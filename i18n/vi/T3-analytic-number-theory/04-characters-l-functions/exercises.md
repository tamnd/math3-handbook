---
title: "Bài tập"
source: content/T3-analytic-number-theory/04-characters-l-functions/exercises.md
source_hash: "22b736ce"
translator: agent
reviewed_by: ""
---

::: exercise exr:anch-mod-eight {level=1}
Một đặc trưng modulo $8$ được xác định bởi $\chi(3)$ và $\chi(5)$.

1. Hãy viết ra mọi đặc trưng modulo $8$, và dùng @lem:anch-induced để tìm những đặc trưng nguyên thủy.
2. Có bao nhiêu đặc trưng modulo $16$ là nguyên thủy? Hãy mô tả chúng bằng các giá trị tại $-1$ và $5$.
:::

::: exercise exr:anch-values {level=1}
Hãy chứng tỏ rằng mỗi giá trị của một đặc trưng modulo $q$ là $0$ hoặc một căn của đơn vị có cấp là ước của $\varphi(q)$. Hãy tìm số $m \ge 1$ nhỏ nhất với $\chi(n)^m = 1$ cho mọi đặc trưng $\chi$ modulo $63$ và mọi $n$ nguyên tố cùng nhau với $63$, rồi so sánh nó với $\varphi(63)$.
:::

::: exercise exr:anch-two-m {level=1}
Giả sử $m$ lẻ. Hãy chứng tỏ rằng không có đặc trưng nào modulo $2m$ là nguyên thủy. Không dùng @eq:anch-primitive-count.
:::

::: exercise exr:anch-mean-square {level=1}
Giả sử $c_a$ là các số phức ứng với các lớp $a$ modulo $q$. Hãy chứng tỏ rằng trung bình của $\big| \sum_a c_a \chi(a) \big|^2$ theo mọi đặc trưng $\chi$ modulo $q$ là $\sum_{\gcd(a, q) = 1} |c_a|^2$. Từ đó hãy suy ra rằng với $N < q$, trung bình của $|\sum_{n \le N} \chi(n)|^2$ theo mọi đặc trưng modulo $q$ không vượt quá $N$.
:::

::: exercise exr:anch-primitive-count {level=2}
Gọi $\varphi^*(q)$ là số các đặc trưng nguyên thủy modulo $q$, và giả sử $\sum_{d \mid q} \varphi^*(d) = \varphi(q)$ với mọi $q$.

1. Hãy dùng @thm:arf-mobius-inversion để chứng tỏ rằng $\varphi^*$ có tính nhân.
2. Hãy tìm $\varphi^*(p^k)$ và chứng minh @eq:anch-primitive-count.
:::

::: exercise exr:anch-gauss-induced {level=2}
Giả sử đặc trưng nguyên thủy $\chi^*$ modulo $f$ cảm sinh $\chi$ modulo $q$, và đặt $r = \frac qf$. Hãy chứng tỏ rằng $g(\chi) = \mu(r) \chi^*(r) g(\chi^*)$. Với những $\chi$ nào thì $g(\chi) = 0$?
:::

::: exercise exr:anch-power-solutions {level=2}
Cho $p$ là một số nguyên tố và $k \ge 1$, và đặt $d = \gcd(k, p - 1)$.

1. Hãy chứng tỏ rằng có đúng $d$ đặc trưng modulo $p$ thỏa mãn $\chi^k = \chi_0$.
2. Hãy chứng tỏ rằng với $p \nmid a$, đồng dư thức $x^k \equiv a \pmod p$ có $\sum_{\chi^k = \chi_0} \chi(a)$ nghiệm $x$ modulo $p$.
3. Với những $a$ nào modulo $13$ thì $x^4 \equiv a$ có nghiệm?
:::

::: exercise exr:anch-jacobi-sum {level=2}
Với các đặc trưng $\chi$ và $\psi$ modulo một số nguyên tố $p$, đặt $J(\chi, \psi) = \sum_{n \bmod p} \chi(n) \psi(1 - n)$. Đây là một tổng Jacobi.

1. Giả sử $\chi$, $\psi$ và $\chi\psi$ đều khác $\chi_0$. Hãy chứng tỏ rằng $J(\chi, \psi) = \frac{g(\chi) g(\psi)}{g(\chi\psi)}$ và $|J(\chi, \psi)| = \sqrt p$.
2. Giả sử $p = 4k + 1$. Hãy chứng tỏ rằng $p$ là tổng của hai số chính phương.
3. Hãy tính $J(\chi, \chi)$ với đặc trưng modulo $13$ có $\chi(2) = i$, và kiểm tra phần 2.
:::

