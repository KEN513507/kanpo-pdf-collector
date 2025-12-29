# Quick Command Reference - PowerShell

## Pre-Deployment Checklist Execution (One-Liner)

Execute full automated verification:

```powershell
.\PRE_DEPLOYMENT_CHECKLIST.ps1
```

---

## Manual Verification Commands (If Script Unavailable)

### 1. Python & Dependencies

- **Check Python version**
    ```powershell
    python --version
    ```
- **Check pip**
    ```powershell
    pip --version
    ```
- **Install dependencies**
    ```powershell
    pip install -r requirements.txt
    ```
- **Verify installed packages**
    ```powershell
    pip list | grep -E "requests|beautifulsoup4"
    ```

---

### 2. Code Validation

- **Check syntax**
    ```powershell
    python -m py_compile fetch_kanpo.py config.py
    ```
- **Run module import test**
    ```powershell
    python -c "import fetch_kanpo; print('✅ Module loads successfully')"
    ```
- **Check function existence**
    ```powershell
    python -c "
    import fetch_kanpo
    funcs = ['fetch_kanpo_html', 'extract_pdf_urls', 'save_to_json', 'main']
    for f in funcs:
            assert hasattr(fetch_kanpo, f), f'Missing function: {f}'
    print('✅ All required functions present')
    "
    ```

---

### 3. Network Connectivity

- **Test Official Gazette**
    ```powershell
    Test-NetConnection -ComputerName "kanpo.go.jp" -Port 443 -Verbose
    ```
- **Test GitHub**
    ```powershell
    Test-NetConnection -ComputerName "github.com" -Port 443 -Verbose
    ```
- **Test PyPI**
    ```powershell
    Test-NetConnection -ComputerName "pypi.org" -Port 443 -Verbose
    ```

---

### 4. Git Configuration

- **Check if repo initialized**
    ```powershell
    Test-Path .git
    ```
- **Initialize (if needed)**
    ```powershell
    git init
    ```
- **Configure user**
    ```powershell
    git config --global user.name "Your Name"
    git config --global user.email "your.email@example.com"
    ```
- **Verify configuration**
    ```powershell
    git config --list
    ```
- **Check remote**
    ```powershell
    git remote -v
    ```

---

### 5. File Structure Verification

- **Check required files**
    ```powershell
    @("fetch_kanpo.py", "config.py", "requirements.txt", "README.md", ".gitignore") | ForEach-Object {
            if (Test-Path $_) {
                    Write-Host "✅ $_"
            } else {
                    Write-Host "❌ $_ MISSING"
            }
    }
    ```
- **Check directories**
    ```powershell
    @(".github/workflows", "output") | ForEach-Object {
            if (Test-Path $_) {
                    Write-Host "✅ $_ exists"
            } else {
                    Write-Host "⚠️ $_ not found"
            }
    }
    ```

---

### 6. Configuration Validation

- **Test config import**
    ```powershell
    python -c "
    from config import KANPO_BASE_URL, OUTPUT_DIR, OUTPUT_FILE, SETTLEMENT_KEYWORDS
    print(f'KANPO_BASE_URL: {KANPO_BASE_URL}')
    print(f'OUTPUT_DIR: {OUTPUT_DIR}')
    print(f'OUTPUT_FILE: {OUTPUT_FILE}')
    print(f'SETTLEMENT_KEYWORDS: {SETTLEMENT_KEYWORDS}')
    print('✅ Config valid')
    "
    ```

---

### 7. Test Execution (Dry-Run)

- **Test fetch (actual execution - safe, read-only)**
    ```powershell
    python fetch_kanpo.py
    ```
- **Check output**
    ```powershell
    if (Test-Path "output/kanpo_pdfs.json") {
            Write-Host "✅ Output file created"
            $count = (Get-Content "output/kanpo_pdfs.json" | ConvertFrom-Json).Count
            Write-Host "📊 PDFs collected: $count"
    } else {
            Write-Host "❌ Output file not created"
    }
    ```
- **Test with specific date**
    ```powershell
    python fetch_kanpo.py --date 2025-01-15
    ```

---

### 8. Security Check

- **Check for hardcoded secrets**
    ```powershell
    Select-String -Path "*.py" -Pattern "password|token|secret|api_key" -Verbose
    ```
- **Verify .gitignore exists**
    ```powershell
    Test-Path .gitignore
    ```
- **Review .gitignore**
    ```powershell
    Get-Content .gitignore | head -20
    ```

---

### 9. Code Metrics

