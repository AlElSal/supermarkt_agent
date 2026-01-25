import type { StoreResult, AcceptedSubstitute } from '../api/types';

interface StoreCardProps {
    store: StoreResult;
    rank: number;
    onAcceptSubstitute: (substitute: AcceptedSubstitute) => void;
}

export function StoreCard({ store, rank, onAcceptSubstitute }: StoreCardProps) {
    return (
        <div className="store-card">
            <div className="store-header">
                <h3>
                    #{rank} - {store.store_name}
                </h3>
                <div className="store-meta">
                    <span className="supermarket-badge">{store.supermarket}</span>
                    <span>{store.distance_km} km</span>
                </div>
            </div>

            <div className="store-address">
                {store.address.street} {store.address.house_number},{' '}
                {store.address.postal_code} {store.address.city}
            </div>

            <div className="store-stats">
                <div className="stat">
                    <label>Coverage:</label>
                    <span>
                        {store.coverage.exact_count}
                        {store.coverage.substituted_count > 0 &&
                            ` + ${store.coverage.substituted_count}`}{' '}
                        / {store.coverage.total_count}
                    </span>
                </div>
                <div className="stat">
                    <label>Total Cost:</label>
                    <span>
                        €{store.costs.total_cost.toFixed(2)}
                    </span>
                </div>
            </div>

            {store.matches.length > 0 && (
                <div className="matches-section">
                    <h4>Matched Items</h4>
                    <table className="matches-table">
                        <thead>
                            <tr>
                                <th>Shopping Item</th>
                                <th>Match Type</th>
                                <th>Product</th>
                                <th>Quantity</th>
                                <th>Price</th>
                                <th>Price Type</th>
                            </tr>
                        </thead>
                        <tbody>
                            {store.matches.map((match, idx) => (
                                <tr key={idx}>
                                    <td>{match.shopping_list_item}</td>
                                    <td>
                                        <span className={`match-type ${match.match_type.toLowerCase()}`}>
                                            {match.match_type}
                                        </span>
                                    </td>
                                    <td>{match.product.product_name}</td>
                                    <td>
                                        {match.product.quantity} {match.product.unit}
                                    </td>
                                    <td>
                                        €{match.price_used.amount.toFixed(2)}
                                    </td>
                                    <td>{match.price_used.price_type}</td>
                                </tr>
                            ))}
                        </tbody>
                    </table>
                </div>
            )}

            {store.missing_items.length > 0 && (
                <div className="missing-section">
                    <h4>Missing Items</h4>
                    <ul className="missing-list">
                        {store.missing_items.map((item, idx) => (
                            <li key={idx}>{item}</li>
                        ))}
                    </ul>
                </div>
            )}

            {store.substitute_suggestions.length > 0 && (
                <div className="substitutes-section">
                    <h4>Substitute Suggestions</h4>
                    {store.substitute_suggestions.map((suggestion, idx) => (
                        <div key={idx} className="substitute-group">
                            <h5>For: {suggestion.shopping_list_item}</h5>
                            <div className="candidates">
                                {suggestion.candidates.map((candidate, cidx) => (
                                    <div key={cidx} className="candidate">
                                        <div className="candidate-info">
                                            <strong>{candidate.product_name}</strong>
                                            <span className="confidence">
                                                Confidence: {(candidate.confidence * 100).toFixed(0)}%
                                            </span>
                                            <p className="reason">{candidate.reason}</p>
                                        </div>
                                        <button
                                            className="btn-accept"
                                            onClick={() =>
                                                onAcceptSubstitute({
                                                    shopping_list_item: suggestion.shopping_list_item,
                                                    accepted_product_id: candidate.product_id,
                                                })
                                            }
                                        >
                                            Accept
                                        </button>
                                    </div>
                                ))}
                            </div>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
}
