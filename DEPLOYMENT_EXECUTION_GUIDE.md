# Deployment Execution Guide

## Final Pre-Deployment Checklist (Professional Standards)

---

## Purpose

This guide provides a **professional engineer-grade verification checklist** before deploying `kanpo-pdf-collector` to production. It covers:

- Python environment validation
- Dependency verification
- Network connectivity
- Code quality checks
- Security validation
- Git configuration

---

## Prerequisites

- **OS**: Windows 10/11 with PowerShell 5.0+
- **Python**: 3.11 or higher
- **Git**: Latest version
- **Network**: Internet connectivity

---

## Execution Steps

### Step 1: Clone the Pre-Deployment Checklist

Save the script locally:

```powershell
Invoke-WebRequest -Uri "https://raw.githubusercontent.com/YOUR_USERNAME/kanpo-pdf-collector/main/PRE_DEPLOYMENT_CHECKLIST.ps1" -OutFile "PRE_DEPLOYMENT_CHECKLIST.ps1"
```

Or copy from workspace:

```powershell
Copy-Item "C:\path\to\PRE_DEPLOYMENT_CHECKLIST.ps1" .
```

### Step 2: Review the Script (Optional)

View the script before execution:

```powershell
Get-Content PRE_DEPLOYMENT_CHECKLIST.ps1 | more
```

### Step 3: Ensure PowerShell Execution Policy

Check current policy:

```powershell
Get-ExecutionPolicy
```

If restricted, temporarily allow local scripts:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser -Force
```

Verify:

```powershell
Get-ExecutionPolicy
```

Expected output: `RemoteSigned`

### Step 4: Execute the Checklist

Navigate to project directory:

```powershell
cd C:\path\to\kanpo-pdf-collector
```

Run the validation script:

```powershell
.\PRE_DEPLOYMENT_CHECKLIST.ps1
```

Alternative: Run with explicit policy:

```powershell
powershell -ExecutionPolicy RemoteSigned -File .\PRE_DEPLOYMENT_CHECKLIST.ps1
```

### Step 5: Review Results

The script will display:

- ✅ PASS (green)
- ⚠️ WARN (yellow)
- ❌ FAIL (red)

**Exit code meanings:**

- `0` = Ready for deployment
- `1` = Fix failures before deployment

---

## What Each Section Validates

### 1. Python Environment (Section 1)

| Check                | Purpose                        |
|----------------------|--------------------------------|
| Python installation  | Verify Python executable exists |
| Version >= 3.11      | Confirm compatibility           |
| pip availability     | Check package manager           |
| Virtual environment  | Detect venv directory           |

**Action if failed:**

- Install Python from python.org
- Add to PATH
- Verify: `python --version`

---

### 2. Dependencies (Section 2)

| Check            | Purpose                    |
|------------------|---------------------------|
| requirements.txt | Verify dependency file     |
| requests package | HTTP library availability |
| beautifulsoup4   | HTML parsing library      |

**Action if failed:**

- Activate venv first: `venv\Scripts\Activate.ps1`
- Install dependencies: `pip install -r requirements.txt`
- Verify: `pip list | grep -E "requests|beautifulsoup4"`

---

### 3. Source Code (Section 3)

| Check           | Purpose                |
|-----------------|-----------------------|
| fetch_kanpo.py  | Main script presence  |
| config.py       | Configuration file    |
| Python syntax   | Code validity         |
| Code metrics    | File size reasonableness |

**Action if failed:**

- Check syntax: `python -m py_compile fetch_kanpo.py`
- View error details: `python -m py_compile fetch_kanpo.py 2>&1`

---

### 4. Network Connectivity (Section 4)

| Check        | Purpose                      |
|--------------|-----------------------------|
| kanpo.go.jp  | Target website accessibility|
| github.com   | Deployment platform         |
| pypi.org     | Package repository          |

**Troubleshooting:**

- Test connectivity: `Test-NetConnection -ComputerName "kanpo.go.jp" -Port 443`
- Check proxy: `netsh winhttp show proxy`
- Alternative: Use curl: `curl -I https://www.kanpo.go.jp`

---

### 5. Git Configuration (Section 5)

| Check             | Purpose                     |
|-------------------|----------------------------|
| Git installation  | Version control availability|
| Repository init   | `.git` directory presence  |
| User configuration| Identity for commits       |

