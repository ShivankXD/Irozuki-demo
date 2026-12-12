$env:TERM_TITLE = "Irozuke Frontend"
. "$PSScriptRoot\typed.ps1"
Clear-Host

function Wait-Port([int]$Port) {
  while ($true) {
    try { $c = New-Object Net.Sockets.TcpClient; $c.Connect("127.0.0.1", $Port); $c.Close(); return } catch { Start-Sleep -Milliseconds 400 }
  }
}
Wait-Port 8000
Idle 4000
Idle 800
Run "cd D:\Irozuke"
Run "python -m http.server 5500"
