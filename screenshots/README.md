# Proses sübutları

`terminal-log.txt` faktiki ChatGPT Linux terminalının çıxışıdır və şəxsi kompüter ekran görüntüsü deyil. Müəllim tələb etdiyi görüntülər üçün öz terminalında (Windows PowerShell) aşağıdakıları icra edin və həqiqi ekran şəklini çəkin:

```powershell
Write-Output "M2026201182"
whoami
Get-Date
python --version
pip list | Select-Object -First 10
python gen_w1.py 2026201182
python -m src.lab1_run
```

Hər görüntüdə ID, whoami və tarix görünsün. Linux/macOS-da `date` və `pip list | head` istifadə oluna bilər.
