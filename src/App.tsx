import { useState } from 'react';
import { InputForm, type FormData } from './components/InputForm';
import { ResultsView } from './components/ResultsView';
import type {
  EvaluateRequest,
  EvaluateResponse,
  AcceptedSubstitute,
} from './api/types';
import * as api from './api/client';

function App() {
  const [evaluationResult, setEvaluationResult] = useState<EvaluateResponse | null>(null);
  const [acceptedSubstitutes, setAcceptedSubstitutes] = useState<AcceptedSubstitute[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const handleEvaluate = async (formData: FormData) => {
    setLoading(true);
    setError(null);

    try {
      // Build location input - send EITHER address OR coordinates, not both
      const location: EvaluateRequest['location'] = {};

      if (formData.street && formData.postalCode && formData.city) {
        // User provided address - use address only
        location.address = {
          street: formData.street,
          ...(formData.houseNumber && { house_number: formData.houseNumber }),
          postal_code: formData.postalCode,
          city: formData.city,
          country: 'DE',
        };
        // Don't send coordinates when using address
      } else if (formData.lat && formData.lon) {
        // User provided coordinates - use coordinates only
        location.coordinates = {
          lat: parseFloat(formData.lat),
          lon: parseFloat(formData.lon),
        };
        // Don't send address when using coordinates
      } else {
        throw new Error('Please provide either address or coordinates');
      }

      // Build request
      const request: EvaluateRequest = {
        shopping_list: formData.shoppingList
          .split('\n')
          .map((line) => line.trim())
          .filter((line) => line.length > 0),
        location,
        radius_km: formData.radiusKm,
        enabled_supermarkets: formData.enabledSupermarkets,
        mode: formData.mode,
        accepted_substitutes:
          acceptedSubstitutes.length > 0 ? acceptedSubstitutes : undefined,
      };

      const response = await api.evaluate(request);
      setEvaluationResult(response);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'An error occurred');
    } finally {
      setLoading(false);
    }
  };

  const handleAcceptSubstitute = (substitute: AcceptedSubstitute) => {
    // Check if already accepted
    const exists = acceptedSubstitutes.some(
      (s) =>
        s.shopping_list_item === substitute.shopping_list_item &&
        s.accepted_product_id === substitute.accepted_product_id
    );

    if (!exists) {
      setAcceptedSubstitutes([...acceptedSubstitutes, substitute]);
      alert(
        `Substitute accepted! You can now switch to "Exact + Accepted Substitutes" mode and re-evaluate.`
      );
    }
  };

  return (
    <div className="app">
      <header className="app-header">
        <h1>Supermarkt Agent</h1>
        <p>Find the best supermarket for your shopping list</p>
      </header>

      <main className="app-main">
        <div className="container">
          <InputForm
            onEvaluate={handleEvaluate}
            hasAcceptedSubstitutes={acceptedSubstitutes.length > 0}
            resolvedCoordinates={evaluationResult?.request_echo?.resolved_location || null}
          />

          {loading && (
            <div className="loading">
              <p>Evaluating...</p>
            </div>
          )}

          {error && (
            <div className="error">
              <h3>Error</h3>
              <p>{error}</p>
            </div>
          )}

          {evaluationResult && !loading && (
            <ResultsView
              result={evaluationResult}
              onAcceptSubstitute={handleAcceptSubstitute}
            />
          )}

          {acceptedSubstitutes.length > 0 && (
            <div className="accepted-substitutes">
              <h3>Accepted Substitutes ({acceptedSubstitutes.length})</h3>
              <ul>
                {acceptedSubstitutes.map((sub, idx) => (
                  <li key={idx}>
                    {sub.shopping_list_item} → Product ID: {sub.accepted_product_id}
                  </li>
                ))}
              </ul>
            </div>
          )}
        </div>
      </main>
    </div>
  );
}

export default App;
