---
title: "Bài tập"
source: content/N8-fourier-analysis/03-l2-theory/exercises.md
source_hash: "3a9bf5ff"
translator: agent
reviewed_by: ""
---

::: exercise exr:ltwo-energy-wave {level=1}
Cho $f(\theta) = \cos \theta + 2 \sin 3\theta$. Tìm các hệ số của $f$ và chứng minh rằng $\lVert f \rVert_2^2 = \frac52$. Kiểm tra giá trị này bằng cách tính trực tiếp tích phân của $f^2$.
:::

::: exercise exr:ltwo-abs-sine {level=1}
Các hệ số của $|\sin \theta|$ là $\frac{2}{\pi(1 - n^2)}$ với $n$ chẵn và $0$ với $n$ lẻ (@exr:fser-abs-sine). Dùng đẳng thức Parseval để chứng minh rằng $\sum_{m \ge 1} \frac{1}{(4m^2 - 1)^2} = \frac{\pi^2 - 8}{16}$.
:::

::: exercise exr:ltwo-sobolev-sine {level=1}
Chứng minh rằng $\lVert \sin \rVert_{H^1} = 1$ bằng @def:ltwo-sobolev, và một lần nữa bằng @eq:ltwo-sobolev-norm.
:::

::: exercise exr:ltwo-lean {level=2 lean=true}
Trong Mathlib, `tsum_sq_fourierCoeff` là đẳng thức Parseval cho `f : Lp ℂ 2 haarAddCircle` trên `AddCircle T`. Hãy phát biểu nó trong Lean với $T = 2\pi$ và chứng minh nó bằng cách áp dụng bổ đề này. Giải thích vì sao không có thừa số $\frac{1}{2\pi}$ nào xuất hiện.
:::

::: exercise exr:ltwo-polarized {level=2}
Cho $f, g \in L^2(\mathbb{T})$.

1. Suy ra @eq:ltwo-polarized từ @eq:ltwo-parseval bằng đẳng thức phân cực $4 \langle f, g \rangle = \sum_{k=0}^{3} i^{k} \lVert i^k f + g \rVert_2^2$.
2. Chứng minh rằng $\widehat{f g}(n) = \sum_m \hat f(m) \hat g(n - m)$, với một chuỗi hội tụ tuyệt đối.
:::

::: exercise exr:ltwo-dirac-lebesgue {level=2}
Cho $\mu$ là một độ đo dương hữu hạn trên $\mathbb{T}$. Chứng minh rằng $\frac{1}{2N+1} \sum_{|n| \le N} |\hat\mu(n)|^2 \to \sum_{a} \mu(\{a\})^2$. Viết vế trái thành $\iint D_N(\theta - \varphi) \, d\mu(\theta) \, d\mu(\varphi) / (2N + 1)$, và dùng định lý hội tụ bị trội. Suy ra rằng một độ đo có các hệ số dần tới $0$ thì không có nguyên tử.
:::

::: exercise exr:ltwo-sawtooth-sobolev {level=2}
Cho $f(\theta) = \theta$ trên $(-\pi, \pi)$, được mở rộng tuần hoàn với chu kỳ $2\pi$. Chứng minh rằng $f \in H^s(\mathbb{T})$ khi và chỉ khi $s < \frac12$, và tính $\lVert f \rVert_2^2$ theo hai cách.
:::

::: exercise exr:ltwo-poisson-positive {level=2}
Cho $0 \le r < 1$. Chứng minh rằng $c_n = r^{|n|}$ là một dãy xác định dương, rằng độ đo của nó là $P_r(\theta) \, d\theta / 2\pi$, và đối chiếu điều này với @thm:ltwo-herglotz với $\mu(\mathbb{T}) = c_0$.
:::

::: exercise exr:ltwo-wiener-inverse {level=2}
Cho $f(\theta) = 2 + \cos \theta$ và $q = 2 - \sqrt 3$.

1. Phân tích $2 + \cos \theta = \frac{1}{2q} (1 + q e^{i\theta})(1 + q e^{-i\theta})$, và khai triển $1/f$ thành hai cấp số nhân. Chứng minh rằng $\widehat{1/f}(n) = \frac{1}{\sqrt 3} (\sqrt 3 - 2)^{|n|}$.
2. Chứng minh rằng $\sum_n |\widehat{1/f}(n)| = 1$, và giải thích giá trị này bằng cách tính $1/f$ tại $\pi$.
:::

::: exercise exr:ltwo-algebra {level=2}
1. Suy ra công thức tích chập và bất đẳng thức chuẩn cho các hệ số của một tích ở Mục 3.5 từ phần 2 của @exr:ltwo-polarized.
2. Cho $f = \sum_{k \ge 1} k^{-2} e_{2^k}$. Chứng minh rằng $\sum_n |\hat f(n)| < \infty$ nhưng $f \notin H^s(\mathbb{T})$ với mọi $s > 0$.
:::

