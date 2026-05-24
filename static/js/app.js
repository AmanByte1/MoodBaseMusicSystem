// Mood-Based Music System - Frontend JavaScript
// FSD-1 Full Stack Development

let currentStream = null;
let questions = [];
let selectedAnswers = [];
let cameraDetectionTimer = null;
let isCameraActive = false;

// Initialize app
document.addEventListener('DOMContentLoaded', function() {
    console.log('Mood-Based Music System initialized');
});

// Start Questionnaire Mode
async function startQuestionnaire() {
    try {
        // Clear previous results
        clearResults();
        showLoading(true);
        hideAllSections();
        
        // Fetch questions from API
        const response = await fetch('/api/questions');
        const data = await response.json();
        questions = data.questions;
        selectedAnswers = [];
        
        // Display questions
        displayQuestions();
        document.getElementById('questionnaireSection').classList.remove('d-none');
        showLoading(false);
    } catch (error) {
        console.error('Error loading questions:', error);
        showAlert('Error loading questions. Please try again.', 'danger');
        showLoading(false);
    }
}

// Display Questions
function displayQuestions() {
    const container = document.getElementById('questionsContainer');
    container.innerHTML = '';
    
    questions.forEach((question, index) => {
        const questionDiv = document.createElement('div');
        questionDiv.className = 'question-item fade-in';
        questionDiv.innerHTML = `
            <h5>Q${question.id}: ${question.question}</h5>
            <div class="d-flex flex-wrap justify-content-center">
                ${question.options.map((option, optIndex) => `
                    <button 
                        class="btn btn-outline-primary option-btn" 
                        onclick="selectAnswer(${index}, ${optIndex})"
                        id="q${index}_opt${optIndex}">
                        ${option.label}
                    </button>
                `).join('')}
            </div>
        `;
        container.appendChild(questionDiv);
    });
}

// Select Answer
function selectAnswer(questionIndex, optionIndex) {
    const question = questions[questionIndex];
    const option = question.options[optionIndex];
    
    // Remove previous selection for this question
    question.options.forEach((_, idx) => {
        const btn = document.getElementById(`q${questionIndex}_opt${idx}`);
        if (btn) {
            btn.classList.remove('selected');
        }
    });
    
    // Mark selected
    const btn = document.getElementById(`q${questionIndex}_opt${optionIndex}`);
    if (btn) {
        btn.classList.add('selected');
    }
    
    // Store answer
    selectedAnswers[questionIndex] = {
        questionId: question.id,
        value: option.value,
        score: option.score
    };
    
    // Enable submit button if all questions answered
    const allAnswered = selectedAnswers.length === questions.length && 
                       selectedAnswers.every(a => a !== undefined);
    document.getElementById('submitBtn').disabled = !allAnswered;
}

// Submit Questionnaire
async function submitQuestionnaire() {
    if (selectedAnswers.length !== questions.length) {
        showAlert('Please answer all questions before submitting.', 'warning');
        return;
    }
    
    try {
        showLoading(true);
        
        const response = await fetch('/api/detect-mood-questionnaire', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                answers: selectedAnswers
            })
        });
        
        const data = await response.json();
        
        if (data.success) {
            await selectAndPlayMusic(data.mood);
        } else {
            showAlert('Error detecting mood: ' + data.error, 'danger');
            showLoading(false);
        }
    } catch (error) {
        console.error('Error submitting questionnaire:', error);
        showAlert('Error processing your answers. Please try again.', 'danger');
        showLoading(false);
    }
}

// Start Camera Mode
async function startCamera() {
    try {
        // Clear previous results
        clearResults();
        
        // Stop any existing camera stream first
        stopCamera();
        
        hideAllSections();
        document.getElementById('cameraSection').classList.remove('d-none');
        
        const video = document.getElementById('videoElement');
        const constraints = {
            video: {
                width: { ideal: 640 },
                height: { ideal: 480 },
                facingMode: 'user'
            }
        };
        
        currentStream = await navigator.mediaDevices.getUserMedia(constraints);
        video.srcObject = currentStream;
        isCameraActive = true;
        
        // Update UI
        document.getElementById('captureBtn').disabled = false;
        document.getElementById('cameraPreview').innerHTML = '<p class="lead text-success">Camera active! Detection will start automatically...</p>';
        
        // Start automatic detection after 5-7 seconds
        const delay = Math.floor(Math.random() * 2000) + 5000; // Random between 5-7 seconds
        console.log(`Auto-detection will start in ${delay/1000} seconds`);
        
        cameraDetectionTimer = setTimeout(() => {
            if (isCameraActive && currentStream) {
                console.log('Starting automatic mood detection...');
                captureAndDetect();
            }
        }, delay);
        
        // Show countdown
        showCountdown(delay);
        
    } catch (error) {
        console.error('Error accessing camera:', error);
        showAlert('Could not access camera. Please check permissions.', 'danger');
        isCameraActive = false;
    }
}

