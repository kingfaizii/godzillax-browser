# GodzillaX
Experimental Windows 11 x64 and Android 8+ browser by [Faizan Siddiqui](https://www.instagram.com/king.faiziii/).

## Testing builds
[Windows ZIP](https://github.com/kingfaizii/godzillax-browser/releases/download/alpha-1/GodzillaX-Windows.zip) · [Android APK](https://github.com/kingfaizii/godzillax-browser/releases/download/alpha-1/GodzillaX.apk)

Windows is unsigned. Android is test-signed. Neither build has been validated on physical target devices. Avoid sensitive accounts. Keep security protections enabled.

## Development
Windows uses Electron. With Node 24, run `npm ci`, `npm test` and `npm start` inside GodzillaX. See [desktop notes](GodzillaX/README.txt) for the three profiles, private mode, optional local AI and proxy requirements.

Android uses System WebView. See [Android setup](Android/README.md). Android 9+ supports separate spaces. Android VPN and Tor controls open system settings and a separate app respectively. Neither build includes a VPN subscription or guarantees anonymity.

## Website
Publish the website directory on Netlify without a build command after publishing the alpha-1 release. The Windows asset is hosted by GitHub Releases.
