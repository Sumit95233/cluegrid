"use client";

import { useState } from "react";

export function ChatPanel() {
  const [message, setMessage] = useState("");
  return (
    <section className="flex h-full flex-col p-4">
      <h2 className="font-semibold">Detective Copilot</h2>
      <div className="flex-1" />
      <input
        className="rounded border px-3 py-2"
        value={message}
        onChange={(event) => setMessage(event.target.value)}
        placeholder="Ask about the case..."
      />
    </section>
  );
}
