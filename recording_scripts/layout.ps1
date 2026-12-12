param(
  [Parameter(Mandatory)][string]$Title,
  [Parameter(Mandatory)][int]$X,
  [Parameter(Mandatory)][int]$Y,
  [Parameter(Mandatory)][int]$W,
  [Parameter(Mandatory)][int]$H,
  [switch]$Top,
  [switch]$Min
)
Add-Type @"
using System;
using System.Text;
using System.Runtime.InteropServices;
public class WinPos {
  public delegate bool EnumProc(IntPtr h, IntPtr l);
  [DllImport("user32.dll")] public static extern bool EnumWindows(EnumProc p, IntPtr l);
  [DllImport("user32.dll")] public static extern int GetWindowText(IntPtr h, StringBuilder s, int n);
  [DllImport("user32.dll")] public static extern bool IsWindowVisible(IntPtr h);
  [DllImport("user32.dll")] public static extern bool SetWindowPos(IntPtr h, IntPtr after, int x, int y, int w, int hh, uint flags);
  [DllImport("user32.dll")] public static extern bool ShowWindow(IntPtr h, int cmd);
  [DllImport("user32.dll")] public static extern bool SetProcessDPIAware();
  [DllImport("user32.dll")] public static extern bool GetWindowRect(IntPtr h, out RECT r);
  [DllImport("dwmapi.dll")] public static extern int DwmGetWindowAttribute(IntPtr h, int a, out RECT r, int sz);
  [StructLayout(LayoutKind.Sequential)] public struct RECT { public int L, T, R, B; }
  public static IntPtr Find(string sub) {
    IntPtr found = IntPtr.Zero;
    EnumWindows((h, l) => {
      if (!IsWindowVisible(h)) return true;
      var sb = new StringBuilder(256); GetWindowText(h, sb, 256);
      if (sb.ToString().Contains(sub)) { found = h; return false; }
      return true;
    }, IntPtr.Zero);
    return found;
  }
}
"@
[WinPos]::SetProcessDPIAware() | Out-Null
$h = [IntPtr]::Zero
for ($i = 0; $i -lt 40 -and $h -eq [IntPtr]::Zero; $i++) { $h = [WinPos]::Find($Title); if ($h -eq [IntPtr]::Zero) { Start-Sleep -Milliseconds 250 } }
if ($h -eq [IntPtr]::Zero) { Write-Error "window '$Title' not found"; exit 1 }
if ($Min) { [WinPos]::ShowWindow($h, 6) | Out-Null; exit 0 }
[WinPos]::ShowWindow($h, 9) | Out-Null   # restore
$after = if ($Top) { [IntPtr](-1) } else { [IntPtr]::Zero }
[WinPos]::SetWindowPos($h, $after, $X, $Y, $W, $H, 0x0040) | Out-Null
# compensate for Windows' invisible resize borders so the visible frame lands exactly on the requested box
$r1 = New-Object WinPos+RECT; $r2 = New-Object WinPos+RECT
[WinPos]::GetWindowRect($h, [ref]$r1) | Out-Null
[WinPos]::DwmGetWindowAttribute($h, 9, [ref]$r2, 16) | Out-Null
$dl = $r2.L - $r1.L; $dt = $r2.T - $r1.T; $dr = $r1.R - $r2.R; $db = $r1.B - $r2.B
[WinPos]::SetWindowPos($h, $after, $X - $dl, $Y - $dt, $W + $dl + $dr, $H + $dt + $db, 0x0040) | Out-Null
