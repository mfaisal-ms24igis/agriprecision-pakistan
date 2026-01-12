# ===================================
# GITHUB UPLOAD PRE-FLIGHT CHECK
# ===================================
# Run this script before pushing to GitHub
# It will verify that sensitive data has been removed

Write-Host "=========================================" -ForegroundColor Cyan
Write-Host "  GitHub Upload Pre-Flight Check" -ForegroundColor Cyan
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host ""

$errors = 0
$warnings = 0

# Check 1: Sensitive Files
Write-Host "[1/8] Checking for sensitive credential files..." -ForegroundColor Yellow

$sensitiveFiles = @(
    "backend\agriprecsion-pakistan-80be9b93237e.json",
    "config\gee-service-account.json",
    "backend\.env",
    "frontend\.env.local",
    ".env"
)

foreach ($file in $sensitiveFiles) {
    if (Test-Path $file) {
        Write-Host "  ❌ FOUND: $file (SHOULD BE DELETED)" -ForegroundColor Red
        $errors++
    }
}

if ($errors -eq 0) {
    Write-Host "  ✅ No sensitive credential files found" -ForegroundColor Green
}

# Check 2: .env files (should only be .env.example)
Write-Host ""
Write-Host "[2/8] Checking for .env files..." -ForegroundColor Yellow

$envFiles = Get-ChildItem -Path . -Filter ".env*" -Recurse -File | Where-Object { $_.Name -notlike "*.example" }

if ($envFiles.Count -gt 0) {
    Write-Host "  ⚠️  Found .env files (these should be in .gitignore):" -ForegroundColor Red
    foreach ($file in $envFiles) {
        Write-Host "     - $($file.FullName)" -ForegroundColor Red
    }
    $errors++
} else {
    Write-Host "  ✅ No .env files found (only .env.example files exist)" -ForegroundColor Green
}

# Check 3: Service Account JSON files
Write-Host ""
Write-Host "[3/8] Checking for service account JSON files..." -ForegroundColor Yellow

$jsonFiles = Get-ChildItem -Path . -Filter "*service-account*.json" -Recurse -File | 
    Where-Object { $_.Name -notlike "*template*" -and $_.Name -notlike "*example*" }

if ($jsonFiles.Count -gt 0) {
    Write-Host "  ❌ Found service account files:" -ForegroundColor Red
    foreach ($file in $jsonFiles) {
        Write-Host "     - $($file.FullName)" -ForegroundColor Red
    }
    $errors++
} else {
    Write-Host "  ✅ No service account JSON files found" -ForegroundColor Green
}

# Check 4: Large backup directories
Write-Host ""
Write-Host "[4/8] Checking for large backup directories..." -ForegroundColor Yellow

$backupDirs = @(
    "frontend_backup_20251106_120005",
    "deprecated_main",
    "backend\deprecated"
)

foreach ($dir in $backupDirs) {
    if (Test-Path $dir) {
        Write-Host "  ⚠️  FOUND: $dir (SHOULD BE DELETED)" -ForegroundColor Red
        $warnings++
    }
}

if ($warnings -eq 0) {
    Write-Host "  ✅ No large backup directories found" -ForegroundColor Green
}

# Check 5: GDAL wheel files
Write-Host ""
Write-Host "[5/8] Checking for large binary files..." -ForegroundColor Yellow

$whlFiles = Get-ChildItem -Path . -Filter "*.whl" -File

if ($whlFiles.Count -gt 0) {
    Write-Host "  ⚠️  Found .whl files (should be downloaded separately):" -ForegroundColor Yellow
    foreach ($file in $whlFiles) {
        $sizeMB = [math]::Round($file.Length / 1MB, 2)
        Write-Host "     - $($file.Name) ($sizeMB MB)" -ForegroundColor Yellow
    }
    $warnings++
} else {
    Write-Host "  ✅ No .whl files found" -ForegroundColor Green
}

# Check 6: Required files exist
Write-Host ""
Write-Host "[6/8] Checking for required files..." -ForegroundColor Yellow

$requiredFiles = @(
    "README.md",
    "LICENSE",
    ".gitignore",
    "SECURITY_NOTICE.md",
    "backend\.env.example",
    "frontend\.env.example"
)

