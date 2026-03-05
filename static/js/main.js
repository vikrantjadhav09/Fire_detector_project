document.addEventListener('DOMContentLoaded', () => {
    const pixelCountEl = document.getElementById('pixel-count');
    const pixelMeterEl = document.getElementById('pixel-meter');
    const fireOverlay = document.getElementById('fire-overlay');
    const activeBadge = document.getElementById('active-alert-badge');
    const statusCard = document.getElementById('status-card');
    const mainStatusIcon = document.getElementById('main-status-icon');
    const mainStatusText = document.getElementById('main-status-text');
    const mainStatusDetail = document.getElementById('main-status-detail');
    const fireBanner = document.getElementById('fire-banner');
    const sysStatusDot = document.getElementById('sys-status');

    let isFireActive = false;

    // Polling function to get detection status from the backend
    async function updateStatus() {
        try {
            const response = await fetch('/status');
            const data = await response.json();

            // Update Pixel Stats
            const pixelCount = data.pixel_count || 0;
            const threshold = data.threshold || 25000;
            pixelCountEl.innerText = pixelCount.toLocaleString();

            const percentage = Math.min((pixelCount / threshold) * 100, 100);
            pixelMeterEl.style.width = percentage + '%';

            // Change progress bar color based on proximity to threshold
            if (percentage > 80) {
                pixelMeterEl.style.background = '#FF3B30';
                pixelMeterEl.style.boxShadow = '0 0 15px rgba(255, 59, 48, 0.4)';
            } else {
                pixelMeterEl.style.background = '#FF4D00';
                pixelMeterEl.style.boxShadow = '0 0 15px rgba(255, 77, 0, 0.4)';
            }

            // Update UI if Fire is Detected
            if (data.fire_detected) {
                if (!isFireActive) {
                    triggerFireUI(true);
                }
            } else {
                if (isFireActive) {
                    triggerFireUI(false);
                }
            }

            sysStatusDot.innerText = 'Active';
            sysStatusDot.parentElement.classList.add('live');

        } catch (error) {
            console.error('Failed to fetch status:', error);
            sysStatusDot.innerText = 'Offline';
            sysStatusDot.parentElement.classList.remove('live');
        }
    }

    function triggerFireUI(isDetected) {
        isFireActive = isDetected;

        if (isDetected) {
            // FIRE STATE
            fireOverlay.classList.add('active');
            activeBadge.innerText = 'DANGER';
            activeBadge.classList.add('danger');
            
            statusCard.classList.remove('standby');
            statusCard.classList.add('danger');
            
            mainStatusIcon.className = 'fas fa-radiation status-icon pulsate';
            mainStatusText.innerText = 'FIRE DETECTED';
            mainStatusDetail.innerText = 'Emergency protocols activated. Evacuate immediately.';
            
            fireBanner.classList.add('active');

            // Optional: Shake the screen or add serious visual feedback
            document.body.classList.add('alert-shake');
        } else {
            // NORMAL STATE
            fireOverlay.classList.remove('active');
            activeBadge.innerText = 'NORMAL';
            activeBadge.classList.remove('danger');
            
            statusCard.classList.remove('danger');
            statusCard.classList.add('standby');
            
            mainStatusIcon.className = 'fas fa-shield-alt status-icon';
            mainStatusText.innerText = 'SYSTEM SECURE';
            mainStatusDetail.innerText = 'Monitoring environment for fire markers...';
            
            fireBanner.classList.remove('active');
            document.body.classList.remove('alert-shake');
        }
    }

    // Reset Sensors Button
    document.getElementById('reset-btn').addEventListener('click', () => {
        triggerFireUI(false);
        console.log('Sensors manually reset');
    });

    // Mute/Audio Test Button
    document.getElementById('mute-btn').addEventListener('click', (e) => {
        const icon = e.currentTarget.querySelector('i');
        icon.classList.toggle('fa-volume-up');
        icon.classList.toggle('fa-volume-mute');
        console.log('Audio test triggered');
    });

    // Run polling every 100ms for responsiveness
    setInterval(updateStatus, 100);
});
