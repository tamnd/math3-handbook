---
title: Bài tập
source: content/T1-elementary-number-theory/07-continued-fractions/exercises.md
source_hash: "35bebfb5"
translator: agent
reviewed_by: ""
---

::: exercise exr:cfr-expand-rationals {level=1}
Khai triển $355/113$, $89/55$ và $-17/5$ thành liên phân số, và liệt kê các phân số hội tụ của mỗi số.
:::

::: exercise exr:cfr-sqrt-small {level=1}
Khai triển $\sqrt 3$ và $\sqrt 7$ bằng hệ thức truy hồi của @prop:cfr-sqrt-algorithm. Liệt kê các phân số hội tụ $p/q$ của chúng với $q < 50$, và tính $p^2 - d q^2$ cho mỗi phân số.
:::

::: exercise exr:cfr-linear {level=1}
Dùng các phân số hội tụ của $43/19$ để tìm mọi nghiệm nguyên của $43x - 19y = 5$. Sau đó tìm mọi nghiệm nguyên của $89x + 55y = 1$.
:::

::: exercise exr:cfr-value {level=2}
Tìm giá trị của $[1; \overline{2, 3}]$ dưới dạng $(P + \sqrt d)/Q$.
:::

::: exercise exr:cfr-constant {level=2}
Cho $a \geq 1$ là một số nguyên. Chứng minh rằng $[a; a, a, \dots] = \bigl(a + \sqrt{a^2 + 4}\bigr)/2$. Những giá trị nào của $a$ cho $\varphi$ và $1 + \sqrt 2$?
:::

::: exercise exr:cfr-sqrt-families {level=2}
Cho $a \geq 1$ là một số nguyên. Chứng minh rằng $\sqrt{a^2 + 1} = [a; \overline{2a}]$ và $\sqrt{a^2 + 2} = [a; \overline{a, 2a}]$. Tìm một công thức tương tự cho $\sqrt{a^2 - 1}$ với $a \geq 2$.
:::

::: exercise exr:cfr-between {level=2}
Cho $p_n/q_n$ và $p_{n+1}/q_{n+1}$ là hai phân số hội tụ liên tiếp của $x$, và cho $p/q$ với $q \geq 1$ nằm thực sự giữa chúng. Chứng minh rằng $q > q_{n+1}$. Trong các phân số nằm giữa chúng, phân số nào có mẫu số nhỏ nhất?
:::

::: exercise exr:cfr-reverse {level=2}
Cho $a_0 \geq 1$. Chứng minh rằng $p_n/p_{n-1} = [a_n; a_{n-1}, \dots, a_0]$ với $n \geq 0$ và $q_n/q_{n-1} = [a_n; a_{n-1}, \dots, a_1]$ với $n \geq 1$. Kiểm tra cả hai đẳng thức cho $67/29$ với $n = 3$.
:::

::: exercise exr:cfr-periods {level=2 compute=true}
Dùng `Sqrt` để tính độ dài chu kỳ của $\sqrt d$ với mỗi số không chính phương $d \leq 10^5$. Có bao nhiêu độ dài là số lẻ? Số $d$ nào có chu kỳ dài nhất?
:::

::: exercise exr:cfr-best-converse {level=3}
Cho $x$ là số vô tỉ. Chứng minh rằng mọi xấp xỉ tốt nhất của $x$ đều là một phân số hội tụ của $x$. Phân số $p_0/q_0$ có luôn là một xấp xỉ tốt nhất không?
:::

::: exercise exr:cfr-two-consecutive {level=3}
Cho $x$ là số vô tỉ. Chứng minh rằng trong hai phân số hội tụ liên tiếp $p_n/q_n$ và $p_{n+1}/q_{n+1}$, có ít nhất một phân số thỏa mãn $|x - p/q| < 1/(2q^2)$. Hãy dùng việc $x$ nằm giữa chúng.
:::

::: exercise exr:cfr-gauss-measure {level=3}
Cho $x$ là một số ngẫu nhiên trong $(0, 1)$ sao cho $P(x \leq t) = \log_2(1 + t)$ khi $0 \leq t \leq 1$. Chứng minh rằng $1/x - \lfloor 1/x \rfloor$ có cùng phân phối. Sau đó chứng minh rằng $P(\lfloor 1/x \rfloor = k) = \log_2\bigl(1 + \frac{1}{k(k + 2)}\bigr)$. Giải thích vì sao điều này phù hợp với @prop:cfr-gauss-kuzmin.
:::

::: exercise exr:cfr-hurwitz-proof {level=4 source=hurwitz1891}
Chứng minh khẳng định thứ nhất của @prop:cfr-hurwitz: trong ba phân số hội tụ liên tiếp của $x$, có ít nhất một phân số thỏa mãn $|x - p/q| < 1/(\sqrt 5\, q^2)$. Giả sử cả $p_n/q_n$ và $p_{n+1}/q_{n+1}$ đều không thỏa mãn bất đẳng thức này. Chứng tỏ rằng $\lambda = q_{n+1}/q_n$ thỏa mãn $\lambda + 1/\lambda \leq \sqrt 5$, nên $\lambda < \varphi$. Sau đó chứng tỏ rằng khi đó $p_{n+2}/q_{n+2}$ phải thỏa mãn bất đẳng thức. Chứng minh của chính Hurwitz dùng các phân số Farey.
:::

::: exercise exr:cfr-galois {level=4 source=galois1829}
Chứng minh @prop:cfr-galois theo bốn bước. Thứ nhất, nếu $x$ rút gọn, thì $x_1$ cũng vậy. Thứ hai, nếu $x$ rút gọn, thì $a_0 = \lfloor -1/x_1' \rfloor$, nên $x_1$ xác định $x$. Thứ ba, kết hợp điều này với @thm:cfr-lagrange-periodic. Thứ tư, với $x = [\overline{a_0; \dots, a_{k-1}}]$, chứng tỏ rằng $x'$ là một nghiệm trong $(-1, 0)$ của $q_{k-1} t^2 + (q_{k-2} - p_{k-1}) t - p_{k-2}$, và lấy chuyển vị tích ma trận của @sec:cfr-convergents cho chu kỳ đảo ngược.
:::

::: exercise exr:cfr-niven {level=4 source=niven1947}
Chứng minh của Niven rằng $\pi$ là số vô tỉ. Giả sử $\pi = a/b$ với các số nguyên dương $a$ và $b$. Đặt $f(x) = x^n (a - bx)^n/n!$ và $F = f - f'' + f^{(4)} - \cdots + (-1)^n f^{(2n)}$. Chứng minh rằng $f$ và mọi đạo hàm của nó nhận giá trị nguyên tại 0 và tại $\pi$. Chứng minh rằng $\int_0^\pi f(x) \sin x \, dx = F(\pi) + F(0)$. Sau đó chứng tỏ rằng tích phân này nằm thực sự giữa 0 và 1 khi $n$ lớn.
:::
