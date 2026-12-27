---
title: "Tính đầy đủ"
source: content/N23-special-functions-asymptotics-approximation/08-orthogonal-polynomials/06-opol-completeness.md
source_hash: "e2936887"
translator: agent
reviewed_by: ""
---

Các đa thức $p_0, p_1, p_2, \dots$ là một họ trực chuẩn trong $L^2(\mu)$. Khi nào họ này đầy đủ, nghĩa là mỗi $f \in L^2(\mu)$ là tổng của chuỗi $\sum \langle p_n, f \rangle \, p_n$ của $f$? Theo @thm:hilb-parseval, ta phải chỉ ra rằng các đa thức trù mật, và theo @prop:hilb-perp-perp, rằng chỉ có $g = 0$ trực giao với mọi đa thức.

## Các khoảng bị chặn

::: proposition prop:opol-complete-compact (Giá compact) {lean="none: Mathlib không có đa thức trực giao của một độ đo"}
Nếu $\mu$ có giá compact thì các đa thức trù mật trong $L^2(\mu)$.
:::

::: proof
Giả sử giá chứa trong $[a, b]$, và cho $g \in L^2(\mu)$ sao cho $\int p \, g \, d\mu = 0$ với mọi đa thức $p$. Vì $\mu$ hữu hạn nên $g$ khả tích. Cho $f$ là một hàm liên tục trên $[a, b]$. Theo @thm:weierstrass-approximation, có các đa thức hội tụ đều đến $f$ trên $[a, b]$. Vậy $\int f \, g \, d\mu = 0$. Cho $c \in \mathbb{R}$, và gọi $f_\delta$ là hàm bằng 1 trên $(-\infty, c]$, bằng 0 trên $[c + \delta, \infty)$ và tuyến tính ở giữa. Khi $\delta \to 0$, định lý hội tụ bị trội (@thm:mct-dominated) cho
$$ \int_{(-\infty, c]} g \, d\mu = 0 . $$
Các tập Borel $S$ có $\int_S g \, d\mu = 0$ tạo thành một hệ Dynkin (@def:salg-dynkin); tập $\mathbb{R}$ thuộc hệ này do trường hợp $c = b$. Các nửa đường thẳng $(-\infty, c]$ tạo thành một π-hệ sinh ra các tập Borel. Theo @thm:salg-pi-lambda, $\int_S g \, d\mu = 0$ với mọi tập Borel $S$. Ta lấy $S$ là các tập mà trên đó phần thực hoặc phần ảo của $g$ dương hoặc âm. Vậy $g = 0$ hầu khắp nơi, theo @prop:lint-zero-ae.
:::

