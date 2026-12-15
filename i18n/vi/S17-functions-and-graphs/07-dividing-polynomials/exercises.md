---
title: "Bài tập"
source: content/S17-functions-and-graphs/07-dividing-polynomials/exercises.md
source_hash: "ac6ce92a"
translator: agent
reviewed_by: ""
---

::: exercise exr:pdiv-long-basic {level=1}
Chia theo cột. Cho biết thương và dư.

(a) $x^2 + 8x + 15$ cho $x + 3$ (b) $x^3 - 3x^2 + 5x - 2$ cho $x - 1$ (c) $2x^3 + x^2 - 5$ cho $x - 2$ (d) $x^3 + 27$ cho $x + 3$
:::

::: exercise exr:pdiv-synthetic-basic {level=1}
Chia theo sơ đồ Horner. Cho biết thương và dư.

(a) $x^3 - 4x^2 + x + 6$ cho $x - 2$ (b) $2x^4 - x^2 + 3$ cho $x + 1$ (c) $x^5 - 1$ cho $x - 1$
:::

::: exercise exr:pdiv-check {level=1}
Chứng minh bằng phép nhân rằng $3x^3 - 2x^2 + x - 5 = (x - 1)\left(3x^2 + x + 2\right) - 3$. Thương và dư của $3x^3 - 2x^2 + x - 5$ chia cho $x - 1$ là gì? Vì sao?
:::

::: exercise exr:pdiv-which-remainder {level=1}
Đa thức nào trong các đa thức sau có thể là dư của một phép chia cho $x^2 - 4$? Hãy giải thích.

(a) $7$ (b) $3x - 1$ (c) $x^2$ (d) $0$ (e) $x^3 - x$
:::

::: exercise exr:pdiv-proper-form {level=1}
Viết thành một đa thức cộng với một phân thức thực sự.

(a) $\dfrac{x^2 + 3x + 5}{x + 1}$ (b) $\dfrac{2x^2 - x}{x - 3}$ (c) $\dfrac{x^3 + 2}{x^2 + 1}$
:::

::: exercise exr:pdiv-degrees {level=1}
Một đa thức $p$ bậc 9 có hệ số cao nhất 6 được chia cho một đa thức $d$ bậc 4 có hệ số cao nhất 3.

(a) Cho biết bậc và hệ số cao nhất của thương.

(b) Dư có thể có những bậc nào?

(c) Thương và dư là gì nếu thay vào đó $d$ có bậc 10?
:::

::: exercise exr:pdiv-quadratic-divisor {level=2}
Chia theo cột. Kiểm tra mỗi kết quả bằng phép nhân.

(a) $x^4 + 2x^3 - x + 1$ cho $x^2 + x - 1$ (b) $2x^3 + x^2 + 3$ cho $x^2 + x + 1$
:::

::: exercise exr:pdiv-linear-divisor {level=2}
Chia theo sơ đồ Horner và @prop:pdiv-linear-divisor.

(a) $4x^3 - 2x^2 + 6x - 1$ cho $2x - 1$ (b) $2x^2 - 3x + 4$ cho $2x + 1$
:::

::: exercise exr:pdiv-two-ways {level=2}
Chia $x^3 + 3x^2 + 3x + 5$ cho $x + 1$ theo ba cách: chia theo cột, chia theo sơ đồ Horner, và dùng khai triển của $(x + 1)^3$. Ở đây cách nào nhanh nhất?
:::

::: exercise exr:pdiv-find-k {level=2}
(a) Tìm số $k$ sao cho $x^3 + kx^2 - 4x + 12$ chia hết cho $x - 2$. Hãy dùng sơ đồ Horner với chữ $k$.

(b) Với $k$ này, hãy viết đa thức thành tích của ba nhân tử bậc 1.
:::

