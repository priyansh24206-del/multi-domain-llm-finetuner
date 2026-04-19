import React from 'react';

export default function ResponseDisplay({ response }) {
  if (!response) return <p>No response yet.</p>;
  return <pre>{response.response}</pre>;
}
