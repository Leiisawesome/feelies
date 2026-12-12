$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'

$Repo = (git --no-pager rev-parse --show-toplevel)
if ($LASTEXITCODE -ne 0) { throw "git rev-parse failed: $LASTEXITCODE" }
$Repo = $Repo.Trim()
$Ref = 'b4e872bcdc4de15f3d09bd0fa5a9038471646a6b'
$Utf8 = New-Object System.Text.UTF8Encoding $false
$IdRe = [regex]::new('\bF-[A-Z][A-Za-z0-9]*(?:-[A-Za-z0-9]+)?\b')
$OutDir = Join-Path $env:USERPROFILE 'feelies-probes\T-21'
if (-not (Test-Path -LiteralPath $OutDir)) {
    New-Item -ItemType Directory -Path $OutDir | Out-Null
}

function Split-GitText([string]$text) {
    if ($text.Length -gt 0 -and [int]$text[0] -eq 0xFEFF) {
        $text = $text.Substring(1)
    }
    $parts = $text.Split([string[]]@("`n"), [System.StringSplitOptions]::None)
    $n = $parts.Length
    if ($n -gt 0 -and $parts[$n - 1].Length -eq 0) {
        $n = $n - 1
    }
    $lines = New-Object string[] $n
    for ($i = 0; $i -lt $n; $i++) {
        $lines[$i] = $parts[$i].TrimEnd([char]13)
    }
    return ,$lines
}

