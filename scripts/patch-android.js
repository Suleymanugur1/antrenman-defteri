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

// Health Connect: okuma izinleri, izin açıklaması etkinliği ve paket sorgusu
{
  const mf = 'android/app/src/main/AndroidManifest.xml';
  let m = fs.readFileSync(mf, 'utf8');
  const perms = ['READ_STEPS','READ_WEIGHT','READ_BODY_FAT','READ_RESTING_HEART_RATE','READ_SLEEP','READ_EXERCISE','READ_DISTANCE','READ_HEART_RATE','READ_HEART_RATE_VARIABILITY','READ_VO2_MAX','READ_HEALTH_DATA_HISTORY']
    .map(p => `    <uses-permission android:name="android.permission.health.${p}" />`).join('\n');
  m = m.replace('<application', perms + `
    <uses-permission android:name="android.permission.REQUEST_INSTALL_PACKAGES" />`+`
    <queries><package android:name="com.google.android.apps.healthdata" /></queries>
    <application`);
  const actEnd = m.indexOf('</activity>');
  m = m.slice(0, actEnd) + `
            <intent-filter><action android:name="androidx.health.ACTION_SHOW_PERMISSIONS_RATIONALE" /></intent-filter>
        ` + m.slice(actEnd);
  m = m.replace('</application>', `    <activity-alias android:name="ViewPermissionUsageActivity" android:exported="true" android:targetActivity=".MainActivity" android:permission="android.permission.START_VIEW_PERMISSION_USAGE">
            <intent-filter>
                <action android:name="android.intent.action.VIEW_PERMISSION_USAGE" />
                <category android:name="android.intent.category.HEALTH_PERMISSIONS" />
            </intent-filter>
        </activity-alias>
    </application>`);
  fs.writeFileSync(mf, m);
  console.log('Health Connect izinleri eklendi');
}

// Health Connect kitaplığı en az Android 8 (API 26) ister
{
  const vg = 'android/variables.gradle';
  let v = fs.readFileSync(vg, 'utf8');
  v = v.replace(/minSdkVersion\s*=\s*\d+/, 'minSdkVersion = 26').replace(/compileSdkVersion\s*=\s*\d+/, 'compileSdkVersion = 36');
  fs.appendFileSync('android/gradle.properties', '\nandroid.suppressUnsupportedCompileSdk=36\n');
  fs.writeFileSync(vg, v);
  const rb = 'android/build.gradle';
  fs.writeFileSync(rb, fs.readFileSync(rb, 'utf8').replace(/com\.android\.tools\.build:gradle:[\d.]+/, 'com.android.tools.build:gradle:8.9.1'));
  console.log('minSdk 26, compileSdk 36, AGP 8.9.1');
}
