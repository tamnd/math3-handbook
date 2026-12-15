---
title: Tóm tắt
source: content/N1-calculus/09-taylor/summary.md
source_hash: "4e5ed6fb"
translator: agent
reviewed_by: ""
---

- Đa thức Taylor $T_n(x) = \sum_{k \le n} f^{(k)}(a)(x - a)^k/k!$ là đa thức duy nhất có bậc không quá $n$ có cùng các đạo hàm với $f$ tại $a$ tới cấp $n$ (@def:taylor-polynomial). Phần dư là $R_n = f - T_n$ (@def:taylor-remainder).
- Nếu $f$ khả vi $n + 1$ lần thì $R_n(x) = f^{(n+1)}(\xi)(x - a)^{n+1}/(n+1)!$ với một $\xi$ nào đó giữa $a$ và $x$ (@thm:taylor-lagrange). Dạng Cauchy là $R_n(x) = f^{(n+1)}(\xi)(x - \xi)^n (x - a)/n!$ (@thm:taylor-cauchy).
- Nếu $|f^{(n+1)}| \le M$ giữa $a$ và $x$ thì $|R_n(x)| \le M |x - a|^{n+1}/(n+1)!$ (@cor:tay-bound). Điều này cho $e$, các căn bậc hai và các giá trị của $\sin$ với sai số đã được chứng minh.
- Nếu $f'(c) = 0$ và $f''(c) > 0$ thì $c$ là một điểm cực tiểu địa phương ngặt; nếu $f''(c) < 0$ thì $c$ là một điểm cực đại địa phương ngặt (@thm:second-derivative-test). Nếu $f''(c) = 0$, tiêu chuẩn không cho biết gì.
- $f(x) = o(g(x))$ khi $x \to a$ nghĩa là $f$ nhỏ so với $g$ ở gần $a$ (@def:little-o-at-point). Nếu $f^{(n)}(a)$ tồn tại thì $f(x) = T_n(x) + o\big((x - a)^n\big)$ (@thm:taylor-peano), và $T_n$ là đa thức duy nhất có bậc không quá $n$ có tính chất này (@prop:taylor-uniqueness).
- Hàm $\exp(-1/x^2)$ là hàm trơn, và mọi đạo hàm của nó tại 0 đều bằng 0 (@ex:tay-flat). Chuỗi Taylor của nó tại 0 hội tụ, nhưng không hội tụ về hàm đó.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $T_{n}$ | đa thức Taylor bậc $n$ của $f$ tại $a$ | @sec:tay-polynomial |
| $R_{n}$ | phần dư $f - T_n$ | @sec:tay-polynomial |
| $o(g)$ | một hàm nhỏ so với $g$ ở gần một điểm | @sec:tay-little-o |
| $O(g)$ | một hàm không vượt quá một hằng số nhân với $g$ ở gần một điểm | @sec:tay-little-o |
