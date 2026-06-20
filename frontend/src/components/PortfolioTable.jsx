export default function PortfolioTable({ logs }) {

    if (!logs) return null;

    return (

        <table className="portfolio-table">

            <thead>
                <tr>
                    <th>Symbol</th>
                    <th>Weight</th>
                    <th>ROE</th>
                    <th>PE Ratio</th>
                </tr>
            </thead>

            <tbody>

                {logs.map((item, index) => (

                    <tr key={index}>

                        <td>{item.symbol}</td>

                        <td>
                            {(item.weight * 100).toFixed(2)}%
                        </td>

                        <td>
                            {(item.roe * 100).toFixed(2)}%
                        </td>

                        <td>
                            {item.pe_ratio?.toFixed(2)}
                        </td>

                    </tr>

                ))}

            </tbody>

        </table>

    );
}