# Run the backend fastapi server and open the browser
Write-Output "Starting Urban Traffic Intelligence Platform..."

# Create a process for the Fast API server
Start-Process powershell -ArgumentList "-NoExit -Command `"cd 'c:\Users\ADMIN\Desktop\smartcity\backend'; pip install -r requirements.txt; uvicorn main:app --reload`"" -WindowStyle Normal

# Wait a few seconds for the server to start
Start-Sleep -Seconds 5

# Open Frontend in Chrome/Edge or default browser
Write-Output "Opening Frontend..."
Start-Process "c:\Users\ADMIN\Desktop\smartcity\frontend\index.html"

Write-Output "System is running!"
