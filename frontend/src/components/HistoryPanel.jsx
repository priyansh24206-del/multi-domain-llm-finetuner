import React from 'react';

export default function HistoryPanel({ history }) {
  return (
    <ul>
      {history.map((item, idx) => (
        <li key={idx}>{item.domain}: {item.prompt.slice(0, 40)}</li>
      ))}
    </ul>
  );
}
