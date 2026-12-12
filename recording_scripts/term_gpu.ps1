$env:TERM_TITLE = "Irozuke GPU"
. "$PSScriptRoot\typed.ps1"
Clear-Host

function Wait-Port([int]$Port) {
  while ($true) {
    try { $c = New-Object Net.Sockets.TcpClient; $c.Connect("127.0.0.1", $Port); $c.Close(); return } catch { Start-Sleep -Milliseconds 400 }
  }
}
Wait-Port 5500
Idle 3500
Idle 800
Run "curl.exe http://localhost:8000/health"
Idle 1200
Run "curl.exe http://localhost:5500/ -s -o NUL -w '%{http_code}`n'"
Idle 1500
Run "nvidia-smi --query-gpu=name,utilization.gpu,memory.used,temperature.gpu --format=csv -l 2"
