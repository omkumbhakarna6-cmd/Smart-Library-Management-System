# Flowchart Collection
These Mermaid diagrams correspond to the main assignment operations.

## Add Book
```mermaid
flowchart TD
A([START])-->B[Read details]-->C{ID exists?}
C--Yes-->D[Reject duplicate]-->Z([STOP])
C--No-->E{Valid ISBN/price?}
E--No-->F[Show error]-->Z
E--Yes-->G[Create dictionary]-->H[Append to list]-->I[Save]-->J[Success]-->Z
```
## Search
```mermaid
flowchart TD
A([START])-->B[Read title]-->C[Check next book]-->D{Match?}
D--Yes-->E[Display book]-->Z([STOP])
D--No-->F{More books?}
F--Yes-->C
F--No-->G[Book Not Found]-->Z
```
## Update
```mermaid
flowchart TD
A([START])-->B[Read ID]-->C{Found?}
C--No-->D[Not Found]-->Z([STOP])
C--Yes-->E[Read field/value]-->F{Allowed?}
F--No-->G[Show allowed fields]-->Z
F--Yes-->H[Update dictionary]-->I[Save]-->J[Success]-->Z
```
## Count Available
```mermaid
flowchart TD
A([START])-->B[Count=0]-->C[Read next book]-->D{Available?}
D--Yes-->E[Count=Count+1]-->F{More?}
D--No-->F
F--Yes-->C
F--No-->G[Display count]-->Z([STOP])
```
