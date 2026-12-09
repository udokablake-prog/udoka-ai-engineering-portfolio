$ErrorActionPreference = 'Stop'

$remote = 'https://github.com/udokablake-prog/udoka-ai-engineering-portfolio.git'
$repoUrl = 'https://github.com/udokablake-prog/udoka-ai-engineering-portfolio'

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    throw 'Git was not found. Install Git for Windows, reopen PowerShell, and retry.'
}
try {
    $response = Invoke-WebRequest -Uri $repoUrl -Method Head -UseBasicParsing -TimeoutSec 10
    if ($response.StatusCode -ge 400) { throw "GitHub returned HTTP $($response.StatusCode)." }
} catch {
    throw "Could not verify remote repository $repoUrl. No files were pushed."
}
if (-not (Test-Path '.git')) { git init }

$name = git config user.name
$email = git config user.email
if (-not $name -or -not $email) {
    throw 'Configure git user.name and user.email before committing.'
}
git add .
if (git status --porcelain) {
    git commit -m 'Add initial software and AI engineering portfolio'
}
git branch -M main
$existing = git remote get-url origin 2>$null
if ($LASTEXITCODE -ne 0 -or -not $existing) {
    git remote add origin $remote
} elseif ($existing -ne $remote) {
    throw "Origin already points to $existing. Review it before changing anything."
}
git push -u origin main
Write-Host "Published: $repoUrl" -ForegroundColor Green
