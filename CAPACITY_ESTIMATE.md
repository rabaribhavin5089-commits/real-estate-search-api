# High-volume Property Search API
## Capacity Estimate

### 1. Project Overview
- Backend: Python FastAPI
- Database: MySQL
- Dataset: 100,000+ property records
- Authentication: JWT
- Pagination: Cursor-based pagination

### 2. Expected Load
The system is designed with a target of supporting 10 times the expected workload.

- Current dataset: 100,000+ properties
- Target dataset planning: 1,000,000+ properties
- Search queries: Indexed database queries
- API responses: Paginated results

### 3. Database Optimization
The database uses indexes on:
- City
- Price
- Bedrooms
- Property Type
- City + Price (Composite Index)

### 4. Performance Testing
A MySQL EXPLAIN ANALYZE test was performed.

- Query: City and Price filter
- Composite Index: idx_city_price
- Measured query execution: Approximately 47 ms
- Target: Under 100 ms
- Result: PASS

### 5. Scalability Strategy
- Use database indexes for faster searches.
- Use cursor pagination to reduce large result transfers.
- Use connection pooling.
- Run multiple FastAPI workers when required.
- Monitor database query performance.
- Scale database resources according to workload.

### 6. Conclusion
The current system successfully handles 100,000+ generated property records. The indexed search query achieved approximately 47 ms in the measured test. The architecture is planned for future growth toward 10 times the current workload. Actual 10× load capacity requires additional load testing.