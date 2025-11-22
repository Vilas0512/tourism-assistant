// Main JavaScript for Travel Assistant - Enhanced with smooth animations

document.addEventListener('DOMContentLoaded', function() {
    const form = document.getElementById('travel-form');
    const userInput = document.getElementById('user-input');
    const submitBtn = document.getElementById('submit-btn');
    const btnText = document.getElementById('btn-text');
    const btnLoader = document.getElementById('btn-loader');
    const responseSection = document.getElementById('response-section');
    const responseContent = document.getElementById('response-content');
    const inputCard = document.querySelector('.input-card');

    // Add parallax effect to background orbs
    let mouseX = 0, mouseY = 0;
    document.addEventListener('mousemove', (e) => {
        mouseX = (e.clientX / window.innerWidth - 0.5) * 2;
        mouseY = (e.clientY / window.innerHeight - 0.5) * 2;
        
        const orbs = document.querySelectorAll('.gradient-orb');
        orbs.forEach((orb, index) => {
            const speed = (index + 1) * 0.5;
            orb.style.transform = `translate(${mouseX * 20 * speed}px, ${mouseY * 20 * speed}px)`;
        });
    });

    // Add input focus effects
    userInput.addEventListener('focus', () => {
        inputCard.style.transform = 'translateY(-4px)';
        inputCard.style.boxShadow = '0 16px 64px rgba(0, 0, 0, 0.6)';
    });

    userInput.addEventListener('blur', () => {
        if (userInput.value.trim() === '') {
            inputCard.style.transform = 'translateY(0)';
            inputCard.style.boxShadow = '0 8px 32px rgba(0, 0, 0, 0.4)';
        }
    });

    // Enhanced form submission
    form.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        const input = userInput.value.trim();
        if (!input) return;

        // Show loading state with animation
        submitBtn.disabled = true;
        btnText.style.opacity = '0';
        btnText.style.transform = 'translateY(-10px)';
        setTimeout(() => {
            btnText.style.display = 'none';
            btnLoader.style.display = 'block';
            btnLoader.style.opacity = '1';
            btnLoader.style.transform = 'scale(1)';
        }, 200);

        // Hide previous response with fade out
        if (responseSection.style.display === 'block') {
            responseSection.style.opacity = '0';
            responseSection.style.transform = 'translateY(20px)';
            setTimeout(() => {
                responseSection.style.display = 'none';
            }, 300);
        } else {
            responseSection.style.opacity = '0';
            responseSection.style.transform = 'translateY(20px)';
        }

        try {
            const response = await fetch('/api/query', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    user_input: input
                })
            });

            const data = await response.json();

            // Build the response HTML with structured data
            let html = '';
            
            // Weather card
            if (data.weather) {
                html += `
                    <div class="info-card weather-card">
                        <div class="card-icon">
                            <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
                                <path d="M12 2V4M12 20V22M4 12H2M6.31412 6.31412L4.8999 4.8999M17.6859 6.31412L19.1001 4.8999M6.31412 17.69L4.8999 19.1042M17.6859 17.69L19.1001 19.1042M22 12H20M17 12C17 14.7614 14.7614 17 12 17C9.23858 17 7 14.7614 7 12C7 9.23858 9.23858 7 12 7C14.7614 7 17 9.23858 17 12Z" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                            </svg>
                        </div>
                        <div class="card-content">
                            <div class="card-label">Weather</div>
                            <div class="card-value">${data.weather}</div>
                        </div>
                    </div>
                `;
            }
            
            // Location header
            if (data.location) {
                html += `<div class="location-header"><span class="location-icon">📍</span> ${data.location}</div>`;
            }
            
            // Places as cards
            if (data.places && data.places.length > 0) {
                html += '<div class="places-section">';
                html += '<div class="places-title">Places to Visit</div>';
                html += '<div class="places-grid">';
                data.places.forEach((place, index) => {
                    html += `
                        <div class="place-card" style="animation-delay: ${index * 0.1}s">
                            <div class="place-number">${String(index + 1).padStart(2, '0')}</div>
                            <div class="place-name">${place}</div>
                            <div class="place-icon">
                                <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
                                    <path d="M10 10C11.3807 10 12.5 8.88071 12.5 7.5C12.5 6.11929 11.3807 5 10 5C8.61929 5 7.5 6.11929 7.5 7.5C7.5 8.88071 8.61929 10 10 10Z" stroke="currentColor" stroke-width="1.5"/>
                                    <path d="M10 18.3333C14.1667 13.3333 17.5 9.7619 17.5 7.14286C17.5 3.7619 14.1667 1.66667 10 1.66667C5.83333 1.66667 2.5 3.7619 2.5 7.14286C2.5 9.7619 5.83333 13.3333 10 18.3333Z" stroke="currentColor" stroke-width="1.5"/>
                                </svg>
                            </div>
                        </div>
                    `;
                });
                html += '</div></div>';
            }
            
            // Fallback to text response if no structured data
            if (!html && data.response) {
                html = `<p>${data.response.replace(/\n/g, '<br>')}</p>`;
            }

            // Display response with animation
            responseContent.innerHTML = html;
            responseSection.style.display = 'block';
            responseSection.style.opacity = '0';
            responseSection.style.transform = 'translateY(20px)';
            
            // Animate in
            requestAnimationFrame(() => {
                setTimeout(() => {
                    responseSection.style.opacity = '1';
                    responseSection.style.transform = 'translateY(0)';
                }, 50);
            });

            // Scroll to response smoothly
            setTimeout(() => {
                responseSection.scrollIntoView({ 
                    behavior: 'smooth', 
                    block: 'nearest' 
                });
            }, 400);

            // Animate place cards
            const placeCards = responseContent.querySelectorAll('.place-card');
            placeCards.forEach((card, index) => {
                card.style.opacity = '0';
                card.style.transform = 'translateY(20px) scale(0.9)';
                setTimeout(() => {
                    card.style.transition = 'all 0.5s cubic-bezier(0.16, 1, 0.3, 1)';
                    card.style.opacity = '1';
                    card.style.transform = 'translateY(0) scale(1)';
                }, 600 + (index * 100));
            });

        } catch (error) {
            responseContent.innerHTML = 'Sorry, an error occurred. Please try again.';
            responseSection.style.display = 'block';
            setTimeout(() => {
                responseSection.style.opacity = '1';
                responseSection.style.transform = 'translateY(0)';
            }, 100);
            console.error('Error:', error);
        } finally {
            // Reset button state with animation
            setTimeout(() => {
                btnLoader.style.opacity = '0';
                btnLoader.style.transform = 'scale(0.8)';
                setTimeout(() => {
                    btnLoader.style.display = 'none';
                    btnText.style.display = 'inline-flex';
                    btnText.style.opacity = '1';
                    btnText.style.transform = 'translateY(0)';
                    btnText.style.transition = 'all 0.3s ease';
                    submitBtn.disabled = false;
                }, 200);
            }, 300);
        }
    });

    // Enhanced keyboard interactions
    userInput.addEventListener('keydown', function(e) {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            form.dispatchEvent(new Event('submit'));
        }
    });

    // Add character counter animation (optional)
    userInput.addEventListener('input', function() {
        if (userInput.value.trim()) {
            inputCard.style.borderColor = 'rgba(255, 255, 255, 0.15)';
        } else {
            inputCard.style.borderColor = 'rgba(255, 255, 255, 0.1)';
        }
    });

    // Add smooth entrance animation
    const container = document.querySelector('.container');
    container.style.opacity = '0';
    setTimeout(() => {
        container.style.transition = 'opacity 0.8s ease';
        container.style.opacity = '1';
    }, 100);

    // Copy to clipboard functionality
    const copyBtn = document.getElementById('copy-btn');
    if (copyBtn) {
        copyBtn.addEventListener('click', async function() {
            const content = responseContent.innerText || responseContent.textContent;
            try {
                await navigator.clipboard.writeText(content);
                
                // Visual feedback
                const originalHTML = copyBtn.innerHTML;
                copyBtn.innerHTML = `
                    <svg width="16" height="16" viewBox="0 0 16 16" fill="none">
                        <path d="M13.3333 4L6 11.3333L2.66667 8" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                    </svg>
                `;
                copyBtn.style.color = 'var(--accent)';
                
                setTimeout(() => {
                    copyBtn.innerHTML = originalHTML;
                    copyBtn.style.color = '';
                }, 2000);
            } catch (err) {
                console.error('Failed to copy:', err);
            }
        });
    }

    // Clear response functionality
    const clearBtn = document.getElementById('clear-btn');
    if (clearBtn) {
        clearBtn.addEventListener('click', function() {
            responseSection.style.opacity = '0';
            responseSection.style.transform = 'translateY(20px)';
            setTimeout(() => {
                responseSection.style.display = 'none';
                responseContent.innerHTML = '';
            }, 300);
        });
    }

    // Quick example buttons
    const exampleButtons = document.querySelectorAll('.example-btn');
    exampleButtons.forEach(btn => {
        btn.addEventListener('click', function() {
            const example = this.getAttribute('data-example');
            userInput.value = example;
            userInput.focus();
            
            // Trigger form submission
            setTimeout(() => {
                form.dispatchEvent(new Event('submit'));
            }, 300);
        });
    });

    // Hide examples when user starts typing
    const quickExamples = document.getElementById('quick-examples');
    userInput.addEventListener('input', function() {
        if (this.value.trim() && quickExamples) {
            quickExamples.style.opacity = '0.5';
        } else if (quickExamples) {
            quickExamples.style.opacity = '1';
        }
    });
});

