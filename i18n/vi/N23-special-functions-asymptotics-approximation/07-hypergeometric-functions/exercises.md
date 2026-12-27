---
title: "Bài tập"
source: content/N23-special-functions-asymptotics-approximation/07-hypergeometric-functions/exercises.md
source_hash: "bc558907"
translator: agent
reviewed_by: ""
---

::: exercise exr:hygf-arctan {level=1}
1. Cho $|z| < 1$. Từ tỉ số của hai số hạng liên tiếp, chỉ ra rằng $\frac12 \operatorname{Log} \frac{1 + z}{1 - z} = z \, F(\frac12, 1; \frac32; z^2)$. Suy ra công thức cho $\arctan z$ trong @ex:hygf-arctan.
2. Tính $\ln 2$ từ công thức thứ nhất với $z = \frac13$ và bốn số hạng.
3. Dùng phép biến đổi Pfaff để chỉ ra rằng, với $x$ thực,
$$ \arctan x = \frac{x}{1 + x^2} \sum_{n=0}^{\infty} \frac{2^{2n} (n!)^2}{(2n + 1)!} \Big( \frac{x^2}{1 + x^2} \Big)^n , $$
và tính $\arctan \frac12$ bằng bốn số hạng.
:::

::: exercise exr:hygf-derivative {level=1}
1. Chỉ ra rằng $\frac{d}{dz} F(a, b; c; z) = \frac{ab}{c} F(a + 1, b + 1; c + 1; z)$ trên $\mathbb{C} \setminus [1, \infty)$, và tìm đạo hàm cấp $n$.
2. Viết $\frac{dK}{dk}$ của tích phân eliptic $K(k)$ thành một giá trị của $F$.
:::

::: exercise exr:hygf-erf {level=1}
1. Chỉ ra rằng $\operatorname{erf} x = \frac{2x}{\sqrt\pi} \, M(\frac12, \frac32, -x^2)$ với mọi $x \in \mathbb{R}$.
2. Viết $\int_0^x e^{t^2} \, dt$ qua $M$. Tích phân này có dáng điệu như thế nào khi $x \to \infty$?
:::

::: exercise exr:hygf-incomplete {level=1}
Cho $\operatorname{Re} a > 0$ và $x > 0$, và cho $\gamma(a, x)$ và $\Gamma(a, x)$ là các hàm gamma không đầy đủ của @def:gmfn-incomplete.

1. Chỉ ra rằng $\gamma(a, x) = \frac{x^a}{a} M(a, a + 1, -x) = \frac{x^a}{a} \, e^{-x} M(1, a + 1, x)$.
2. Chỉ ra rằng $\Gamma(a, x) = x^a e^{-x} \, U(1, a + 1, x)$, và tìm khai triển của $\Gamma(a, x)$ khi $x \to \infty$.
:::

::: exercise exr:hygf-legendre-poly {level=2}
Cho $P_n$ là đa thức Legendre của @def:frob-legendre-poly.

1. Dùng phương trình vi phân, chỉ ra rằng $P_n(x) = F(-n, n + 1; 1; \frac{1 - x}{2})$.
2. Tìm $P_n(-1)$ bằng tổng Vandermonde.
3. Chỉ ra rằng $P_n(x) = 2^{-n} \sum_{k=0}^{n} \binom nk^2 (x - 1)^k (x + 1)^{n-k}$.
:::

::: exercise exr:hygf-hermite {level=2}
Cho $H_n(x) = (-1)^n e^{x^2} \frac{d^n}{dx^n} e^{-x^2}$ là các đa thức Hermite của @exr:frob-hermite-recurrence. Với $n \ge 0$, chỉ ra rằng
$$ H_{2n}(x) = (-1)^n \, \frac{(2n)!}{n!} \, M \big( -n, \tfrac12, x^2 \big) , \qquad H_{2n+1}(x) = (-1)^n \, \frac{(2n + 1)!}{n!} \, 2x \, M \big( -n, \tfrac32, x^2 \big) . $$
:::

::: exercise exr:hygf-powers {level=2}
Cho $a \in \mathbb{C}$.

