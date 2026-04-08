# PowerShell version of API chat
# This demonstrates how to make HTTP requests to OpenAI API

# Import the API Key Manager
. .\api_key_manager.ps1

$manager = [APIKeyManager]::new()
$apiKey = $manager.GetKey("OpenAI GPT-4")

# Set up headers for API requests
$headers = @{
    "Authorization" = "Bearer $apiKey"
    "Content-Type" = "application/json"
}

Write-Host "GPT-4 Chat Ready!" -ForegroundColor Green

while ($true) {
    $userInput = Read-Host "You"
    if ($userInput.ToLower() -in @("exit", "quit")) {
        break
    }
    
    # Prepare request body
    $body = @{
        model = "gpt-4"
        messages = @(@{
            role = "user"
            content = $userInput
        })
    } | ConvertTo-Json -Depth 10

    try {
        # Make API request
        $response = Invoke-RestMethod -Uri "https://api.openai.com/v1/chat/completions" `
                                     -Method Post `
                                     -Headers $headers `
                                     -Body $body `
                                     -ContentType "application/json"
        
        $aiResponse = $response.choices[0].message.content
        Write-Host "AI: $aiResponse"
    }
    catch {
        Write-Host "Error: $($_.Exception.Message)" -ForegroundColor Red
        Write-Host "Make sure your API key is valid and you have internet connection" -ForegroundColor Yellow
    }
}

Write-Host "Chat ended" -ForegroundColor Yellow
