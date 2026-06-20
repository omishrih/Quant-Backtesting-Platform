import { useState } from "react";

export default function BacktestForm({ onRun }) {

    const [form, setForm] = useState({
        start_date: "2021-01-01",
        end_date: "2025-01-01",
        portfolio_size: 20,
        market_cap_min: 1000000000,
        roce_min: 5,
        position_sizing: "market_cap",
        rebalancing_frequency: "yearly",
        initial_capital: 100000
    });

    const handleChange = (e) => {
        setForm({
            ...form,
            [e.target.name]: e.target.value
        });
    };

    const handleSubmit = (e) => {
        e.preventDefault();
        onRun(form);
    };

    return (
        <form
            onSubmit={handleSubmit}
            className="strategy-panel"
        >
            <h2>Strategy Inputs</h2>

            <label>Start Date</label>
            <input
                type="date"
                name="start_date"
                value={form.start_date}
                onChange={handleChange}
            />

            <label>End Date</label>
            <input
                type="date"
                name="end_date"
                value={form.end_date}
                onChange={handleChange}
            />

            <label>Portfolio Size</label>
            <select
                name="portfolio_size"
                value={form.portfolio_size}
                onChange={handleChange}
            >
                <option value="10">10</option>
                <option value="20">20</option>
                <option value="30">30</option>
            </select>

            <label>Market Cap Min</label>
            <input
                type="number"
                name="market_cap_min"
                value={form.market_cap_min}
                onChange={handleChange}
            />

            <label>ROCE Min</label>
            <input
                type="number"
                name="roce_min"
                value={form.roce_min}
                onChange={handleChange}
            />

            <label>Position Sizing</label>
            <select
                name="position_sizing"
                value={form.position_sizing}
                onChange={handleChange}
            >
                <option value="equal">
                    Equal Weight
                </option>

                <option value="market_cap">
                    Market Cap
                </option>

                <option value="roe">
                    ROE Weight
                </option>
            </select>
            <label>Rebalancing Frequency</label>

            <select
                name="rebalancing_frequency"
                value={form.rebalancing_frequency}
                onChange={handleChange}
            >
                <option value="monthly">
                    Monthly
                </option>

                <option value="quarterly">
                    Quarterly
                </option>

                <option value="yearly">
                    Yearly
                </option>
            </select>

            <label>Initial Capital</label>
            <input
                type="number"
                name="initial_capital"
                value={form.initial_capital}
                onChange={handleChange}
            />

            <button type="submit">
                Run Backtest
            </button>
        </form>
    );
}