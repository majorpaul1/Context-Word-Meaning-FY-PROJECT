async function startListening() {
  try {
    // Show listening indicator
    document.getElementById("sentence").innerText = "Listening...";

    const response = await fetch("/process", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({})
    });
    const data = await response.json();

    if (data.error) {
      document.getElementById("sentence").innerText = "Error: " + data.error;
      return;
    }

    // Save sentence and duration globally
    window.currentSentence = data.sentence;
    window.currentDuration = data.duration;

    // Show recognized sentence directly
    document.getElementById("sentence").innerText = data.sentence;

    // Populate dropdown with words
    const select = document.getElementById("wordSelect");
    select.innerHTML = "";
    data.words.forEach(word => {
      const option = document.createElement("option");
      option.value = word;
      option.textContent = word;
      select.appendChild(option);
    });
  } catch (err) {
    document.getElementById("sentence").innerText = "Error: " + err.message;
  }
}

async function getMeaning() {
  const selectedWord = document.getElementById("wordSelect").value;
  const sentence = window.currentSentence;
  const duration = window.currentDuration;

  try {
    const response = await fetch("/process", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ word: selectedWord, sentence: sentence, duration: duration })
    });
    const data = await response.json();

    // Build output text
    let output = `<h3>Meaning of '${data.word}' in context:</h3>`;
    output += `<p><strong>POS:</strong> ${data.pos_tag || "N/A"}</p>`;
    output += `<p><strong>Definition:</strong> ${data.definition}</p>`;
    if (data.examples && data.examples.length > 0) {
      output += `<p><strong>Examples:</strong> ${data.examples.join("; ")}</p>`;
    }
    output += `<p><strong>Duration:</strong> ${data.duration} seconds</p>`;

    document.getElementById("output").innerHTML = output;
  } catch (err) {
    document.getElementById("output").innerText = "Error: " + err.message;
  }
}
