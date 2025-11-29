// Professional Actuarial Calculator - Enhanced JavaScript

const API_BASE = '/api/calculate';

// Utility Functions
const formatNumber = (num, decimals = 2) => {
    return new Intl.NumberFormat('en-US', {
        minimumFractionDigits: decimals,
        maximumFractionDigits: decimals
    }).format(num);
};

const formatCurrency = (num) => {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD',
        minimumFractionDigits: 2,
        maximumFractionDigits: 2
    }).format(num);
};

// Loading Overlay Management
const showLoadingOverlay = () => {
    const overlay = document.getElementById('loading-overlay');
    if (overlay) {
        overlay.classList.add('show');
    }
};

const hideLoadingOverlay = () => {
    const overlay = document.getElementById('loading-overlay');
    if (overlay) {
        overlay.classList.remove('show');
    }
};

// Enhanced Result Display - Corporate Style
const displayResult = (elementId, response, isCurrency = false) => {
    const resultBox = document.getElementById(elementId);
    if (!resultBox) return;
    
    const formatFunc = isCurrency ? formatCurrency : formatNumber;
    const decimals = isCurrency ? 2 : (elementId.includes('discount') ? 6 : 4);
    
    // Format timestamp for professional display
    const timestamp = new Date().toLocaleString('en-US', {
        month: 'short',
        day: 'numeric',
        year: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    });
    
    resultBox.innerHTML = `
        <h3>Calculation Result</h3>
        <div class="result-value">${formatFunc(response.result, decimals)}</div>
        <div class="result-details">
            ${response.message}
            <div style="margin-top: 0.5rem; font-size: 0.75rem; color: var(--text-tertiary);">
                Calculated: ${timestamp}
            </div>
        </div>
    `;
    
    resultBox.classList.remove('error');
    resultBox.classList.add('show', 'success');
    
    // Scroll result into view smoothly
    resultBox.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    
    // Add success animation
    resultBox.style.animation = 'none';
    setTimeout(() => {
        resultBox.style.animation = 'fadeIn 0.3s ease-out';
    }, 10);
};

// Enhanced Error Display - Professional Error Handling
const displayError = (elementId, message) => {
    const resultBox = document.getElementById(elementId);
    if (!resultBox) return;
    
    const errorMessage = message || 'An unexpected error occurred. Please verify your input values and try again.';
    
    resultBox.innerHTML = `
        <h3>Calculation Error</h3>
        <div class="result-details">
            ${errorMessage}
            <div style="margin-top: 0.5rem; font-size: 0.75rem; color: var(--text-tertiary);">
                Please review your inputs and ensure all values are within acceptable ranges.
            </div>
        </div>
    `;
    
    resultBox.classList.remove('success');
    resultBox.classList.add('show', 'error');
    
    // Scroll error into view
    resultBox.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
    
    // Add error animation
    resultBox.style.animation = 'none';
    setTimeout(() => {
        resultBox.style.animation = 'fadeIn 0.3s ease-out';
    }, 10);
};

// Input Validation
const validateInput = (input) => {
    const value = parseFloat(input.value);
    const min = parseFloat(input.min) || 0;
    const max = parseFloat(input.max);
    
    if (isNaN(value) || value < min) {
        input.value = min;
        return false;
    }
    
    if (max !== undefined && value > max) {
        input.value = max;
        return false;
    }
    
    // Remove error styling
    input.style.borderColor = '';
    return true;
};

// Add input validation styling
const markInputError = (input) => {
    input.style.borderColor = 'var(--error)';
    input.style.boxShadow = '0 0 0 4px rgba(211, 47, 47, 0.1)';
    
    setTimeout(() => {
        input.style.borderColor = '';
        input.style.boxShadow = '';
    }, 2000);
};

