$env:TERM_TITLE = "Irozuke Backend"
. "$PSScriptRoot\typed.ps1"
$env:PYTHONUTF8 = "1"
Clear-Host
while (-not (Test-Path "$PSScriptRoot\go.flag")) { Start-Sleep -Milliseconds 200 }
Idle 1200
Run "cd D:\Irozuke"
Idle 700
Run "git fetch origin"
Run "git status -sb"
Idle 600
Run "git log --oneline -5"
Idle 1500
Run "ls"
Idle 1300
Run "cd backend"
Run "ls"
Idle 1500
Run "ls models, manga_colorization_v2\networks"
Idle 1600
Run "C:\Users\shiva\irozuke_env\Scripts\Activate.ps1"
$global:VenvTag = "(irozuke_env) "
Idle 600
Run "python -c `"import torch; print('torch', torch.__version__, '| CUDA:', torch.cuda.is_available(), '|', torch.cuda.get_device_name(0))`""
Idle 1500
Run "python -m uvicorn main:app --port 8000"
