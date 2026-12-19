
import { useEffect, useState } from "react";
import {
  LineChart, Line, XAxis, YAxis, CartesianGrid,
  Tooltip, ResponsiveContainer, Legend,
  BarChart, Bar
} from "recharts";
import {
  TrendingUp, Activity, ShieldCheck, RefreshCw
} from "lucide-react";
import "./App.css";

const API = "http://127.0.0.1:8000";

function App() {
  const [comparison, setComparison] = useState(null);
  const [portfolio, setPortfolio] = useState(null);
  const [backtest, setBacktest] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  async function fetchData() {
    try {
      setLoading(true);
      setError("");

      const [comparisonRes, portfolioRes, backtestRes] =
        await Promise.all([
          fetch(`${API}/api/comparison`),
          fetch(`${API}/api/portfolio`),
          fetch(`${API}/api/backtest`)
        ]);

      if (!comparisonRes.ok || !portfolioRes.ok || !backtestRes.ok) {
        throw new Error("Unable to load dashboard data.");
      }

      const [comparisonData, portfolioData, backtestData] =
        await Promise.all([
          comparisonRes.json(),
          portfolioRes.json(),
          backtestRes.json()
        ]);

      setComparison(comparisonData);
      setPortfolio(portfolioData);
      setBacktest(backtestData);

    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    fetchData();
  }, []);

  if (loading) return <h2 className="status">Loading dashboard...</h2>;
  if (error) return <h2 className="status">{error}</h2>;

  return (
    <div className="dashboard">

      <header className="header">
        <div>
          <h1>Indian Market Analytics</h1>
          <p>Equity Performance & Backtesting Dashboard</p>
        </div>

        <button onClick={fetchData}>
          <RefreshCw size={16} /> Refresh
        </button>
      </header>

      <section className="section">
        <h2><TrendingUp size={20} /> Comparative Performance</h2>

        <div className="table-container">
          <table>
            <thead>
              <tr>
                <th>Metric</th>
                {Object.keys(comparison).map(name => (
                  <th key={name}>{name}</th>
                ))}
              </tr>
            </thead>

            <tbody>
              {Object.keys(comparison[Object.keys(comparison)[0]]).map(metric => (
                <tr key={metric}>
                  <td>{metric}</td>
                  {Object.keys(comparison).map(name => (
                    <td key={name}>
                      {Number(comparison[name][metric]).toFixed(4)}
                    </td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </section>

      <section className="section">
        <h2><Activity size={20} /> Portfolio Analysis</h2>
        <pre>{JSON.stringify(portfolio, null, 2)}</pre>
      </section>

      <section className="section">
        <h2><ShieldCheck size={20} /> Backtesting Performance</h2>

        <div className="table-container">
          <table>
            <thead>
              <tr>
                <th>Metric</th>
                {Object.keys(backtest.report).map(name => (
                  <th key={name}>{name}</th>
                ))}
              </tr>
            </thead>

            <tbody>
              {Object.keys(backtest.report).length > 0 &&
                Object.keys(
                  backtest.report[Object.keys(backtest.report)[0]]
                ).map(metric => (
                  <tr key={metric}>
                    <td>{metric}</td>
                    {Object.keys(backtest.report).map(name => (
                      <td key={name}>
                        {Number(backtest.report[name][metric]).toFixed(4)}
                      </td>
                    ))}
                  </tr>
                ))}
            </tbody>
          </table>
        </div>

        <h3>Strategy vs Buy and Hold</h3>

        <ResponsiveContainer width="100%" height={350}>
          <LineChart data={backtest.details}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="Date" minTickGap={40} />
            <YAxis />
            <Tooltip />
            <Legend />
            <Line
              type="monotone"
              dataKey="Strategy"
              stroke="#2563eb"
              dot={false}
            />
            <Line
              type="monotone"
              dataKey="Buy_Hold"
              stroke="#16a34a"
              dot={false}
            />
          </LineChart>
        </ResponsiveContainer>
      </section>

    </div>
  );
}

export default App;