// Stop Camera
function stopCamera() {
    // Clear any pending timers
    if (cameraDetectionTimer) {
        clearTimeout(cameraDetectionTimer);
        cameraDetectionTimer = null;
    }
    
    // Stop camera stream
    if (currentStream) {
        currentStream.getTracks().forEach(track => {
            track.stop();
            track.enabled = false;
        });
        currentStream = null;
    }
    
    // Clear video element
    const video = document.getElementById('videoElement');
    if (video) {
        video.srcObject = null;
        video.pause();
    }
    
    isCameraActive = false;
    
    // Update UI
    const preview = document.getElementById('cameraPreview');
    if (preview) {
        preview.innerHTML = '<p class="lead">Camera stopped. Click "Start Camera" to begin again.</p>';
    }
    
    console.log('Camera stopped successfully');
}

// Capture and Detect Mood
async function captureAndDetect() {
    // Clear the auto-detection timer if manual capture
    if (cameraDetectionTimer) {
        clearTimeout(cameraDetectionTimer);
        cameraDetectionTimer = null;
    }
    
    try {
        const video = document.getElementById('videoElement');
        const canvas = document.getElementById('canvasElement');
        
        if (!video || !video.videoWidth || !video.videoHeight) {
            showAlert('Camera not ready. Please wait a moment.', 'warning');
            return;
        }
        
        const context = canvas.getContext('2d');
        
        // Set canvas dimensions
        canvas.width = video.videoWidth;
        canvas.height = video.videoHeight;
        
        // Draw video frame to canvas
        context.drawImage(video, 0, 0);
        
        // Enhance image quality before sending
        // Apply some image processing for better detection
        const imageData = canvas.toDataURL('image/jpeg', 0.95); // Higher quality
        
        // Stop camera after capture
        stopCamera();
        
        showLoading(true);
        
        // Update preview
        const preview = document.getElementById('cameraPreview');
        if (preview) {
            preview.innerHTML = '<p class="lead text-info">Processing your mood...</p>';
        }
        
        // Send to API
        const response = await fetch('/api/detect-mood-camera', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                image: imageData
            })
        });
        
        const data = await response.json();
        
        if (data.success) {
            console.log('Mood detected:', data.mood);
            await selectAndPlayMusic(data.mood);
        } else {
            const errorMsg = data.error || 'Unknown error occurred';
            console.error('Mood detection error:', errorMsg);
            showAlert('Error detecting mood: ' + errorMsg + '. Please try again or use Questionnaire mode.', 'danger');
            showLoading(false);
            
            // Show option to try again
            const preview = document.getElementById('cameraPreview');
            if (preview) {
                preview.innerHTML = `
                    <p class="lead text-danger">Detection failed</p>
                    <button class="btn btn-primary" onclick="startCamera()">Try Again</button>
                `;
            }
        }
    } catch (error) {
        console.error('Error capturing image:', error);
        showAlert('Error capturing image. Please try again or use Questionnaire mode.', 'danger');
        showLoading(false);
        stopCamera();
    }
}

// Select and Play Music
async function selectAndPlayMusic(mood) {
    try {
        const response = await fetch('/api/select-music', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                mood: mood,
                use_youtube: true  // Use YouTube for music
            })
        });
        
        const data = await response.json();
        
        if (data.success) {
            showResults(mood, data);
        } else {
            showAlert('Error selecting music: ' + data.error, 'danger');
            showLoading(false);
        }
    } catch (error) {
        console.error('Error selecting music:', error);
        showAlert('Error selecting music. Please try again.', 'danger');
        showLoading(false);
    }
}

// Clear Results
function clearResults() {
    const moodElement = document.getElementById('detectedMood');
    const moodDescription = document.getElementById('moodDescription');
    const playerContainer = document.getElementById('musicPlayerContainer');
    
    if (moodElement) {
        moodElement.textContent = '';
        moodElement.className = 'display-3 mb-3';
    }
    
    if (moodDescription) {
        moodDescription.textContent = '';
    }
    
    if (playerContainer) {
        playerContainer.innerHTML = '';
    }
}

