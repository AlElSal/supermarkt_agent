# API Contract (OpenAPI as Source of Truth)

## Contract Principle

The OpenAPI specification is the **single source of truth** for:
- frontend-backend integration,
- request/response formats,
- and all evaluation output fields.

Backend implementation must follow this contract exactly.  
Frontend must call only these endpoints and rely on these schemas.

---

## Endpoints (Minimal Set)

1) `GET /supermarkets`  
Returns the supported supermarket chains and whether they are enabled by default.

2) `POST /evaluate`  
Main endpoint. Evaluates shopping list vs. daily offers within radius and returns rankings + store details.

---

## OpenAPI Specification (YAML)

```yaml
openapi: 3.0.3
info:
  title: Grocery Decision Agent API
  version: 0.1.0
  description: >
    API to evaluate daily supermarket offers against a personal shopping list
    within a configurable radius around a user-defined location.
servers:
  - url: http://localhost:8000

paths:
  /supermarkets:
    get:
      summary: List supported supermarket chains
      operationId: listSupermarkets
      responses:
        "200":
          description: Supported supermarkets
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/SupermarketListResponse"

  /evaluate:
    post:
      summary: Evaluate best single-store option for a shopping list
      operationId: evaluateShoppingList
      requestBody:
        required: true
        content:
          application/json:
            schema:
              $ref: "#/components/schemas/EvaluateRequest"
      responses:
        "200":
          description: Evaluation result (ranked supermarkets + details)
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/EvaluateResponse"
        "400":
          description: Invalid input (e.g., missing location or invalid radius)
          content:
            application/json:
              schema:
                $ref: "#/components/schemas/ErrorResponse"

components:
  schemas:
    # --------------------
    # Requests
    # --------------------
    EvaluateRequest:
      type: object
      required:
        - shopping_list
        - radius_km
        - enabled_supermarkets
      properties:
        shopping_list:
          type: array
          description: User shopping list items (free text)
          items:
            type: string
          example: ["bananas", "cheddar cheese", "coffee beans"]
        location:
          $ref: "#/components/schemas/LocationInput"
        radius_km:
          type: number
          minimum: 0.1
          description: Radius in kilometers for store filtering
          example: 3
        enabled_supermarkets:
          type: array
          description: List of supermarkets included in the comparison
          items:
            $ref: "#/components/schemas/SupermarketId"
          example: ["ALDI_NORD", "LIDL", "EDEKA"]
        mode:
          $ref: "#/components/schemas/CalculationMode"
        accepted_substitutes:
          type: array
          description: >
            Optional list of user-accepted substitutes. Only applied when mode is EXACT_PLUS_ACCEPTED_SUBSTITUTES.
          items:
            $ref: "#/components/schemas/AcceptedSubstitute"

    LocationInput:
      type: object
      description: Location can be provided as a full postal address or as coordinates.
      oneOf:
        - $ref: "#/components/schemas/PostalAddress"
        - $ref: "#/components/schemas/Coordinates"

    PostalAddress:
      type: object
      required: [street, house_number, postal_code, city]
      properties:
        street:
          type: string
          example: "Alexanderplatz"
        house_number:
          type: string
          example: "1"
        postal_code:
          type: string
          example: "10178"
        city:
          type: string
          example: "Berlin"
        country:
          type: string
          default: "DE"
          example: "DE"

    Coordinates:
      type: object
      required: [lat, lon]
      properties:
        lat:
          type: number
          example: 52.5219
        lon:
          type: number
          example: 13.4132

    CalculationMode:
      type: string
      description: Calculation mode for ranking and totals.
      enum:
        - EXACT_ONLY
        - EXACT_PLUS_ACCEPTED_SUBSTITUTES
      default: EXACT_ONLY

    AcceptedSubstitute:
      type: object
      required: [shopping_list_item, accepted_product_id]
      properties:
        shopping_list_item:
          type: string
          description: The original item from the shopping list
          example: "bananas"
        accepted_product_id:
          type: string
          description: Provider-specific product identifier for the accepted substitute
          example: "LIDL:123456"

    # --------------------
    # Responses
    # --------------------
    SupermarketListResponse:
      type: object
      required: [supermarkets]
      properties:
        supermarkets:
          type: array
          items:
            $ref: "#/components/schemas/SupermarketMeta"

    SupermarketMeta:
      type: object
      required: [id, display_name, is_default_enabled]
      properties:
        id:
          $ref: "#/components/schemas/SupermarketId"
        display_name:
          type: string
          example: "Lidl"
        is_default_enabled:
          type: boolean
          example: true

    EvaluateResponse:
      type: object
      required:
        - request_echo
        - rankings
        - stores
      properties:
        request_echo:
          $ref: "#/components/schemas/EvaluateRequestEcho"
        rankings:
          $ref: "#/components/schemas/RankingResult"
        stores:
          type: array
          description: Detailed results per store branch inside radius
          items:
            $ref: "#/components/schemas/StoreResult"

    EvaluateRequestEcho:
      type: object
      required: [radius_km, enabled_supermarkets, mode]
      properties:
        radius_km:
          type: number
        enabled_supermarkets:
          type: array
          items:
            $ref: "#/components/schemas/SupermarketId"
        mode:
          $ref: "#/components/schemas/CalculationMode"
        resolved_location:
          $ref: "#/components/schemas/Coordinates"

    RankingResult:
      type: object
      required: [by_coverage_then_cost]
      properties:
        by_coverage_then_cost:
          type: array
          items:
            $ref: "#/components/schemas/RankedStoreRef"

    RankedStoreRef:
      type: object
      required: [store_id, supermarket, coverage_count, total_cost]
      properties:
        store_id:
          type: string
          example: "EDEKA:branch_987"
        supermarket:
          $ref: "#/components/schemas/SupermarketId"
        coverage_count:
          type: integer
          example: 7
        total_cost:
          type: number
          example: 23.45
        currency:
          type: string
          default: "EUR"
          example: "EUR"

    StoreResult:
      type: object
      required:
        - store_id
        - supermarket
        - store_name
        - address
        - distance_km
        - coverage
        - costs
        - matches
        - missing_items
        - substitute_suggestions
      properties:
        store_id:
          type: string
          example: "LIDL:branch_123"
        supermarket:
          $ref: "#/components/schemas/SupermarketId"
        store_name:
          type: string
          example: "Lidl Berlin Mitte"
        address:
          $ref: "#/components/schemas/StoreAddress"
        distance_km:
          type: number
          example: 1.7

        coverage:
          $ref: "#/components/schemas/CoverageInfo"
        costs:
          $ref: "#/components/schemas/CostInfo"

        matches:
          type: array
          description: Matched shopping list items (exact or substituted, depending on mode/user acceptance)
          items:
            $ref: "#/components/schemas/MatchedItem"

        missing_items:
          type: array
          items:
            type: string
          example: ["cream cheese"]

        substitute_suggestions:
          type: array
          description: Suggestions for missing items (non-scoring until accepted by the user)
          items:
            $ref: "#/components/schemas/SubstituteSuggestion"

    StoreAddress:
      type: object
      required: [street, house_number, postal_code, city, country]
      properties:
        street:
          type: string
        house_number:
          type: string
        postal_code:
          type: string
        city:
          type: string
        country:
          type: string
          example: "DE"

    CoverageInfo:
      type: object
      required: [exact_count, substituted_count, total_count]
      properties:
        exact_count:
          type: integer
          example: 5
        substituted_count:
          type: integer
          example: 1
        total_count:
          type: integer
          example: 6

    CostInfo:
      type: object
      required: [total_cost]
      properties:
        total_cost:
          type: number
          example: 23.45
        currency:
          type: string
          default: "EUR"
          example: "EUR"
        note:
          type: string
          description: Optional explanation (e.g., base price used where available)
          example: "Base prices (€/kg, €/L) used when provided; otherwise package prices."

    MatchedItem:
      type: object
      required:
        - shopping_list_item
        - match_type
        - product
        - price_used
      properties:
        shopping_list_item:
          type: string
          example: "bananas"
        match_type:
          type: string
          enum: [EXACT, SUBSTITUTED]
          example: "EXACT"
        product:
          $ref: "#/components/schemas/ProductMatch"
        price_used:
          $ref: "#/components/schemas/PriceUsed"

    ProductMatch:
      type: object
      required: [product_id, product_name, quantity, unit]
      properties:
        product_id:
          type: string
          description: Provider-specific product identifier
          example: "LIDL:123456"
        product_name:
          type: string
          description: Product name as listed by the supermarket
          example: "Bananas"
        quantity:
          type: number
          description: Quantity value as displayed in the offer
          example: 1.0
        unit:
          type: string
          description: Unit of the quantity (kg, g, l, ml, pack, piece)
          example: "kg"
        brand:
          type: string
          nullable: true
          example: "Freshona"

    PriceUsed:
      type: object
      required: [amount, currency, price_type]
      properties:
        amount:
          type: number
          example: 1.29
        currency:
          type: string
          example: "EUR"
        price_type:
          type: string
          enum: [BASE_PRICE, PACKAGE_PRICE]
          example: "BASE_PRICE"
        base_price_unit:
          type: string
          nullable: true
          description: Unit for base price (e.g., €/kg or €/L) when price_type is BASE_PRICE
          example: "EUR_PER_KG"

    SubstituteSuggestion:
      type: object
      required: [shopping_list_item, candidates]
      properties:
        shopping_list_item:
          type: string
          example: "cream cheese"
        candidates:
          type: array
          items:
            $ref: "#/components/schemas/SubstituteCandidate"

    SubstituteCandidate:
      type: object
      required: [product_id, product_name, confidence, reason]
      properties:
        product_id:
          type: string
          example: "EDEKA:555000"
        product_name:
          type: string
          example: "Cream Cheese Double Cream"
        confidence:
          type: number
          minimum: 0
          maximum: 1
          example: 0.72
        reason:
          type: string
          example: "Same product category (cream cheese) and similar wording."

    ErrorResponse:
      type: object
      required: [error, details]
      properties:
        error:
          type: string
          example: "INVALID_REQUEST"
        details:
          type: string
          example: "radius_km must be >= 0.1"

    # --------------------
    # Enums
    # --------------------
    SupermarketId:
      type: string
      enum:
        - KAUFLAND
        - LIDL
        - ALDI_NORD
        - EDEKA
        - NETTO
        - PENNY
        - METRO
