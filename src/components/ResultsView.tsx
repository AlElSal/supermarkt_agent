import type { EvaluateResponse, AcceptedSubstitute } from '../api/types';
import { StoreCard } from './StoreCard';

interface ResultsViewProps {
    result: EvaluateResponse;
    onAcceptSubstitute: (substitute: AcceptedSubstitute) => void;
}

export function ResultsView({ result, onAcceptSubstitute }: ResultsViewProps) {
    return (
        <div className="results-view">
            <h2>Evaluation Results</h2>

            <div className="ranking-table-container">
                <h3>Store Rankings</h3>
                <table className="ranking-table">
                    <thead>
                        <tr>
                            <th>Rank</th>
                            <th>Supermarket</th>
                            <th>Store Name</th>
                            <th>Distance (km)</th>
                            <th>Coverage</th>
                            <th>Total Cost</th>
                        </tr>
                    </thead>
                    <tbody>
                        {result.rankings.by_coverage_then_cost.map((rank, idx) => {
                            const store = result.stores.find((s) => s.store_id === rank.store_id);
                            if (!store) return null;

                            return (
                                <tr key={rank.store_id}>
                                    <td>{idx + 1}</td>
                                    <td>{rank.supermarket}</td>
                                    <td>{store.store_name}</td>
                                    <td>{store.distance_km.toFixed(1)}</td>
                                    <td>
                                        {store.coverage.exact_count}
                                        {store.coverage.substituted_count > 0 &&
                                            ` + ${store.coverage.substituted_count}`}{' '}
                                        / {store.coverage.total_count}
                                    </td>
                                    <td>€{rank.total_cost.toFixed(2)}</td>
                                </tr>
                            );
                        })}
                    </tbody>
                </table>
            </div>

            <div className="stores-detail">
                <h3>Store Details</h3>
                {result.rankings.by_coverage_then_cost.map((rank, idx) => {
                    const store = result.stores.find((s) => s.store_id === rank.store_id);
                    if (!store) return null;

                    return (
                        <StoreCard
                            key={store.store_id}
                            store={store}
                            rank={idx + 1}
                            onAcceptSubstitute={onAcceptSubstitute}
                        />
                    );
                })}
            </div>
        </div>
    );
}
