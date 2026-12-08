// cap add android sonrası: sabit imza ayarı
const fs = require('fs');
const bg = 'android/app/build.gradle';
let g = fs.readFileSync(bg, 'utf8');
g = g.replace(/android\s*\{/, `android {
    lint {
        checkReleaseBuilds false
        abortOnError false
    }
    signingConfigs {
        fixed {
            storeFile file(System.getenv("AD_KS") ?: "../../keystore/missing.jks")
            storePassword System.getenv("AD_KS_PASS")
            keyAlias "antrenman"
            keyPassword System.getenv("AD_KS_PASS")
        }
    }
    buildTypes {
        debug { signingConfig signingConfigs.fixed }
        release { signingConfig signingConfigs.fixed }
    }`);
fs.writeFileSync(bg, g);
console.log('imza ayarı eklendi');

// Bildirim simgesi (beyaz beşgen)
const path = require('path');
const res = 'android/app/src/main/res/drawable';
fs.mkdirSync(res, { recursive: true });
fs.writeFileSync(path.join(res, 'ic_stat_ad.xml'), `<?xml version="1.0" encoding="utf-8"?>
<vector xmlns:android="http://schemas.android.com/apk/res/android" android:width="24dp" android:height="24dp" android:viewportWidth="24" android:viewportHeight="24">
    <path android:fillColor="#FFFFFFFF" android:pathData="M12,2.5L21.5,9.4L17.9,20.6H6.1L2.5,9.4Z"/>
</vector>`);
console.log('bildirim simgesi eklendi');
