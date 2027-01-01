# Point in time fundamentals

Facts retained: 8,727. period_end is
economic time. known_at is filing public date. As-of query
filters known_at first, then latest period and version.
Versions are retained, not overwritten. Annual flow facts use
10-K duration near one year. Balance sheet facts use latest
period known by as-of. Concept changes are explicit, revenue
and net income fallbacks are modeled in code.
