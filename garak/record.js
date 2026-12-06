#!/usr/bin/env node
// Enregistre quelques secondes de VOTRE flux HLS (.m3u8) en local avec ffmpeg.
// Usage : node record.js <url_m3u8> [secondes] [fichier_sortie]
// Exemple : node record.js http://localhost:8080/live/stream.m3u8 5 test.mp4

const { spawn } = require('child_process');
const path = require('path');

const [, , url, secondsArg = '5', outArg] = process.argv;

if (!url) {
  console.error('Usage : node record.js <url_m3u8> [secondes] [fichier_sortie]');
  process.exit(1);
}

if (url.startsWith('blob:')) {
  console.error(
    "Une URL blob: n'existe que dans la mémoire de l'onglet du navigateur : elle est inutilisable ici.\n" +
    "Donnez l'URL .m3u8 que votre serveur de streaming expose (ex. http://localhost:8080/live/stream.m3u8)."
  );
  process.exit(1);
}

const seconds = Number(secondsArg);
if (!Number.isFinite(seconds) || seconds <= 0) {
  console.error('Durée invalide');
  process.exit(1);
}

const output = path.resolve(
  outArg || `record-${new Date().toISOString().replace(/[:.]/g, '-')}.mp4`
);

const args = [
  '-hide_banner',
  '-loglevel', 'error',
  '-y',                      // écrase le fichier s'il existe
  '-i', url,                 // flux HLS source
  '-t', String(seconds),     // durée d'enregistrement
  '-c', 'copy',              // pas de réencodage : rapide et sans perte
  '-bsf:a', 'aac_adtstoasc', // nécessaire pour mettre de l'AAC (HLS/TS) dans un MP4
  output,
];

console.log(`Enregistrement de ${seconds}s depuis ${url} ...`);
const ff = spawn('ffmpeg', args, { stdio: ['ignore', 'inherit', 'inherit'] });

ff.on('error', (err) => {
  console.error(err.code === 'ENOENT' ? 'ffmpeg introuvable : installez-le.' : err);
  process.exit(1);
});

ff.on('close', (code) => {
  if (code === 0) console.log(`OK : ${output}`);
  else console.error(`ffmpeg s'est terminé avec le code ${code}`);
  process.exit(code === null ? 1 : code);
});
