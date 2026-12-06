# run_tests.ps1 - runs the SIS 4 load test at four load levels, headless.
# Start target.py in another window first, then run this from the project
# folder with the venv activated:   .\run_tests.ps1
# Total time: about 9 minutes.

$levels = 30, 60, 90, 120

New-Item -ItemType Directory -Force results | Out-Null

foreach ($u in $levels) {
    Write-Host "=== $u users, 2 minutes ===" -ForegroundColor Cyan
    python -m locust -f locustfile.py --host http://127.0.0.1:8000 `
        --headless --users $u --spawn-rate 20 --run-time 2m `
        --reset-stats --only-summary --csv "results/u$u"
    Start-Sleep -Seconds 5   # let the server drain between levels
}

Write-Host "Done. Results are in the results folder." -ForegroundColor Green