- **Count lines**
    ```powershell
    $total = (Get-Content "fetch_kanpo.py" | Measure-Object -Line).Lines
    $code = (Get-Content "fetch_kanpo.py" | Where-Object { $_.Trim() -and -not $_.Trim().StartsWith("#") } | Measure-Object -Line).Lines
    $comments = (Get-Content "fetch_kanpo.py" | Where-Object { $_.Trim().StartsWith("#") } | Measure-Object -Line).Lines

    Write-Host "Total lines: $total"
    Write-Host "Code lines: $code"
    Write-Host "Comment lines: $comments"
    Write-Host "Ratio: $([math]::Round($comments / $code * 100, 1))%"
    ```

---

### 10. Environment Info

- **System info**
    ```powershell
    $env:OS
    $PSVersionTable.PSVersion
    ```
- **Python path**
    ```powershell
    (Get-Command python).Source
    ```
- **Virtual environment status**
    ```powershell
    if (Test-Path "venv/Scripts/python.exe") {
            "✅ Virtual environment found at: venv"
    } else {
            "⚠️ No virtual environment"
    }
    ```
- **Git status**
    ```powershell
    git status
    git log --oneline -5
    ```

---

## Troubleshooting Commands

### Issue: "Python not found"

- **Find Python**
    ```powershell
    Get-Command python
    ```
- Or install from Microsoft Store
- Or add to PATH:
    ```powershell
    $env:Path += ";C:\Python311"
    ```

---

### Issue: "ModuleNotFoundError"

- **Activate virtual environment**
    ```powershell
    venv\Scripts\Activate.ps1
    ```
- **Install all dependencies**
    ```powershell
    pip install --upgrade pip
    pip install -r requirements.txt --upgrade
    ```

---

### Issue: "Network unreachable"

- **Check internet**
    ```powershell
    ping 8.8.8.8
    ```
- **Check proxy**
    ```powershell
    netsh winhttp show proxy
    ```
- **Test HTTPS specifically**
    ```powershell
    [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
    Invoke-WebRequest -Uri "https://www.kanpo.go.jp" -TimeoutSec 10
    ```

---

### Issue: "Git not configured"

- **Configure Git**
    ```powershell
    git config --global user.name "Your Name"
    git config --global user.email "your@email.com"
    git config --global --list
    ```

---

### Issue: "Script execution blocked"

- **Check policy**
    ```powershell
    Get-ExecutionPolicy
    ```
- **Allow execution (current session only)**
    ```powershell
    Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
    ```
- **Run script**
    ```powershell
    .\PRE_DEPLOYMENT_CHECKLIST.ps1
    ```

---

## Pre-Deployment Final Commands

1. **Full verification**
     ```powershell
     .\PRE_DEPLOYMENT_CHECKLIST.ps1
     ```
2. **Test run**
     ```powershell
     python fetch_kanpo.py
     ```
3. **Verify output**
     ```powershell
     Get-Content output/kanpo_pdfs.json | ConvertFrom-Json | Select-Object -First 1
     ```
4. **Prepare commit**
     ```powershell
     git add .
     git status
     ```
5. **Commit**
     ```powershell
     git commit -m "Pre-deployment verification complete: all checks passed"
     ```
6. **Push**
     ```powershell
     git push origin main
     ```

---

## GitHub Actions Monitoring (Post-Deployment)

- **Open GitHub repo (requires browser)**
    ```powershell
    Start-Process "https://github.com/YOUR_USERNAME/kanpo-pdf-collector"
    ```
- **Open Actions tab**
    ```powershell
    Start-Process "https://github.com/YOUR_USERNAME/kanpo-pdf-collector/actions"
    ```
- **Open workflow runs**
    ```powershell
    Start-Process "https://github.com/YOUR_USERNAME/kanpo-pdf-collector/actions/workflows/fetch-kanpo-daily.yml"
    ```

---

## Exit Codes

| Code | Meaning                | Action                        |
|------|------------------------|-------------------------------|
| 0    | ✅ Ready for deployment | Proceed to GitHub             |
| 1    | ❌ Failures detected    | Fix issues and rerun          |

---

## Quick Summary

| Task         | Command                                               |
|--------------|------------------------------------------------------|
| Full check   | `.\PRE_DEPLOYMENT_CHECKLIST.ps1`                     |
| Test execution | `python fetch_kanpo.py`                            |
| Install deps | `pip install -r requirements.txt`                    |
| Git commit   | `git add . && git commit -m "message"`               |
| Git push     | `git push origin main`                               |
| Check Python | `python --version`                                   |
| List packages| `pip list`                                           |
| Network test | `Test-NetConnection -ComputerName "kanpo.go.jp" -Port 443` |

---

## Next Steps After ✅ DEPLOYMENT READY

1. Create GitHub repository
2. Push code: `git push origin main`
3. Enable GitHub Actions
4. Monitor first automated run
5. Verify output in Actions tab
6. Check `output/kanpo_pdfs.json` updates
