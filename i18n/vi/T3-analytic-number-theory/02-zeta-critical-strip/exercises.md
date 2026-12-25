---
title: "Bài tập"
source: content/T3-analytic-number-theory/02-zeta-critical-strip/exercises.md
source_hash: "af3b778a"
translator: agent
reviewed_by: ""
---

::: exercise exr:anzf-zeta-half {level=2}
Số $S = \sum_{n \ge 1} (-1)^{n + 1} n^{-1/2}$ bằng $(1 - \sqrt2) \, \zeta(\frac12)$ theo @eq:gz-eta. Với $j \ge 0$ đặt $a_j = (10 + j)^{-1/2}$, và cho $\Delta a_j = a_j - a_{j + 1}$, $\Delta^2 a_j = \Delta a_j - \Delta a_{j + 1}$, và cứ như thế. Mọi sai phân này đều dương và giảm theo $j$.

1. Hãy chứng tỏ rằng $a_0 - a_1 + a_2 - \cdots = \frac12 a_0 + \frac12 (\Delta a_0 - \Delta a_1 + \Delta a_2 - \cdots)$.
2. Hãy dùng điều này bốn lần. Sau đó hãy tìm $S$ từ các số hạng với $n \le 14$, cùng một cận cho sai số.
3. Hãy tìm $\zeta(\frac12)$ với sai số dưới $2 \cdot 10^{-5}$.
:::

::: exercise exr:anzf-factor-line {level=1}
Hãy chứng tỏ rằng $|X(\frac12 + it)| = 1$ với mọi $t$ thực. Hãy dùng @eq:anzf-factor-symmetric.
:::

::: exercise exr:anzf-minus-one-line {level=1}
Hãy tìm hai số dương $c$ và $C$ sao cho với mỗi $\varepsilon > 0$ và mọi $t$ lớn, thương của $|\zeta(-1 + it)|$ và $t^{3/2}$ nằm giữa $c - \varepsilon$ và $C + \varepsilon$.
:::

::: exercise exr:anzf-negative-odd {level=1}
Cho $k \ge 1$. Hãy dùng @thm:anzf-zeta-em với $N = 1$ và $K = k$ tại $s = 1 - 2k$. Vì sao phần dư bằng $0$? Hãy suy ra giá trị của $\zeta(1 - 2k)$, và so sánh nó với @prop:gz-zeta-bernoulli.
:::

