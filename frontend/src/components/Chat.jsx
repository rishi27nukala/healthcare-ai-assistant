import { useState } from "react";

export default function Chat() {
  const [messages, setMessages] = useState([]);
  const [input, setInput] = useState("");

  const sendMessage = async () => {
    const res = await fetch("http://localhost:8000/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: input }),
    });

    const data = await res.json();
    setMessages([...messages, { user: input }, { bot: data.response }]);
    setInput("");
  };

  return (
    <div className="p-6 max-w-xl mx-auto">
      <h1 className="text-2xl font-bold mb-4">Healthcare AI Assistant</h1>
      <div className="border p-4 h-80 overflow-y-scroll mb-4">
        {messages.map((m, i) => (
          <p key={i} className="mb-2">
            <strong>{m.user ? "You:" : "AI:"}</strong> {m.user || m.bot}
          </p>
        ))}
      </div>
      <input
        className="border p-2 w-full mb-2"
        value={input}
        onChange={(e) => setInput(e.target.value)}
        placeholder="Ask a health question..."
      />
      <button onClick={sendMessage} className="bg-blue-600 text-white px-4 py-2">
        Send
      </button>
    </div>
  );
}
