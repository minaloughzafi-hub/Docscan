// يجهّز مشروع أندرويد: ينسخ ملفات الويب إلى www ويضيف المنصة والصلاحيات
const fs = require('fs');
const path = require('path');
const cp = require('child_process');

fs.mkdirSync('www', { recursive: true });
for (const f of ['index.html', 'manifest.json', 'icon.png']) {
  fs.copyFileSync(f, path.join('www', f));
}

if (!fs.existsSync('android')) {
  cp.execSync('npx cap add android', { stdio: 'inherit' });
}

const mf = 'android/app/src/main/AndroidManifest.xml';
let xml = fs.readFileSync(mf, 'utf8');
const perms = [
  '<uses-permission android:name="android.permission.CAMERA" />',
  '<uses-feature android:name="android.hardware.camera" android:required="false" />'
];
for (const p of perms) {
  if (!xml.includes(p)) xml = xml.replace('<application', p + '\n    <application');
}
if (!xml.includes('android:supportsRtl')) {
  xml = xml.replace('<application', '<application android:supportsRtl="true"');
}
fs.writeFileSync(mf, xml);
console.log('Android project ready');
