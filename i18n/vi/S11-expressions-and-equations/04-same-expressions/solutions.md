---
title: Lời giải
source: content/S11-expressions-and-equations/04-same-expressions/solutions.md
source_hash: "9c80423f"
translator: agent
reviewed_by: ""
---

::: answer chk:sam-agree
1. Với $x = 0, 1, 2, 3$, cả hai hàng đều là $-6, -3, 0, 3$. Có, chúng bằng nhau. Tính chất phân phối cho thấy chúng bằng nhau với mọi $x$.
2. Không. Với $x = 2$, $x + x + x = 6$ nhưng $x^3 = 8$. Biểu thức $x + x + x$ là $3x$.
3. Không. Bảng không chứng minh được gì về các số khác. Chẳng hạn, $x$ và $x + x(x - 1)(x - 2) \cdots (x - 10)$ bằng nhau với $x = 1, \ldots, 10$ và khác nhau với $x = 11$.
:::

::: answer chk:sam-counter
1. $x = 0$: vế trái bằng $3$ và vế phải bằng $1$.
2. Tại $x = 2$, cả hai vế đều bằng $4$, nên $x = 2$ không phải là phản ví dụ. Tại $x = 5$, hai vế bằng $25$ và $10$, nên $x = 5$ là một phản ví dụ.
3. $a = 3$, $b = 1$: $(3 - 1)^2 = 4$ nhưng $9 - 1 = 8$.
:::

::: answer chk:sam-linear
1. $4(x + 2) - x = 4x + 8 - x$ là biểu thức bậc nhất. Tại $x = 0$, cả hai đều bằng $8$. Tại $x = 1$, cả hai đều bằng $11$. Vậy chúng tương đương.
2. Không. Tại $x = 0$, các giá trị là $1$ và $3$. Bằng nhau tại một giá trị là chưa đủ.
3. $x^2$ không phải là biểu thức bậc nhất. Phép thử sẽ kết luận “tương đương”, vì cả hai bằng nhau tại $0$ và tại $1$, nhưng tại $x = 2$ các giá trị là $4$ và $2$.
:::

::: answer chk:sam-proofs
1. $2(x + 4) + 3x = 2x + 8 + 3x$ (khai triển) $= 5x + 8$ (thu gọn các hạng tử đồng dạng).
2. $(x + 1)^2 = (x + 1)(x + 1) = x(x + 1) + 1(x + 1) = x^2 + x + x + 1 = x^2 + 2x + 1$. Tại $x = 3$: $4^2 = 16$ và $9 + 6 + 1 = 16$.
3. Dấu trừ trước dấu ngoặc bớt đi toàn bộ $x + 2$, nên dòng thứ hai phải là $10 - x - 2$, tức là $8 - x$. Tại $x = 0$, biểu thức ban đầu bằng $8$, nhưng $12 - x$ bằng $12$.
:::

::: solution exr:sam-table-check
Với $x = -1, 0, 1, 2, 3$, cả hai hàng đều là $-6, -3, 0, 3, 6$. Các hàng bằng nhau. Theo tính chất phân phối, $3(x - 1) = 3x - 3 \cdot 1 = 3x - 3$ với mọi số $x$.
:::

::: solution exr:sam-which-equivalent
1. Không tương đương. Tại $x = 1$: $x + x = 2$ và $x^2 = 1$.
2. Tương đương: thứ tự các hạng tử của một tổng không làm thay đổi tổng.
3. Không tương đương. Tại $x = 0$: $2$ và $1$.
4. Tương đương: thứ tự các thừa số của một tích không làm thay đổi tích.
5. Tương đương: $6x$ chia cho $3$ được $2x$.
:::

::: solution exr:sam-counter-1
Lấy $x = 0$. Vế trái bằng $3 \cdot 4 = 12$. Vế phải bằng $4$. Mọi số khác cũng là phản ví dụ, vì vế trái bằng $3x + 12$.
:::

::: solution exr:sam-value-two
Tại $x = 2$, cả hai đều bằng $9$. Chúng không tương đương: tại $x = 0$, các giá trị là $5$ và $3$. Hai đường thẳng có thể cắt nhau tại một điểm, như trong @fig:sam-lines-meet.
:::

::: solution exr:sam-expand-check
$2(x + 5) + 3x = 2x + 10 + 3x$ (khai triển) $= 5x + 10$ (thu gọn các hạng tử đồng dạng). Tại $x = 1$: $2 \cdot 6 + 3 = 15$ và $5 + 10 = 15$.
:::

::: solution exr:sam-linear-test
Sau khi khai triển, biểu thức thứ nhất là $6x - 12 + 12 - 3x$, chỉ có các hạng tử chứa $x$ và các hạng tử là số, nên nó là biểu thức bậc nhất. $3x$ là biểu thức bậc nhất. Tại $x = 0$: $6 \cdot (-2) + 3 \cdot 4 = 0$ và $0$. Tại $x = 1$: $6 \cdot (-1) + 3 \cdot 3 = 3$ và $3$. Các giá trị bằng nhau, nên theo @prop:sam-two-values hai biểu thức tương đương.
:::

::: solution exr:sam-linear-test-2
Tại $x = 0$: $2 \cdot 1 - (-4) = 6$ và $2$. Chúng không tương đương. Thu gọn biểu thức thứ nhất: $6x + 2 - x + 4 = 5x + 6$. Kiểm tra tại $x = 1$: $2 \cdot 4 - (-3) = 11$ và $5 + 6 = 11$.
:::