// Enhanced Form Submission Handler
const handleSubmit = async (event, endpoint, resultElementId, isCurrency = false, dataMapper) => {
    event.preventDefault();
    
    const form = event.target;
    const submitButton = form.querySelector('button[type="submit"]');
    const resultBox = document.getElementById(resultElementId);
    const inputs = form.querySelectorAll('input[type="number"]');
    
    // Validate all inputs
    let isValid = true;
    inputs.forEach(input => {
        if (!validateInput(input)) {
            markInputError(input);
            isValid = false;
        }
    });
    
    if (!isValid) {
        displayError(resultElementId, 'Invalid input values detected. Please ensure all fields contain valid numbers within the specified ranges.');
        return;
    }
    
    // Show loading state
    form.classList.add('loading');
    submitButton.disabled = true;
    resultBox.classList.remove('show', 'success', 'error');
    
    // Show subtle loading overlay for better UX
    showLoadingOverlay();
    
    try {
        // Collect form data
        const data = dataMapper(form);
        
        // Make API request with timeout
        const controller = new AbortController();
        const timeoutId = setTimeout(() => controller.abort(), 10000); // 10 second timeout
        
        const response = await fetch(`${API_BASE}/${endpoint}`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(data),
            signal: controller.signal
        });
        
        clearTimeout(timeoutId);
        
        if (!response.ok) {
            const error = await response.json().catch(() => ({ detail: 'Server error' }));
            throw new Error(error.detail || `HTTP ${response.status}: ${response.statusText}`);
        }
        
        const result = await response.json();
        
        // Small delay for better UX
        await new Promise(resolve => setTimeout(resolve, 300));
        
        displayResult(resultElementId, result, isCurrency);
        
    } catch (error) {
        console.error('Calculation error:', error);
        
        let errorMessage = 'An error occurred. Please check your inputs.';
        
        if (error.name === 'AbortError') {
            errorMessage = 'Request timeout: The calculation request exceeded the time limit. Please try again.';
        } else if (error.message) {
            // Format error message for professional display
            errorMessage = error.message.replace(/HTTP \d+: /, '').replace(/Calculation error: /, '');
            if (!errorMessage.endsWith('.')) {
                errorMessage += '.';
            }
        }
        
        displayError(resultElementId, errorMessage);
        
    } finally {
        // Reset loading state
        form.classList.remove('loading');
        submitButton.disabled = false;
        hideLoadingOverlay();
    }
};

// Data Mapper Functions
const mapDiscountFactorData = (form) => {
    const interest = parseFloat(document.getElementById('df-interest').value) / 100;
    const years = parseInt(document.getElementById('df-years').value);
    return {
        interest_rate: interest,
        years: years
    };
};

const mapPresentValueData = (form) => {
    const futureValue = parseFloat(document.getElementById('pv-future').value);
    const interest = parseFloat(document.getElementById('pv-interest').value) / 100;
    const years = parseInt(document.getElementById('pv-years').value);
    return {
        future_value: futureValue,
        interest_rate: interest,
        years: years
    };
};

const mapAnnuityFactorData = (form) => {
    const interest = parseFloat(document.getElementById('annuity-interest').value) / 100;
    const years = parseInt(document.getElementById('annuity-years').value);
    return {
        interest_rate: interest,
        years: years
    };
};

// Enhanced Input Handlers
const setupInputHandlers = () => {
    const numberInputs = document.querySelectorAll('input[type="number"]');
    
    numberInputs.forEach(input => {
        // Real-time validation
        input.addEventListener('input', (e) => {
            validateInput(e.target);
        });
        
        // Blur validation
        input.addEventListener('blur', (e) => {
            validateInput(e.target);
        });
        
        // Enter key to submit
        input.addEventListener('keypress', (e) => {
            if (e.key === 'Enter') {
                const form = e.target.closest('form');
                if (form) {
                    form.requestSubmit();
                }
            }
        });
        
        // Clear result when input changes
        input.addEventListener('input', (e) => {
            const form = e.target.closest('form');
            if (form) {
                const formId = form.id;
                let resultId = '';
                
                if (formId === 'discount-form') resultId = 'discount-result';
                else if (formId === 'pv-form') resultId = 'pv-result';
                else if (formId === 'annuity-form') resultId = 'annuity-result';
                
                if (resultId) {
                    const resultBox = document.getElementById(resultId);
                    if (resultBox) {
                        resultBox.classList.remove('show');
                    }
                }
            }
        });
    });
};

// Initialize Application
const init = () => {
    // Setup form handlers
    const discountForm = document.getElementById('discount-form');
    if (discountForm) {
        discountForm.addEventListener('submit', (e) => {
            handleSubmit(e, 'discount-factor', 'discount-result', false, mapDiscountFactorData);
        });
    }
    
    const pvForm = document.getElementById('pv-form');
    if (pvForm) {
        pvForm.addEventListener('submit', (e) => {
            handleSubmit(e, 'present-value', 'pv-result', true, mapPresentValueData);
        });
    }
    
    const annuityForm = document.getElementById('annuity-form');
    if (annuityForm) {
        annuityForm.addEventListener('submit', (e) => {
            handleSubmit(e, 'annuity-factor', 'annuity-result', false, mapAnnuityFactorData);
        });
    }
    
    // Setup input handlers
    setupInputHandlers();
    
    // Add smooth scroll behavior
    document.documentElement.style.scrollBehavior = 'smooth';
    
    // Health check on load - Enterprise monitoring
    fetch('/api/health')
        .then(response => {
            if (response.ok) {
                return response.json();
            }
            throw new Error('Health check failed');
        })
        .then(data => {
            if (data.status === 'healthy') {
                console.log('[System] API service operational');
            }
        })
        .catch(error => {
            console.warn('[System] Health check failed:', error);
        });
    
    // Log initialization for enterprise monitoring
    console.log('[System] Actuarial Calculator initialized - Enterprise Mode');
};

// Initialize when DOM is ready
if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
} else {
    init();
}
