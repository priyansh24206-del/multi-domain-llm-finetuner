import React, { useState } from 'react';
import DomainSelector from '../components/DomainSelector';
import InputForm from '../components/InputForm';
import ResponseDisplay from '../components/ResponseDisplay';
import HistoryPanel from '../components/HistoryPanel';
import Dashboard from '../components/Dashboard';
import { predict } from '../services/api';

export default function Home() {
  const [domain, setDomain] = useState('finance');
  const [response, setResponse] = useState(null);
  const [history, setHistory] = useState([]);

  const handleSubmit = async (prompt) => {
    const result = await predict({ prompt, domain });
    setResponse(result);
    setHistory((prev) => [...prev, { domain, prompt }]);
  };

  return (
    <div>
      <h1>Multi-Domain LLM</h1>
      <DomainSelector domain={domain} setDomain={setDomain} />
      <InputForm onSubmit={handleSubmit} />
      <ResponseDisplay response={response} />
      <Dashboard history={history} />
      <HistoryPanel history={history} />
    </div>
  );
}