::: solution exr:sam-minus-bracket
$10 - (3 - x) = 10 - 3 + x$ (dấu trừ trước dấu ngoặc đổi cả hai dấu) $= 7 + x$ (tính) $= x + 7$ (thứ tự các hạng tử). Tại $x = 2$: $10 - 1 = 9$ và $2 + 7 = 9$.
:::

::: solution exr:sam-fractions
1. Lấy $x = 6$. Vế trái bằng $3 + 2 = 5$. Vế phải bằng $\frac{12}{5}$.
2. $\frac{x}{2} + \frac{x}{2}$ là hai bản của $\frac{x}{2}$, tức là $2 \cdot \frac{x}{2} = x$.
:::

::: solution exr:sam-square-diff
Phản ví dụ: $a = 3$, $b = 1$ cho $(3 - 1)^2 = 4$ và $9 - 1 = 8$. Hai vế bằng nhau với $a = 5$, $b = 0$ (cả hai bằng $25$) và với $a = 2$, $b = 2$ (cả hai bằng $0$). Thật ra hai vế bằng nhau khi $b = 0$ hoặc $a = b$, và chỉ trong các trường hợp đó.
:::

::: solution exr:sam-two-letters
$2(a + b) - a = 2a + 2b - a$ (khai triển) $= a + 2b$ (thu gọn các hạng tử đồng dạng). Tại $a = 3$, $b = 5$: $2 \cdot 8 - 3 = 13$ và $3 + 10 = 13$.
:::

::: solution exr:sam-puzzle-share
Với $10, 11, 12$: $121 - 120 = 1$. Với $1, 2, 3$: $4 - 3 = 1$. Chứng minh: ba số là $n - 1$, $n$ và $n + 1$. Dùng tính chất phân phối hai lần, ta được $(n - 1)(n + 1) = n(n + 1) - 1(n + 1) = n^2 + n - n - 1 = n^2 - 1$. Vậy $n^2 - (n - 1)(n + 1) = n^2 - n^2 + 1 = 1$ với mọi $n$.
:::

::: solution exr:sam-check-chain
Tại $x = 2$, dòng thứ nhất bằng $2 \cdot (-1) - 3 \cdot 1 = -5$. Dòng thứ hai bằng $4 - 6 - 6 - 3 = -11$. Bước đầu tiên sai: $-3(x - 1)$ là $-3x + 3$, không phải $-3x - 3$. Chuỗi đúng là $2x - 6 - 3x + 3 = -x - 3$, và tại $x = 2$ nó cho $-5$.
:::

::: solution exr:sam-match-triangles
Với $n = 4$, hàng có $9$ que diêm. Cả hai biểu thức đều cho $9$: $12 - 3$ và $8 + 1$. Chứng minh: $3n - (n - 1) = 3n - n + 1$ (dấu trừ trước dấu ngoặc đổi cả hai dấu) $= 2n + 1$ (thu gọn các hạng tử đồng dạng).
:::

::: solution exr:sam-any-two-values
Tại $x = 2$: $2a + b = 2c + d$, nên $2e + f = 0$. Tại $x = 5$: $5a + b = 5c + d$, nên $5e + f = 0$. Lấy câu thứ hai trừ câu thứ nhất: $3e = 0$, nên $e = 0$. Khi đó $f = 0$ từ $2e + f = 0$. Vậy $a = c$ và $b = d$, và hai biểu thức tương đương.
:::

::: solution exr:sam-product-trick
$(a - b)^2 = (a - b)(a - b) = a(a - b) - b(a - b) = a^2 - ab - ab + b^2 = a^2 - 2ab + b^2$. Khi đó $(a + b)^2 - (a - b)^2 = a^2 + 2ab + b^2 - a^2 + 2ab - b^2 = 4ab$. Tại $a = 5$, $b = 2$: $49 - 9 = 40$ và $4 \cdot 10 = 40$.
:::

::: solution exr:sam-three-values
Tại $x = 0, 1, 2$, một thừa số của $x(x - 1)(x - 2)$ bằng không, nên cả hai biểu thức đều bằng $2x + 1$. Tại $x = 3$, các giá trị là $7$ và $7 + 6 = 13$. Biểu thức thứ hai không phải bậc nhất, vì tích chứa $x \cdot x \cdot x$. Vì vậy @prop:sam-two-values không áp dụng được. Một câu trả lời cho phần cuối: $2x + 1 + x(x - 1)(x - 2)(x - 3)(x - 4)$.
:::

::: solution exr:sam-rectangle
Tại $x = 0$, cả hai vế đều bằng $6$, nên hãy thử một giá trị khác. Tại $x = 4$: $7 \cdot 6 = 42$ và $16 + 6 = 22$. Mô hình diện tích của hình chữ nhật có các cạnh $x + 3$ và $x + 2$ gồm bốn phần: $x^2$, $3x$, $2x$ và $6$. Vậy $(x + 3)(x + 2) = x^2 + 5x + 6$. Chứng minh: $(x + 3)(x + 2) = x(x + 2) + 3(x + 2) = x^2 + 2x + 3x + 6 = x^2 + 5x + 6$. Kiểm tra tại $x = 4$: $16 + 20 + 6 = 42$.
:::

::: solution exr:sam-only-zero
Theo @prop:sam-square-of-sum, $(a + b)^2 = a^2 + 2ab + b^2$. Biểu thức này bằng $a^2 + b^2$ khi $2ab = 0$, tức là khi $a = 0$ hoặc $b = 0$. Đó là các cột có khung trong @fig:sam-counter-table.
:::