::: exercise exr:pdiv-integer-values {level=2}
Tìm mọi số nguyên $n$ sao cho $\dfrac{n^2 + 2n + 5}{n + 1}$ là một số nguyên.
:::

::: exercise exr:pdiv-gcd-compute {level=2}
Tìm ước chung lớn nhất bằng thuật toán Euclid.

(a) $x^3 - 1$ và $x^2 - 1$ (b) $x^4 - 1$ và $x^3 + 2x^2 + 2x + 1$
:::

::: exercise exr:pdiv-common-root {level=2}
Tìm ước chung lớn nhất của $x^3 - 3x + 2$ và $x^3 - x^2 - x + 1$, và các nghiệm chung của chúng.
:::

::: exercise exr:pdiv-close-line {level=2}
(a) Với những $x > 1$ nào thì khoảng cách giữa $\dfrac{x^2 + 1}{x - 1}$ và $x + 1$ nhỏ hơn $0.01$?

(b) Với những $x > -1$ nào thì $\dfrac{2x + 3}{x + 1}$ cách 2 không quá $0.001$?
:::

::: exercise exr:pdiv-same-remainder {level=3}
Cho $d \ne 0$. Chứng minh rằng $p$ và $s$ có cùng dư khi chia cho $d$ khi và chỉ khi $p - s$ chia hết cho $d$.
:::

::: exercise exr:pdiv-high-power {level=3}
Tìm dư của $x^{100}$ khi chia cho $x^2 - 1$, và dư của $x^{101}$ khi chia cho $x^2 - 1$. Gợi ý: $y^{50} - 1$ chia hết cho $y - 1$.
:::

::: exercise exr:pdiv-find-ab {level=3}
Tìm các số $a$ và $b$ sao cho $x^4 + ax^2 + b$ chia hết cho $x^2 + x + 1$.
:::

::: exercise exr:pdiv-combination {level=3}
(a) Tìm các đa thức $u$ và $v$ với $u(x)\left(x^2 + 1\right) + v(x)\,(x + 1) = 1$. Hãy dùng phép chia $x^2 + 1$ cho $x + 1$.

(b) Dùng (a), hãy giải thích vì sao $x^2 + 1$ và $x + 1$ không có nghiệm chung.
:::

::: exercise exr:pdiv-proper-bound {level=3}
(a) Chứng minh rằng $\left|\dfrac{x}{x^2 + 1}\right| \le \dfrac{1}{2}$ với mọi số $x$. Gợi ý: $(|x| - 1)^2 \ge 0$.

(b) Chứng minh rằng $\left|\dfrac{x}{x^2 + 1}\right| < 0.01$ với $|x| > 100$.
:::

::: exercise exr:pdiv-cube-trick {level=4 source=rusczyk2008}
Tìm dư của $x^{100} + x^{50} + x^{10} + 1$ khi chia cho $x^2 + x + 1$. Gợi ý: trước hết hãy chứng minh rằng $x^3 - 1$ chia hết cho $x^2 + x + 1$, rồi chứng minh rằng $x^{3k} - 1$ chia hết cho $x^2 + x + 1$ với mọi số tự nhiên $k \ge 1$.
:::

## Cùng trao đổi

1. Bạn của bạn nói: “Phép chia đa thức theo cột là phép chia số theo cột mà không có nhớ.” Hãy tìm một ví dụ ủng hộ câu này.
2. Vì sao dư của một phép chia cho $x - a$ luôn là một số? Hãy giải thích bằng bậc, rồi bằng sơ đồ Horner.
3. Hãy so sánh định lí về phép chia cho các số tự nhiên và cho các đa thức. Trong mỗi trường hợp, điều gì làm cho dư “nhỏ”?
4. Dự án: Lập một bảng tính thực hiện phép chia cho $x - a$ theo sơ đồ Horner. Chia $x^5 - 1$, $x^6 - 1$ và $x^{10} - 1$ cho $x - 1$. Bạn thấy quy luật gì trong các thương?
