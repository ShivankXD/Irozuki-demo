# Dot-source this in a terminal. Run "cmd" types the command like a person, then really executes it.
$Host.UI.RawUI.WindowTitle = $env:TERM_TITLE
$global:VenvTag = ""
function prompt { "$($global:VenvTag)PS $((Get-Location).Path)> " }

function Show-Prompt {
  Write-Host -NoNewline $global:VenvTag -ForegroundColor DarkGray
  Write-Host -NoNewline "PS $((Get-Location).Path)> " -ForegroundColor Green
}

function Run {
  param([string]$Cmd, [int]$Think = 900, [int]$KeyMs = 55)
  Show-Prompt
  Start-Sleep -Milliseconds $Think
  foreach ($c in $Cmd.ToCharArray()) {
    Write-Host -NoNewline $c
    Start-Sleep -Milliseconds ($KeyMs + (Get-Random -Minimum -20 -Maximum 45))
  }
  Start-Sleep -Milliseconds 350
  Write-Host ""
  Invoke-Expression $Cmd
}

function Idle { param([int]$Ms = 1500) Start-Sleep -Milliseconds $Ms }
