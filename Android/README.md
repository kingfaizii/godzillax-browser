# GodzillaX Android 0.2 alpha
Created by Faizan Siddiqui · https://www.instagram.com/king.faiziii/

Android 8+ with updated System WebView. On Android 9+ tap the current space in the bottom bar to switch between Personal, Work, Research and Private. Each uses a separate process and WebView data directory. Home closes the current page. Android can reclaim background processes. More spaces use more RAM.

Private disables cookies, scripts, DOM storage and screenshots. Use Menu → End private session to clear cookies, WebStorage and cache. WebView can leave files on disk. Private does not hide IP addresses. Tor opens the separate Tor Browser app. VPN settings require a configured provider. This test build is not intended for sensitive browsing.

Build with Java 21, ECJ 3.39.0, SDK platform 35 and build tools 35. Set ECJ to the compiler jar, J to android.jar and B to the build tools directory. Run bash build.sh from Android. Uses a local test key only.
