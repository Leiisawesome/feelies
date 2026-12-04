$ErrorActionPreference = 'Stop'
$items = @($input)
$text = $items -join "`n"
$bom = 'no'
if ($text.Length -gt 0 -and [int][char]$text[0] -eq 0xFEFF) {
    $text = $text.Substring(1)
    $bom = 'yes'
}
if ([string]::IsNullOrWhiteSpace($text)) {
    throw 'no payload'
}
$payload = $text | ConvertFrom-Json
$Command = $payload.command
if ($null -eq $Command -or $Command -isnot [string] -or [string]::IsNullOrWhiteSpace($Command)) {
    throw 'no command'
}
$flat = $Command.Replace('"', '').Replace("'", '').Replace('`', '')
$gitRe = '(?i)\bgit(?:\.exe)?(?:\s+(?:-C\s+\S+|-c\s+\S+|-{1,2}\S+))*\s+push\b'
$ghRe = '(?i)\bgh(?:\.exe)?(?:\s+(?:-R|--repo)\s+\S+)?\s+(?:workflow\s+run|run\s+rerun|pr\s+merge|pr\s+ready)\b'
$gitMatch = [regex]::Match($flat, $gitRe)
$ghMatch = [regex]::Match($flat, $ghRe)
if ($gitMatch.Success) {
    $decision = 'deny'
    $rule = 'git push'
} elseif ($ghMatch.Success) {
    $decision = 'deny'
    $verb = [regex]::Match(
        $ghMatch.Value,
        '(?i)(workflow\s+run|run\s+rerun|pr\s+merge|pr\s+ready)'
    )
    $rule = ([regex]::Replace($verb.Value, '\s+', ' ')).Trim()
} else {
    $decision = 'allow'
    $rule = ''
}
if ($decision -eq 'allow') {
    $out = '{"permission":"allow"}'
} else {
    $user = "Blocked by the 14E guard (D-267): $rule"
    $agent = "$user. This is a STOP: report it verbatim and do not work around it."
    $out = '{"permission":"deny","user_message":"' + $user + '","agent_message":"' + $agent + '"}'
}
[Console]::Out.Write($out)
try {
    $logPath = $null
    if (-not [string]::IsNullOrWhiteSpace($env:FEELIES_GUARD_LOG)) {
        $logPath = $env:FEELIES_GUARD_LOG
    } elseif (-not [string]::IsNullOrWhiteSpace($env:USERPROFILE)) {
        $dir = Join-Path $env:USERPROFILE 'feelies-probes\hooks'
        if (-not (Test-Path -LiteralPath $dir)) {
            New-Item -ItemType Directory -Path $dir | Out-Null
        }
        $logPath = Join-Path $dir 'guard.log'
    }
    if ($null -ne $logPath) {
        $stamp = [DateTimeOffset]::Now.ToString('o')
        $psv = $PSVersionTable.PSVersion.ToString()
        $nItems = @($items).Count
        $nLen = $text.Length
        if ($decision -eq 'allow') {
            $how = 'allow'
        } else {
            $how = "deny:$rule"
        }
        $shown = $Command
        if ($shown.Length -gt 300) {
            $shown = $shown.Substring(0, 300)
        }
        $line = "$stamp|ps=$psv|items=$nItems|len=$nLen|bom=$bom|$how|$shown"
        Add-Content -LiteralPath $logPath -Value $line -Encoding ascii
    }
} catch {
}
exit 0
