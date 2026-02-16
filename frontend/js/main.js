const BASE_URL = "http://127.0.0.1:5000";
let attendanceChart;

/* ================= THEME (OPTIONAL) ================= */
function toggleTheme() {
  document.body.classList.toggle("dark");
}

/* ================= CREATE MEETING ================= */
function createMeeting() {
  const titleEl = document.getElementById("title");
  const participantsEl = document.getElementById("participants");
  const transcriptEl = document.getElementById("transcript");
  const loader = document.getElementById("createLoader");
  const result = document.getElementById("result");

  loader.style.display = "block";
  result.innerText = "";

  const title = titleEl.value.trim();
  const participants = participantsEl.value
    .split(",")
    .map(p => p.trim())
    .filter(p => p.length > 0);
  const transcript = transcriptEl.value.trim();

  if (!title || !transcript) {
    result.innerText = "❌ Title and transcript are required";
    loader.style.display = "none";
    return;
  }

  fetch(`${BASE_URL}/meetings/create`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      title,
      participants,
      transcript
    })
  })
    .then(res => res.json())
    .then(data => {
      if (data.meeting_id) {
        result.innerText =
          `✅ Meeting Created Successfully\n\nMeeting ID:\n${data.meeting_id}`;

        // 🔥 Auto-fill Meeting ID for attendance & summary
        document.getElementById("meetingId").value = data.meeting_id;
      } else {
        result.innerText = "❌ Failed to create meeting";
      }
    })
    .catch(() => {
      result.innerText = "❌ Backend not reachable";
    })
    .finally(() => {
      loader.style.display = "none";
    });
}

/* ================= ATTENDANCE ================= */
function fetchAttendance() {
  const meetingId = document.getElementById("meetingId").value.trim();
  const loader = document.getElementById("attLoader");
  const output = document.getElementById("attendanceOutput");

  if (!meetingId) {
    output.innerText = "❌ Please enter a Meeting ID";
    return;
  }

  loader.style.display = "block";
  output.innerText = "";

  fetch(`${BASE_URL}/attendance/${meetingId}`)
    .then(res => res.json())
    .then(data => {
      let names = [];
      let turns = [];
      let text = "👥 ATTENDANCE REPORT\n";
      text += "-----------------------------\n";

      for (const person in data) {
        names.push(person);
        turns.push(data[person].speaking_turns);

        text += `\n${person}\n`;
        text += `• Present: ${data[person].present}\n`;
        text += `• Speaking Turns: ${data[person].speaking_turns}\n`;
        text += `• Engagement: ${data[person].engagement}\n`;
      }

      output.innerText = text;
      drawAttendanceChart(names, turns);
    })
    .catch(() => {
      output.innerText = "❌ Error fetching attendance";
    })
    .finally(() => {
      loader.style.display = "none";
    });
}

/* ================= ATTENDANCE CHART ================= */
function drawAttendanceChart(labels, data) {
  const ctx = document.getElementById("attendanceChart");

  if (attendanceChart) {
    attendanceChart.destroy();
  }

  attendanceChart = new Chart(ctx, {
    type: "bar",
    data: {
      labels: labels,
      datasets: [{
        label: "Speaking Turns",
        data: data
      }]
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      scales: {
        y: {
          beginAtZero: true
        }
      }
    }
  });
}

/* ================= SUMMARY + MOM ================= */
function generateOutput() {
  const meetingId = document.getElementById("meetingId").value.trim();
  const type = document.getElementById("type").value;
  const loader = document.getElementById("genLoader");
  const output = document.getElementById("output");

  if (!meetingId) {
    output.innerText = "❌ Please enter a Meeting ID";
    return;
  }

  loader.style.display = "block";
  output.innerText = "";

  fetch(`${BASE_URL}/summaries/generate`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      meeting_id: meetingId,
      type: type
    })
  })
    .then(res => res.json())
    .then(data => {
      let text = "";

      if (data.summary) {
        text += "📌 SUMMARY\n";
        text += "-----------------------------\n";
        text += data.summary + "\n\n";
      }

      if (data.mom) {
        text += "📝 MINUTES OF MEETING (MOM)\n";
        text += "-----------------------------\n";
        text += data.mom;
      }

      output.innerText = text || "❌ No output generated";
    })
    .catch(() => {
      output.innerText = "❌ Error generating output";
    })
    .finally(() => {
      loader.style.display = "none";
    });
}
