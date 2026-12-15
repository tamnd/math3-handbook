---
title: "Lời giải"
source: content/S15-polynomials-and-quadratic-equations/06-zero-product/solutions.md
source_hash: "ca4e1276"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:zp-property
1. $x + 3 = 0$ hoặc $x - 8 = 0$, nên $x = -3$ hoặc $x = 8$. Tiếp theo, $4x - 1 = 0$ hoặc $2x + 5 = 0$, nên $x = \frac{1}{4}$ hoặc $x = -\frac{5}{2}$.
2. Theo @cor:zp-three-factors, $5 = 0$ hoặc $x = 0$ hoặc $x + 9 = 0$. Thừa số 5 không bao giờ bằng 0, nên các nghiệm là 0 và $-9$.
3. $x = 2$ hoặc $x = -1$ hoặc $x = 6$.
4. Lấy $a = 0$ và $b = 3$. Khi đó $ab = 0$, nhưng $b$ không bằng 0. Tính chất nói “một trong hai số”, chứ không nói “cả hai số”.
:::

::: answer chk:zp-quadratic
1. $2x^2 - x = 3$, nên $2x^2 - x - 3 = 0$, với $a = 2$, $b = -1$ và $c = -3$.
2. Không. $x^2 - 4x + 4 = x^2 + 1$ cho $-4x + 3 = 0$, là một phương trình bậc nhất. Nghiệm của nó là $x = \frac{3}{4}$.
3. $(x + 5)(x - 2) = 0$, nên $x = -5$ hoặc $x = 2$. Tiếp theo, $3x^2 - 12 = 3(x - 2)(x + 2) = 0$, nên $x = 2$ hoặc $x = -2$.
4. $1 - 4 + 3 = 0$, nên $-1$ là một nghiệm. $1 + 4 + 3 = 8$, nên 1 không phải là nghiệm.
:::

::: answer chk:zp-pitfalls
1. Thiếu nghiệm 0. Học sinh đã chia cho $x$, mà $x$ có thể bằng 0. Hãy viết $x^2 - 5x = x(x - 5) = 0$ để được cả hai nghiệm, 0 và 5.
2. Theo @prop:zp-cancel, $x = 3$ hoặc $x + 4 = 0$. Vậy $x = 3$ hoặc $x = -4$.
3. $x^2 + x - 2 = 4$, nên $x^2 + x - 6 = (x + 3)(x - 2) = 0$. Các nghiệm là $-3$ và 2. Thử lại: $(-4) \cdot (-1) = 4$ và $1 \cdot 4 = 4$.
4. Bình phương: $x^2 = x + 6$, nên $(x - 3)(x + 2) = 0$. Với $x = 3$, $\sqrt{9} = 3$, nên 3 là một nghiệm. Với $x = -2$, $\sqrt{4} = 2$, không bằng $-2$. Vậy $-2$ không thỏa mãn, và nghiệm duy nhất là 3.
:::

::: answer chk:zp-problems
1. Gọi chiều rộng là $x$ m. Khi đó $x(x + 3) = 40$, nên $x^2 + 3x - 40 = (x + 8)(x - 5) = 0$. Chiều rộng là số dương, nên $x = 5$. Các cạnh là 5 m và 8 m.
2. $x + x^2 = 42$, nên $x^2 + x - 42 = (x + 7)(x - 6) = 0$. Các số là 6 và $-7$. Thử lại: $6 + 36 = 42$ và $-7 + 49 = 42$.
3. $20t - 5t^2 = 20$ cho $t^2 - 4t + 4 = (t - 2)^2 = 0$. Vậy chỉ có $t = 2$. Đây là đỉnh của đường cong trong @fig:zp-throw.
:::

::: answer chk:zp-higher
1. $2x^3 - 18x = 2x(x^2 - 9) = 2x(x - 3)(x + 3)$, nên các nghiệm là 0, 3 và $-3$.
2. $x^2(x + 1) - 4(x + 1) = (x + 1)(x - 2)(x + 2)$, nên các nghiệm là $-1$, 2 và $-2$.
3. $(x - 3)(x + 4) = 0$, tức là $x^2 + x - 12 = 0$.
4. $(3x - 2)(x - 1) = 0$, tức là $3x^2 - 5x + 2 = 0$.
:::

