# Ametller Origen Automation

## Setup

1. Instala dependencias: `pip install -r requirements.txt`
2. Apps móviles:
   - Crea/copia `AmetllerOrigen_26_03_19.apk` y `AmetllerOrigen_26_03_19.ipa` en `apps/`
   - Actualiza `config/capabilities.py` si cambian versiones/bundleId/appPackage/appActivity
3. Appium:
   - `npm install -g appium`
   - `appium` (puerto 4723)
4. Emulador/Dispositivo:
   - Android: Android Studio > AVD Manager > Pixel_7 (API 34)
   - iOS: Xcode > Simulator > iPhone 15 (iOS 17)
   -BrowserStack - 
   
   # Subir APK Android
      curl -u "user:key" -X POST "https://api-cloud.browserstack.com/app-automate/upload" -F "file=@apps/AmetllerOrigen_26_03_19.apk" -F "custom_id=AmetllerAndroid"
   # Subir IPA iOS
      curl -u "user:key" -X POST "https://api-cloud.browserstack.com/app-automate/upload" -F "file=@apps/AmetllerOrigen.ipa" -F "custom_id=AmetlleriOS"

   # Respuesta que recibirás:
   # {"app_url":"bs://abc123xxxx..."}  ← Este ID va en el .env

5. Ejecuta tests:
   - Android: `pytest tests/android/ -v`
   - iOS: `pytest tests/ios/ -v`
   # ── LOCAL (necesitas emulador abierto) ──────────────────
   pytest tests/android/ -v --platform=android

   # ── BROWSERSTACK ────────────────────────────────────────
   # Android en BrowserStack
   pytest tests/android/ -v --platform=android --browserstack

   # iOS en BrowserStack  
   pytest tests/ios/ -v --platform=ios --browserstack

   # Ambas plataformas
   pytest tests/ -v --platform=android --browserstack
   pytest tests/ -v --platform=ios --browserstack

   # Con reporte Allure
   pytest tests/android/ -v --platform=android --browserstack \
   --alluredir=reports/allure-results

   allure serve reports/allure-results

   Un archivo	pytest tests\ios\test_login_ios.py
   Un test concreto	pytest tests\ios\test_login_ios.py::test_login_valido
   Por marker	pytest -m smoke
   Por nombre	pytest -k "login"
   Toda una plataforma	pytest tests\ios\
   Todo el proyecto	pytest tests\

## Estructura
- `config/`: Capabilities y driver factory
- `pages/`: Page Object Model (POM)
- `locators/`: Localizadores plataforma-específicos
- `tests/`: Tests pytest
- `apps/`: Archivos .apk/.ipa

## bundleId/appPackage
- iOS bundleId: com.ametller.origen (verificar con `xcrun simctl launch --bundleid`)
- Android: appPackage=com.ametller.origen, appActivity=.MainActivity (verificar con `adb shell dumpsys window`)
