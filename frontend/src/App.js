import { useState, useEffect, useRef } from "react";
import "./App.css";

function App() {
  const [message, setMessage] = useState("");
  const [chatHistory, setChatHistory] = useState([]);
  const [loading, setLoading] = useState(false);
  const [status, setStatus] = useState("");

  const [formData, setFormData] = useState({
    hcp_name: "",
    date: "",
    time: "",
    interaction_type: "",
    product: "",
    notes: "",
    sentiment: "",
    follow_up: "",
  });

  const chatEndRef = useRef(null);

  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [chatHistory]);

  const sendMessage = async () => {
    if (!message) return;

    const userMsg = {
      type: "user",
      text: message,
      time: new Date().toLocaleTimeString(),
    };

    setChatHistory((prev) => [...prev, userMsg]);
    setMessage("");
    setLoading(true);

    try {
      const res = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ message }),
      });

      const data = await res.json();
      const structured = data?.structured_data || {};

      const now = new Date();

      setFormData((prev) => ({
        ...prev,
        ...structured,
        date: now.toISOString().split("T")[0], // YYYY-MM-DD
        time: now.toTimeString().slice(0, 5),  // HH:MM
      }));

      const botMsg = {
        type: "bot",
        text: "✔ Interaction logged successfully! Form auto-filled.",
        time: new Date().toLocaleTimeString(),
      };

      setChatHistory((prev) => [...prev, botMsg]);
      setStatus("✅ Interaction processed");
    } catch (err) {
      setChatHistory((prev) => [
        ...prev,
        {
          type: "bot",
          text: "❌ Failed to process request",
          time: new Date().toLocaleTimeString(),
        },
      ]);
      setStatus("❌ Backend error");
    }

    setLoading(false);
  };

  return (
    <div className="container">
      <h1>Log HCP Interaction</h1>

      <div className="layout">
        {/* LEFT FORM */}
        <div className="form-section">
          <h3>Interaction Details</h3>

          <label>HCP Name</label>
          <input value={formData.hcp_name} readOnly />

          {/* DATE + TIME ROW */}
          <div className="row">
            <div className="col">
              <label>Date</label>
              <input type="date" value={formData.date} readOnly />
            </div>

            <div className="col">
              <label>Time</label>
              <input type="time" value={formData.time} readOnly />
            </div>
          </div>

          <label>Interaction Type</label>
          <input value={formData.interaction_type} readOnly />

          <label>Product</label>
          <input value={formData.product} readOnly />

          <label>Notes</label>
          <textarea value={formData.notes} readOnly />

          <label>Sentiment</label>
          <input value={formData.sentiment} readOnly />

          <label>Follow Up</label>
          <input value={formData.follow_up} readOnly />

          <button className="save-btn">Save Interaction</button>

          {status && <div className="status">{status}</div>}
        </div>

        {/* RIGHT CHAT */}
        <div className="chat-section">
          <h3>AI Assistant</h3>

          <div className="ai-box">
            Example:
            <br />
            <b>
              Met Dr Sharma, discussed insulin, positive response
            </b>
          </div>

          <div className="chat-history">
            {chatHistory.map((msg, index) => (
              <div key={index} className={`chat-bubble ${msg.type}`}>
                <div>{msg.text}</div>
                <span className="time">{msg.time}</span>
              </div>
            ))}

            {loading && (
              <div className="chat-bubble bot typing">
                🤖 AI is thinking...
              </div>
            )}

            <div ref={chatEndRef} />
          </div>

          <div className="chat-input">
            <input
              value={message}
              onChange={(e) => setMessage(e.target.value)}
              placeholder="Describe interaction..."
            />
            <button onClick={sendMessage}>Log</button>
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;