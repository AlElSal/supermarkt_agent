import { useState, useMemo } from 'react';
import { Search, MapPin, List, Settings, Check, X, ArrowRight, ShoppingCart } from 'lucide-react';
import { motion, AnimatePresence } from 'framer-motion';
import { parseShoppingList } from './logic/listParser';
import { getSupermarketData, SUPPORTED_CHAINS } from './logic/supermarketData';
import { compareSupermarkets } from './logic/comparisonEngine';

export default function App() {
  const [shoppingText, setShoppingText] = useState("1 Milk\n2 Bread\n500g Apples\n1 Butter");
  const [location, setLocation] = useState("Berlin, Mitte");
  const [radius, setRadius] = useState(5);
  const [selectedChains, setSelectedChains] = useState<string[]>(SUPPORTED_CHAINS);
  const [isCalculated, setIsCalculated] = useState(false);

  const parsedList = useMemo(() => parseShoppingList(shoppingText), [shoppingText]);

  const results = useMemo(() => {
    if (!isCalculated) return [];
    // Mock lat/lng based on location for demo
    const mockLat = 52.5200;
    const mockLng = 13.4050;
    const branches = getSupermarketData(mockLat, mockLng, radius);
    return compareSupermarkets(parsedList, branches.filter(b => selectedChains.includes(b.chain)));
  }, [isCalculated, parsedList, radius, selectedChains]);

  const handleCalculate = () => {
    setIsCalculated(true);
  };

  return (
    <div className="max-w-5xl mx-auto px-4 py-12">
      <header className="text-center mb-16">
        <motion.div
          initial={{ opacity: 0, y: -20 }}
          animate={{ opacity: 1, y: 0 }}
          className="inline-block p-3 glass mb-4"
        >
          <ShoppingCart className="w-8 h-8 text-primary" />
        </motion.div>
        <motion.h1
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          className="text-5xl font-bold mb-4 title-gradient"
        >
          Supermarkt Agent
        </motion.h1>
        <p className="text-text-muted text-lg max-w-xl mx-auto">
          Find the best single store for your shopping list. Optimize for coverage and cost in seconds.
        </p>
      </header>

      <div className="grid grid-cols-1 lg:grid-cols-12 gap-8">
        {/* Input Panel */}
        <motion.div
          layout
          className="lg:col-span-5 space-y-6"
        >
          <div className="glass p-8 space-y-6">
            <div>
              <label className="flex items-center gap-2 text-sm font-semibold mb-3 text-text-muted uppercase tracking-wider">
                <List className="w-4 h-4" /> Shopping List
              </label>
              <textarea
                className="input-field min-h-[200px] text-lg resize-none"
                placeholder="e.g. 1 Milk&#10;500g Flour&#10;Butter"
                value={shoppingText}
                onChange={(e) => setShoppingText(e.target.value)}
              />
            </div>

            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <div>
                <label className="flex items-center gap-2 text-sm font-semibold mb-3 text-text-muted uppercase tracking-wider">
                  <MapPin className="w-4 h-4" /> Location
                </label>
                <input
                  type="text"
                  className="input-field"
                  value={location}
                  onChange={(e) => setLocation(e.target.value)}
                />
              </div>
              <div>
                <label className="flex items-center gap-2 text-sm font-semibold mb-3 text-text-muted uppercase tracking-wider">
                  <Settings className="w-4 h-4" /> Radius ({radius}km)
                </label>
                <input
                  type="range"
                  min="1"
                  max="20"
                  className="w-full accent-primary"
                  value={radius}
                  onChange={(e) => setRadius(parseInt(e.target.value))}
                />
              </div>
            </div>

            <div>
              <label className="block text-sm font-semibold mb-3 text-text-muted uppercase tracking-wider">
                Select Supermarkets
              </label>
              <div className="flex flex-wrap gap-2">
                {SUPPORTED_CHAINS.map(chain => (
                  <button
                    key={chain}
                    onClick={() => {
                      setSelectedChains(prev =>
                        prev.includes(chain) ? prev.filter(c => c !== chain) : [...prev, chain]
                      )
                    }}
                    className={`px-3 py-1.5 rounded-full text-sm font-medium transition-all ${selectedChains.includes(chain)
                      ? 'bg-primary text-white border-primary'
                      : 'bg-transparent border border-border text-text-muted hover:border-text-muted'
                      }`}
                  >
                    {chain}
                  </button>
                ))}
              </div>
            </div>

            <button
              onClick={handleCalculate}
              className="btn-primary w-full flex items-center justify-center gap-2 group"
            >
              Analyze Markets <ArrowRight className="w-5 h-5 group-hover:translate-x-1 transition-transform" />
            </button>
          </div>
        </motion.div>

        {/* Results Panel */}
        <motion.div
          layout
          className="lg:col-span-7"
        >
          {!isCalculated ? (
            <div className="h-full flex flex-col items-center justify-center glass p-12 text-center text-text-muted border-dashed">
              <div className="p-4 rounded-full bg-slate-800/50 mb-4">
                <Search className="w-12 h-12 opacity-20" />
              </div>
              <h3 className="text-xl font-medium mb-2">Ready to Search</h3>
              <p>Enter your shopping list and press Analyze to find the best deals.</p>
            </div>
          ) : (
            <div className="space-y-6">
              <h2 className="text-2xl font-bold flex items-center gap-2">
                Recommendations <span className="text-sm font-normal text-text-muted bg-slate-800 px-2 py-1 rounded-md">{results.length} stores found</span>
              </h2>

              <AnimatePresence mode="popLayout">
                {results.map((res, index) => (
                  <motion.div
                    key={res.branch.id}
                    initial={{ opacity: 0, x: 20 }}
                    animate={{ opacity: 1, x: 0 }}
                    transition={{ delay: index * 0.1 }}
                    className={`glass p-6 relative overflow-hidden ${index === 0 ? 'border-primary ring-1 ring-primary/30' : ''}`}
                  >
                    {index === 0 && (
                      <div className="absolute top-0 right-0 bg-primary text-white text-[10px] font-bold px-3 py-1 rounded-bl-xl uppercase tracking-tighter">
                        Best Choice
                      </div>
                    )}

                    <div className="flex flex-col md:flex-row md:items-center justify-between gap-4 mb-6">
                      <div>
                        <div className="flex items-center gap-2 mb-1">
                          <h3 className="text-xl font-bold">{res.branch.chain}</h3>
                          <span className="text-xs text-text-muted flex items-center gap-1">
                            <MapPin className="w-3 h-3" /> {res.branch.distance?.toFixed(1)}km
                          </span>
                        </div>
                        <p className="text-sm text-text-muted">{res.branch.address}</p>
                      </div>
                      <div className="text-right">
                        <div className="text-2xl font-bold text-accent">€{res.totalCost.toFixed(2)}</div>
                        <div className="text-xs text-text-muted">Total Cost</div>
                      </div>
                    </div>

                    <div className="grid grid-cols-2 gap-4 mb-6">
                      <div className="bg-slate-800/50 rounded-xl p-3 border border-border/50">
                        <div className="text-xs text-text-muted uppercase mb-1">Coverage</div>
                        <div className="text-lg font-bold">{(res.coverage * 100).toFixed(0)}%</div>
                        <div className="w-full bg-slate-700 h-1 rounded-full mt-2 overflow-hidden">
                          <div className="bg-primary h-full" style={{ width: `${res.coverage * 100}%` }} />
                        </div>
                      </div>
                      <div className="bg-slate-800/50 rounded-xl p-3 border border-border/50">
                        <div className="text-xs text-text-muted uppercase mb-1">Items</div>
                        <div className="text-lg font-bold">{res.matchedItems.length} / {parsedList.length}</div>
                      </div>
                    </div>

                    <div className="space-y-3">
                      <div className="text-sm font-semibold flex items-center gap-2">
                        <Check className="w-4 h-4 text-accent" /> Available Items
                      </div>
                      <div className="flex flex-col gap-2">
                        {res.matchedItems.map((m, i) => (
                          <div key={i} className="text-xs bg-slate-800/50 p-2 rounded-lg border border-border flex justify-between items-center group hover:bg-slate-800 transition-colors">
                            <div>
                              <div className="font-medium text-text-main">{m.product.name}</div>
                              <div className="text-text-muted">
                                {m.product.unit === 'kg' || m.product.unit === 'L'
                                  ? `Base Price: €${m.product.price.toFixed(2)} / ${m.product.unit}`
                                  : `Package: ${m.product.unit}`
                                }
                              </div>
                            </div>
                            <div className="text-right">
                              <span className="text-accent font-bold">€{m.product.price.toFixed(2)}</span>
                              <div className="text-[10px] text-text-muted">
                                Matched: {m.shoppingItem.originalText}
                              </div>
                            </div>
                          </div>
                        ))}
                      </div>

                      {res.missingItems.length > 0 && (
                        <>
                          <div className="text-sm font-semibold flex items-center gap-2 mt-4">
                            <X className="w-4 h-4 text-secondary" /> Missing Items
                          </div>
                          <div className="flex flex-wrap gap-2">
                            {res.missingItems.map((m, i) => (
                              <div key={i} className="text-xs bg-slate-800/30 text-text-muted px-2 py-1.5 rounded-lg border border-dashed border-border">
                                {m.originalText}
                              </div>
                            ))}
                          </div>
                        </>
                      )}
                    </div>
                  </motion.div>
                ))}
              </AnimatePresence>
            </div>
          )}
        </motion.div>
      </div>

      <footer className="mt-20 pt-8 border-t border-border text-center text-text-muted text-sm">
        <p>&copy; 2026 Supermarkt Agent. Daily prices and coverage estimations.</p>
      </footer>
    </div>
  );
}
