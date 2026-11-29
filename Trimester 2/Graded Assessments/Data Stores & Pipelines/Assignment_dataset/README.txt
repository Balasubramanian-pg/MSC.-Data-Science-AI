E-COMMERCE LAKEHOUSE ASSIGNMENT DATASET

FILES
- orders_initial.csv: 1,000 initial order rows (includes intentional quality issues)
- orders_updates.csv: 220 incoming event rows (updates, new orders, stale events, duplicates and invalid rows)
- inventory_initial.csv: 150 product rows (includes intentional quality issues)
- inventory_movements.csv: 320 movement rows (300 events, 12 duplicate copies, 8 invalid rows)

BUSINESS KEYS
- Orders: order_id
- Inventory: product_id
- Inventory movements: movement_id

EVENT ORDERING
- 120 existing orders have update events with event_sequence=2.
- 60 new orders have IDs O01001 through O01060.
- 15 stale events for existing orders have event_sequence=1 but a later updated_at value.
- Use event_sequence as the business ordering field; do not let a late-arriving stale event overwrite a newer state.
- Deduplicate by business key and event ordering before MERGE/UPSERT.
- Keep rejected records in quarantine with dq_failure_reason.

DATA QUALITY ISSUES
Missing keys, duplicate keys/events, non-positive quantities, negative prices,
invalid statuses/categories/movement types, and malformed timestamps are intentionally included.

INVENTORY MOVEMENT SIGN CONVENTION (suggested)
PURCHASE: subtract stock; RETURN: add stock; RESTOCK: add stock; DAMAGE: subtract stock.
Flag any calculation that would result in negative stock.

SUGGESTED WORKFLOW
1. Read CSV files using PySpark and parse/cast fields.
2. Apply validation and write rejected rows to quarantine.
3. Deduplicate events deterministically.
4. Create initial managed tables using ONE selected format (Hudi, Iceberg or Delta).
5. Apply updates using UPSERT/MERGE.
6. Prove stale events do not overwrite newer event_sequence values.
7. Demonstrate time travel to the initial version.
8. Produce the required analytical outputs.

Exact final counts depend on the student's documented validation and deduplication policy.
Report accepted, rejected, deduplicated, updated and inserted counts separately.

Synthetic deterministic data; no real customer information.