::: exercise exr:anch-lower-sum {level=2}
Cho $\chi$ là một đặc trưng nguyên thủy modulo $q > 1$, và đặt $S(t) = \sum_{n \le t} \chi(n)$. Hãy viết $g(\chi)$ dưới dạng một tích phân của $S(t)$ trên $[0, q]$, và chứng tỏ rằng $|S(t)| \ge \frac{\sqrt q}{2\pi}$ với một $t$ nào đó.
:::

::: exercise exr:anch-l-one-odd {level=2}
Cho $\chi$ là một đặc trưng nguyên thủy lẻ modulo $q$. Hãy dùng phương trình hàm và @prop:anch-continuation để chứng tỏ rằng $L(1, \chi) = \frac{\pi i \, g(\chi)}{q^2} \sum_{a = 1}^q a \bar\chi(a)$. Hãy tìm $L(1, \chi_{-7})$. (Với $\chi_D$, T2 diễn giải tổng này theo số lớp.)
:::

::: exercise exr:anch-negative-values {level=2}
Cho $\chi$ là một đặc trưng modulo $q$, nguyên thủy hoặc không, và cho $n \ge 0$ là một số nguyên.

1. Hãy chứng tỏ rằng $L(-n, \chi) = 0$ nếu $\chi(-1) = (-1)^n$, trừ trường hợp $n = 0$ và $q = 1$.
2. Hãy chứng tỏ rằng $L(-n, \chi) \neq 0$ nếu $\chi(-1) = (-1)^{n + 1}$ và $n \ge 1$.
3. Hãy tìm một đặc trưng lẻ $\chi$ với $L(0, \chi) = 0$.
:::

::: exercise exr:anch-pv-even {level=3}
Cho $\chi$ là một đặc trưng nguyên thủy chẵn modulo $q > 1$, và đặt $S = \sum_{n \le N} \chi(n)$ với $1 \le N < q$.

1. Hãy chứng tỏ rằng $S = \frac{1}{2 g(\bar\chi)} \sum_{a = 1}^{q - 1} \bar\chi(a) \frac{\sin(\pi a m/q)}{\sin(\pi a/q)}$ với $m = 2N + 1$. Từ đó hãy suy ra rằng $|S| < \frac1\pi \sqrt q \log \frac{4q}{\pi}$.
2. Hãy cải thiện kết quả này thành $|S| \le \frac{2}{\pi^2} \sqrt q \log q + O(\sqrt q)$ với một hằng số tuyệt đối. Bạn có thể dùng $|\sin x| = \frac2\pi - \frac4\pi \sum_{k \ge 1} \frac{\cos 2kx}{4k^2 - 1}$ và $\frac{\sin^2 lx}{\sin x} = \sum_{j = 1}^l \sin (2j - 1)x$.
:::

::: exercise exr:anch-gauss-squares {level=3}
Cho $p$ là một số nguyên tố lẻ, và với $p \nmid c$ đặt $K(c) = \sum_{ab \equiv c} e(\frac{a + b}{p})$, trong đó $a$ và $b$ chạy qua các lớp modulo $p$ với $ab \equiv c$.

1. Hãy chứng tỏ rằng $\sum_\chi g(\chi)^2 = (p - 1) K(1)$, trong đó $\chi$ chạy qua mọi đặc trưng modulo $p$.
2. Hãy kiểm tra điều này với $p = 7$, khi đó $K(1) = 2.0489$.
3. Hãy chứng tỏ rằng $\sum_{c = 1}^{p - 1} |K(c)|^2 = p^2 - p - 1$. Vậy $|K(c)| < p$ với mọi $c$.
:::

::: exercise exr:anch-hurwitz-functional {level=3}
Bài tập này cho phương trình hàm của $L(s, \chi)$ mà không dùng hàm theta. Cho $0 < a \le 1$.