**Action if failed:**

- Initialize git: `git init`
- Configure user:
    ```powershell
    git config --global user.name "Your Name"
    git config --global user.email "your.email@example.com"
    ```
- Verify: `git config --list`

---

### 6. File Structure (Section 6)

| Check              | Purpose                    |
|--------------------|---------------------------|
| Project files      | All necessary files present|
| .github/workflows  | CI/CD configuration       |
| output directory   | Runtime data directory    |

**Expected structure:**

```
kanpo-pdf-collector/
├── fetch_kanpo.py
├── config.py
├── requirements.txt
├── README.md
├── .gitignore
├── output/
└── .github/workflows/
        └── fetch-kanpo-daily.yml
```

---

### 7. Configuration Validation (Section 7)

| Check              | Purpose                |
|--------------------|-----------------------|
| config.py parameters | Settings validity    |
| KANPO_BASE_URL     | Official gazette URL  |
| SETTLEMENT_KEYWORDS| Filter keywords       |

**Debug:**

```powershell
python -c "from config import KANPO_BASE_URL, SETTLEMENT_KEYWORDS; print(KANPO_BASE_URL); print(SETTLEMENT_KEYWORDS)"
```

---

### 8. Test Execution (Section 8)

| Check            | Purpose                   |
|------------------|--------------------------|
| Module imports   | Library availability     |
| Function presence| Required functions exist |
| Structure validity| Code organization       |

**Debug:**

```powershell
python -c "
import sys
sys.path.insert(0, '.')
import fetch_kanpo
print('Module loaded')
print('Functions:', dir(fetch_kanpo))
"
```

---

### 9. Security (Section 9)

| Check            | Purpose                  |
|------------------|-------------------------|
| .gitignore       | Secrets protection      |
| Hardcoded secrets| Credential detection    |

**Manual review:**

- Search for sensitive patterns:
    ```powershell
    Select-String -Path "*.py" -Pattern "password|token|secret|api_key"
    ```
- Check .gitignore:
    ```powershell
    Get-Content .gitignore
    ```

---

### 10. Documentation (Section 10)

| Check      | Purpose                |
|------------|-----------------------|
| README.md  | User documentation    |
| Code comments | Developer documentation |

**Verify:**

- Check README: `Test-Path README.md`
- Count comment lines:
    ```powershell
    (Select-String -Path "fetch_kanpo.py" -Pattern "^\s*#").Count
    ```

---

## Common Issues & Resolutions

### Issue: "Python not found"

- Verify installation: `python --version`
- Add to PATH if needed:
    ```powershell
    $env:Path += ";C:\Python311"
    python --version
    ```

### Issue: "ModuleNotFoundError: requests"

- Activate venv: `venv\Scripts\Activate.ps1`
- Install: `pip install -r requirements.txt`
- Verify: `pip show requests`

### Issue: "GitHub not accessible"

- Check internet: `ping github.com`
- Check proxy settings: `netsh winhttp show proxy`
- Alternative: Use SSH if HTTPS blocked:
    ```powershell
    git remote set-url origin git@github.com:YOUR_USERNAME/kanpo-pdf-collector.git
    ```

### Issue: "Git user not configured"

- Set globally:
    ```powershell
    git config --global user.name "Your Name"
    git config --global user.email "you@example.com"
    ```
- Or locally (repo only):
    ```powershell
    git config --local user.name "Your Name"
    git config --local user.email "you@example.com"
    ```

### Issue: "ExecutionPolicy prevents script"

- Temporary for current session:
    ```powershell
    Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope Process
    ```
- Or use explicit bypass:
    ```powershell
    powershell -ExecutionPolicy Bypass -File .\PRE_DEPLOYMENT_CHECKLIST.ps1
    ```

---

## Success Criteria

### Minimum Requirements (MUST PASS)

- [ ] ✅ Python 3.11+ installed
- [ ] ✅ All dependencies installed
- [ ] ✅ fetch_kanpo.py syntax valid
- [ ] ✅ kanpo.go.jp accessible
- [ ] ✅ All project files present
- [ ] ✅ config.py parameters valid
- [ ] ✅ Required functions present

### Recommended (SHOULD PASS)

- [ ] ✅ Virtual environment setup
- [ ] ✅ Git repository initialized
- [ ] ✅ User configured in git
- [ ] ⚠️ 15+ comment lines in code
- [ ] ✅ .gitignore present
- [ ] ✅ README.md documented