// Show Results
function showResults(mood, musicData) {
    // Clear any previous results first
    clearResults();
    
    hideAllSections();
    showLoading(false);
    
    const moodElement = document.getElementById('detectedMood');
    if (moodElement) {
        moodElement.textContent = mood.toUpperCase();
        // Remove any old mood classes and add new one
        moodElement.className = 'display-3 mb-3';
        moodElement.classList.add('mood-badge', `mood-${mood}`);
    }
    
    const moodDescriptions = {
        'happy': 'You seem happy! Let\'s play some upbeat music!',
        'sad': 'Feeling down? We have some calming music for you.',
        'angry': 'Feeling intense? Here\'s some powerful music.',
        'neutral': 'Feeling balanced? Enjoy some ambient music.',
        'surprised': 'Surprised? Let\'s play something dynamic!',
        'fear': 'Feeling tense? Here\'s some atmospheric music.',
        'disgust': 'Feeling edgy? Let\'s try something alternative.'
    };
    
    const moodDescElement = document.getElementById('moodDescription');
    if (moodDescElement) {
        moodDescElement.textContent = moodDescriptions[mood] || 'Enjoy your music!';
    }
    
    // Display music player - YouTube or local
    const playerContainer = document.getElementById('musicPlayerContainer');
    
    if (musicData.music_source === 'youtube' || musicData.video_id) {
        // YouTube player
        const videoId = musicData.video_id;
        const title = musicData.title || 'Music';
        const watchUrl = musicData.watch_url || `https://www.youtube.com/watch?v=${videoId}`;
        
        playerContainer.innerHTML = `
            <div class="youtube-player-container">
                <h5 class="mb-3">${title}</h5>
                <div class="ratio ratio-16x9 mb-3">
                    <iframe 
                        src="https://www.youtube.com/embed/${videoId}?autoplay=1&rel=0" 
                        frameborder="0" 
                        allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" 
                        allowfullscreen
                        class="rounded">
                    </iframe>
                </div>
                <a href="${watchUrl}" target="_blank" class="btn btn-outline-danger">
                    <i class="bi bi-youtube"></i> Open on YouTube
                </a>
            </div>
        `;
    } else {
        // Local audio player (fallback)
        playerContainer.innerHTML = `
            <div class="audio-player">
                <h5>${musicData.name || 'Music'}</h5>
                <audio controls autoplay class="w-100">
                    <source src="${musicData.path}" type="audio/mpeg">
                    Your browser does not support the audio element.
                </audio>
            </div>
        `;
    }
    
    document.getElementById('resultsSection').classList.remove('d-none');
    document.getElementById('resultsSection').classList.add('fade-in');
}

// Show Countdown
function showCountdown(delay) {
    const preview = document.getElementById('cameraPreview');
    if (!preview) return;
    
    let remaining = Math.ceil(delay / 1000);
    preview.innerHTML = `<p class="lead">Camera active! Auto-detection in <span id="countdown" class="fw-bold text-primary">${remaining}</span> seconds...</p>`;
    
    const countdownInterval = setInterval(() => {
        remaining--;
        const countdownEl = document.getElementById('countdown');
        if (countdownEl) {
            countdownEl.textContent = remaining;
            if (remaining <= 0) {
                clearInterval(countdownInterval);
                preview.innerHTML = '<p class="lead text-info">Detecting mood...</p>';
            }
        } else {
            clearInterval(countdownInterval);
        }
    }, 1000);
}

// Reset App
function resetApp() {
    stopCamera();
    clearResults(); // Clear any displayed results
    hideAllSections();
    selectedAnswers = [];
    questions = [];
    document.getElementById('modeSelection').classList.remove('d-none');
    document.getElementById('alertContainer').innerHTML = '';
    isCameraActive = false;
}

// Hide All Sections
function hideAllSections() {
    document.getElementById('modeSelection').classList.add('d-none');
    document.getElementById('questionnaireSection').classList.add('d-none');
    document.getElementById('cameraSection').classList.add('d-none');
    document.getElementById('resultsSection').classList.add('d-none');
}

// Show Loading
function showLoading(show) {
    const spinner = document.getElementById('loadingSpinner');
    if (show) {
        spinner.classList.remove('d-none');
    } else {
        spinner.classList.add('d-none');
    }
}

// Show Alert
function showAlert(message, type = 'info') {
    const container = document.getElementById('alertContainer');
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    container.appendChild(alertDiv);
    
    // Auto-dismiss after 5 seconds
    setTimeout(() => {
        alertDiv.remove();
    }, 5000);
}

// Cleanup on page unload
window.addEventListener('beforeunload', function() {
    stopCamera();
});