1. Hãy chứng tỏ rằng $\zeta(s, a) = - \frac{s(s + 1)}{2} \int_0^\infty \tilde B_2(v - a) \, v^{-s - 2} \, dv$ với $-2 < \sigma < -1$, trong đó tích phân là một giới hạn trên $[0, T]$ khi $T \to \infty$.
2. Bạn có thể dùng $\int_0^\infty v^{w - 1} e^{\pm iv} \, dv = \Gamma(w) e^{\pm \pi i w/2}$ với $0 < \operatorname{Re} w < 1$. Hãy thay chuỗi $\tilde B_2(x) = \frac{1}{\pi^2} \sum_{n \ge 1} \frac{\cos 2\pi nx}{n^2}$ vào và chứng tỏ rằng với $-2 < \sigma < -1$
$$ \zeta(s, a) = \frac{\Gamma(1 - s)}{(2\pi)^{1 - s}} \sum_{n = 1}^\infty \frac{e^{-\pi i (1 - s)/2} \, e(na) + e^{\pi i (1 - s)/2} \, e(-na)}{n^{1 - s}} . $$
3. Giả sử $\chi$ nguyên thủy modulo $q > 1$. Hãy suy ra @eq:anch-l-asymmetric.
:::

::: exercise exr:anch-off-line {level=4 source=davenportheilbronn1936}
Gọi $\chi$ là đặc trưng modulo $5$ với $\chi(2) = i$, và đặt $\kappa = \tan(\frac12 \arg W(\chi)) = 0.284079\ldots$ Đặt $f(s) = \frac{1 - i\kappa}{2} L(s, \chi) + \frac{1 + i\kappa}{2} L(s, \bar\chi)$.

1. Hãy chứng tỏ rằng $f(s) = \sum c_n n^{-s}$ với $c_n = 1, \kappa, -\kappa, -1, 0$ khi $n \equiv 1, 2, 3, 4, 5$ modulo $5$, và $f$ có một phương trình hàm với $s$ và $1 - s$, giống như $L(s, \chi_{-4})$.
2. Hãy dùng máy tính để tìm một không điểm của $f$ ở gần $0.81 + 85.70 i$. Bạn chắc chắn tới mức nào rằng nó không nằm trên đường tới hạn?
3. Hãy đọc về những hàm loại này trong các bài báo của Davenport và Heilbronn. Tính chất nào của $L(s, \chi)$ mà $f$ không có?
:::

::: exercise exr:anch-schur {level=4 source=schur1918}
Hãy đọc bài viết ngắn của Schur về bất đẳng thức này, hoặc Chương 23 trong cuốn sách của Davenport. Sau đó hãy chứng minh bất đẳng thức theo cách ngắn sau đây cho một đặc trưng nguyên thủy $\chi$ modulo $q > 1$ và $S = \sum_{n \le N} \chi(n)$.

1. Hãy chứng tỏ rằng $|S| \le \frac{2}{\sqrt q} \sum_{1 \le a < q/2} \frac{1}{\sin(\pi a/q)}$.
2. Hãy dùng $\sin \pi x \ge 2x$ với $0 \le x \le \frac12$ và $\frac1a < \log \frac{2a + 1}{2a - 1}$ để được $|S| < \sqrt q \log q$.
:::

::: exercise exr:anch-compute {level=2 compute=true}
Với một số nguyên tố lẻ $p$, gọi $M(p)$ là giá trị lớn nhất của $\big| \sum_{n \le x} \big( \frac np \big) \big|$ theo $x$. Hãy tính $r(p) = \frac{M(p)}{\sqrt p}$ với mọi số nguyên tố lẻ $p \le 10^5$. Hãy so sánh các giá trị trung bình ứng với các số nguyên tố dạng $4k + 1$ và dạng $4k + 3$. Bạn có giải thích được sự khác nhau không?
:::

::: exercise exr:anch-lean {level=2 lean=true}
Trong Mathlib, một đặc trưng modulo $q$ là một `DirichletCharacter ℂ q`, tức là một hàm trên `ZMod q`, và đặc trưng chính là `1`. Hãy chứng minh trong Lean rằng tổng của một đặc trưng $\chi \neq \chi_0$ trên một hệ thặng dư đầy đủ bằng $0$, như trong chứng minh của @thm:anch-orthogonality.
:::

## Thảo luận

- Hãy giải thích cho một người bạn vì sao các số phức giúp ta đếm các số nguyên tố có chữ số tận cùng là $7$.
- Hãy giảng cho người khác sự khác nhau giữa chu kỳ nhỏ nhất và dẫn tử của một đặc trưng.
- Dự án: với một vài $q \le 50$, hãy vẽ các tổng riêng của mọi đặc trưng nguyên thủy modulo $q$ thành các đường đi trong mặt phẳng. Hãy so sánh các đặc trưng chẵn và lẻ.