### If 1+ FAIL items exist:

- **STOP** - Fix failures before deployment
- **Debug** - Review error messages above
- **Rerun** - Execute checklist again

### If only WARN items exist:

- **PROCEED** - Warnings are optional
- **REVIEW** - Consider addressing warnings
- **DOCUMENT** - Note reasons for skips

---

## Pre-Deployment Final Checklist

Before pushing to GitHub:

1. Run full checklist:
     ```powershell
     .\PRE_DEPLOYMENT_CHECKLIST.ps1
     ```
2. Review status  
     Expected: "DEPLOYMENT READY"
3. Final manual test (optional):
     ```powershell
     python fetch_kanpo.py
     ```
4. Check output:
     ```powershell
     Test-Path output/kanpo_pdfs.json
     Get-Content output/kanpo_pdfs.json | ConvertFrom-Json | Measure-Object
     ```
5. Commit and push:
     ```powershell
     git add .
     git commit -m "Pre-deployment verification complete"
     git push origin main
     ```
6. Verify on GitHub  
     Visit: https://github.com/YOUR_USERNAME/kanpo-pdf-collector

---

## Post-Deployment Verification

### First GitHub Actions Run

1. **Visit Actions Tab**  
     https://github.com/YOUR_USERNAME/kanpo-pdf-collector/actions

2. **Manual Trigger**
     - Click "Fetch Kanpo PDFs Daily"
     - Click "Run workflow"
     - Monitor execution

3. **Verify Results**
     - Check commit history for "update kanpo pdf list"
     - Review `output/kanpo_pdfs.json` content
     - Confirm PDF URLs in JSON

### Continuous Monitoring

Watch scheduled runs  
Cron: `0 0 * * *` (00:00 UTC / 09:00 JST)  
Set calendar reminder to check:

- Execution status
- Commit frequency
- Error logs (if any)

---

## Support & Troubleshooting

### PowerShell Script Debugging

- Run with verbose output:
    ```powershell
    .\PRE_DEPLOYMENT_CHECKLIST.ps1 -Verbose
    ```
- Or manually run individual checks:
    ```powershell
    python --version
    pip list
    Test-NetConnection -ComputerName "kanpo.go.jp" -Port 443
    ```

### Python Debugging

- Test fetch manually:
    ```powershell
    python -c "
    from fetch_kanpo import fetch_kanpo_html
    html = fetch_kanpo_html()
    print(f'HTML length: {len(html)} bytes')
    "
    ```
- Test extraction:
    ```powershell
    python -c "
    from fetch_kanpo import extract_pdf_urls
    # Requires HTML parameter - see fetch_kanpo.py
    "
    ```

### Git Debugging

- Check status: `git status`
- Check log: `git log --oneline`
- Verify remote: `git remote -v`
- Test push: `git push --dry-run origin main`

---

## Appendix: Quick Reference

### Execution Commands

- Full verification:  
    ```powershell
    .\PRE_DEPLOYMENT_CHECKLIST.ps1
    ```
- Minimal checks only (skip some sections):  
    Edit script and run selected sections
- Verbose mode (if supported):  
    ```powershell
    .\PRE_DEPLOYMENT_CHECKLIST.ps1 -Debug
    ```

### Useful One-Liners

- Check all dependencies:
    ```powershell
    pip list | Select-String -Pattern "requests|beautifulsoup4"
    ```
- Verify syntax:
    ```powershell
    python -m py_compile fetch_kanpo.py, config.py
    ```
- Count code lines:
    ```powershell
    (Get-Content fetch_kanpo.py | Measure-Object -Line).Lines
    ```
- Test network:
    ```powershell
    @("kanpo.go.jp", "github.com", "pypi.org") | ForEach-Object { Test-Connection $_ -Count 1 }
    ```
- List project files:
    ```powershell
    Get-ChildItem -Recurse -Include ".py", ".md", ".txt", ".yml"
    ```

---

## Final Sign-Off

Once `PRE_DEPLOYMENT_CHECKLIST.ps1` completes with ✅ **DEPLOYMENT READY**:

- Project is production-ready
- All critical paths verified
- Ready for GitHub publication
- GitHub Actions will function correctly

**Next step:** Push to GitHub and monitor first automated run.  
Happy Deploying! 🚀