## Bài tập

::: solution exr:zp-solve-factored
1. $x = 7$ hoặc $x = -1$.
2. $x = 0$ hoặc $x = -\frac{5}{2}$.
3. $3x - 4 = 0$, nên $x = \frac{4}{3}$ là nghiệm duy nhất.
4. $x = -2$, $x = 2$ hoặc $x = \frac{1}{5}$.
:::

::: solution exr:zp-is-quadratic
1. Là phương trình bậc hai: $2x^2 - 8 = 0$, với $a = 2$, $b = 0$ và $c = -8$.
2. Không phải phương trình bậc hai: các hạng tử $x^2$ triệt tiêu nhau, và $-3x - 1 = 0$ là phương trình bậc nhất. Nghiệm của nó là $-\frac{1}{3}$.
3. Là phương trình bậc hai: $2x^2 - x - 1 = 0$, với $a = 2$, $b = -1$ và $c = -1$.
4. Là phương trình bậc hai: $-x^2 - 3x + 5 = 0$, với $a = -1$, $b = -3$ và $c = 5$. Nhân với $-1$ để được dạng tương đương $x^2 + 3x - 5 = 0$.
:::

::: solution exr:zp-roots-check
(a) $9 - 15 + 6 = 0$, nên 3 là một nghiệm. $4 + 10 + 6 = 20$, nên $-2$ không phải là nghiệm.

(b) $x^3 - 2x^2 - 3x = x(x - 3)(x + 1)$. Vậy $-1$, 0 và 3 là các nghiệm, còn 2 thì không: $8 - 8 - 6 = -6$.
:::

::: solution exr:zp-factor-basic
$(x - 3)(x - 4) = 0$ cho 3 và 4. $(x + 5)(x - 4) = 0$ cho $-5$ và 4. $(x - 3)(x + 3) = 0$ cho 3 và $-3$. $(x + 3)^2 = 0$ chỉ cho $-3$.
:::

::: solution exr:zp-common-factor
$4x(x - 3) = 0$ cho 0 và 3. $5x(x + 3) = 0$ cho 0 và $-3$. $x(x - 1) = 0$ cho 0 và 1.
:::

::: solution exr:zp-graph-read
(a) Đồ thị gặp trục $x$ tại $-2$ và 3. Thử lại: $4 + 2 - 6 = 0$ và $9 - 3 - 6 = 0$.

(b) $x^2 - 4 = (x - 2)(x + 2) = 0$, nên đồ thị gặp trục $x$ tại $(-2, 0)$ và $(2, 0)$.
:::

::: solution exr:zp-standard-then-factor
1. $(2x - 1)(x - 3) = 0$, nên $x = \frac{1}{2}$ hoặc $x = 3$.
2. $3x^2 + x - 2 = (3x - 2)(x + 1) = 0$, nên $x = \frac{2}{3}$ hoặc $x = -1$.
3. $x^2 + x - 12 = (x + 4)(x - 3) = 0$, nên $x = -4$ hoặc $x = 3$.
4. $x^2 - x - 6 = 14$, nên $x^2 - x - 20 = (x - 5)(x + 4) = 0$, và $x = 5$ hoặc $x = -4$.
:::

::: solution exr:zp-find-error
Với $x = 7$, tích là $6 \cdot 11 = 66$, nên 7 sai. Với $x = 2$, tích là $1 \cdot 6 = 6$, nên 2 đúng.

Cách giải đúng: $x^2 + 3x - 4 = 6$, nên $x^2 + 3x - 10 = (x + 5)(x - 2) = 0$, và các nghiệm là $-5$ và 2. Thử lại: $(-6) \cdot (-1) = 6$.

Số 2 đúng là do may mắn: tại $x = 2$, một nhân tử bằng 6 và nhân tử kia bằng 1. Nói chung, phương pháp này không cho kết quả đúng (@pit:zp-not-zero).
:::

