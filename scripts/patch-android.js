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
