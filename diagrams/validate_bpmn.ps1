param(
    [Parameter(Mandatory = $true)]
    [string] $Xsd
)

$ErrorActionPreference = 'Stop'
$source = Join-Path $PSScriptRoot 'source'
$invariant = [Globalization.CultureInfo]::InvariantCulture
$settings = [Xml.XmlReaderSettings]::new()
$settings.Schemas.XmlResolver = [Xml.XmlUrlResolver]::new()
$null = $settings.Schemas.Add('http://www.omg.org/spec/BPMN/20100524/MODEL', (Resolve-Path -LiteralPath $Xsd).Path)
$settings.ValidationType = 'Schema'
$nodeTypes = 'startEvent','endEvent','boundaryEvent','task','userTask','serviceTask','sendTask','receiveTask','exclusiveGateway'

function Get-Bounds($shape) {
    $bounds = $shape.SelectSingleNode("*[local-name()='Bounds']")
    if (!$bounds) { throw "Missing bounds for $($shape.bpmnElement)" }
    $r = [ordered]@{}
    foreach ($attribute in 'x','y','width','height') {
        $r[$attribute] = [double]::Parse($bounds.GetAttribute($attribute), $invariant)
    }
    if ($r.width -le 0 -or $r.height -le 0) { throw "Invalid bounds for $($shape.bpmnElement)" }
    return $r
}

function Assert-Contains($outer, $inner, [string] $label) {
    if ($inner.x -lt $outer.x -or $inner.y -lt $outer.y -or
        $inner.x + $inner.width -gt $outer.x + $outer.width -or
        $inner.y + $inner.height -gt $outer.y + $outer.height) {
        throw "$label exceeds its lane or participant"
    }
}

function Get-Reachable($starts, $adjacency) {
    $visited = @{}
    $queue = [Collections.Generic.Queue[string]]::new()
    foreach ($id in $starts) { $queue.Enqueue($id) }
    while ($queue.Count) {
        $current = $queue.Dequeue()
        if ($visited.ContainsKey($current)) { continue }
        $visited[$current] = $true
        foreach ($id in $adjacency[$current]) { $queue.Enqueue($id) }
    }
    return $visited
}

