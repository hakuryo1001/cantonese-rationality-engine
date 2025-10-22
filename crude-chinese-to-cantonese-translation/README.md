# Cantonese Translation Tool

CLI tool that translates Mandarin characters to Cantonese using character mappings.

## Usage

```bash
# Process all files in in/ directory
python3 crude-chinese-to-cantonese-translation.py

# Process specific file
python3 crude-chinese-to-cantonese-translation.py --input in/myfile.txt

# Process with custom output name
python3 crude-chinese-to-cantonese-translation.py --input in/myfile.txt --output translated.txt

# Verbose output (shows detailed progress)
python3 crude-chinese-to-cantonese-translation.py --verbose
```

## Setup

1. Add text files to `in/` directory
2. Run the script
3. Check `out/` directory for translated files

## Files

- `mappings.json` - Character mappings (Mandarin → Cantonese)
- `in/` - Input directory
- `out/` - Output directory
