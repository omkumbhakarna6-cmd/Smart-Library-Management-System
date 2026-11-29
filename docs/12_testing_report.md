# Program Testing Report
| Test | Expected |
|---|---|
| Existing title | Matching record |
| Case variation (Dune/dune) | Same record |
| Missing title | Book Not Found |
| Duplicate ID | Rejected |
| Invalid ISBN | Rejected |
| Negative price | Rejected |
| Borrow available | Becomes unavailable |
| Borrow borrowed | Rejected |
| Return borrowed | Becomes available |
| Update existing | Field changes |
| Remove existing | Record removed |

Run python -m unittest discover -s tests for automated tests.
