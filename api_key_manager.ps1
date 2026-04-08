class APIKeyManager {
    [System.Collections.Hashtable]$Keys = @{}

    [string]GetKey([string]$ServiceName) {
        if ($this.Keys.ContainsKey($ServiceName)) {
            return $this.Keys[$ServiceName]
        }
        $key = Read-Host "Enter API key for $ServiceName"
        $this.Keys[$ServiceName] = $key
        return $key
    }
}