function Read-GitShow([string]$rel) {
    $git = (Get-Command git -ErrorAction Stop).Source
    $psi = New-Object System.Diagnostics.ProcessStartInfo
    $psi.FileName = $git
    $psi.WorkingDirectory = $Repo
    $spec = '{0}:{1}' -f $Ref, $rel
    $psi.Arguments = "--no-pager show `"$spec`""
    $psi.RedirectStandardOutput = $true
    $psi.RedirectStandardError = $true
    $psi.UseShellExecute = $false
    $psi.CreateNoWindow = $true
    $psi.StandardOutputEncoding = $Utf8
    $psi.StandardErrorEncoding = $Utf8
    $proc = New-Object System.Diagnostics.Process
    $proc.StartInfo = $psi
    [void]$proc.Start()
    $outTask = $proc.StandardOutput.ReadToEndAsync()
    $errTask = $proc.StandardError.ReadToEndAsync()
    [void]$proc.WaitForExit()
    $stdout = $outTask.GetAwaiter().GetResult()
    $stderr = $errTask.GetAwaiter().GetResult()
    if ($proc.ExitCode -ne 0) {
        throw "git show failed ($($proc.ExitCode)) for ${spec}: $stderr"
    }
    return Split-GitText $stdout
}

function Parse-CsvLine([string]$line) {
    $fields = New-Object System.Collections.Generic.List[string]
    $i = 0
    $n = $line.Length
    while ($i -lt $n) {
        if ($line[$i] -eq '"') {
            $i++
            $sb = New-Object System.Text.StringBuilder
            while ($i -lt $n) {
                if ($line[$i] -eq '"') {
                    if ((($i + 1) -lt $n) -and ($line[$i + 1] -eq '"')) {
                        [void]$sb.Append('"')
                        $i += 2
                    } else {
                        $i++
                        break
                    }
                } else {
                    [void]$sb.Append($line[$i])
                    $i++
                }
            }
            [void]$fields.Add($sb.ToString())
            if (($i -lt $n) -and ($line[$i] -eq ',')) { $i++ }
        } else {
            $start = $i
            while (($i -lt $n) -and ($line[$i] -ne ',')) { $i++ }
            [void]$fields.Add($line.Substring($start, $i - $start))
            if (($i -lt $n) -and ($line[$i] -eq ',')) { $i++ }
        }
    }
    return ,$fields
}

function Format-CsvField([string]$s) {
    if ($null -eq $s) { $s = '' }
    return '"' + $s.Replace('"', '""') + '"'
}

function Test-Phrase([string[]]$lines, [int]$lineNo, [string]$phrase) {
    if ($lineNo -lt 1 -or $lineNo -gt $lines.Length) { return $false }
    $a = $lines[$lineNo - 1]
    $b = ''
    if ($lineNo -lt $lines.Length) { $b = $lines[$lineNo] }
    if ($a.Contains($phrase)) { return $true }
    if (($b.Length -gt 0) -and $b.Contains($phrase)) { return $true }
    $joined = $a.TrimEnd() + ' ' + $b.TrimStart()
    if ($joined.Contains($phrase)) { return $true }
    return $false
}

function Get-Sha256Text([string]$path) {
    $sha = [System.Security.Cryptography.SHA256]::Create()
    $fs = [System.IO.File]::Open($path, [System.IO.FileMode]::Open, [System.IO.FileAccess]::Read, [System.IO.FileShare]::Read)
    try {
        $hash = $sha.ComputeHash($fs)
    } finally {
        $fs.Dispose()
        $sha.Dispose()
    }
    return ([System.BitConverter]::ToString($hash)).Replace('-', '')
}

$csvLines = Read-GitShow 'docs/architecture/target/out/exec/P-99c_findings_register.csv'
$decLines = Read-GitShow 'docs/architecture/target/position_engine/decisions.md'
$ledLines = Read-GitShow 'docs/architecture/target/out/exec/LEDGER.md'

if (-not $decLines[2068].StartsWith('BEGIN D-256')) {
    throw "decisions.md line 2069 is not BEGIN D-256: $($decLines[2068])"
}
$d66 = -1
for ($i = 0; $i -lt $decLines.Length; $i++) {
    if ($decLines[$i].StartsWith('### D-66')) {
        $d66 = $i + 1
        break
    }
}
if ($d66 -ne 2764) { throw "### D-66 line is $d66, expected 2764" }

$rows = New-Object System.Collections.Generic.List[object]
foreach ($csvLine in $csvLines) {
    if ($csvLine.Length -eq 0) { continue }
    $parsed = Parse-CsvLine $csvLine
    if ($parsed.Count -ne 18) { throw "P-99c row field count $($parsed.Count) for $($parsed[0])" }
    [void]$rows.Add($parsed)
}
if ($rows.Count -ne 297) { throw "P-99c rows $($rows.Count), expected 297" }

$p99Counts = New-Object 'System.Collections.Generic.Dictionary[string,int]' ([StringComparer]::Ordinal)
foreach ($name in @('CARRIED-14E', 'CARRIED-PAPER-LIVE', 'OPERATOR-POLICY', 'BACKLOG', 'ACCEPTED', 'CLOSED', 'RECORD')) {
    $p99Counts[$name] = 0
}
$reg = New-Object 'System.Collections.Generic.Dictionary[string,object]' ([StringComparer]::Ordinal)
foreach ($parsed in $rows) {
    $id = [string]$parsed[0]
    $disp = [string]$parsed[16]
    $note = [string]$parsed[17]
    if (-not $p99Counts.ContainsKey($disp)) { throw "unknown P-99c disposition $disp for $id" }
    $p99Counts[$disp] = [int]$p99Counts[$disp] + 1
    if ($reg.ContainsKey($id)) { throw "duplicate P-99c id $id" }
    $reg[$id] = [pscustomobject]@{
        P99    = $disp
        E14    = $disp
        Source = 'P-99c'
        Note   = $note
        From   = $disp
    }
}
$expectP99 = @{
    'CARRIED-14E'        = 10
    'CARRIED-PAPER-LIVE' = 18
    'OPERATOR-POLICY'    = 6
    'BACKLOG'            = 26
    'ACCEPTED'           = 20
    'CLOSED'             = 56
    'RECORD'             = 161
}
foreach ($name in @($expectP99.Keys)) {
    if ([int]$p99Counts[$name] -ne [int]$expectP99[$name]) {
        throw "P-99c $name is $($p99Counts[$name]), expected $($expectP99[$name])"
    }
}

$changes = @(
    @{ id = 'F-P96-3'; from = 'BACKLOG'; to = 'CLOSED'; rel = 'docs/architecture/target/position_engine/decisions.md'; line = 2085; phrase = 'F-P96-3 closed'; source = 'decisions.md:2085' }
    @{ id = 'F-P99b-4'; from = 'BACKLOG'; to = 'CLOSED'; rel = 'docs/architecture/target/position_engine/decisions.md'; line = 2085; phrase = 'F-P99b-4 closed by this entry.'; source = 'decisions.md:2085' }
    @{ id = 'F-T2-7'; from = 'OPERATOR-POLICY'; to = 'CLOSED'; rel = 'docs/architecture/target/position_engine/decisions.md'; line = 2165; phrase = 'F-T2-7 and F-T2-10 closed'; source = 'decisions.md:2165' }
    @{ id = 'F-T2-10'; from = 'OPERATOR-POLICY'; to = 'CLOSED'; rel = 'docs/architecture/target/position_engine/decisions.md'; line = 2165; phrase = 'F-T2-10 closed'; source = 'decisions.md:2165' }
    @{ id = 'F-C16-1'; from = 'NEW'; to = 'CARRIED-14E'; rel = 'docs/architecture/target/position_engine/decisions.md'; line = 2126; phrase = 'F-C16-1, CARRIED-14E'; source = 'decisions.md:2126' }
    @{ id = 'F-C16-2'; from = 'NEW'; to = 'ACCEPTED'; rel = 'docs/architecture/target/position_engine/decisions.md'; line = 2112; phrase = 'ACCEPTED as F-C16-2'; source = 'decisions.md:2112' }
    @{ id = 'F-C16-3'; from = 'NEW'; to = 'CLOSED'; rel = 'docs/architecture/target/out/exec/LEDGER.md'; line = 39670; phrase = 'Closed by D-258.'; source = 'LEDGER.md:39670' }
    @{ id = 'F-C16-4'; from = 'NEW'; to = 'CLOSED'; rel = 'docs/architecture/target/out/exec/LEDGER.md'; line = 39671; phrase = 'Closed by D-259.'; source = 'LEDGER.md:39671' }
    @{ id = 'F-C16-5'; from = 'NEW'; to = 'CLOSED'; rel = 'docs/architecture/target/out/exec/LEDGER.md'; line = 39674; phrase = 'closed by D-261.'; source = 'LEDGER.md:39674' }
    @{ id = 'F-C16-6'; from = 'NEW'; to = 'CLOSED'; rel = 'docs/architecture/target/out/exec/LEDGER.md'; line = 39991; phrase = 'Closed by D-263'; source = 'LEDGER.md:39991' }
    @{ id = 'F-C16-7'; from = 'NEW'; to = 'CLOSED'; rel = 'docs/architecture/target/out/exec/LEDGER.md'; line = 39992; phrase = 'Closed by D-264'; source = 'LEDGER.md:39992' }
    @{ id = 'F-C16-8'; from = 'NEW'; to = 'CLOSED'; rel = 'docs/architecture/target/out/exec/LEDGER.md'; line = 39994; phrase = 'Closed by D-263'; source = 'LEDGER.md:39994' }
    @{ id = 'F-C16-9'; from = 'NEW'; to = 'RECORD'; rel = 'docs/architecture/target/position_engine/decisions.md'; line = 2265; phrase = 'F-C16-9 (RECORD)'; source = 'decisions.md:2265' }
    @{ id = 'F-C16-10'; from = 'NEW'; to = 'CLOSED'; rel = 'docs/architecture/target/out/exec/LEDGER.md'; line = 39999; phrase = 'Closed by D-263.'; source = 'LEDGER.md:39999' }
    @{ id = 'F-C16-11'; from = 'NEW'; to = 'CLOSED'; rel = 'docs/architecture/target/out/exec/LEDGER.md'; line = 40001; phrase = 'Closed by D-264.'; source = 'LEDGER.md:40001' }
    @{ id = 'F-C16-12'; from = 'NEW'; to = 'CARRIED-14E'; rel = 'docs/architecture/target/out/exec/LEDGER.md'; line = 40003; phrase = 'OPEN, carried to 14E'; source = 'LEDGER.md:40003' }
    @{ id = 'F-P23b-c'; from = 'BACKLOG'; to = 'CARRIED-PAPER-LIVE'; rel = 'docs/architecture/target/position_engine/decisions.md'; line = 2760; phrase = 'F-P23b-c CARRIED-14E -> CARRIED-PAPER-LIVE'; source = 'decisions.md:2760' }
    @{ id = 'F-C17-1'; from = 'NEW'; to = 'BACKLOG'; rel = 'docs/architecture/target/position_engine/decisions.md'; line = 2624; phrase = 'are BACKLOG: over-blocking only'; source = 'decisions.md:2624' }
    @{ id = 'F-C17-2'; from = 'NEW'; to = 'BACKLOG'; rel = 'docs/architecture/target/position_engine/decisions.md'; line = 2624; phrase = 'are BACKLOG: over-blocking only'; source = 'decisions.md:2624' }
)
if ($changes.Count -ne 19) { throw "change list $($changes.Count), expected 19" }

foreach ($ch in $changes) {
    $id = [string]$ch.id
    $from = [string]$ch.from
    if ($from -eq 'NEW') {
        if ($reg.ContainsKey($id)) { throw "$id from NEW but present in P-99c" }
    } else {
        if (-not $reg.ContainsKey($id)) { throw "$id missing from P-99c" }
        if ($reg[$id].P99 -ne $from) { throw "$id P-99c disposition $($reg[$id].P99), change from $from" }
    }
    $blob = $decLines
    if ($ch.rel -eq 'docs/architecture/target/out/exec/LEDGER.md') { $blob = $ledLines }
    if (-not (Test-Phrase $blob ([int]$ch.line) ([string]$ch.phrase))) {
        throw "phrase not on line $($ch.line) or the next for ${id}: $($ch.phrase)"
    }
    if ($from -eq 'NEW') {
        $reg[$id] = [pscustomobject]@{
            P99    = 'NEW'
            E14    = [string]$ch.to
            Source = [string]$ch.source
            Note   = ''
            From   = 'NEW'
        }
    } else {
        $reg[$id].E14 = [string]$ch.to
        $reg[$id].Source = [string]$ch.source
        $reg[$id].From = $from
    }
}

$reg['F-P23b-c'].Note = 'Drain-RNG half closed; entry order_id half does not affect the 14E bar (D-276).'
$reg['F-T2-7'].Note = ''
$reg['F-T2-10'].Note = ''

$scanned = New-Object 'System.Collections.Generic.HashSet[string]' ([StringComparer]::Ordinal)
for ($ln = 2069; $ln -lt $d66; $ln++) {
    foreach ($m in $IdRe.Matches($decLines[$ln - 1])) {
        [void]$scanned.Add($m.Value)
    }
}
for ($ln = 38973; $ln -le $ledLines.Length; $ln++) {
    foreach ($m in $IdRe.Matches($ledLines[$ln - 1])) {
        [void]$scanned.Add($m.Value)
    }
}
$expectedScan = New-Object 'System.Collections.Generic.HashSet[string]' ([StringComparer]::Ordinal)
foreach ($ch in $changes) {
    [void]$expectedScan.Add([string]$ch.id)
}
if ($scanned.Count -ne 19) { throw "scanned $($scanned.Count), expected 19" }
if ($expectedScan.Count -ne 19) { throw "expected scan set $($expectedScan.Count), expected 19" }
foreach ($sid in $scanned) {
    if (-not $expectedScan.Contains($sid)) { throw "scanned id not in change list: $sid" }
}
foreach ($sid in $expectedScan) {
    if (-not $scanned.Contains($sid)) { throw "change-list id not scanned: $sid" }
}

$order = @('CARRIED-14E', 'CARRIED-PAPER-LIVE', 'OPERATOR-POLICY', 'BACKLOG', 'ACCEPTED', 'CLOSED', 'RECORD')
$want = @{
    'CARRIED-14E'        = 12
    'CARRIED-PAPER-LIVE' = 19
    'OPERATOR-POLICY'    = 4
    'BACKLOG'            = 25
    'ACCEPTED'           = 21
    'CLOSED'             = 68
    'RECORD'             = 162
}
$counts = New-Object 'System.Collections.Generic.Dictionary[string,int]' ([StringComparer]::Ordinal)
foreach ($name in $order) { $counts[$name] = 0 }
$ids = New-Object string[] $reg.Count
$reg.Keys.CopyTo($ids, 0)
[Array]::Sort($ids, [StringComparer]::Ordinal)
foreach ($id in $ids) {
    $e14 = [string]$reg[$id].E14
    if (-not $counts.ContainsKey($e14)) { throw "unknown 14E disposition $e14 for $id" }
    $counts[$e14] = [int]$counts[$e14] + 1
    $note = [string]$reg[$id].Note
    if ($note.Contains('|')) { throw "note contains pipe: $id" }
}
foreach ($name in $order) {
    if ([int]$counts[$name] -ne [int]$want[$name]) {
        throw "14E $name is $($counts[$name]), expected $($want[$name])"
    }
}
if ($ids.Length -ne 311) { throw "total $($ids.Length), expected 311" }

$csv = New-Object System.Text.StringBuilder
[void]$csv.Append("id,disposition_p99c,disposition_14e,source,note`n")
foreach ($id in $ids) {
    $row = $reg[$id]
    $fields = @(
        (Format-CsvField $id),
        (Format-CsvField ([string]$row.P99)),
        (Format-CsvField ([string]$row.E14)),
        (Format-CsvField ([string]$row.Source)),
        (Format-CsvField ([string]$row.Note))
    )
    [void]$csv.Append(($fields -join ','))
    [void]$csv.Append("`n")
}

$md = New-Object System.Text.StringBuilder
[void]$md.Append("# P-14E findings register`n`n")
[void]$md.Append("Generated by P-14E_make_register.ps1 at b4e872bc (D-266, D-276). Not hand-edited.`n`n")
[void]$md.Append("| disposition | n |`n")
[void]$md.Append("|---|---|`n")
foreach ($name in $order) {
    [void]$md.Append("| $name | $($counts[$name]) |`n")
}
[void]$md.Append("`n")
foreach ($name in $order) {
    [void]$md.Append("## $name`n`n")
    [void]$md.Append("| id | from | note | source |`n")
    [void]$md.Append("|---|---|---|---|`n")
    foreach ($id in $ids) {
        if ([string]$reg[$id].E14 -ne $name) { continue }
        $row = $reg[$id]
        [void]$md.Append("| $id | $($row.From) | $($row.Note) | $($row.Source) |`n")
    }
    [void]$md.Append("`n")
}

$csvPath = Join-Path $OutDir 'P-14E_findings_register.csv'
$mdPath = Join-Path $OutDir 'P-14E_findings_register.md'
[System.IO.File]::WriteAllText($csvPath, $csv.ToString(), $Utf8)
[System.IO.File]::WriteAllText($mdPath, $md.ToString(), $Utf8)

foreach ($name in $order) {
    Write-Output ("{0}={1}" -f $name, [int]$counts[$name])
}
Write-Output ("TOTAL={0}" -f $ids.Length)
Write-Output ("SCANNED={0}" -f $scanned.Count)
Write-Output ("SHA256_CSV={0}" -f (Get-Sha256Text $csvPath))
Write-Output ("SHA256_MD={0}" -f (Get-Sha256Text $mdPath))