foreach ($file in Get-ChildItem -LiteralPath $source -Filter '*.bpmn') {
    $reader = [Xml.XmlReader]::Create($file.FullName, $settings)
    try { while ($reader.Read()) {} } finally { $reader.Dispose() }
    $document = [Xml.XmlDocument]::new()
    $document.XmlResolver = $null
    $document.Load($file.FullName)

    $ids = @{}
    foreach ($element in $document.SelectNodes('//*[@id]')) {
        $id = $element.GetAttribute('id')
        if ($ids.ContainsKey($id)) { throw "$($file.Name): duplicate ID $id" }
        $ids[$id] = $element
    }
    foreach ($element in $document.SelectNodes('//*[@messageRef]')) {
        if ($ids[$element.messageRef].LocalName -ne 'message') { throw 'Invalid messageRef' }
    }

    $di = @{}
    foreach ($entry in $document.SelectNodes('//*[@bpmnElement]')) {
        $id = $entry.bpmnElement
        if (!$ids.ContainsKey($id) -or $di.ContainsKey($id)) { throw "Broken or duplicate DI reference: $id" }
        $di[$id] = $entry
    }
    $drawn = $nodeTypes + @('collaboration','participant','lane','sequenceFlow','messageFlow','dataObjectReference','dataInputAssociation','dataOutputAssociation')
    foreach ($element in $ids.Values) {
        if ($element.LocalName -notin $drawn) { continue }
        $id = $element.GetAttribute('id')
        if (!$di.ContainsKey($id)) { throw "Missing DI for $id" }
        if ($element.LocalName -in 'sequenceFlow','messageFlow','dataInputAssociation','dataOutputAssociation') {
            $waypoints = @($di[$id].SelectNodes("*[local-name()='waypoint']"))
            if ($waypoints.Count -lt 2) { throw "Incomplete path for $id" }
            for ($i = 1; $i -lt $waypoints.Count; $i++) {
                if ($waypoints[$i].x -eq $waypoints[$i-1].x -and $waypoints[$i].y -eq $waypoints[$i-1].y) {
                    throw "Repeated point on $id"
                }
            }
        }
    }

    $owner = @{}
    $pools = $document.SelectNodes("//*[local-name()='participant']")
    foreach ($pool in $pools) {
        if (!$pool.processRef) { continue }
        if ($ids[$pool.processRef].LocalName -ne 'process' -or $owner.ContainsKey($pool.processRef)) {
            throw "Invalid or repeated participant process $($pool.processRef)"
        }
        $owner[$pool.processRef] = $pool.id
    }
    $laneOf = @{}
    foreach ($lane in $document.SelectNodes("//*[local-name()='lane']")) {
        $processId = $lane.ParentNode.ParentNode.id
        $poolId = $owner[$processId]
        $laneRegion = Get-Bounds $di[$lane.id]
        Assert-Contains (Get-Bounds $di[$poolId]) $laneRegion $lane.id
        foreach ($ref in $lane.SelectNodes("*[local-name()='flowNodeRef']")) {
            $id = $ref.InnerText
            if ($ids[$id].ParentNode.id -ne $processId -or $ids[$id].LocalName -notin $nodeTypes -or $laneOf.ContainsKey($id)) {
                throw "Invalid lane assignment for $id"
            }
            Assert-Contains $laneRegion (Get-Bounds $di[$id]) $id
            $laneOf[$id] = $lane.id
        }
    }

    $flows = @($document.SelectNodes("//*[local-name()='sequenceFlow']"))
    $messages = @($document.SelectNodes("//*[local-name()='messageFlow']"))
    foreach ($flow in $flows + $messages) {
        $from = $ids[$flow.sourceRef]
        $to = $ids[$flow.targetRef]
        if (!$from -or !$to) { throw "Invalid endpoint on $($flow.id)" }
        if ($flow.LocalName -eq 'sequenceFlow') {
            if ($from.LocalName -notin $nodeTypes -or $to.LocalName -notin $nodeTypes -or
                $from.ParentNode.id -ne $flow.ParentNode.id -or $to.ParentNode.id -ne $flow.ParentNode.id -or
                $from.outgoing -notcontains $flow.id -or $to.incoming -notcontains $flow.id) {
                throw "Inconsistent sequence flow $($flow.id)"
            }
        } else {
            $sourcePool = if ($from.LocalName -eq 'participant') { $from.id } else { $owner[$from.ParentNode.id] }
            $targetPool = if ($to.LocalName -eq 'participant') { $to.id } else { $owner[$to.ParentNode.id] }
            if (!$sourcePool -or !$targetPool -or $sourcePool -eq $targetPool) { throw "Invalid pool crossing $($flow.id)" }
            $refs = @($from.GetAttribute('messageRef'), $to.GetAttribute('messageRef'))
            $refs += @($to.SelectNodes("*[local-name()='messageEventDefinition']") | ForEach-Object { $_.messageRef })
            if ($flow.messageRef -notin $refs) { throw "Inconsistent message $($flow.id)" }
        }
    }

    $associations = @($document.SelectNodes("//*[local-name()='dataInputAssociation' or local-name()='dataOutputAssociation']"))
    foreach ($link in $associations) {
        $from = $ids[$link.sourceRef]
        $to = $ids[$link.targetRef]
        $task = $link.ParentNode
        if ($link.LocalName -eq 'dataInputAssociation') {
            if ($from.LocalName -ne 'dataObjectReference' -or $to.LocalName -ne 'dataInput' -or
                $from.ParentNode.id -ne $task.ParentNode.id -or $to.ParentNode.ParentNode.id -ne $task.id) {
                throw "Invalid data input $($link.id)"
            }
        } elseif ($from.LocalName -ne 'dataOutput' -or $to.LocalName -ne 'dataObjectReference' -or
            $from.ParentNode.ParentNode.id -ne $task.id -or $to.ParentNode.id -ne $task.ParentNode.id) {
            throw "Invalid data output $($link.id)"
        }
    }

    $nodes = @($ids.Values | Where-Object LocalName -in $nodeTypes)
    $next = @{}
    $previous = @{}
    foreach ($node in $nodes) {
        if (!$laneOf.ContainsKey($node.id)) { throw "Unassigned flow node $($node.id)" }
        $next[$node.id] = @()
        $previous[$node.id] = @()
        $incoming = @($node.SelectNodes("*[local-name()='incoming']"))
        $outgoing = @($node.SelectNodes("*[local-name()='outgoing']"))
        foreach ($reference in $incoming) {
            if ($ids[$reference.InnerText].targetRef -ne $node.id) { throw "Broken incoming reference on $($node.id)" }
        }
        foreach ($reference in $outgoing) {
            if ($ids[$reference.InnerText].sourceRef -ne $node.id) { throw "Broken outgoing reference on $($node.id)" }
        }
        switch ($node.LocalName) {
            'startEvent' {
                if ($incoming.Count -ne 0 -or $outgoing.Count -ne 1 -or
                    $node.SelectNodes("*[local-name()='timerEventDefinition' or local-name()='messageEventDefinition']").Count -ne 1) {
                    throw "Invalid start event $($node.id)"
                }
            }
            'endEvent' {
                if ($incoming.Count -lt 1 -or $outgoing.Count -ne 0) { throw "Invalid end event $($node.id)" }
            }
            'boundaryEvent' {
                if ($incoming.Count -ne 0 -or $outgoing.Count -ne 1 -or $node.cancelActivity -ne 'true' -or
                    $ids[$node.attachedToRef].LocalName -ne 'receiveTask' -or $laneOf[$node.attachedToRef] -ne $laneOf[$node.id]) {
                    throw "Invalid timeout event $($node.id)"
                }
            }
            'exclusiveGateway' {
                $conditions = @($outgoing | ForEach-Object { $ids[$_.InnerText].conditionExpression } | Where-Object { $_ })
                if ($node.gatewayDirection -eq 'Diverging') {
                    if ($incoming.Count -ne 1 -or $outgoing.Count -lt 2 -or $conditions.Count -ne $outgoing.Count) {
                        throw "Incomplete decision $($node.id)"
                    }
                    $distinct = @($conditions | ForEach-Object InnerText | Sort-Object -Unique)
                    if ($distinct.Count -ne $outgoing.Count -or $distinct -contains '') {
                        throw "Missing or repeated condition on $($node.id)"
                    }
                } elseif ($node.gatewayDirection -ne 'Converging' -or $incoming.Count -lt 2 -or
                    $outgoing.Count -ne 1 -or $conditions.Count -ne 0) {
                    throw "Invalid merge $($node.id)"
                }
            }
        }
    }
    foreach ($flow in $flows) {
        $next[$flow.sourceRef] += $flow.targetRef
        $previous[$flow.targetRef] += $flow.sourceRef
    }
    foreach ($event in $nodes | Where-Object LocalName -eq 'boundaryEvent') {
        $next[$event.attachedToRef] += $event.id
        $previous[$event.id] += $event.attachedToRef
    }
    $starts = @($nodes | Where-Object LocalName -eq 'startEvent' | ForEach-Object id)
    $ends = @($nodes | Where-Object LocalName -eq 'endEvent' | ForEach-Object id)
    if ((Get-Reachable $starts $next).Count -ne $nodes.Count -or (Get-Reachable $ends $previous).Count -ne $nodes.Count) {
        throw "$($file.Name): a flow node has no start-to-end path"
    }
    Write-Output ("{0}: XSD, DI, pools, lanes, branches and paths OK ({1} starts, {2} ends, {3} message flows, {4} data links)" -f
        $file.BaseName, $starts.Count, $ends.Count, $messages.Count, $associations.Count)
}