::: exercise exr:ltwo-bernoulli-parseval {level=2}
Áp dụng đẳng thức Parseval cho $g_k$ của @prop:ltwo-bernoulli để chứng minh rằng $\int_0^1 B_k(x)^2 \, dx = \frac{2 (k!)^2 \zeta(2k)}{(2\pi)^{2k}}$. Kiểm tra các trường hợp $k = 1$ và $k = 2$ bằng cách tính tích phân trực tiếp.
:::

::: exercise exr:ltwo-basel-compute {level=2 compute=true}
Chạy `BaselTail` của `examples/N8/parseval` với $N = 10, 100, 1000$ và $10^6$, và kiểm tra rằng $N (\frac{\pi^2}{6} - \sum_{n \le N} n^{-2})$ gần với $1 - \frac{1}{2N}$. Chứng minh các cận $\frac{1}{N+1}$ và $\frac{1}{N}$ của Mục 3.7 bằng tổng lồng nhau, và giải thích vì sao tổng số thực dấu phẩy động mất chữ số với $N = 10^6$ trừ khi nó cộng các số hạng nhỏ trước.
:::

::: exercise exr:ltwo-abel-proof {level=3}
Hãy đưa ra một chứng minh thứ hai của @thm:ltwo-parseval-fejer bằng các trung bình Abel. Dùng phần 2 của @cor:fejr-dirichlet-problem để chứng minh $\lVert A_r f - f \rVert_2 \to 0$, tính $\lVert A_r f \rVert_2^2 = \sum r^{2|n|} |\hat f(n)|^2$, và cho $r \to 1$ nhờ định lý hội tụ đơn điệu.
:::

::: exercise exr:ltwo-sobolev-holder {level=3}
Cho $\frac12 < s < \frac32$ và $f \in H^s(\mathbb{T})$. Chứng minh rằng $f$ là Hölder cấp $s - \frac12$. Dùng $|e^{inh} - 1| \le \min(|n| h, 2)$, tách chuỗi tại $|n| = 1/h$, và áp dụng bất đẳng thức Cauchy-Schwarz cho từng phần.
:::

::: exercise exr:ltwo-zygmund {level=3}
Cho $f$ có biến phân bị chặn trên $[-\pi, \pi]$ và là Hölder với một cấp $\alpha > 0$ nào đó. Chứng minh rằng $\sum |\hat f(n)| < \infty$. Trong chứng minh của @thm:ltwo-bernstein, hãy chặn $\lVert g_h \rVert_2^2$ bởi $\sup |g_h|$ nhân với $\frac{1}{2\pi} \int |g_h|$, và chứng minh rằng $\int_{-\pi}^{\pi} |g_h| \le 2h$ nhân với biến phân của $f$.
:::

::: exercise exr:ltwo-herglotz-abel {level=3}
Cho $c$ xác định dương và $0 \le r < 1$. Chứng minh rằng
$$ q_r(\theta) = \sum_{n \in \mathbb{Z}} r^{|n|} c_n e^{in\theta} = (1 - r^2) \sum_{j, k \ge 0} c_{j-k} \, r^{j+k} e^{i(j-k)\theta} \ge 0 , $$
và dùng $q_r$ thay cho $p_N$ để đưa ra một chứng minh thứ hai của @thm:ltwo-herglotz.
:::

::: exercise exr:ltwo-bernstein-modulus {level=4}
Chứng minh của @thm:ltwo-bernstein vẫn đúng khi dùng môđun liên tục $\omega_f$ (@def:mcont-modulus) thay cho chặn Hölder. Chứng minh rằng $\sum_{j \ge 0} 2^{j/2} \omega_f(2^{-j}) < \infty$ kéo theo $\sum |\hat f(n)| < \infty$. Suy ra @thm:ltwo-bernstein, và chứng minh rằng điều kiện $\omega_f(\delta) \le \delta^{1/2} |\log \delta|^{-2}$ với $\delta$ nhỏ cũng đủ.
:::

::: exercise exr:ltwo-herglotz-harmonic {level=4 source=herglotz1911}
Herglotz đã phát biểu định lý của ông cho chuỗi lũy thừa. Cho $F$ chỉnh hình trên đĩa đơn vị với $\operatorname{Re} F > 0$.

1. Đặt $c_0 = \operatorname{Re} F(0)$, $c_n = F^{(n)}(0) / (2 \cdot n!)$ và $c_{-n} = \overline{c_n}$ với $n \ge 1$. Chứng minh rằng các số $r^{|n|} c_n$ là các hệ số của $\theta \mapsto \operatorname{Re} F(r e^{i\theta})$, và suy ra rằng $c$ xác định dương.
2. Suy ra rằng $F(z) = i \operatorname{Im} F(0) + \int_{\mathbb{T}} \frac{e^{i\theta} + z}{e^{i\theta} - z} \, d\mu(\theta)$ với một độ đo dương hữu hạn $\mu$ nào đó.
3. Suy ra rằng một hàm điều hòa dương trên đĩa là tích phân Poisson của một độ đo dương.
:::
