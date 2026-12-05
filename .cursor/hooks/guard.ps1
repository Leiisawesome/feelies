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

function T([string]$s, [bool]$splitComma) {
    $bt = [char]96
    $dq = [char]34
    $sq = [char]39
    $seps = ';|&()'
    $buf = New-Object System.Text.StringBuilder
    $acc = New-Object System.Collections.Generic.List[string]
    $quote = [char]0
    $i = 0
    $n = $s.Length
    while ($i -lt $n) {
        $c = $s[$i]
        if ($quote -ne [char]0) {
            if ($c -eq $bt) {
                if (($i + 1) -lt $n) {
                    $n1 = $s[$i + 1]
                    if ($n1 -eq [char]10 -or $n1 -eq [char]13) {
                        [void]$buf.Append(' ')
                        if ($n1 -eq [char]13 -and ($i + 2) -lt $n -and $s[$i + 2] -eq [char]10) {
                            $i += 3
                        } else {
                            $i += 2
                        }
                        continue
                    }
                    [void]$buf.Append($s[$i + 1])
                    $i += 2
                } else {
                    $i += 1
                }
                continue
            }
            if ($c -eq $quote) {
                $quote = [char]0
                $i += 1
                continue
            }
            [void]$buf.Append($c)
            $i += 1
            continue
        }
        if ($c -eq $bt) {
            if (($i + 1) -lt $n) {
                $n1 = $s[$i + 1]
                if ($n1 -eq [char]10 -or $n1 -eq [char]13) {
                    if ($buf.Length -gt 0) {
                        $acc.Add($buf.ToString())
                        [void]$buf.Clear()
                    }
                    if ($n1 -eq [char]13 -and ($i + 2) -lt $n -and $s[$i + 2] -eq [char]10) {
                        $i += 3
                    } else {
                        $i += 2
                    }
                    continue
                }
                [void]$buf.Append($s[$i + 1])
                $i += 2
            } else {
                $i += 1
            }
            continue
        }
        if ($c -eq $dq -or $c -eq $sq) {
            $quote = $c
            $i += 1
            continue
        }
        if ($seps.IndexOf($c) -ge 0) {
            if ($buf.Length -gt 0) {
                $acc.Add($buf.ToString())
                [void]$buf.Clear()
            }
            $acc.Add([string]$c)
            $i += 1
            continue
        }
        if ($splitComma -and $c -eq ',') {
            if ($buf.Length -gt 0) {
                $acc.Add($buf.ToString())
                [void]$buf.Clear()
            }
            $i += 1
            continue
        }
        if ([char]::IsWhiteSpace($c)) {
            if ($buf.Length -gt 0) {
                $acc.Add($buf.ToString())
                [void]$buf.Clear()
            }
            $i += 1
            continue
        }
        [void]$buf.Append($c)
        $i += 1
    }
    if ($buf.Length -gt 0) {
        $acc.Add($buf.ToString())
    }
    return ,$acc.ToArray()
}

function Walk([string]$s, [int]$depth, $bucket, [bool]$splitComma) {
    $raw = T $s $splitComma
    $seq = New-Object System.Collections.Generic.List[string]
    foreach ($item in @($raw)) {
        if ($item -is [string]) {
            [void]$seq.Add($item)
        }
    }
    [void]$bucket.Add($seq)
    if ($depth -ge 3) {
        return
    }
    foreach ($tok in $seq) {
        $has = $false
        foreach ($ch in $tok.ToCharArray()) {
            if ([char]::IsWhiteSpace($ch)) {
                $has = $true
                break
            }
        }
        if ($has) {
            Walk $tok ($depth + 1) $bucket $splitComma
        }
    }
}

function Scan([object[]]$incoming) {
    $seq = New-Object System.Collections.Generic.List[string]
    foreach ($item in @($incoming)) {
        if ($item -is [string]) {
            [void]$seq.Add($item)
        }
    }
    $n = $seq.Count
    for ($i = 0; $i -lt $n; $i++) {
        $low = $seq[$i].ToLowerInvariant()
        if ($low -match '^(?:.*[\\/])?git(?:\.exe|\.cmd|\.bat)?$') {
            $j = $i + 1
            while ($j -lt $n -and $seq[$j].StartsWith('-')) {
                $opt = [string]$seq[$j]
                if ($opt.Equals('-C') -or $opt.Equals('-c') -or $opt.Equals('--git-dir') -or $opt.Equals('--work-tree') -or $opt.Equals('--namespace') -or $opt.Equals('--config-env')) {
                    $j += 2
                } else {
                    $j += 1
                }
            }
            if ($j -lt $n) {
                $sub = $seq[$j].ToLowerInvariant()
                if ($sub.Equals('push')) {
                    return 'git push'
                }
                if ($sub.Equals('send-pack')) {
                    return 'git send-pack'
                }
                if ($sub.Equals('subtree')) {
                    for ($k = $j + 1; $k -lt $n; $k++) {
                        $seg = [string]$seq[$k]
                        if ($seg.Equals(';') -or $seg.Equals('|') -or $seg.Equals('&') -or $seg.Equals('(') -or $seg.Equals(')')) {
                            break
                        }
                        if ($seg.ToLowerInvariant().Equals('push')) {
                            return 'git subtree push'
                        }
                    }
                }
            }
        }
        if ($low -match '^(?:.*[\\/])?gh(?:\.exe)?$') {
            $j = $i + 1
            while ($j -lt $n -and $seq[$j].StartsWith('-')) {
                $opt = [string]$seq[$j]
                if ($opt.Equals('-R') -or $opt.Equals('--repo')) {
                    $j += 2
                } else {
                    $j += 1
                }
            }
            if (($j + 1) -lt $n) {
                $a = $seq[$j].ToLowerInvariant()
                $b = $seq[$j + 1].ToLowerInvariant()
                $pair = $a + ' ' + $b
                if ($pair.Equals('workflow run') -or $pair.Equals('run rerun') -or $pair.Equals('pr merge') -or $pair.Equals('pr ready')) {
                    return $pair
                }
            }
            if ($j -lt $n -and $seq[$j].ToLowerInvariant().Equals('api')) {
                for ($k = $j + 1; $k -lt $n; $k++) {
                    $tok = $seq[$k].ToLowerInvariant()
                    if ($tok.Contains('/merge') -or $tok.Contains('/dispatches') -or $tok.Contains('/rerun') -or $tok.Contains('mergepullrequest') -or $tok.Contains('markpullrequestreadyforreview') -or $tok.Contains('enablepullrequestautomerge')) {
                        return 'gh api write'
                    }
                }
            }
        }
    }
    return ''
}

$seqs = New-Object System.Collections.Generic.List[object]
$null = Walk $Command 0 $seqs $true
$null = Walk $Command 0 $seqs $false
$decision = 'allow'
$rule = ''
foreach ($seq in $seqs) {
    $hit = Scan -incoming @($seq)
    if (-not [string]::IsNullOrEmpty([string]$hit)) {
        $decision = 'deny'
        $rule = [string]$hit
        break
    }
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
