
// StudySense - Dashboard JavaScript

document.addEventListener("DOMContentLoaded", function () {

    // Get study form
    const studyForm = document.querySelector("form");

    // Form validation
    if (studyForm) {
        studyForm.addEventListener("submit", function (event) {

            const studyHours = Number(
                document.querySelector('[name="study_hours"]').value
            );

            const sleepHours = Number(
                document.querySelector('[name="sleep_hours"]').value
            );

            const weeklyDays = Number(
                document.querySelector('[name="weekly_study_days"]').value
            );

            if (
                studyHours < 0 || studyHours > 24 ||
                sleepHours < 0 || sleepHours > 24 ||
                weeklyDays < 0 || weeklyDays > 7
            ) {
                event.preventDefault();
                alert("Please enter valid study details.");
            }
        });
    }

    // Welcome message
    console.log("Welcome to StudySense!");

    // Dashboard chart function
    window.createStudyChart = function (
        studyHours,
        revisionFrequency,
        weeklyStudyDays
    ) {

        const chartElement = document.getElementById("studyChart");

        if (!chartElement || typeof Chart === "undefined") {
            return;
        }

        if (window.studyChartInstance) {
            window.studyChartInstance.destroy();
        }

        window.studyChartInstance = new Chart(
            chartElement,
            {
                type: "bar",

                data: {
                    labels: [
                        "Study Hours",
                        "Revision Frequency",
                        "Weekly Study Days"
                    ],

                    datasets: [{
                        label: "Study Activity",
                        data: [
                            studyHours,
                            revisionFrequency,
                            weeklyStudyDays
                        ],
                        backgroundColor: [
                            "#8B5CF6",
                            "#EC4899",
                            "#38BDF8"
                        ],
                        borderRadius: 8
                    }]
                },

                options: {
                    responsive: true,

                    plugins: {
                        legend: {
                            display: true
                        }
                    },

                    scales: {
                        y: {
                            beginAtZero: true
                        }
                    }
                }
            }
        );
    };

});
