import {
    LineChart,
    Line,
    XAxis,
    YAxis,
    CartesianGrid,
    Tooltip,
    ResponsiveContainer
} from "recharts";

export default function PerformanceChart({
    result
}) {

    if (!result) return null;

    const data = [
        {
            name: "Initial",
            value: result.initial_capital
        },
        {
            name: "Final",
            value: result.final_capital
        }
    ];

    return (

        <div
            style={{
                background: "#1e293b",
                padding: "20px",
                borderRadius: "16px",
                marginTop: "20px"
            }}
        >

            <h2>
                Portfolio Growth
            </h2>

            <ResponsiveContainer
                width="100%"
                height={300}
            >

                <LineChart
                    data={data}
                >

                    <CartesianGrid
                        strokeDasharray="3 3"
                    />

                    <XAxis
                        dataKey="name"
                    />

                    <YAxis />

                    <Tooltip />

                    <Line
                        type="monotone"
                        dataKey="value"
                    />

                </LineChart>

            </ResponsiveContainer>

        </div>

    );
}