::: exercise exr:anzf-trivial-zeros {level=2}
Hãy quên những gì bạn biết về các không điểm của $\zeta$ ở ngoài dải tới hạn. Chỉ dùng @eq:anzf-log-derivative và các cực điểm của $\frac{\Gamma'}{\Gamma}$, hãy tìm mọi không điểm của $\zeta$ ở ngoài dải này, cùng với cấp của chúng.
:::

::: exercise exr:anzf-theta-half {level=2}
Cho $\theta_2(t) = \sum_{n \in \mathbb{Z}} e^{-\pi (n + 1/2)^2 t}$ với $t > 0$.

1. Hãy viết $\theta_2(\frac1t)$ thành $\sqrt t$ nhân với một tổng theo $n$ có các số hạng thực.
2. Hãy chứng tỏ rằng $\theta(\frac t4) = \theta(t) + \theta_2(t)$.
3. Hãy tìm giới hạn của $\sqrt t \, \theta_2(t)$ khi $t \to 0$.
:::

::: exercise exr:anzf-pl-strip {level=2}
Cho $f(s) = \exp(-i \exp(\pi i s))$.

1. Hãy tìm $|f(\sigma + it)|$.
2. Với các số nguyên $k$ nào thì $|f|$ không vượt quá $1$ trên cả hai đường thẳng $\sigma = k$ và $\sigma = k + 1$, nhưng không bị chặn trong dải giữa hai đường đó?
3. Giả thiết nào của @thm:anzf-phragmen-lindelof không đúng với các dải này?
:::

::: exercise exr:anzf-no-zero-six {level=2}
Không dùng máy tính, hãy chứng minh rằng $\zeta$ không có không điểm không tầm thường nào với $|\gamma_\rho| \le 6$. Hãy chỉ dùng @eq:anzf-b-sum, @eq:anzf-b-value và @prop:anzf-zeros.
:::

::: exercise exr:anzf-b-value {level=2}
Hãy tìm $B$ từ @eq:anzf-log-derivative tại $s = 0$ và các giá trị trong @prop:anzf-zeta-prime-zero. Bạn có thể dùng $\Gamma'(1) = -\gamma$.
:::

::: exercise exr:anzf-divergent {level=2}
Hãy chứng tỏ rằng $\sum_\rho \frac{1}{|\rho|}$ phân kỳ. (Hãy so sánh độ tăng của $\xi(\sigma)$ với độ tăng của một tích có tổng $\sum \frac{1}{|\rho|}$ hội tụ.)
:::

::: exercise exr:anzf-unbounded {level=3}
Hãy chứng tỏ rằng $\zeta(\frac12 + it)$ không bị chặn với $t \ge 1$.

1. Cho $\sigma > 1$ và $S = \sup_{t \ge 1} |\zeta(\sigma + it)|$. Với $k \ge 1$ hãy áp dụng @prop:anzf-mean-dirichlet vào $\zeta(s)^k$, và chứng tỏ rằng $S = \zeta(\sigma)$ bằng cách cho $k \to \infty$.
2. Giả sử $\zeta(\frac12 + it)$ bị chặn với $t \ge 1$. Hãy dùng @thm:anzf-phragmen-lindelof trong một nửa dải và tìm một mâu thuẫn.
:::

::: exercise exr:anzf-three-lines {level=3}
Cho $f$ liên tục và bị chặn với $a \le \sigma \le b$ và chỉnh hình ở bên trong. Cho $M(\sigma)$ là cận trên đúng của $|f|$ trên đường thẳng đứng đi qua $\sigma$. Hãy chứng minh định lý ba đường thẳng Hadamard: $M(\sigma)^{b - a} \le M(a)^{b - \sigma} M(b)^{\sigma - a}$ với $a < \sigma < b$.
:::

::: exercise exr:anzf-xi-derivative {level=3}
Hãy chứng tỏ rằng mọi không điểm của $\xi'$ nằm trong dải mở $0 < \sigma < 1$.
:::

::: exercise exr:anzf-fourth-moment {level=3}
Cho $\sigma > 1$. Hãy chứng tỏ rằng trung bình của $|\zeta(\sigma + it)|^4$ trên $1 \le t \le T$ tiến tới $\frac{\zeta(2\sigma)^4}{\zeta(4\sigma)}$ khi $T \to \infty$.
:::

::: exercise exr:anzf-riemann-memoir {level=4 source=riemann1859}
Hãy đọc công trình của Riemann, trong nguyên bản hoặc trong bản dịch ở cuốn sách của Edwards. Hãy liệt kê các khẳng định của nó về $\zeta$, $\xi$ và số các số nguyên tố. Với mỗi khẳng định, hãy nói Riemann có chứng minh nó không, chương này hay N5 có chứng minh nó không, và phần còn lại được chứng minh ở đâu.
:::

::: exercise exr:anzf-siegel {level=4 source=siegel1932}
Hãy đọc bài của Siegel về các ghi chép của Riemann, hoặc Chương 7 trong cuốn sách của Edwards.

1. Siegel lấy hai công thức nào cho $\zeta(s)$ từ các ghi chép đó?
2. Giả sử $\zeta(s) = \sum_{n \le m} n^{-s} + X(s) \sum_{n \le m} n^{s - 1} + r(s)$ với $m = \lfloor \sqrt{t/2\pi} \rfloor$ trên đường tới hạn. Hãy chứng tỏ rằng điều này cho tổng trong @eq:anzf-riemann-siegel, với một sai số có giá trị tuyệt đối $|r(s)|$.
:::

::: exercise exr:anzf-compute {level=2 compute=true}
Hãy tính $\zeta(\frac12 + 1000i)$ với một sai số được chứng minh là dưới $5 \cdot 10^{-11}$, không kể sai số làm tròn. Với $K = 5$, $10$ và $20$ hãy tìm $N$ nhỏ nhất mà với nó @eq:anzf-em-bound chứng minh điều này. Lựa chọn nào trong ba lựa chọn cần ít công sức nhất?
:::

::: exercise exr:anzf-lean {level=2 lean=true}
Mathlib có định lý `riemannZeta_eq_zero_iff_of_re_nonpos`: với $\operatorname{Re} s \le 0$, $\zeta(s) = 0$ khi và chỉ khi $s = -2(n + 1)$ với một số tự nhiên $n$.

1. Hãy phát biểu và chứng minh trong Lean rằng tập các không điểm có phần thực không vượt quá $0$ là tập các số $-2(n + 1)$.
2. Hãy chứng tỏ trong Lean rằng mọi không điểm khác có $0 < \operatorname{Re} s < 1$. Thư viện còn có `riemannZeta_ne_zero_of_one_le_re`.
:::

## Thảo luận

- Hãy giải thích cho một người bạn vì sao phương trình hàm cho độ lớn của $\zeta$ tại $\sigma = -1$ nhưng không cho tại $\sigma = \frac12$.
- Hãy dạy chứng minh của @prop:anzf-no-low-zero bằng mười đồng xu và một cái ví. Các đồng xu là gì, và vì sao ví không thể chứa thêm hai đồng xu lớn?
- Dự án: Hãy tính $Z(t)$ tới $t = 1000$ và ghi lại mỗi giá trị của $|Z(t)|$ lớn hơn mọi giá trị trước nó. Hãy so sánh các kỷ lục này với $t^{1/4}$ và với $\log t$, và xem $n^{-it}$ với $n = 2, 3, 5$ tại các điểm này.
