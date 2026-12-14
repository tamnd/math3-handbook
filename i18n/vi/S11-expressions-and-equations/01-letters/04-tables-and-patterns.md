---
title: Bảng và quy luật
source: content/S11-expressions-and-equations/01-letters/04-tables-and-patterns.md
source_hash: "032f1463"
translator: agent
reviewed_by: ""
---

Hãy xếp que diêm trên bàn để tạo thành các hình vuông nằm thành một hàng, như trong @fig:let-matches. Một hình vuông cần 4 que diêm. Hai hình vuông cần 7 que, vì hình vuông thứ hai chung một cạnh với hình vuông thứ nhất. Ba hình vuông cần 10 que. Bạn cần bao nhiêu que diêm cho 100 hình vuông?

::: figure fig:let-matches {fig=s11-let-matches width=0.85}
Các hình vuông bằng que diêm xếp thành hàng. Mỗi hình vuông mới, vẽ bằng màu, cần thêm 3 que diêm, vì nó chung một cạnh với hình vuông đứng trước.
:::

Bạn có thể xếp 100 hình vuông rồi đếm, nhưng có một cách ngắn hơn. Hãy nhìn cách hình vẽ lớn dần. Hình vuông đầu tiên có một cạnh bên trái, và sau đó mỗi hình vuông thêm 3 que diêm: một cạnh trên, một cạnh dưới và một cạnh bên phải. Vậy $n$ hình vuông cần $1 + 3n$ que diêm, mà ta viết là $3n + 1$. Với $n = 100$, bạn cần $301$ que diêm.

::: definition def:let-table (Bảng giá trị) {lean="none: a way to show values, not a statement"}
**Bảng giá trị** của một biểu thức ghi ở hàng trên một số giá trị của chữ, và dưới mỗi số đó là giá trị của biểu thức tại số ấy.
:::

@fig:let-match-table là bảng giá trị của $3n + 1$ với $n = 1$ đến $6$. Hãy kiểm tra rằng mỗi giá trị là số que diêm trong @fig:let-matches. Từ mỗi cột sang cột kế tiếp, giá trị tăng thêm 3, đúng bằng số que diêm mà mỗi hình vuông mới thêm vào.

::: figure fig:let-match-table {fig=s11-let-match-table width=0.75}
Bảng giá trị của $3n + 1$. Khi $n$ tăng thêm 1 thì giá trị tăng thêm 3. Số 3 đứng trước $n$ là bước nhảy của bảng.
:::

## Từ bảng đến hình vẽ

Mỗi cột của bảng là một cặp số: $n$ và giá trị. Nếu bạn vẽ mỗi cặp thành một điểm, với $n$ theo chiều sang phải và giá trị theo chiều đi lên, bạn được @fig:let-points. Các điểm nằm trên một đường thẳng. Lý do nằm ở bước nhảy của bảng: mỗi bước 1 sang phải thì đi lên 3, tại mọi điểm đều như nhau.

::: figure fig:let-points {fig=s11-let-points width=0.6}
Các điểm với $n$ theo chiều sang phải và $3n + 1$ theo chiều đi lên, với $n = 0$ đến $6$. Mỗi bước $1$ sang phải thì đi lên $3$, nên các điểm nằm trên một đường thẳng.
:::

## Từ bảng đến biểu thức

Khi các giá trị trong bảng mỗi lần đều tăng thêm cùng một bước nhảy, bạn có thể tìm một biểu thức cho chúng.

::: example ex:let-find-rule (Tìm quy tắc của một bảng)
Một bảng có các số $n = 1, 2, 3, 4$ và các giá trị $5, 9, 13, 17$. Hãy tìm một biểu thức cho các giá trị đó.

Bước 1. Tìm bước nhảy. Các giá trị mỗi lần tăng thêm $4$, nên biểu thức bắt đầu bằng $4n$.

Bước 2. So sánh. Với $n = 1$, $4n$ bằng $4$, nhưng giá trị là $5$. Giá trị lớn hơn $4n$ là $1$.

Bước 3. Viết biểu thức: $4n + 1$.

Bước 4. Kiểm tra một cột khác. Với $n = 4$, $4 \cdot 4 + 1 = 17$. Kết quả khớp.
:::

Một cái ao hình vuông có cạnh $n$ mét. Một lối đi lát bằng các viên gạch vuông, mỗi viên rộng 1 mét, chạy quanh ao, như trong @fig:let-border.

::: figure fig:let-border {fig=s11-let-border width=0.3}
Một cái ao hình vuông cạnh $n = 4$ với một viền gạch. Hãy đếm: có $20$ viên, và $4n + 4 = 20$.
:::

::: example ex:let-border (Gạch quanh ao)
Quanh cái ao của @fig:let-border có bao nhiêu viên gạch?

Mỗi cạnh của ao có $n$ viên gạch nằm sát bên, cho ta $4n$ viên. Bốn góc thêm $4$ viên nữa. Vậy viền có $4n + 4$ viên gạch. Với $n = 4$, số đó là $20$, đúng bằng số đếm được trên hình. Với một cái ao cạnh $10$, số đó là $44$.
:::

::: pitfall pit:let-pattern-guess (Bảng cho thấy một quy luật nhưng không chứng minh nó)
Một bảng chỉ kiểm tra các số có trong bảng. Biểu thức $n^2 - n + 41$ cho một số nguyên tố với $n = 1, 2, 3$ và với mọi $n$ cho đến $40$. Nhưng với $n = 41$, giá trị của nó là $41^2$, không phải số nguyên tố. Để chắc chắn một quy tắc đúng với mọi $n$, hãy đưa ra lý do từ hình vẽ hoặc từ các chữ, như ta đã làm với que diêm.
:::

::: check chk:let-tables
1. Lập bảng giá trị của $2n + 5$ với $n = 0$ đến $5$. Bước nhảy là bao nhiêu?
2. Một bảng có các số $n = 1, 2, 3$ và các giá trị $3, 8, 13$. Hãy tìm một biểu thức cho các giá trị đó.
3. Cần bao nhiêu que diêm để xếp 20 hình vuông thành một hàng?
:::
