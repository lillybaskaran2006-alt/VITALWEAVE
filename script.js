
/* =====================================
   VITALWEAVE - JAVASCRIPT
   Interactive Demo Dashboard
===================================== */

// Get dashboard elements
const heartRate = document.getElementById("heartRate");
const bloodPressure = document.getElementById("bloodPressure");
const oxygen = document.getElementById("oxygen");
const pulse = document.getElementById("pulse");

const analyzeBtn = document.getElementById("analyzeBtn");
const aiMessage = document.getElementById("aiMessage");
const alertMessage = document.getElementById("alertMessage");

// Demonstration readings
const demoReadings = [
    {
        heart: 78,
        bp: "120/80",
        oxygen: 98,
        pulse: 76
    },
    {
        heart: 82,
        bp: "118/78",
        oxygen: 97,
        pulse: 80
    },
    {
        heart: 88,
        bp: "125/82",
        oxygen: 98,
        pulse: 84
    },
    {
        heart: 72,
        bp: "115/75",
        oxygen: 99,
        pulse: 73
    }
];

// Update dashboard readings
function updateVitals() {

    const reading = demoReadings[
        Math.floor(Math.random() * demoReadings.length)
    ];

    heartRate.innerHTML = reading.heart + " <small>BPM</small>";
    bloodPressure.textContent = reading.bp;
    oxygen.innerHTML = reading.oxygen + " <small>%</small>";
    pulse.innerHTML = reading.pulse + " <small>BPM</small>";
}

// AI demonstration analysis
function runAIAnalysis() {

    const heart = parseInt(heartRate.textContent);
    const oxygenLevel = parseInt(oxygen.textContent);

    aiMessage.textContent = "Analysing demonstration readings...";

    analyzeBtn.disabled = true;
    analyzeBtn.textContent = "Analysing...";

    setTimeout(function () {

        if (heart > 85 || oxygenLevel < 95) {

            aiMessage.textContent =
                "A demonstration threshold has been crossed. " +
                "The system flags this reading for further review. " +
                "A real system would require validated models and clinical assessment.";

            alertMessage.textContent =
                "DEMO ALERT: Reading requires further review.";

            alertMessage.style.background = "#49252d";
            alertMessage.style.color = "#ff9a9a";

        } else {

            aiMessage.textContent =
                "The demonstration readings are within the prototype's " +
                "configured thresholds. Continue monitoring and compare " +
                "future readings with the patient's individual baseline.";

            alertMessage.textContent =
                "No demonstration threshold alerts at this time.";

            alertMessage.style.background = "#142d32";
            alertMessage.style.color = "#61dfc1";
        }

        analyzeBtn.disabled = false;
        analyzeBtn.textContent = "Run AI Analysis";

    }, 1200);
}

// Button interaction
analyzeBtn.addEventListener("click", runAIAnalysis);

// Simulated monitoring updates
function startMonitoring() {
    updateVitals();

    setInterval(updateVitals, 10000);
}

// Start dashboard
startMonitoring();

console.log("VITALWEAVE Dashboard Started Successfully!");

// POSTURE MONITORING DEMO

const postureButton = document.getElementById("postureAnalyzeBtn");

if (postureButton) {
    postureButton.addEventListener("click", function () {

        const posture = document.getElementById("postureSelect").value;
        const result = document.getElementById("postureResult");

        if (posture === "sitting") {
            result.textContent =
                "Sitting Position | Demo BP: 120/80 mmHg";
        } else {
            result.textContent =
                "Standing Position | Demo BP: 110/75 mmHg";
        }

    });
}

// MOVEMENT ASSESSMENT DEMO

const movementButton =
    document.getElementById("movementAnalyzeBtn");

if (movementButton) {
    movementButton.addEventListener("click", function () {

        const level =
            document.getElementById("movementSelect").value;

        const result =
            document.getElementById("movementResult");

        if (level === "low") {
            result.textContent =
                "Demo Assessment: Low tremor level selected.";
        } else if (level === "moderate") {
            result.textContent =
                "Demo Assessment: Moderate tremor level selected. Continue observation.";
        } else {
            result.textContent =
                "Demo Assessment: High tremor level selected. Further review may be useful.";
        }
    });
}
