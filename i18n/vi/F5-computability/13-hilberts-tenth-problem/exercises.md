---
title: "Bài tập"
source: content/F5-computability/13-hilberts-tenth-problem/exercises.md
source_hash: "401b5be0"
translator: agent
reviewed_by: ""
---

::: exercise exr:mrdp-odd-composites {level=1}
Hãy chứng minh rằng tập các hợp số lẻ là Diophantus. Hãy đưa ra một phương trình đa thức cho tập đó.
:::

::: exercise exr:mrdp-order {level=1}
Hãy chứng minh rằng $x \le y$ là một quan hệ Diophantus, và $z = \max(x, y)$ và $z = \min(x, y)$ cũng vậy.
:::

::: exercise exr:mrdp-descent {level=1}
Cặp $(97, 56)$ là một nghiệm của $x^2 - 3 y^2 = 1$. Hãy áp dụng bước hạ của @thm:mrdp-pell-solutions cho tới khi bạn tới $(1, 0)$. Chỉ số $n$ của $(97, 56)$ là bao nhiêu?
:::

::: exercise exr:mrdp-coprime {level=2}
Hãy chứng minh rằng $\{ (a, b) : \gcd(a, b) = 1 \}$ là Diophantus. Hãy xét riêng trường hợp $a = 0$ hoặc $b = 0$.
:::

::: exercise exr:mrdp-not-divides {level=2}
Hãy chứng minh rằng quan hệ “$x$ không chia hết $y$” là Diophantus. Hãy cẩn thận với $x = 0$.
:::

::: exercise exr:mrdp-double {level=2}
Hãy dùng các công thức cộng để chứng minh $x_{2n} = 2 x_n^2 - 1$ và $y_{2n} = 2 x_n y_n$. Hãy tính $x_6(2)$ và $y_6(2)$ từ $x_3(2) = 26$ và $y_3(2) = 15$.
:::

::: exercise exr:mrdp-mod-a {level=2}
Hãy chứng minh rằng $x_n(a) \equiv 1 \pmod{a - 1}$ và $x_n(a) \equiv (-1)^n \pmod{a + 1}$ với mọi $n$.
:::

::: exercise exr:mrdp-power-two {level=2}
Hãy chứng minh rằng tập các số không phải là lũy thừa của $2$ là Diophantus. Sau đó, với @thm:mrdp-exponential, hãy chứng minh rằng các lũy thừa của $2$ cũng tạo thành một tập Diophantus.
:::

::: exercise exr:mrdp-primes-bounded {level=2}
Hãy chứng minh rằng các số nguyên tố tạo thành một tập Diophantus nhờ @cor:mrdp-bounded và @exr:mrdp-not-divides, không dùng định lý Wilson hay @thm:mrdp-mrdp.
:::

::: exercise exr:mrdp-register-small {level=2}
Chương trình một dòng $\mathrm{dec}(1, 2)$ ở dạng chuẩn. Với đầu vào $x = 3$, hãy viết ra $s$, giá trị $K$ nhỏ nhất của @alg:mrdp-arithmetize, và các số $I$, $R_1$, $Z_1$, $L_1$, $L_2$, $M_1$. Hãy kiểm tra điều kiện (9) của @prop:mrdp-register.
:::

::: exercise exr:mrdp-pell-units {level=3}
Hãy đưa ra một chứng minh thứ hai cho @thm:mrdp-pell-solutions. Hãy chứng minh rằng một nghiệm $(x, y) \ne (1, 0)$ trong $\mathbb{N}^2$ có $x + y \sqrt{d} \ge a + \sqrt{d}$. Sau đó hãy chứng minh rằng $x + y \sqrt{d}$ nằm trong một khoảng $[\varepsilon^n, \varepsilon^{n + 1})$ nào đó với $\varepsilon = a + \sqrt{d}$, rồi chia cho $\varepsilon^n$.
:::

::: exercise exr:mrdp-gcd-y {level=3}
Hãy chứng minh rằng $\gcd(y_m, y_n) = y_{\gcd(m, n)}$ với dãy Pell của mọi $a \ge 2$.
:::

::: exercise exr:mrdp-infinitely-many {level=3}
Hãy chứng minh rằng không có thuật toán nào quyết định được một phương trình đa thức với hệ số nguyên có vô số nghiệm trong $\mathbb{N}$ hay không.
:::

::: exercise exr:mrdp-positive {level=3}
Hãy chứng minh rằng không có thuật toán nào quyết định được một phương trình đa thức với hệ số nguyên có nghiệm trong các số nguyên dương hay không.
:::

::: exercise exr:mrdp-matiyasevich1970 {level=4 source=matiyasevich1970}
Matiyasevich dùng các số Fibonacci $F_0 = 0$, $F_1 = 1$, $F_{n + 2} = F_{n + 1} + F_n$. Hãy chứng minh rằng $F_{n + 1}^2 - F_{n + 1} F_n - F_n^2 = (-1)^n$, và các nghiệm trong $\mathbb{N}$ của $y^2 - xy - x^2 = \pm 1$ với $x \le y$ là các cặp $(F_n, F_{n + 1})$. Sau đó hãy chứng minh rằng $F_n^2 \mid F_m$ kéo theo $F_n \mid m$ với $n \ge 3$.
:::

::: exercise exr:mrdp-davis1973 {level=3 source=davis1973}
Davis chứng minh rằng các số nguyên tố là Diophantus từ $p > 1$ và $\gcd((p - 1)!, p) = 1$. Hãy thực hiện điều này với @prop:mrdp-binomial. Hãy chứng minh rằng tập các $p$ mà $p$ và $p + 2$ đều là số nguyên tố là Diophantus. Vì sao điều này không quyết định được có vô số cặp số nguyên tố sinh đôi hay không?
:::

::: exercise exr:mrdp-compute {level=2 compute=true}
Hãy dùng gói Go `examples/F5/dioph`.

1. Hãy chạy `CheckPell(a, 50)` với $2 \le a \le 20$. Nó kiểm tra những phần nào của @prop:mrdp-congruences?
2. Hãy chạy `Arithmetize` trên `EvenNormal` với các đầu vào $0, 2, \dots, 10$, và chạy `Check` trên mỗi kết quả. $s$ phụ thuộc vào $x$ như thế nào?
3. Hãy đổi một chữ số của $R_1$ cho đầu vào $4$ rồi chạy `Check`. Điều kiện nào không thỏa?
:::

::: exercise exr:mrdp-lean {level=2 lean=true}
Trong Lean với Mathlib, hãy chứng minh `(26 : ℤ) ^ 2 - 3 * 15 ^ 2 = 1` bằng `norm_num`. Sau đó hãy dùng `Pell.pell_eq` để chứng minh đẳng thức $x_n^2 - 3 y_n^2 = 1$ với mọi cặp `Pell.xn` và `Pell.yn` với $a = 2$.
:::

::: lean exr:mrdp-lean
:::