1. Chỉ ra rằng với mọi $z$ thực
$$ F \big( a, -a; \tfrac12; -z^2 \big) = \frac12 \Big( \big( \sqrt{1 + z^2} + z \big)^{2a} + \big( \sqrt{1 + z^2} - z \big)^{2a} \Big) . $$
2. Chỉ ra rằng $F(a, -a; \frac12; \sin^2 \varphi) = \cos 2a \varphi$ với $|\varphi| < \frac\pi2$.
3. Suy ra rằng $\cos n\varphi = F(-n, n; \frac12; \frac{1 - \cos \varphi}{2})$ với mỗi số nguyên $n \ge 0$ và mỗi số thực $\varphi$. Đây là đa thức nào khi $n = 3$?
:::

::: exercise exr:hygf-ellipse {level=2}
Một elip có các bán trục $\alpha \ge \beta > 0$ và độ dài $4 \alpha E(e)$, trong đó $E(k) = \int_0^{\pi/2} \sqrt{1 - k^2 \sin^2 \varphi} \, d\varphi$ và $e^2 = 1 - \frac{\beta^2}{\alpha^2}$ (@eq:ell-legendre-k). Đặt $h = \frac{\alpha - \beta}{\alpha + \beta}$.

1. Chỉ ra rằng độ dài bằng $2 \pi \alpha \, F(-\frac12, \frac12; 1; e^2)$.
2. Chỉ ra rằng độ dài cũng bằng $\pi (\alpha + \beta) \, F(-\frac12, -\frac12; 1; h^2)$.
3. Tính độ dài với $\alpha = 2$, $\beta = 1$ bằng bốn số hạng của chuỗi thứ hai. Công thức thứ hai nói lên điều gì khi $\beta \to 0$?
:::

::: exercise exr:hygf-kummer-sum {level=2}
Cho $a - b + 1 \notin \{0, -1, -2, \dots\}$. Giá trị $F(a, b; a - b + 1; -1)$ là giá trị của thác triển tại $-1$.