::: solution exr:zp-divide-error
Theo @prop:zp-cancel, $x(x + 3) = 5(x + 3)$ cho $x = 5$ hoặc $x = -3$. Phép chia cho $x + 3$ làm mất $-3$.

$2x^3 - 8x = 2x(x - 2)(x + 2) = 0$ cho 0, 2 và $-2$. Phép chia cho $x$ làm mất 0.
:::

::: solution exr:zp-sqrt-eq
Phương trình thứ nhất: $x^2 = x + 12$, nên $(x - 4)(x + 3) = 0$. Thử lại: $\sqrt{16} = 4$, nên 4 là một nghiệm. Nhưng $\sqrt{9} = 3$, không bằng $-3$, nên $-3$ không thỏa mãn. Nghiệm duy nhất là 4.

Phương trình thứ hai: $(x + 1)^2 = x + 7$, nên $x^2 + x - 6 = (x + 3)(x - 2) = 0$. Thử lại: với $x = 2$, $3 = \sqrt{9}$, nên 2 là một nghiệm. Với $x = -3$, vế trái là $-2$ và vế phải là $\sqrt{4} = 2$, nên $-3$ không thỏa mãn. Nghiệm duy nhất là 2.
:::

::: solution exr:zp-consecutive-odd
Gọi hai số là $n$ và $n + 2$. Khi đó $n^2 + 2n - 143 = (n + 13)(n - 11) = 0$, nên $n = 11$ hoặc $n = -13$. Các cặp số là 11 và 13, và $-13$ và $-11$.
:::

::: solution exr:zp-garden
Chiều dài và chiều rộng có tổng là 13. Gọi chiều rộng là $x$ m; khi đó chiều dài là $13 - x$ m, và $x(13 - x) = 40$. Vậy $x^2 - 13x + 40 = (x - 5)(x - 8) = 0$. Khu vườn dài 8 m và rộng 5 m. Nghiệm 8 cho cùng hình chữ nhật đó, được xoay đi.
:::

::: solution exr:zp-from-roots
1. $(x - 3)(x + 2) = 0$, tức là $x^2 - x - 6 = 0$.
2. $x(x - 5) = 0$, tức là $x^2 - 5x = 0$.
3. $(2x + 1)(x - 4) = 0$, tức là $2x^2 - 7x - 4 = 0$.
4. $(x + 3)^2 = 0$, tức là $x^2 + 6x + 9 = 0$.

Mỗi bội khác không của các phương trình này cũng đúng (@prop:zp-given-roots).
:::

::: solution exr:zp-cubic-group
$x^2(x + 3) - 4(x + 3) = (x + 3)(x - 2)(x + 2) = 0$ cho $-3$, 2 và $-2$.

$x^4 - 10x^2 + 9 = (x^2 - 1)(x^2 - 9) = (x - 1)(x + 1)(x - 3)(x + 3) = 0$ cho $1$, $-1$, 3 và $-3$.
:::

::: hint exr:zp-throw-model
Ở câu (a), hãy chuyển mọi hạng tử về một vế và chia cho 5. Ở câu (b), quả bóng ở cùng độ cao 0 tại $t = 0$ và tại thời điểm nó trở lại ở câu (a).
:::

::: solution exr:zp-throw-model
(a) $5t^2 - 25t + 30 = 0$, nên $t^2 - 5t + 6 = (t - 2)(t - 3) = 0$. Quả bóng ở độ cao 30 m sau 2 giây và sau 3 giây. Với $h = 0$, $5t(5 - t) = 0$, nên nó trở lại sau 5 giây.

(b) Đỉnh nằm chính giữa 0 và 5, tại $t = 2.5$. Tại đó $h = 62.5 - 31.25 = 31.25$ m. Quả bóng lên cao 31.25 m, nên nó không thể đạt tới 35 m.
:::

::: hint exr:zp-other-root
Thay $x = 2$ vào phương trình để tìm $b$. Với cách thứ hai, hai nghiệm khác nhau $r$ và $s$ có $r + s = -\frac{b}{a}$.
:::

