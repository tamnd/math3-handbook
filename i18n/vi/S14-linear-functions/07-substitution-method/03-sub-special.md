---
title: Vô nghiệm hay vô số nghiệm
source: content/S14-linear-functions/07-substitution-method/03-sub-special.md
source_hash: "4885f4f5"
translator: agent
reviewed_by: ""
---

Bao giải hệ $y = 2x + 3$, $4x - 2y = 1$ bằng phương pháp thế. Bạn ấy được $4x - 2(2x + 3) = 1$, rồi $4x - 4x - 6 = 1$, tức là $-6 = 1$. Chữ $x$ đã biến mất, và phương trình thì sai. Bao có làm sai không? Không. Trong Chương 6, ta đã thấy có những hệ vô nghiệm, và có những hệ có vô số nghiệm. Trong mục này, ta xem phương pháp thế cho thấy các trường hợp này như thế nào.

## Phương trình sau phép thế

Phép thế luôn kết thúc bằng một phương trình có cùng một dạng. Trong hệ $y = mx + b$, $px + qy = r$, Bước 2 cho $px + q(mx + b) = r$. Khai triển và gom các hạng tử chứa $x$:
$$(p + qm)x = r - qb.$$
Đây là một phương trình $ax = b$ như trong S11, Chương 12, với $a = p + qm$. Ở đó, một phương trình như vậy có đúng một nghiệm khi $a \neq 0$. Khi $a = 0$, nó vô nghiệm nếu vế phải khác 0, và mọi số đều là nghiệm nếu vế phải bằng 0. Khi đó phương trình $0 = 0$ là một [[identity|hằng đẳng thức]].

::: theorem thm:sub-cases (Điều phép thế cho thấy)
Xét hệ $y = mx + b$, $px + qy = r$.

1. Nếu $p + qm \neq 0$, hệ có đúng một nghiệm. Tọa độ thứ nhất của nó là $x = \frac{r - qb}{p + qm}$.
2. Nếu $p + qm = 0$ và $r - qb \neq 0$, hệ vô nghiệm.
3. Nếu $p + qm = 0$ và $r - qb = 0$, các cặp $(x, mx + b)$ với mọi số $x$ đều là nghiệm, nên hệ có vô số nghiệm.
:::

::: proof
Theo @thm:sub-works, các nghiệm của hệ là các cặp $(x, mx + b)$ mà $x$ là nghiệm của $px + q(mx + b) = r$. Phương trình này tương đương với $(p + qm)x = r - qb$.

Trường hợp 1. Nếu $p + qm \neq 0$, chia cho $p + qm$. Chỉ đúng một giá trị $x$ thỏa mãn, $x = \frac{r - qb}{p + qm}$, và nó cho đúng một cặp.

Trường hợp 2. Nếu $p + qm = 0$, vế trái là $0 \times x = 0$ với mọi $x$. Nếu thêm $r - qb \neq 0$, phương trình trở thành $0 = r - qb$, một điều sai. Không có $x$ nào thỏa mãn, nên hệ vô nghiệm.

Trường hợp 3. Nếu $p + qm = 0$ và $r - qb = 0$, phương trình trở thành $0 = 0$, đúng với mọi $x$. Vậy mọi cặp $(x, mx + b)$ đều là nghiệm, và hệ có vô số nghiệm.
:::

Ba trường hợp này tương ứng với ba trường hợp của Chương 6. Nếu $q \neq 0$, đường thẳng thứ hai có hệ số góc $-\frac{p}{q}$, và $p + qm = 0$ nói rằng hệ số góc này bằng $m$. Vậy hai đường thẳng song song trong Trường hợp 2, và chúng là cùng một đường thẳng trong Trường hợp 3.

## Hai ví dụ

@fig:sub-cases cho thấy hai hệ của các ví dụ tiếp theo. Mỗi hệ có phương trình thứ nhất là $y = 2x + 3$.

