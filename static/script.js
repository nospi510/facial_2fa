const video = document.getElementById('video');
const canvas = document.getElementById('canvas');
const ctx = canvas.getContext('2d');
const captureBtn = document.getElementById('capture');
const status = document.getElementById('status');

// Accès caméra réel (compatible tous appareils)
navigator.mediaDevices.getUserMedia({ video: true })
    .then(stream => {
        video.srcObject = stream;
    })
    .catch(err => {
        status.textContent = 'Erreur caméra: ' + err.message;
    });

captureBtn.addEventListener('click', () => {
    ctx.drawImage(video, 0, 0, 320, 240);
    const dataUrl = canvas.toDataURL('image/jpeg');
    
    fetch('/recognize', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ image: dataUrl })
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            window.location.href = '/welcome';
        } else {
            status.textContent = data.message || 'Échec';
        }
    })
    .catch(err => status.textContent = 'Erreur: ' + err);
});
