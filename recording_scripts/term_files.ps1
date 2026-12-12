$env:TERM_TITLE = "Irozuke Files"
. "$PSScriptRoot\typed.ps1"
Clear-Host
while (-not (Test-Path "$PSScriptRoot\go.flag")) { Start-Sleep -Milliseconds 200 }
Idle 1200
Run "cd 'E:\Downloads\Irozuke demo'"
Run "ls"
Idle 1500
Run "ls 01_Original_Manga_PDF"
Idle 2000
Run "ls 02_Colorized_Output_PDF"
Idle 2500
Run "ls 03_Videos"
Idle 3500
