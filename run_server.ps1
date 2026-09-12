param(
    [ValidateRange(1, 65535)]
    [int]$Port = 4000
)

$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot

# RubyInstaller may not be in PATH until a new terminal is opened.
if (-not (Get-Command ruby -ErrorAction SilentlyContinue)) {
    if (Test-Path -LiteralPath 'C:\Ruby33-x64\bin\ruby.exe') {
        $env:Path = 'C:\Ruby33-x64\bin;' + $env:Path
    } else {
        throw 'Ruby is missing. Install RubyInstaller with Devkit, then reopen the terminal.'
    }
}

# Read Chinese content consistently on Windows.
$env:LANG = 'en_US.UTF-8'
$env:JEKYLL_ENV = 'development'
$env:RUBYOPT = '-EUTF-8:UTF-8'

& bundle check
if ($LASTEXITCODE -ne 0) {
    & bundle install
    if ($LASTEXITCODE -ne 0) { throw 'bundle install failed.' }
}

Write-Host "Local preview: http://127.0.0.1:$Port (Ctrl+C to stop)"
& bundle exec jekyll serve --host 127.0.0.1 --port $Port --force_polling
exit $LASTEXITCODE
