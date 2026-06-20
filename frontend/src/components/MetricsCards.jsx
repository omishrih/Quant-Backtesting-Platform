export default function MetricsCards({ result }) {

    if (!result) return null;

    return (

        <div className="metrics-grid">

            <div className="metric-card">
                <h3>Return</h3>
                <p>{result.portfolio_return}%</p>
            </div>

            <div className="metric-card">
                <h3>CAGR</h3>
                <p>{result.cagr}%</p>
            </div>

            <div className="metric-card">
                <h3>Sharpe Ratio</h3>
                <p>{result.sharpe_ratio}</p>
            </div>

            <div className="metric-card">
                <h3>Max Drawdown</h3>
                <p>{result.max_drawdown}%</p>
            </div>
            <div className="metric-card">
                <h3>Rebalancing</h3>
                <p>
                    {result.rebalancing_frequency}
                </p>
            </div>

            <div className="metric-card">
                <h3>Final Capital</h3>
                <p>
                    ₹
                    {Number(
                        result.final_capital
                    ).toLocaleString(
                        "en-IN"
                    )}
                </p>
            </div>

            <div className="metric-card">
                <h3>Initial Capital</h3>
                <p>
                    ₹
                    {Number(
                        result.initial_capital
                    ).toLocaleString(
                        "en-IN"
                    )}
                </p>
            </div>

        </div>
    );
}