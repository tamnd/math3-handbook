---
title: "Bài tập"
source: content/S17-functions-and-graphs/08-remainder-factor/exercises.md
source_hash: "a01a46e9"
translator: agent
reviewed_by: ""
---

::: exercise exr:rft-remainder-basic {level=1}
Tìm dư mà không làm phép chia.

(a) $x^3 - 2x + 5$ chia cho $x - 2$ (b) $x^3 - 2x + 5$ chia cho $x + 1$ (c) $x^4 + x^3 + x^2 + x + 1$ chia cho $x - 1$ (d) $2x^3 - x + 4$ chia cho $2x - 1$
:::

::: exercise exr:rft-factor-check {level=1}
Cho $p(x) = x^3 - 3x + 2$.

(a) Tính $p(1)$, $p(-1)$, $p(2)$ và $p(-2)$.

(b) Những đa thức nào trong $x - 1$, $x + 1$, $x - 2$ và $x + 2$ là nhân tử của $p$?

(c) Phân tích $p$ thành nhân tử một cách đầy đủ.
:::

::: exercise exr:rft-root-count {level=1}
(a) Một đa thức bậc 4 có thể có năm nghiệm khác nhau không? Hãy giải thích.

(b) Hãy cho một đa thức bậc 3 có đúng một nghiệm, và một đa thức bậc 4 có đúng hai nghiệm.

(c) Một đa thức $p$ bằng 0 hoặc có bậc nhiều nhất là 2, và $p(1) = p(2) = p(5) = 0$. $p$ là đa thức nào?
:::

::: exercise exr:rft-compare {level=1}
Tìm các số $a$, $b$ và $c$ sao cho $a(x - 1)^2 + b(x - 1) + c = 3x^2 - 5x + 3$ với mọi $x$. Kiểm tra câu trả lời của bạn tại $x = 2$.
:::

::: exercise exr:rft-factor-cubic {level=1}
Phân tích $x^3 + 2x^2 - 5x - 6$ thành nhân tử. Gợi ý: thử các số $\pm 1$ và $\pm 2$.
:::

::: exercise exr:rft-interpolate-line {level=1}
Tìm đa thức nội suy.

(a) Cho các điểm $(0, 0)$, $(1, 1)$ và $(2, 4)$.

(b) Cho các điểm $(1, 2)$, $(2, 5)$ và $(3, 10)$.
:::

::: exercise exr:rft-find-k {level=2}
(a) Đa thức $x^3 + kx^2 - x + 2$ chia cho $x + 2$ có dư 4. Tìm $k$.

(b) Với $k$ nào thì $x - 1$ là một nhân tử của $x^3 + kx^2 - x + 2$?
:::

::: exercise exr:rft-two-unknowns {level=2}
Đa thức $x^3 + ax^2 + bx - 6$ chia hết cho $x - 1$ và cho $x + 2$. Tìm $a$ và $b$, và phân tích đa thức thành nhân tử một cách đầy đủ.
:::

::: exercise exr:rft-two-remainders {level=2}
Một đa thức $p$ chia cho $x - 1$ có dư 2 và chia cho $x + 2$ có dư $-1$. Tìm dư của nó khi chia cho $(x - 1)(x + 2)$.
:::

::: exercise exr:rft-powers {level=2}
(a) Chứng minh rằng $x + 1$ là một nhân tử của $x^5 + 1$, và tìm thương.

(b) $x + 1$ có phải là một nhân tử của $x^6 + 1$ không? Hãy giải thích.

(c) Chứng minh rằng $8^n - 1$ chia hết cho 7 với mỗi số tự nhiên $n \ge 1$. Gợi ý: $x^n - 1 = (x - 1)\,q(x)$, và dùng @prop:pdiv-integer.
:::

::: exercise exr:rft-horizontal {level=2}
Cho $p(x) = x^3 - 3x$.

(a) Tìm các điểm mà đường thẳng $y = 0$ cắt đồ thị của $p$.

(b) Chứng minh rằng $x^3 - 3x - 2 = (x + 1)^2(x - 2)$. Đường thẳng $y = 2$ cắt đồ thị bao nhiêu lần?

(c) Hãy giải thích vì sao không có đường thẳng nằm ngang nào cắt đồ thị bốn lần.
:::

