# Pseudocode
## Add Book
```text
START
READ book details
IF ID exists THEN DISPLAY duplicate
ELSE validate ISBN and price
IF valid THEN create dictionary, append to list, save
ELSE display validation error
END IF
STOP
```
## Search
```text
START
READ title
FOR each book
  IF title matches THEN DISPLAY book and STOP LOOP
END FOR
IF no match THEN DISPLAY Book Not Found
STOP
```
## Unique Categories
```text
START
CREATE empty set
FOR each book
  ADD book category to set
END FOR
DISPLAY set
STOP
```
## Count Available
```text
START
SET count = 0
FOR each book
  IF available THEN count = count + 1
END FOR
DISPLAY count
STOP
```
