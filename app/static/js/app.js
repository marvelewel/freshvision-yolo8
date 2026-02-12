/**
 * FreshVision Scientific UI Logic
 * Monolithic architecture for reliability and ease of debugging.
 */

const App = {
    // State
    state: {
        isLoading: false,
        cameraStream: null,
        history: [],
        charts: {}
    },

    // Config
    config: {
        apiBase: '',
        storageKey: 'freshvision_log_v1',
        refreshRate: 500
    },

    /**
     * Initialize Application
     */
    init: async () => {
        console.log("Initializing FreshVision AI...");

        App.bindEvents();
        App.loadHistory();
        await App.loadMetrics();

        // Initial Render
        App.renderHistory();
    },

    /**
     * Bind DOM Events
     */
    bindEvents: () => {
        // Upload
        const dropZone = document.getElementById('dropZone');
        const fileInput = document.getElementById('fileInput');
        const uploadPlaceholder = document.getElementById('uploadPlaceholder');

        // Click to upload
        if (uploadPlaceholder) {
            uploadPlaceholder.addEventListener('click', (e) => {
                e.preventDefault();
                e.stopPropagation(); // Stop propagation to avoid double triggering
                fileInput.click();
            });
        }

        // File Input Change
        if (fileInput) {
            fileInput.addEventListener('change', (e) => {
                if (e.target.files.length > 0) {
                    App.handleFile(e.target.files[0]);
                    fileInput.value = ''; // Reset
                }
            });
        }

        // Drag & Drop
        if (dropZone) {
            ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
                dropZone.addEventListener(eventName, (e) => e.preventDefault());
            });

            dropZone.addEventListener('drop', (e) => {
                const dt = e.dataTransfer;
                if (dt.files.length > 0) App.handleFile(dt.files[0]);
            });
        }

        // Camera
        document.getElementById('btnCamera')?.addEventListener('click', App.openCamera);
        document.getElementById('btnCapture')?.addEventListener('click', App.capturePhoto);
        document.getElementById('btnCloseCamera')?.addEventListener('click', App.closeCamera);

        // Filters & Sort
        document.getElementById('logFilter')?.addEventListener('change', () => App.renderHistory());
        document.getElementById('logSort')?.addEventListener('change', () => App.renderHistory());

        // Reset Lab
        document.getElementById('btnReset')?.addEventListener('click', App.resetLab);
    },

    /**
     * Core: Handle File Upload & Inference
     */
    handleFile: async (file) => {
        if (!file.type.startsWith('image/')) {
            alert("Scientific Error: Invalid file format. Please upload an image.");
            return;
        }

        // UI: Loading State
        App.setLoading(true, file);

        const formData = new FormData();
        formData.append('file', file);

        try {
            const res = await fetch(`${App.config.apiBase}/predict`, {
                method: 'POST',
                body: formData
            });

            if (!res.ok) throw new Error("Inference API Failed");

            const data = await res.json();

            // Artificial delay for UX (per blueprint)
            await new Promise(r => setTimeout(r, 600));

            if (data.success) {
                App.renderResult(data);
                App.logDetection(data, file);
            } else {
                throw new Error(data.error);
            }

        } catch (err) {
            console.error(err);
            alert(`System Error: ${err.message}`);
        } finally {
            App.setLoading(false);
        }
    },

    /**
     * UI: Reset Lab State
     */
    resetLab: () => {
        console.log("Resetting Lab...");
        // 1. Clear Preview
        const preview = document.getElementById('imagePreview');
        preview.src = '';
        preview.classList.add('hidden');

        // 2. Show Upload
        const dropZone = document.getElementById('dropZone');
        dropZone.classList.remove('upload-active');
        document.getElementById('uploadPlaceholder').style.display = 'block'; // Ensure visible
        document.getElementById('fileInput').value = '';

        // 3. Reset Result Panel
        document.getElementById('activeResult').classList.add('hidden');
        document.getElementById('emptyState').classList.remove('hidden');

        // 4. Reset Status
        document.getElementById('statusText').textContent = 'SYSTEM READY';
        document.getElementById('statusDot').className = 'status-dot active';
    },

    /**
     * UI: Update Loading State
     */
    setLoading: (loading, file = null) => {
        const preview = document.getElementById('imagePreview');
        const overlay = document.getElementById('loadingOverlay');
        const placeholder = document.getElementById('uploadPlaceholder');
        const statusDot = document.getElementById('statusDot');
        const statusText = document.getElementById('statusText');

        if (loading) {
            if (file) {
                // Show local preview immediately
                const reader = new FileReader();
                reader.onload = e => {
                    preview.src = e.target.result;
                    preview.classList.remove('hidden');
                    document.getElementById('dropZone').classList.add('upload-active');
                    if (placeholder) placeholder.style.display = 'none';
                };
                reader.readAsDataURL(file);
            }
            overlay.classList.remove('hidden');

            // Terminal Status: Busy
            if (statusDot) {
                statusDot.className = 'status-dot busy';
                statusText.textContent = 'PROCESSING...';
            }

        } else {
            overlay.classList.add('hidden');
            // Terminal Status: Ready
            if (statusDot) {
                statusDot.className = 'status-dot active';
                statusText.textContent = 'SYSTEM READY';
            }
        }
    },

    /**
     * UI: Render Prediction Result
     */
    renderResult: (data) => {
        const p = data.prediction;
        const resPanel = document.getElementById('activeResult');
        const emptyState = document.getElementById('emptyState');

        // Toggle Panels
        emptyState.classList.add('hidden');
        resPanel.classList.remove('hidden');

        // Confidence Logic
        let tierColor = "var(--tier-low)";
        const conf = p.confidence_percent;
        if (conf > 95) tierColor = "var(--tier-high)";
        else if (conf >= 80) tierColor = "var(--tier-mid)";

        // 1. Classification
        const statusEl = document.getElementById('resStatus');
        statusEl.textContent = p.status;
        statusEl.style.color = p.is_fresh ? 'var(--primary)' : 'var(--danger)';

        // 2. Breakdown Bars
        const freshProb = p.is_fresh ? p.confidence_percent : (100 - p.confidence_percent).toFixed(2);
        const rottenProb = !p.is_fresh ? p.confidence_percent : (100 - p.confidence_percent).toFixed(2);

        const elProbFresh = document.getElementById('probFresh');
        elProbFresh.textContent = `${freshProb}%`;
        elProbFresh.style.fontWeight = p.is_fresh ? '800' : '400';

        const elBarFresh = document.getElementById('barFresh');
        elBarFresh.style.width = `${freshProb}%`;
        elBarFresh.style.opacity = p.is_fresh ? '1' : '0.3';

        const elProbRotten = document.getElementById('probRotten');
        elProbRotten.textContent = `${rottenProb}%`;
        elProbRotten.style.fontWeight = !p.is_fresh ? '800' : '400';

        const elBarRotten = document.getElementById('barRotten');
        elBarRotten.style.width = `${rottenProb}%`;
        elBarRotten.style.opacity = !p.is_fresh ? '1' : '0.3';

        // 3. Meta Data
        document.getElementById('resTime').textContent = `${p.inference_ms}ms`;
        const confBadge = `<span class="conf-badge" style="color:${tierColor}; border-color:${tierColor}">${p.confidence_percent}%</span>`;
        document.getElementById('resConfidence').innerHTML = confBadge;

        // 4. Recommendation
        const recBox = document.getElementById('recommendationBox');
        if (p.is_fresh) {
            recBox.innerHTML = `<p class="text-secondary"><strong>Recommendation:</strong> Ready for market. Store in cool, dry place.</p>`;
            recBox.style.borderLeft = "4px solid var(--primary)";
        } else {
            recBox.innerHTML = `<p class="text-secondary"><strong>Recommendation:</strong> Quality check failed. Separate immediately.</p>`;
            recBox.style.borderLeft = "4px solid var(--danger)";
        }
        recBox.style.padding = "1rem";
        recBox.style.marginTop = "1.5rem";
        recBox.style.background = "var(--bg-main)";
    },

    /**
     * Data: Load & Render Metrics
     */
    loadMetrics: async () => {
        try {
            const res = await fetch(`${App.config.apiBase}/api/metrics`);
            const data = await res.json();

            if (data.success) {
                App.renderCharts(data.training);
                App.renderConfusionMatrix(data.confusion_matrix);
            }
        } catch (err) {
            console.error("Metrics Load Error", err);
        }
    },

    renderCharts: (metrics) => {
        const commonOptions = {
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { display: false } },
            elements: { point: { radius: 0, hitRadius: 10 } },
            scales: {
                x: { grid: { display: false } },
                y: { border: { display: false } }
            }
        };

        // Loss Chart
        new Chart(document.getElementById('lossChart'), {
            type: 'line',
            data: {
                labels: metrics.epochs,
                datasets: [{
                    data: metrics.train_loss,
                    borderColor: '#0EA5E9',
                    borderWidth: 2,
                    tension: 0.3
                }]
            },
            options: commonOptions
        });

        // Acc Chart
        new Chart(document.getElementById('accChart'), {
            type: 'line',
            data: {
                labels: metrics.epochs,
                datasets: [{
                    data: metrics.val_accuracy,
                    borderColor: '#22C55E',
                    borderWidth: 2,
                    tension: 0.3,
                    fill: { target: 'origin', above: 'rgba(34, 197, 94, 0.1)' }
                }]
            },
            options: commonOptions
        });
    },

    renderConfusionMatrix: (cm) => {
        const grid = document.getElementById('heatmapGrid');
        grid.innerHTML = '';

        // Flatten 2x2: [TP, FN, FP, TN]
        const flats = cm.matrix.flat();
        // We know structure: Row 0 (True Fresh), Row 1 (True Rotten)
        // Cell 0: True Fresh (Fresh pred) -> Green
        // Cell 1: False Rotten (Rotten pred) -> Red
        // Cell 2: False Fresh (Fresh pred) -> Red
        // Cell 3: True Rotten (Rotten pred) -> Green

        const config = [
            { val: flats[0], color: '#22C55E', label: 'True Fresh' },
            { val: flats[1], color: '#DC2626', label: 'False Rotten' },
            { val: flats[2], color: '#DC2626', label: 'False Fresh' },
            { val: flats[3], color: '#22C55E', label: 'True Rotten' }
        ];

        // Normalize for opacity
        const max = Math.max(...flats);

        config.forEach(c => {
            const el = document.createElement('div');
            el.className = 'heatmap-cell';
            const opacity = 0.4 + (c.val / max) * 0.6;
            el.style.backgroundColor = c.color;
            el.style.opacity = opacity;
            el.innerHTML = `<span style="font-size:1.5rem">${c.val}</span><span class="hm-label">${c.label}</span>`;
            grid.appendChild(el);
        });

        // Derived Metrics
        const dmGrid = document.getElementById('derivedMetrics');
        const dm = cm.derived_metrics;

        const metricsHtml = [
            { label: 'Precision (Fresh)', val: dm.precision_fresh },
            { label: 'Recall (Fresh)', val: dm.recall_fresh },
            { label: 'Specificity', val: dm.specificity },
            { label: 'F1-Score', val: cm.f1_score }
        ];

        dmGrid.innerHTML = metricsHtml.map(m => `
            <div class="dm-item">
                <span class="dm-val monospace">${m.val}${m.val > 1 ? '%' : ''}</span>
                <span class="dm-lbl">${m.label}</span>
            </div>
        `).join('');
    },

    /**
     * History & Storage
     */
    logDetection: (data, file) => {
        const record = {
            id: Date.now(),
            timestamp: new Date().toISOString(),
            prediction: data.prediction,
            imageName: file.name
        };

        App.state.history.unshift(record);
        // Persist
        localStorage.setItem(App.config.storageKey, JSON.stringify(App.state.history));

        App.renderHistory();
    },

    loadHistory: () => {
        const raw = localStorage.getItem(App.config.storageKey);
        if (raw) App.state.history = JSON.parse(raw);
    },

    renderHistory: (filter = 'all') => {
        const tbody = document.getElementById('logTableBody');
        tbody.innerHTML = '';

        let items = App.state.history;
        if (filter !== 'all') {
            items = items.filter(i => i.prediction.status.toLowerCase() === filter);
        }

        items.forEach(item => {
            const p = item.prediction;
            const date = new Date(item.timestamp).toLocaleString();

            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td><img src="${p.image_url}" class="log-thumb"></td>
                <td><span class="status-pill ${p.is_fresh ? 'fresh' : 'rotten'}">${p.status}</span></td>
                <td class="monospace">${p.confidence_percent}%</td>
                <td class="monospace">${p.inference_ms}</td>
                <td class="text-muted text-sm monospace">${date}</td>
            `;
            tbody.appendChild(tr);
        });
    },

    /**
     * Camera Logic
     */
    openCamera: async () => {
        try {
            const stream = await navigator.mediaDevices.getUserMedia({ video: { facingMode: 'environment' } });
            App.state.cameraStream = stream;
            document.getElementById('cameraStream').srcObject = stream;
            document.getElementById('cameraModal').classList.remove('hidden');
        } catch (err) {
            alert("Camera Access Denied");
        }
    },

    capturePhoto: () => {
        if (!App.state.cameraStream) return;

        const video = document.getElementById('cameraStream');
        const canvas = document.createElement('canvas');
        canvas.width = video.videoWidth;
        canvas.height = video.videoHeight;

        const ctx = canvas.getContext('2d');
        ctx.drawImage(video, 0, 0);

        canvas.toBlob(blob => {
            const file = new File([blob], "capture.jpg", { type: "image/jpeg" });
            App.handleFile(file);
            App.closeCamera();
        }, 'image/jpeg');
    },

    closeCamera: () => {
        if (App.state.cameraStream) {
            App.state.cameraStream.getTracks().forEach(t => t.stop());
            App.state.cameraStream = null;
        }
        document.getElementById('cameraModal').classList.add('hidden');
    }
};

// Start
document.addEventListener('DOMContentLoaded', App.init);

// Global Clear for inline onclick
window.clearLogs = () => {
    if (confirm("Clear local detection log?")) {
        localStorage.removeItem(App.config.storageKey);
        App.state.history = [];
        App.renderHistory();
    }
};