::: example ex:opol-step (Khai triển một bước nhảy theo các đa thức Legendre)
Cho $f(x) = -1$ với $x < 0$ và $f(x) = 1$ với $x > 0$, trong $L^2(-1, 1)$. Chuỗi của $f$ là $\sum c_n P_n$ với $c_n = \frac{2n+1}{2} \int_{-1}^1 f \, P_n \, dx$. Với $n$ chẵn, hệ số này bằng 0. Với $n$ lẻ, ta dùng phương trình $((1 - x^2) P_n')' = -n(n+1) P_n$ của @eq:frob-legendre-selfadjoint và lấy tích phân trên $[0, 1]$:
$$ c_n = (2n + 1) \int_0^1 P_n \, dx = \frac{(2n+1) \, P_n'(0)}{n(n+1)} . $$ {#eq:opol-step}
Vậy $f = \frac32 P_1 - \frac78 P_3 + \frac{11}{16} P_5 - \frac{75}{128} P_7 + \cdots$ trong $L^2(-1, 1)$. Chuẩn của sai số sau $1$, $2$, $3$ và $4$ số hạng là $0.707$, $0.530$, $0.442$ và $0.387$. Sau 11 số hạng, tức là đến bậc 21, chuẩn này là $0.238$. Chuỗi hội tụ, như @prop:opol-complete-compact khẳng định, nhưng bước nhảy làm cho sự hội tụ chậm. Các hệ số chỉ giảm như $n^{-1/2}$.
:::

## Các hàm trọng trên cả đường thẳng

Nếu giá không bị chặn thì định lý Weierstrass không giúp được. Ví dụ của Stieltjes là một lời cảnh báo: hàm $g(x) = \sin(2\pi \ln x)$ khác 0 trong $L^2(w_0 \, dx)$. Theo @eq:opol-stieltjes-moments, với các trường hợp $\varepsilon = 0$ và $\varepsilon = 1$, hàm $g$ trực giao với mọi đa thức. Vậy các đa thức không trù mật trong không gian này. Hàm trọng $x^{-\ln x}$ tiến tới 0 nhanh hơn mỗi lũy thừa của $x$, nhưng như vậy chưa đủ. Tốc độ giảm mũ thì đủ.

::: theorem thm:opol-complete (Tính đầy đủ đối với các hàm trọng giảm mũ) {lean="none: Mathlib không có định lý nào về tính đầy đủ của các đa thức trên đường thẳng"}
Cho $w \ge 0$ là một hàm đo được trên $\mathbb{R}$, và giả sử $\int e^{c|x|} \, w(x) \, dx < \infty$ với một số $c > 0$ nào đó. Khi đó các đa thức trù mật trong $L^2(\mathbb{R}, w \, dx)$.
:::

::: proof
Các đa thức thuộc $L^2(\mathbb{R}, w \, dx)$, vì $|x|^n \le C_n e^{c|x|}$. Cho $g \in L^2(\mathbb{R}, w \, dx)$ sao cho $\int p \, g \, w \, dx = 0$ với mọi đa thức $p$. Ta chỉ ra rằng $g w = 0$ hầu khắp nơi.

*Một hàm chỉnh hình.* Đặt $S = \{ z : |\operatorname{Im} z| < \frac c2 \}$. Với $z \in S$, đặt
$$ \Phi(z) = \int_{-\infty}^\infty e^{-ixz} \, g(x) \, w(x) \, dx . $$
Ta có $|e^{-ixz}| = e^{x \operatorname{Im} z} \le e^{c|x|/2}$. Theo bất đẳng thức Cauchy-Schwarz (@thm:lsp-holder)
$$ \int e^{c|x|/2} \, |g| \, w \, dx \le \Big( \int |g|^2 \, w \, dx \Big)^{1/2} \Big( \int e^{c|x|} \, w \, dx \Big)^{1/2} < \infty . $$
Vậy một hàm khả tích chung chặn hàm dưới dấu tích phân với mọi $z \in S$. Ta áp dụng @lem:gmfn-parameter cho mỗi nửa đường thẳng. Hàm $\Phi$ chỉnh hình trong $S$, và
$$ \Phi^{(n)}(0) = \int_{-\infty}^\infty (-ix)^n \, g(x) \, w(x) \, dx = 0 \qquad (n \ge 0) . $$

*Kết thúc.* Chuỗi lũy thừa của $\Phi$ tại 0 bằng 0. Vậy $\Phi = 0$ ở gần 0, và theo [[identity-theorem|định lý đồng nhất]] (@thm:cif-identity), $\Phi = 0$ trong $S$. Với $\xi$ thực, số $\Phi(2\pi\xi)$ là biến đổi Fourier của $g w$ tại $\xi$, và $g w \in L^1(\mathbb{R})$. Theo @cor:ftr-injective, $g w = 0$ hầu khắp nơi. Vậy $g$ bằng 0 trong $L^2(\mathbb{R}, w \, dx)$, và @prop:hilb-perp-perp cho khẳng định.
:::

Định lý này áp dụng được cho hàm trọng $e^{-x^2}$, nên cho một chứng minh thứ hai rằng các hàm Hermite là đầy đủ (@thm:plch-hermite-basis). Định lý cũng áp dụng được cho $x^\alpha e^{-x}$ trên $(0, \infty)$ với $\alpha > -1$, và cho $e^{-|x|^s}$ với mọi $s \ge 1$. Khi hàm trọng giảm chậm hơn, kết luận của định lý có thể sai: @exr:opol-quarter chỉ ra điều này đối với $e^{-x^{1/4}}$ trên $(0, \infty)$.

::: check chk:opol-completeness
1. Cho $\mu$ là tổng của các khối lượng điểm $m_k > 0$ tại $\frac1k$ với $k = 1, 2, \dots$, trong đó $\sum m_k < \infty$. Các đa thức có trù mật trong $L^2(\mu)$ hay không?
2. Chứng minh của @thm:opol-complete không còn đúng ở chỗ nào đối với $w_0(x) = x^{-\ln x}$ trên $(0, \infty)$?
3. Công thức @eq:opol-step cho điều gì về tổng $\sum \frac{2 c_n^2}{2n+1}$?
:::
