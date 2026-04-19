import React, { useState } from 'react';

export default function InputForm({ onSubmit }) {
  const [prompt, setPrompt] = useState('');

  return (
    <form onSubmit={(e) => { e.preventDefault(); onSubmit(prompt); }}>
      <textarea value={prompt} onChange={(e) => setPrompt(e.target.value)} rows={6} />
      <button type="submit">Predict</button>
    </form>
  );
}
