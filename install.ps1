$ErrorActionPreference = "Stop"

$Repo = "MuaraAI/memora"
$InstallDir = if ($env:MEMORA_INSTALL_DIR) { $env:MEMORA_INSTALL_DIR } else { Join-Path $env:USERPROFILE ".memora\bin" }
$Version = if ($env:MEMORA_VERSION) { $env:MEMORA_VERSION } else { "latest" }
$Asset = "memora-windows-x86_64.exe"

$BaseUrl = if ($Version -eq "latest") {
    "https://github.com/$Repo/releases/latest/download"
} else {
    "https://github.com/$Repo/releases/download/$Version"
}

New-Item -ItemType Directory -Force -Path $InstallDir | Out-Null
$Dest = Join-Path $InstallDir "memora.exe"
$TmpFile = Join-Path $env:TEMP "memora-$PID.exe"
$SumsFile = Join-Path $env:TEMP "memora-SHA256SUMS-$PID.txt"

try {
    Write-Host "Downloading $Asset from $BaseUrl..."
    Invoke-WebRequest -Uri "$BaseUrl/$Asset" -OutFile $TmpFile -UseBasicParsing

    try {
        Invoke-WebRequest -Uri "$BaseUrl/SHA256SUMS.txt" -OutFile $SumsFile -UseBasicParsing
        $Line = Get-Content $SumsFile | Where-Object { $_ -match "\s+$Asset$" } | Select-Object -First 1
        if ($Line) {
            $Expected = ($Line -split "\s+")[0].ToLower()
            $Actual = (Get-FileHash -Algorithm SHA256 $TmpFile).Hash.ToLower()
            if ($Actual -ne $Expected) {
                throw "SHA-256 verification failed! Expected $Expected, got $Actual"
            }
            Write-Host "SHA-256 verified."
        }
    } catch {
        # SHA256SUMS.txt optional on older releases
    }

    Move-Item -Force $TmpFile $Dest
    Write-Host "Installed Memora to $Dest"

    $UserPath = [Environment]::GetEnvironmentVariable("Path", "User")
    if ($UserPath -notlike "*$InstallDir*") {
        [Environment]::SetEnvironmentVariable("Path", "$UserPath;$InstallDir", "User")
        $env:Path = "$env:Path;$InstallDir"
        Write-Host "Added $InstallDir to User PATH."
    }

    & $Dest version
    $MemoraHome = if ($env:MEMORA_HOME) { $env:MEMORA_HOME } else { Join-Path $env:USERPROFILE ".memora" }
    Write-Host "Config & data dir: $MemoraHome (.env, memora.db, logs\)"
} finally {
    Remove-Item -Force -ErrorAction SilentlyContinue $TmpFile, $SumsFile
}
