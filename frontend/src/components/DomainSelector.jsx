import React from 'react';

const domains = ['finance', 'healthcare', 'legal', 'ecommerce', 'code'];

export default function DomainSelector({ domain, setDomain }) {
  return (
    <select value={domain} onChange={(e) => setDomain(e.target.value)}>
      {domains.map((d) => (
        <option key={d} value={d}>{d}</option>
      ))}
    </select>
  );
}
