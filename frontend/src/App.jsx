import './App.css'

function App() {
  return (
    <main className="app">
      <header className="header">
        <h1>CodePulse</h1>
        <p>Codeforces weak-tag dashboard, capped SM-2 upsolve queue, and mistake log.</p>
      </header>

      <section className="grid">
        <article className="card">
          <h2>Weak-Tag Analytics</h2>
          <p>Identify algorithmic tags with low acceptance rates across your submissions.</p>
        </article>
        <article className="card">
          <h2>SM-2 Upsolve Queue</h2>
          <p>Review struggled problems on a capped spaced-repetition schedule.</p>
        </article>
        <article className="card">
          <h2>Mistake Log</h2>
          <p>Record root causes and takeaways for every wrong submission.</p>
        </article>
      </section>
    </main>
  )
}

export default App
