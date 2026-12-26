#!/bin/bash
set -eu
B=${B:-/tmp/android-15}
J=${J:-/tmp/android-35/android.jar}
D=$(mktemp -d)
mkdir "$D/classes"
java -jar "${ECJ:-/tmp/ecj.jar}" -8 -proc:none -bootclasspath "$J:$B/core-lambda-stubs.jar" -d "$D/classes" Main.java
"$B/aapt2" compile --dir res -o "$D/res.zip"
"$B/aapt2" link -I "$J" --manifest AndroidManifest.xml -o "$D/base.apk" "$D/res.zip"
"$B/d8" --min-api 26 --lib "$J" --output "$D" "$D"/classes/xyz/godzillax/mobile/*.class
(cd "$D"; zip -q base.apk classes.dex)
"$B/zipalign" 4 "$D/base.apk" "$D/aligned.apk"
K="${HOME}/.gx-alpha.jks"
test -f "$K" || keytool -genkeypair -keystore "$K" -storepass android -alias debug -keyalg RSA -validity 3650 -dname "CN=GodzillaX Test"
"$B/apksigner" sign --ks "$K" --ks-pass pass:android --out ../GodzillaX.apk "$D/aligned.apk"
"$B/apksigner" verify --verbose ../GodzillaX.apk
