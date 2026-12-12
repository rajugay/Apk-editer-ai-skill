# Dumb APK Modder

APK ko mod karo bina kisi advanced knowledge ke. Bas 3 step:

## 1. Unpack
```bash
python3 /work/u16446/apkmod.py unpack app.apk out/
```

## 2. Edit
- `out/res/values/strings.xml` — text change
- `out/res/layout/` — layout change
- `out/smali/` — code change (agar apktool installed hai)
- Common mods:
  - **Coins infinite**: search "coins" in smali, change value to 999999
  - **Ads remove**: `out/AndroidManifest.xml` me ad-related activity/classes delete karo
  - **Premium unlock**: `out/res/values/strings.xml` me "premium" search karo

## 3. Pack
```bash
python3 /work/u16446/apkmod.py pack app.apk out/
```

## Requirements
- Python 3
- `apktool` (optional, for smali editing)
- `apksigner` ya `jarsigner` (for signing)

## Example: Infinite coins
```bash
# unpack
python3 apkmod.py unpack game.apk out/
# edit smali
find out/ -name "*.smali" | xargs grep -l "coins" | head -1 | xargs sed -i 's/const\/42 0x0/const\/42 0x270/'
# pack
python3 apkmod.py pack game.apk out/
```