::: exercise exr:rft-shift-form {level=2}
Viết $x^3 - 2x + 1$ theo các lũy thừa của $x - 1$, tức là dưới dạng $a(x - 1)^3 + b(x - 1)^2 + c(x - 1) + d$. Số $d$ cho bạn biết điều gì về nhân tử $x - 1$?
:::

::: exercise exr:rft-partial {level=2}
(a) Tìm $A$ và $B$ sao cho $\dfrac{2}{x^2 - 1} = \dfrac{A}{x - 1} + \dfrac{B}{x + 1}$ với mọi $x \ne 1, -1$.

(b) Dùng (a) để tính $\dfrac{2}{2^2 - 1} + \dfrac{2}{3^2 - 1} + \cdots + \dfrac{2}{10^2 - 1}$.
:::

::: exercise exr:rft-sequence {level=2}
Một dãy số bắt đầu bằng $2, 5, 10, 17, 26$, ứng với các vị trí $n = 1, 2, 3, 4, 5$.

(a) Tìm đa thức có bậc nhiều nhất là 2 đi qua ba điểm đầu tiên $(1, 2)$, $(2, 5)$ và $(3, 10)$.

(b) Nó có khớp với hai số hạng còn lại không?

(c) Hãy cho một đa thức thứ hai khớp với cả năm số hạng và cho một số hạng thứ sáu khác.
:::

::: exercise exr:rft-sum-coefficients {level=3}
(a) Chứng minh rằng tổng các hệ số của một đa thức $p$ là $p(1)$.

(b) Cho $p(x) = \left(x^2 - x + 1\right)^{10}$. Tìm tổng tất cả các hệ số của nó, và tổng các hệ số của các lũy thừa chẵn $x^0, x^2, x^4, \ldots$.
:::

::: exercise exr:rft-three-values {level=3}
Một đa thức $p$ bậc 3 có hệ số cao nhất bằng 1, và $p(1) = 1$, $p(2) = 2$, $p(3) = 3$. Tìm $p(4)$.
:::

::: exercise exr:rft-periodic {level=3}
Một đa thức $p$ thỏa mãn $p(x + 1) = p(x)$ với mọi số $x$. Chứng minh rằng $p$ là một hằng số.
:::

::: exercise exr:rft-big-remainder {level=3}
Tìm dư của $x^{100}$ khi chia cho $x^2 - 3x + 2$.
:::

::: exercise exr:rft-no-quadratic {level=3}
Chứng minh rằng không có đa thức nào có bậc nhiều nhất là 2 đi qua bốn điểm $(0, 0)$, $(1, 1)$, $(2, 4)$ và $(3, 10)$. Sau đó tìm đa thức nội suy cho bốn điểm này.
:::

::: exercise exr:rft-girard {level=4 source=oconnor2010}
Năm 1629, Albert Girard viết về phương trình $x^4 = 4x^3 + 7x^2 - 34x + 24$, có bốn nghiệm 1, 2, $-3$ và 4.

(a) Chứng minh rằng bốn số đó là nghiệm, và viết $x^4 - 4x^3 - 7x^2 + 34x - 24$ thành tích của bốn nhân tử bậc 1. Vì sao không có nghiệm nào khác?

(b) Tính tổng các nghiệm, tổng các tích của hai nghiệm, tổng các tích của ba nghiệm, và tích của cả bốn nghiệm. So sánh với các hệ số.

(c) Chứng minh quy luật đó cho mỗi đa thức $(x - a)(x - b)(x - c)(x - d)$.
:::

## Cùng trao đổi

1. Bạn của bạn nói: “Để tìm dư, mình thay nghiệm của số chia vào đa thức.” Khi nào điều này đúng, và khi nào nó chưa đủ?
2. Định lý Bézout và định lý về nghiệm và nhân tử: định lý nào là trường hợp riêng của định lý kia? Hãy giải thích bằng lời của bạn.
3. Một cỗ máy cho bạn các giá trị của một đa thức bí mật có bậc nhiều nhất là 5. Bạn cần bao nhiêu giá trị để biết đa thức đó? Vì sao ít giá trị hơn thì không đủ?
4. Dự án: Đánh dấu $n$ điểm trên một đường tròn và nối mỗi cặp điểm bằng một đoạn thẳng, sao cho không có ba đoạn thẳng nào gặp nhau tại một điểm bên trong. Đếm số phần của hình tròn với $n = 1, 2, 3, 4, 5$, rồi với $n = 6$. So sánh với @pit:rft-next-term.