1. Với $\operatorname{Re} a > 0$ và $\operatorname{Re} b < 1$, dùng tích phân Euler để chỉ ra rằng
$$ F(a, b; a - b + 1; -1) = \frac{\Gamma(a - b + 1) \, \Gamma(\frac a2 + 1)}{\Gamma(a + 1) \, \Gamma(\frac a2 - b + 1)} . $$
2. Chỉ ra rằng với mọi $a$ và $b$ thỏa mãn $a - b + 1 \notin \{0, -1, -2, \dots\}$, giá trị này là
$$ \frac{\sqrt\pi \; \Gamma(a - b + 1)}{2^a \, \Gamma(\frac{a + 1}{2}) \, \Gamma(\frac a2 - b + 1)} . $$ {#eq:hygf-kummer-sum}
3. Tìm $\sum_{k=0}^{n} (-1)^k \binom nk^2$.
:::

::: exercise exr:hygf-gauss-second {level=2}
Cho $\frac{a + b + 1}{2} \notin \{0, -1, -2, \dots\}$.

1. Dùng phép biến đổi Pfaff và @eq:hygf-kummer-sum để chỉ ra rằng
$$ F \Big( a, b; \frac{a + b + 1}{2}; \frac12 \Big) = \frac{\sqrt\pi \; \Gamma(\frac{a + b + 1}{2})}{\Gamma(\frac{a + 1}{2}) \, \Gamma(\frac{b + 1}{2})} . $$
2. Tìm $K(\frac{1}{\sqrt2})$ theo cách này.
:::

::: exercise exr:hygf-binomial {level=2}
Cho $m, n, r \ge 0$ là các số nguyên. Chỉ ra rằng
$$ \sum_{k=0}^{n} (-1)^k \binom nk \binom{m + k}{r} = (-1)^n \binom{m}{r - n} , $$
trong đó $\binom{m}{j} = 0$ với $j < 0$. Hãy chú ý đến trường hợp $m < r$, khi số hạng đầu tiên bằng 0.
:::

::: exercise exr:hygf-wronskian {level=2}
Cho $\operatorname{Re} a > 0$ và $c \notin \{0, -1, -2, \dots\}$. Ta viết $M = M(a, c, z)$ và $U = U(a, c, z)$ với $\operatorname{Re} z > 0$.

1. Chỉ ra rằng $U'(a, c, z) = -a \, U(a + 1, c + 1, z)$, và tìm $M'$.
2. Chỉ ra rằng $M U' - M' U = -\frac{\Gamma(c)}{\Gamma(a)} \, z^{-c} e^z$.
3. Cho $w$ là một nghiệm của @eq:hygf-kummer-equation trên $(0, \infty)$ với $e^{-x} x^{c-a} w(x) \to 0$ khi $x \to \infty$. Chỉ ra rằng $w$ là một bội hằng số của $U$.
:::

::: exercise exr:hygf-legendre-relation {level=3}
Với $0 < k < 1$, đặt $k' = \sqrt{1 - k^2}$, và cho $E(k)$ là tích phân trong @exr:hygf-ellipse. Chứng minh hệ thức Legendre
$$ E(k) \, K(k') + E(k') \, K(k) - K(k) \, K(k') = \frac\pi2 . $$

1. Chỉ ra rằng $\frac{dE}{dk} = \frac{E - K}{k}$ và $\frac{dK}{dk} = \frac{E - k'^2 K}{k k'^2}$.
2. Chỉ ra rằng đạo hàm của vế trái bằng 0.
3. Tìm hằng số từ giới hạn khi $k \to 0$.
4. Tính $E(\frac{1}{\sqrt2})$ từ $K(\frac{1}{\sqrt2}) = 1.8540746773$.

@exr:ell-legendre có một dạng khác của hệ thức này, với một chứng minh bằng tích phân trên một chu tuyến.
:::

::: exercise exr:hygf-cubes {level=3}
Với các số nguyên $a, b, c \ge 0$ và $k \in \mathbb{Z}$, đặt
$$ T_c(k) = \frac{(-1)^k}{(a + k)! \, (a - k)! \, (b + k)! \, (b - k)! \, (c + k)! \, (c - k)!} , $$
trong đó $\frac{1}{m!} = 0$ với mỗi số nguyên $m < 0$. Chỉ có hữu hạn số $T_c(k)$ khác 0.

1. Đặt $C = c + 1$ và $G(k) = -\frac12 (a + k)(b + k)(C + k) \, T_C(k)$. Chỉ ra rằng
$$ C (a + C)(b + C) \, T_C(k) - (a + b + C) \, T_c(k) = G(k + 1) - G(k) . $$
2. Suy ra rằng $\sum_k T_c(k) = \frac{(a + b + c)!}{a! \, b! \, c! \, (a + b)! \, (b + c)! \, (c + a)!}$.
3. Suy ra rằng $\sum_{k=0}^{2n} (-1)^k \binom{2n}{k}^3 = (-1)^n \, \frac{(3n)!}{(n!)^3}$ với $n \ge 0$.
:::

::: exercise exr:hygf-triangle {level=3}
Cho $\lambda, \mu, \nu > 0$ với $\lambda + \mu + \nu < 1$. Đặt $b = \frac12 (1 - \lambda - \mu - \nu)$, $a = b + \nu$ và $c = 1 - \lambda$. Gọi $\mathbb{H}$ là nửa mặt phẳng trên mở, và đặt
$$ f(z) = F(a, b; c; z) , \qquad g(z) = z^{1-c} F(a - c + 1, b - c + 1; 2 - c; z) , \qquad s(z) = \frac{g(z)}{f(z)} . $$
Chỉ ra rằng $s$ là một song ánh từ $\mathbb{H}$ lên phần trong của một tam giác. Các cạnh của tam giác này là hai đoạn thẳng và một cung tròn, và các góc của tam giác là $\pi \lambda$, $\pi \mu$ và $\pi \nu$ tại các điểm $s(0)$, $s(1)$ và $s(\infty)$.

1. Chỉ ra rằng $c - a - b = \mu$, rằng $f$ không có không điểm nào trong $\mathbb{H}$, và rằng $f$ và $g$ có các giới hạn liên tục tại mỗi điểm thực. Các giới hạn của $f$ khác 0. Chỉ ra rằng $s$ có một giới hạn tại vô cùng.
2. Chỉ ra rằng $f g' - f' g = (1 - c) \, z^{-c} (1 - z)^{c - a - b - 1}$. Ảnh của $(-\infty, 0)$ và của $(0, 1)$ là gì?
3. Chỉ ra rằng ảnh của $(1, \infty)$ là một cung tròn. Tiếp tuyến của cung này quay một góc bao nhiêu?
4. Hoàn tất chứng minh bằng nguyên lý acgumen.
:::

::: exercise exr:hygf-apery {level=4 source=apery1979}
Để chứng minh rằng $\zeta(3)$ là số vô tỉ, Apéry dùng các số nguyên $u_n = \sum_{k=0}^{n} \binom nk^2 \binom{n + k}{k}^2$.

1. Viết $u_n$ thành một giá trị của một ${}_4F_3$ tại 1.
2. Đặt $\lambda(n, k) = \binom nk^2 \binom{n + k}{k}^2$, với $\lambda(n, k) = 0$ khi $k < 0$ và khi $k > n$. Đặt $B(n, k) = 4 (2n + 1) \big( k (2k + 1) - (2n + 1)^2 \big) \lambda(n, k)$. Với $n \ge 1$ và $0 \le k \le n + 1$, chứng minh rằng
$$ (n + 1)^3 \lambda(n + 1, k) - (34 n^3 + 51 n^2 + 27 n + 5) \, \lambda(n, k) + n^3 \lambda(n - 1, k) = B(n, k) - B(n, k - 1) . $$
3. Suy ra hệ thức truy hồi $(n + 1)^3 u_{n+1} - (34 n^3 + 51 n^2 + 27 n + 5) \, u_n + n^3 u_{n-1} = 0$ với $n \ge 1$, và tính $u_4$ từ $u_0 = 1$ và $u_1 = 5$.
4. Chỉ ra rằng $\frac{u_{n+1}}{u_n} \to (1 + \sqrt2)^4$ khi $n \to \infty$.
:::

::: exercise exr:hygf-circle {level=2 compute=true}
Cho $a = \frac12$, $b = \frac13$, $c = \frac54$ và $z = e^{i \varphi}$ với $0 < \varphi \le \pi$.

1. Các giá trị tuyệt đối của sáu đối số trong @sec:hygf-saalschutz là bao nhiêu? Với những $\varphi$ nào thì có một giá trị nhỏ hơn 1?
2. Viết một chương trình tính $F(a, b; c; e^{i \varphi})$ với $\varphi = 15^\circ, 60^\circ, 90^\circ, 120^\circ, 180^\circ$, và so sánh kết quả với tích phân Euler.
3. Chuỗi cũng hội tụ trên đường tròn $|z| = 1$. Chuỗi cần khoảng bao nhiêu số hạng để có sai số $10^{-10}$?
:::

::: exercise exr:hygf-lean {level=2 lean=true}
Nếu $a = -n$ với số nguyên $n \ge 0$ thì $F$ là một đa thức, và ta có thể lấy đạo hàm từng số hạng của đa thức này trên một trường bất kỳ có đặc số 0. Hãy định nghĩa hệ số $u_k(a, b, c) = \frac{(a)_k (b)_k}{(c)_k \, k!}$ trong Lean bằng `ascPochhammer`, và chứng minh rằng
$$ \frac{d}{dX} \sum_{k=0}^{n} u_k(a, b, c) \, X^k = \frac{ab}{c} \sum_{k=0}^{n-1} u_k(a + 1, b + 1, c + 1) \, X^k . $$
Sau đó chỉ ra rằng $u_k(-n, b, c) = 0$ với $k > n$.
:::

## Cùng trao đổi

- Hai chương trình in ra các giá trị khác nhau cho “K(0.5)”. Cả hai chương trình đều không có lỗi. Lý do là gì, và làm thế nào để biết một chương trình dùng quy ước nào?
- Một người bạn hỏi vì sao lại cần một hàm có ba tham số, nếu máy tính có thể tính mọi tích phân. Bạn sẽ đưa ra ba kết quả nào của chương này?
- Định lý Pfaff-Saalschütz đến từ việc so sánh các hệ số trong một dòng. Đồng nhất thức nào khác của chương này cho một tổng mới theo cách đó?
