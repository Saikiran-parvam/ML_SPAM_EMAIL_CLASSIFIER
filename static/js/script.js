function scrollToClassifier() {
    document.getElementById("classifier").scrollIntoView({
        behavior: "smooth"
    });
}

async function classifyEmail() {

    const emailText = document.getElementById("emailText").value;

    if(emailText.trim() === "") {
        alert("Please enter email content");
        return;
    }

    const response = await fetch("/classify", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            email_text: emailText
        })
    });

    const data = await response.json();

    document.getElementById("input-screen").classList.add("hidden");
    document.getElementById("output-screen").classList.remove("hidden");

    document.getElementById("emailOutput").innerText = emailText;

    const prediction = document.getElementById("prediction");
    const confidence = document.getElementById("confidence");
    const resultCard = document.getElementById("resultCard");

    confidence.innerText = data.confidence + "%";

    if(data.prediction === "spam") {

        prediction.innerText = "SPAM";
        prediction.style.color = "red";

        resultCard.style.background = "#fee2e2";

    } else {

        prediction.innerText = "NOT SPAM";
        prediction.style.color = "green";

        resultCard.style.background = "#dcfce7";
    }
}

function resetScreen() {

    document.getElementById("output-screen").classList.add("hidden");

    document.getElementById("input-screen").classList.remove("hidden");

    document.getElementById("emailText").value = "";
}