::: figure fig:sub-cases {fig=s14-sub-cases width=0.85}
Bên trái: $y = 2x + 3$ và $4x - 2y = 1$ cho hai đường thẳng song song, và phép thế cho phương trình sai $-6 = 1$. Bên phải: $y = 2x + 3$ và $4x - 2y = -6$ cho cùng một đường thẳng, và phép thế cho phương trình đúng $-6 = -6$.
:::

::: example ex:sub-none (Vô nghiệm)
Giải hệ $y = 2x + 3$, $4x - 2y = 1$.

Bước 1. Phương trình thứ nhất cho $y = 2x + 3$.

Bước 2. Thế: $4x - 2(2x + 3) = 1$.

Bước 3. Khai triển: $4x - 4x - 6 = 1$, nên $-6 = 1$. Điều này sai với mọi $x$.

Vậy hệ vô nghiệm. Ở đây $p + qm = 4 + (-2) \times 2 = 0$ và $r - qb = 1 - (-2) \times 3 = 7$, đó là Trường hợp 2. Phương trình thứ hai cho $y = 2x - \frac{1}{2}$, một đường thẳng song song với đường thẳng thứ nhất.
:::

::: example ex:sub-many (Vô số nghiệm)
Giải hệ $y = 2x + 3$, $4x - 2y = -6$.

Bước 2. Thế: $4x - 2(2x + 3) = -6$.

Bước 3. Khai triển: $4x - 4x - 6 = -6$, nên $-6 = -6$. Điều này đúng với mọi $x$.

Vậy mọi cặp $(x, 2x + 3)$ đều là nghiệm: chẳng hạn $(0, 3)$, $(1, 5)$ và $(-2, -1)$. Thử lại $(1, 5)$: $4 - 10 = -6$. Phương trình thứ hai là phương trình thứ nhất nhân với $-2$ rồi sắp xếp lại, nên hai phương trình cho cùng một đường thẳng.
:::

Để viết đáp số trong Trường hợp 3, hãy cho các cặp bằng một chữ: “mọi cặp $(x, 2x + 3)$”. Mấy chữ “vô số nghiệm” không nói đó là những cặp nào.

::: example ex:sub-zero-answer (Một phản ví dụ: x = 0)
Giải hệ $y = x + 2$, $3x + y = 2$. Phép thế cho $3x + (x + 2) = 2$, nên $4x = 0$ và $x = 0$. Khi đó $y = 2$. Hệ này có một nghiệm, $(0, 2)$. Phương trình $4x = 0$ không phải là một trường hợp đặc biệt: hệ số của $x$ là 4, không phải 0. Số 0 là một nghiệm ở đây, như mọi số khác.
:::

::: pitfall pit:sub-zero (Đọc 0 = 0 thành x = 0)
Mai giải hệ $y = x - 1$, $2x - 2y = 2$. Bạn ấy được $2x - 2x + 2 = 2$, tức là $2 = 2$, rồi $0 = 0$. Bạn ấy viết “$x = 0$, nên nghiệm là $(0, -1)$”. Nhưng phương trình $0 = 0$ không nói rằng $x$ bằng 0. Nó nói rằng mọi $x$ đều thỏa mãn. Hệ có vô số nghiệm, là mọi cặp $(x, x - 1)$, và $(0, -1)$ chỉ là một trong số đó. Hãy so sánh $4x = 0$, nói rằng $x = 0$, với $0 \times x = 0$, không nói gì về $x$.
:::

::: check chk:sub-special
1. Giải hệ $y = 3x - 1$, $6x - 2y = 2$.
2. Giải hệ $y = -x + 4$, $2x + 2y = 5$.
3. Giải hệ $y = 5x$, $2x + y = 0$.
4. Với số $r$ nào thì hệ $y = x + 3$, $x - y = r$ có vô số nghiệm? Điều gì xảy ra với các giá trị khác của $r$?
:::
