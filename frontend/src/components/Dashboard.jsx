import React from 'react';

export default function Dashboard({ history }) {
  return <p>Total requests: {history.length}</p>;
}
