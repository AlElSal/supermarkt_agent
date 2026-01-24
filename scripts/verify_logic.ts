
import { parseShoppingList } from '../src/logic/listParser';
import { getSupermarketData } from '../src/logic/supermarketData';
import { compareSupermarkets } from '../src/logic/comparisonEngine';

async function runVerification() {
    console.log("Starting Logic Verification...");

    // 1. Test Parser
    const inputList = `
    2 Milk
    1 Eggs
    500g Flour
    Butter
  `;
    const parsed = parseShoppingList(inputList);
    console.log("Parsed List:", parsed);

    if (parsed.length !== 4) {
        console.error("FAILED: Expected 4 items, got " + parsed.length);
        process.exit(1);
    }
    if (parsed[0].name !== 'Milk' || parsed[0].quantity !== 2) {
        console.error("FAILED: First item parsing incorrect");
        process.exit(1);
    }

    // 2. Test Data Retrieval
    const lat = 52.5200;
    const lng = 13.4050;
    const radius = 10;
    const branches = getSupermarketData(lat, lng, radius);
    console.log(`Found ${branches.length} branches within ${radius}km`);

    if (branches.length === 0) {
        console.error("FAILED: No branches found (mock data might be empty?)");
        process.exit(1);
    }

    // 3. Test Comparison
    const results = compareSupermarkets(parsed, branches);
    console.log("Top Result:", JSON.stringify(results[0], null, 2));

    if (results[0].coverage <= 0) {
        console.error("FAILED: Top result has 0 coverage, expected matches");
        process.exit(1);
    }

    console.log("SUCCESS: Logic verification passed!");
}

runVerification();
