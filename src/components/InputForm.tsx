import { useState, useEffect } from 'react';
import type { SupermarketMeta, SupermarketId, CalculationMode } from '../api/types';
import * as api from '../api/client';

interface InputFormProps {
    onEvaluate: (formData: FormData) => void;
    hasAcceptedSubstitutes: boolean;
    resolvedCoordinates?: { lat: number; lon: number } | null;
}

export interface FormData {
    shoppingList: string;
    street: string;
    houseNumber: string;
    postalCode: string;
    city: string;
    lat: string;
    lon: string;
    radiusKm: number;
    enabledSupermarkets: SupermarketId[];
    mode: CalculationMode;
}

export function InputForm({ onEvaluate, hasAcceptedSubstitutes, resolvedCoordinates }: InputFormProps) {
    const [supermarkets, setSupermarkets] = useState<SupermarketMeta[]>([]);
    const [formData, setFormData] = useState<FormData>({
        shoppingList: '500g Flour\n2 Milk\nEggs\n1kg Butter',
        street: '',
        houseNumber: '',
        postalCode: '',
        city: '',
        lat: '52.5200',
        lon: '13.4050',
        radiusKm: 5.0,
        enabledSupermarkets: [],
        mode: 'EXACT_ONLY',
    });

    useEffect(() => {
        api.getSupermarkets().then((response) => {
            setSupermarkets(response.supermarkets);
            // Enable all by default
            setFormData((prev) => ({
                ...prev,
                enabledSupermarkets: response.supermarkets
                    .filter((s) => s.is_default_enabled)
                    .map((s) => s.id),
            }));
        });
    }, []);

    // Auto-fill coordinates when address is geocoded
    useEffect(() => {
        if (resolvedCoordinates) {
            setFormData((prev) => ({
                ...prev,
                lat: resolvedCoordinates.lat.toFixed(6),
                lon: resolvedCoordinates.lon.toFixed(6),
            }));
        }
    }, [resolvedCoordinates]);

    const handleSubmit = (e: React.FormEvent) => {
        e.preventDefault();
        onEvaluate(formData);
    };

    const toggleSupermarket = (id: SupermarketId) => {
        setFormData((prev) => ({
            ...prev,
            enabledSupermarkets: prev.enabledSupermarkets.includes(id)
                ? prev.enabledSupermarkets.filter((s) => s !== id)
                : [...prev.enabledSupermarkets, id],
        }));
    };

    return (
        <form onSubmit={handleSubmit} className="input-form">
            <h2>Shopping List Evaluation</h2>

            <div className="form-group">
                <label htmlFor="shoppingList">Shopping List (one item per line)</label>
                <textarea
                    id="shoppingList"
                    value={formData.shoppingList}
                    onChange={(e) =>
                        setFormData({ ...formData, shoppingList: e.target.value })
                    }
                    rows={6}
                    required
                />
            </div>

            <div className="form-section">
                <h3>Location</h3>
                <div className="form-row">
                    <div className="form-group">
                        <label htmlFor="street">Street</label>
                        <input
                            id="street"
                            type="text"
                            value={formData.street}
                            onChange={(e) =>
                                setFormData({ ...formData, street: e.target.value })
                            }
                        />
                    </div>
                    <div className="form-group">
                        <label htmlFor="houseNumber">House Number</label>
                        <input
                            id="houseNumber"
                            type="text"
                            value={formData.houseNumber}
                            onChange={(e) =>
                                setFormData({ ...formData, houseNumber: e.target.value })
                            }
                        />
                    </div>
                </div>
                <div className="form-row">
                    <div className="form-group">
                        <label htmlFor="postalCode">Postal Code</label>
                        <input
                            id="postalCode"
                            type="text"
                            value={formData.postalCode}
                            onChange={(e) =>
                                setFormData({ ...formData, postalCode: e.target.value })
                            }
                        />
                    </div>
                    <div className="form-group">
                        <label htmlFor="city">City</label>
                        <input
                            id="city"
                            type="text"
                            value={formData.city}
                            onChange={(e) =>
                                setFormData({ ...formData, city: e.target.value })
                            }
                        />
                    </div>
                </div>

                <p className="form-hint">Or use coordinates:</p>
                <div className="form-row">
                    <div className="form-group">
                        <label htmlFor="lat">Latitude</label>
                        <input
                            id="lat"
                            type="text"
                            value={formData.lat}
                            onChange={(e) => setFormData({ ...formData, lat: e.target.value })}
                        />
                    </div>
                    <div className="form-group">
                        <label htmlFor="lon">Longitude</label>
                        <input
                            id="lon"
                            type="text"
                            value={formData.lon}
                            onChange={(e) => setFormData({ ...formData, lon: e.target.value })}
                        />
                    </div>
                </div>
            </div>

            <div className="form-group">
                <label htmlFor="radius">Radius (km)</label>
                <input
                    id="radius"
                    type="number"
                    step="0.1"
                    min="0.1"
                    value={formData.radiusKm}
                    onChange={(e) =>
                        setFormData({ ...formData, radiusKm: parseFloat(e.target.value) })
                    }
                    required
                />
            </div>

            <div className="form-group">
                <label>Enabled Supermarkets</label>
                <div className="checkbox-group">
                    {supermarkets.map((sm) => (
                        <label key={sm.id} className="checkbox-label">
                            <input
                                type="checkbox"
                                checked={formData.enabledSupermarkets.includes(sm.id)}
                                onChange={() => toggleSupermarket(sm.id)}
                            />
                            {sm.display_name}
                        </label>
                    ))}
                </div>
            </div>

            <div className="form-group">
                <label htmlFor="mode">Calculation Mode</label>
                <select
                    id="mode"
                    value={formData.mode}
                    onChange={(e) =>
                        setFormData({
                            ...formData,
                            mode: e.target.value as CalculationMode,
                        })
                    }
                    disabled={!hasAcceptedSubstitutes}
                >
                    <option value="EXACT_ONLY">Exact Only</option>
                    <option value="EXACT_PLUS_ACCEPTED_SUBSTITUTES">
                        Exact + Accepted Substitutes
                    </option>
                </select>
                {!hasAcceptedSubstitutes && (
                    <p className="form-hint">
                        Accept substitutes below to enable this mode
                    </p>
                )}
            </div>

            <button type="submit" className="btn-primary">
                Evaluate
            </button>
        </form>
    );
}