::: solution exr:zp-other-root
$8 + 2b - 6 = 0$, nên $b = -1$. Bằng cách phân tích thành nhân tử, $2x^2 - x - 6 = (2x + 3)(x - 2)$, nên nghiệm còn lại là $-\frac{3}{2}$. Với @eq:zp-sum-of-roots, $2 + s = \frac{1}{2}$, nên ta lại được $s = -\frac{3}{2}$.
:::

::: hint exr:zp-square-of-quadratic
Với $A = x^2 - 5x$ và $B = 6$, bạn được hai phương trình bậc hai.
:::

::: solution exr:zp-square-of-quadratic
Theo @prop:zp-squaring, $x^2 - 5x = 6$ hoặc $x^2 - 5x = -6$. Phương trình thứ nhất cho $(x - 6)(x + 1) = 0$, nên được 6 và $-1$. Phương trình thứ hai cho $(x - 2)(x - 3) = 0$, nên được 2 và 3. Có bốn nghiệm: $-1$, 2, 3 và 6.

Điều này không mâu thuẫn với @prop:zp-at-most-two. Khi khai triển, phương trình có hạng tử $x^4$, nên nó không phải là phương trình bậc hai, và mệnh đề không áp dụng được.
:::

::: hint exr:zp-clock
Với câu (b), hãy bình phương từng giờ trong mười hai giờ trên đồng hồ. Với câu (c), hãy tìm bước trong chứng minh có dùng @thm:zp-zero-product.
:::

::: solution exr:zp-clock
(a) Ví dụ $3 \cdot 4 = 12$, $2 \cdot 6 = 12$ và $6 \cdot 6 = 36$, tất cả đều là 0 trên đồng hồ.

(b) Các bình phương trên đồng hồ là $0, 1, 4, 9, 4, 1, 0, 1, 4, 9, 4, 1$ với $x = 0, 1, \ldots, 11$. Vậy $x \cdot x = x$ khi và chỉ khi $x = 0$, 1, 4 hoặc 9: bốn nghiệm.

(c) Chứng minh đi tới $(r - s)(a(r + s) + b) = 0$ với $r - s \ne 0$, rồi dùng tính chất tích bằng không để nói rằng nhân tử thứ hai bằng 0. Trên đồng hồ, bước này không đúng. Ví dụ, với $r = 4$ và $s = 0$ trong $x^2 - x = 0$, tích là $4 \cdot 3 = 12$, là 0 trên đồng hồ, nhưng không nhân tử nào bằng 0.
:::

::: hint exr:zp-babylonian
Với câu (b), gọi căn bậc hai là $m$, để $m^2 = \frac{d^2}{4} + A$. Khi đó $x + d = m + \frac{d}{2}$, và bạn có thể dùng hiệu hai bình phương.
:::

::: solution exr:zp-babylonian
(a) $x(x + 7) = 60$, nên $x^2 + 7x - 60 = (x + 12)(x - 5) = 0$. Chiều rộng là số dương, nên nó bằng 5, và chiều dài là 12.

(b) Cho $m = \sqrt{\frac{d^2}{4} + A}$ và $x = m - \frac{d}{2}$.

| Bước | Lý do |
|---|---|
| $x + d = m + \frac{d}{2}$ | cộng $d$ vào $x = m - \frac{d}{2}$ |
| $x(x + d) = (m - \frac{d}{2})(m + \frac{d}{2})$ | thay hai biểu thức vào |
| $= m^2 - \frac{d^2}{4}$ | hiệu hai bình phương |
| $= \frac{d^2}{4} + A - \frac{d^2}{4} = A$ | định nghĩa của $m$ |

Vậy $x$ là một nghiệm của $x(x + d) = A$.

(c) Cùng phép tính đó với $x = -m - \frac{d}{2}$ cho $x + d = -m + \frac{d}{2}$, và $x(x + d) = m^2 - \frac{d^2}{4} = A$. Với tấm bảng, nghiệm này là $-8.5 - 3.5 = -12$. Nó là số âm, mà cạnh của một hình chữ nhật là số dương, nên nó không trả lời bài toán.
:::
