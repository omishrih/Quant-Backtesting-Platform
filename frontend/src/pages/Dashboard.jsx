import { useState, useEffect } from "react";

import api from "../services/api";

import BacktestForm from "../components/BacktestForm";
import MetricsCards from "../components/MetricsCards";
import PerformanceChart from "../components/PerformanceChart";
import PortfolioTable from "../components/PortfolioTable";

export default function Dashboard() {

    const [result, setResult] = useState(null);

    const runBacktest = async (payload) => {

        try {

            const response = await api.post(
                "/backtest/run/",
                payload
            );

            setResult(
                response.data
            );

        } catch (error) {

            console.error(
                "Backtest Error:",
                error
            );
        }
    };

    useEffect(() => {

        runBacktest({

            start_date: "2021-01-01",

            end_date: "2025-01-01",

            portfolio_size: 20,

            market_cap_min: 1000000000,

            roce_min: 5,

            position_sizing: "market_cap",

            initial_capital: 100000

        });

    }, []);

    return (

        <div className="dashboard">

            <h1>
                Quant Backtesting Platform
            </h1>

            <div className="content">

                <BacktestForm
                    onRun={runBacktest}
                />

                <div className="results">

                    <MetricsCards
                        result={result}
                    />

                    <PerformanceChart
                        result={result}
                    />

                    <PortfolioTable
                        logs={
                            result?.portfolio_logs
                        }
                    />

                </div>

            </div>

        </div>

    );
}