$missingFiles = @()
foreach ($file in $requiredFiles) {
    if (-not (Test-Path $file)) {
        Write-Host "  ❌ MISSING: $file" -ForegroundColor Red
        $missingFiles += $file
        $errors++
    }
}

if ($missingFiles.Count -eq 0) {
    Write-Host "  ✅ All required files exist" -ForegroundColor Green
}

# Check 7: .gitignore patterns
Write-Host ""
Write-Host "[7/8] Checking .gitignore..." -ForegroundColor Yellow

if (Test-Path ".gitignore") {
    $gitignoreContent = Get-Content ".gitignore" -Raw
    
    $requiredPatterns = @(
        ".env",
        "**/*service-account*.json",
        "*.whl",
        "frontend_backup_",
        "deprecated_main"
    )
    
    $missingPatterns = @()
    foreach ($pattern in $requiredPatterns) {
        if ($gitignoreContent -notmatch [regex]::Escape($pattern)) {
            $missingPatterns += $pattern
        }
    }
    
    if ($missingPatterns.Count -gt 0) {
        Write-Host "  ⚠️  .gitignore missing patterns:" -ForegroundColor Yellow
        foreach ($pattern in $missingPatterns) {
            Write-Host "     - $pattern" -ForegroundColor Yellow
        }
        $warnings++
    } else {
        Write-Host "  ✅ .gitignore has all required patterns" -ForegroundColor Green
    }
} else {
    Write-Host "  ❌ .gitignore file not found!" -ForegroundColor Red
    $errors++
}

# Check 8: Hardcoded credentials in settings.py
Write-Host ""
Write-Host "[8/8] Checking for hardcoded credentials..." -ForegroundColor Yellow

if (Test-Path "backend\agriprecision\settings.py") {
    $settingsContent = Get-Content "backend\agriprecision\settings.py" -Raw
    
    # Check for hardcoded passwords
    $foundCredentials = $false
    
    if ($settingsContent -match "METEOMATICS_PASSWORD\s*=\s*'[^']+'") {
        if ($settingsContent -notmatch "os\.getenv") {
            Write-Host "  ⚠️  Possible hardcoded Meteomatics password in settings.py" -ForegroundColor Yellow
            $warnings++
            $foundCredentials = $true
        }
    }
    
    if (-not $foundCredentials) {
        Write-Host "  ✅ No hardcoded credentials detected in settings.py" -ForegroundColor Green
    }
} else {
    Write-Host "  ⚠️  settings.py not found" -ForegroundColor Yellow
}

# Summary
Write-Host ""
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host "  PRE-FLIGHT CHECK SUMMARY" -ForegroundColor Cyan
Write-Host "=========================================" -ForegroundColor Cyan
Write-Host ""

if ($errors -eq 0 -and $warnings -eq 0) {
    Write-Host "✅ ALL CHECKS PASSED!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Your repository is ready for GitHub upload!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Next steps:" -ForegroundColor Cyan
    Write-Host "  1. Review QUICK_START_GITHUB_UPLOAD.md" -ForegroundColor White
    Write-Host "  2. Initialize git: git init" -ForegroundColor White
    Write-Host "  3. Add files: git add ." -ForegroundColor White
    Write-Host "  4. Commit: git commit -m 'Initial commit'" -ForegroundColor White
    Write-Host "  5. Create GitHub repo and push" -ForegroundColor White
    Write-Host "  6. IMPORTANT: Follow SECURITY_NOTICE.md" -ForegroundColor Yellow
    Write-Host ""
} else {
    Write-Host "⚠️  ISSUES FOUND" -ForegroundColor Yellow
    Write-Host "   Errors: $errors" -ForegroundColor Red
    Write-Host "   Warnings: $warnings" -ForegroundColor Yellow
    Write-Host ""
    
    if ($errors -gt 0) {
        Write-Host "❌ CRITICAL: Fix all errors before uploading to GitHub!" -ForegroundColor Red
        Write-Host ""
        Write-Host "Please remove sensitive files and ensure all required files exist." -ForegroundColor Yellow
    }
    
    if ($warnings -gt 0) {
        Write-Host "⚠️  Review warnings - some may be acceptable for your use case." -ForegroundColor Yellow
    }
    
    Write-Host ""
}

Write-Host "=========================================" -ForegroundColor Cyan
