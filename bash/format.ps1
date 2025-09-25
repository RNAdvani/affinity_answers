# Download data from AMFI NAV text file
$data = Invoke-WebRequest -Uri "https://portal.amfiindia.com/spages/NAVAll.txt" -UseBasicParsing

# Split the content into lines (each mutual fund entry is one line)
$lines = $data.Content -split "`n"

# Initialize empty output array
$output = @()

# Process each line
foreach ($line in $lines) {
    # Split each line by semicolon (;)
    $fields = $line -split ";"

    # Check if line has exactly 6 fields and starts with a number (scheme code)
    if ($fields.Count -eq 6 -and $line -match "^[0-9]+;") {
        # Extract scheme name (4th field)
        $schemeName = $fields[3].Trim()

        # Extract NAV value (5th field)
        $navValue = $fields[4].Trim()

        # Validate values (ignore empty or invalid ones)
        if ($schemeName -ne "" -and $navValue -ne "" -and $navValue -ne "-") {
            # Append result as "SchemeName <tab> NAV"
            $output += "$schemeName`t$navValue"
        }
    }
}

# Save the output as a tab-separated values file
$output | Out-File -FilePath "./nav_data.tsv" -Encoding UTF8
