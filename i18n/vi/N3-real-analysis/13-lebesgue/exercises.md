---
title: Bài tập
source: content/N3-real-analysis/13-lebesgue/exercises.md
source_hash: "14a30553"
translator: agent
reviewed_by: ""
---

::: exercise exr:leb-covers {level=1}
1. Phủ tập $\{0, \frac12, 1\}$ bởi các khoảng mở có tổng độ dài nhỏ hơn $0.01$.
2. Cho $A$ là tập các số $k / 2^n$ trong $[0, 1]$, với $n \ge 0$ và $0 \le k \le 2^n$. Liệt kê $A$ thành một dãy, và phủ nó bởi các khoảng mở có tổng độ dài nhỏ hơn $\varepsilon$.
3. Chứng minh rằng tập các nghiệm thực của mọi đa thức hệ số nguyên có độ đo không. Dùng việc tập này đếm được.
:::

::: exercise exr:leb-oscillations-practice {level=1}
Tìm dao độ $\omega_f(x)$ tại mỗi điểm $x$.

1. $f(x) = \lfloor x \rfloor$ trên $[0, 3]$.
2. $f(x) = x \sin(1/x)$ trên $[-1, 1]$, với $f(0) = 0$.
3. $f(x) = x$ với $x$ hữu tỉ và $f(x) = 0$ với $x$ vô tỉ, trên $[-1, 1]$.
4. $f(x) = x$ với $x$ hữu tỉ và $f(x) = 1 - x$ với $x$ vô tỉ, trên $[0, 1]$.
:::

::: exercise exr:leb-integrable-or-not {level=1}
Dùng @thm:leb-criterion để quyết định hàm nào trong các hàm sau khả tích Riemann trên $[0, 1]$.

1. Hàm của phần 3 trong @exr:leb-oscillations-practice.
2. $f(x) = 1$ nếu $\sin(1/x) > 0$ và $f(x) = 0$ trong trường hợp còn lại, với $f(0) = 0$.
3. Hàm chỉ tiêu của tập Cantor.
4. Hàm chỉ tiêu của tập Cantor béo.
5. $f(p/q) = 1/q$ với một phân số tối giản $p/q$, và $f(x) = 1$ với $x$ vô tỉ.
:::

::: exercise exr:leb-interval-kinds {level=2}
1. Giả sử với mỗi $\varepsilon > 0$, một tập $A$ có thể được phủ bởi đếm được các khoảng đóng có tổng độ dài nhỏ hơn $\varepsilon$. Chứng minh rằng $A$ có độ đo không.
2. Chứng minh điều tương tự cho các khoảng nửa mở $[c, d)$.
3. Chứng minh rằng trong @def:leb-measure-zero có thể đòi hỏi các khoảng có dạng $(k 2^{-n}, (k + 1) 2^{-n})$ với các số nguyên $k$ và $n$, nếu mỗi điểm của $A$ được phép nằm trong bao đóng của hợp thay vì trong hợp.
:::

::: exercise exr:leb-digit-seven {level=2}
Cho $A$ là tập các số trong $[0, 1]$ có một khai triển thập phân không chứa chữ số $7$.

1. Chứng minh rằng với mỗi $n$, tập $A$ nằm trong một hợp của $9^n$ khoảng đóng có độ dài $10^{-n}$.
2. Suy ra $A$ có độ đo không.
3. Chứng minh rằng $A$ không đếm được. Gợi ý: dùng một lập luận đường chéo, hoặc so sánh với tập Cantor.
:::

::: exercise exr:leb-monotone-jumps {level=2}
Cho $f$ tăng trên $[a, b]$.

1. Chứng minh rằng $f$ có nhiều nhất $n (f(b) - f(a))$ bước nhảy có độ lớn ít nhất $\frac1n$. Suy ra $f$ có nhiều nhất đếm được điểm gián đoạn, và $f$ khả tích.
2. Cho $r_1, r_2, \dots$ là một cách liệt kê các số hữu tỉ của $(0, 1]$, và đặt $f(x) = \sum_{k \colon r_k \le x} 2^{-k}$. Chứng minh rằng $f$ tăng và gián đoạn tại mỗi điểm hữu tỉ của $(0, 1]$. Vì sao nó vẫn khả tích?
:::

::: exercise exr:leb-ae-examples {level=2}
Chứng minh hoặc bác bỏ mỗi mệnh đề sau về các hàm trên $[0, 1]$.

1. Nếu $f = g$ hầu khắp nơi và $g = h$ hầu khắp nơi, thì $f = h$ hầu khắp nơi.
2. Nếu $f_n = g_n$ hầu khắp nơi với mỗi $n$, và $f_n \to f$ và $g_n \to g$ tại mỗi điểm, thì $f = g$ hầu khắp nơi.
3. Nếu $f$ liên tục và $f = 0$ hầu khắp nơi, thì $f = 0$ tại mỗi điểm.
4. Nếu $f$ tăng và $f = 0$ hầu khắp nơi, thì $f = 0$ tại mỗi điểm.
5. Nếu $f$ liên tục hầu khắp nơi và $g$ liên tục, thì $g \circ f$ liên tục hầu khắp nơi.
:::

::: exercise exr:leb-compute {level=2 compute=true}
Dùng chương trình `oscillation` của @alg:leb-bad-intervals, hoặc tự viết chương trình của bạn.

1. Tính độ dài xấu $\beta_n(0.1)$ của hàm Thomae với $n = 10^3, 10^4, 10^5$. Giải thích vì sao $n \beta_n(0.1) = 48$. Gợi ý: có $33$ phân số trong $[0, 1]$ với mẫu số nhiều nhất là $10$, và một số trong đó là đầu mút của các ô.
2. Tính $\beta_n(\frac12)$ cho hàm chỉ tiêu của tập Cantor béo với $n = 4^k$ ô, $k = 2, \dots, 8$. Chứng tỏ bằng số rằng $\beta_n(\frac12) - \frac12$ gần với $2 / \sqrt n$.
3. Dùng hàm `Sampled` với $s = 4$ để ước lượng $\beta_n(0.5)$ cho $\sin(1/x)$ trên $[0, 1]$, với giá trị $0$ tại $0$, với $n = 10^2, \dots, 10^5$. Chứng tỏ bằng số rằng $\sqrt n \, \beta_n(0.5)$ luôn gần $1.1$, và giải thích thừa số $\sqrt n$. Vì sao ước lượng không bao giờ lớn hơn giá trị chính xác?
:::

::: exercise exr:leb-lean {level=2 lean=true}
Trong Mathlib, độ dài của các tập con của $\mathbb{R}$ là độ đo `volume`. Một tập có độ đo không theo nghĩa của @def:leb-measure-zero là một tập `s` với `volume s = 0`. Phát biểu và chứng minh trong Lean:

1. tập các số hữu tỉ, xem như ảnh của ánh xạ `((↑) : ℚ → ℝ)`, có độ đo không;
2. tập các số vô tỉ trong $[0, 1]$ có độ đo $1$.

Dùng `Set.countable_range`, `Set.Countable.measure_zero`, `MeasureTheory.measure_sdiff_null` và `Real.volume_Icc`.
:::

::: lean exr:leb-lean
:::

::: exercise exr:leb-bad-length {level=3}
Cho $\beta_n(\varepsilon)$ là độ dài xấu của @prop:leb-bad-length cho các ô của $[0, 1]$.

1. Với hàm Thomae, cho $N(\varepsilon)$ là số các phân số $p/q \in [0, 1]$ với $1/q \ge \varepsilon$. Chứng minh rằng $\beta_n(\varepsilon) \le 2 N(\varepsilon) / n$.
2. Với hàm chỉ tiêu của tập Cantor béo, chứng minh rằng $\beta_n(\varepsilon) \ge \frac12$ với mỗi $n$ và mỗi $\varepsilon \le 1$.
3. Cho $f$ bị chặn với hữu hạn điểm gián đoạn. Chứng minh trực tiếp từ định nghĩa, không dùng @thm:leb-criterion, rằng $\beta_n(\varepsilon) \to 0$ với mỗi $\varepsilon > 0$.
:::

::: exercise exr:leb-fat-cantor-general {level=3}
Cho $r_1, r_2, \dots > 0$ với $c = \sum_k 2^{k-1} r_k < 1$. Dựng $S$ như trong @sec:leb-consequences, với các khoảng giữa bị bỏ đi có độ dài $r_k$ ở bước $k$.

1. Chứng minh rằng mỗi bước đều thực hiện được, $S$ đóng và không chứa khoảng nào, và $S$ không có độ đo không.
2. Chứng minh rằng $\lambda(S) = 1 - c$ theo nghĩa của @sec:leb-next.
3. Dùng các tập như vậy với $c = 1/m$ cho $m = 2, 3, \dots$ để tìm các tập đóng $F_1, F_2, \dots$ không có điểm trong mà hợp của chúng có phần bù có độ đo không trong $[0, 1]$. So sánh với @thm:baire-category: một tập có thể nhỏ theo nghĩa Baire và lớn theo nghĩa độ đo.
:::

::: exercise exr:leb-composition-fails {level=3}
1. Đặt $f(0) = 0$ và $f(y) = 1$ với $y \ne 0$, và cho $T$ là hàm Thomae. Chứng minh rằng $f$ và $T$ khả tích trên $[0, 1]$, nhưng $f \circ T$ thì không.
2. Cho $g(x)$ là khoảng cách từ $x$ tới tập Cantor béo $S$. Chứng minh rằng $g$ liên tục và $f \circ g$ không khả tích. Vậy $f \circ g$ có thể không khả tích ngay cả với $g$ liên tục và $f$ chỉ có một điểm gián đoạn.
:::

::: exercise exr:leb-zero-integral {level=3}
1. Cho $f \ge 0$ khả tích Riemann trên $[a, b]$ với $\int_a^b f = 0$. Chứng minh rằng $f = 0$ tại mỗi điểm mà $f$ liên tục, nên $f = 0$ hầu khắp nơi.
2. Suy ra $d_1(f, g) = 0$ đúng khi $f = g$ hầu khắp nơi, với $f$ và $g$ khả tích Riemann.
3. Cho $f$ là một hàm trên $[a, b]$ với $f = 0$ trừ trên một tập có độ đo không. Chứng minh rằng $f$ khả tích Lebesgue với tích phân $0$, ngay cả khi $f$ không bị chặn.
:::

::: exercise exr:leb-upper-not-symmetric {level=3}
Cho $G = [0, 1] \setminus S$ với tập Cantor béo $S$. @sec:leb-riesz-integral đã chỉ ra rằng $\mathbf 1_G$ là một hàm trên.

1. Cho $\varphi$ là một hàm bậc thang với $\varphi \le -\mathbf 1_G$ hầu khắp nơi. Chứng minh rằng $\varphi \le -1$ trừ tại hữu hạn điểm.
2. Suy ra $-\mathbf 1_G$ không phải là một hàm trên.
3. $\mathbf 1_S$ có phải là một hàm trên không?
:::

::: exercise exr:leb-improper {level=3}
Cho $0 < s$ và đặt $f(x) = x^{-s}$ với $0 < x \le 1$, với $f(0) = 0$.

1. Với $s < 1$, chứng minh như trong @ex:leb-unbounded rằng $f$ là một hàm trên với $\int_0^1 f = 1/(1 - s)$.
2. Với $s \ge 1$, chứng minh rằng $f$ không khả tích Lebesgue. Gợi ý: so sánh $f$ với $\min(f, N)$ và dùng việc $f \ge g$ hầu khắp nơi cho $\int f \ge \int g$.
3. Cho $f$ khả tích Lebesgue trên $[0, 1]$, và liên tục trên $(0, 1]$. Dùng @thm:leb-dominated-convergence để chứng minh rằng $\int_\delta^1 f \to \int_0^1 f$ khi $\delta \to 0$.
:::

::: exercise exr:leb-volterra {level=4 source=volterra1881}
Bài tập này dựng hàm $V$ của @rem:leb-volterra. Đặt $h(x) = x^2 \sin(1/x)$ với $x > 0$ và $h(0) = 0$.

1. Chứng minh rằng $h$ khả vi trên $[0, \infty)$ với $h'(0) = 0$, rằng $|h'(x)| \le 3$ với $0 \le x \le 1$, và rằng $h'$ có dao độ $2$ tại $0$.
2. Với một khoảng $[\alpha, \beta]$ có độ dài $\ell \le 1$, cho $c$ là điểm lớn nhất của $(0, \ell/2]$ với $h'(c) = 0$. Đặt $\psi(x) = h(x - \alpha)$ trên $[\alpha, \alpha + c]$, $\psi(x) = h(c)$ trên $[\alpha + c, \beta - c]$ và $\psi(x) = h(\beta - x)$ trên $[\beta - c, \beta]$. Chứng minh rằng $\psi$ khả vi, $|\psi'| \le 3$ và $|\psi(x)| \le \min(x - \alpha, \beta - x)^2$.
3. Đặt $V = \psi$ trên mỗi khoảng bị bỏ đi của tập Cantor béo $S$, với $\psi$ dựng cho khoảng đó, và $V = 0$ trên $S$. Chứng minh rằng $V$ khả vi tại mỗi điểm $x \in S$ với $V'(x) = 0$. Gợi ý: $|V(y)| \le |y - x|^2$.
4. Chứng minh rằng $V'$ có dao độ ít nhất bằng $2$ tại mỗi đầu mút của một khoảng bị bỏ đi. Dùng @prop:leb-oscillation-closed để chứng minh rằng điều tương tự đúng tại mỗi điểm của $S$. Suy ra $V'$ bị chặn và không khả tích Riemann.
:::

::: exercise exr:leb-l1-complete {level=4 source=riesznagy1955}
Bài tập này chứng minh @thm:leb-l1-complete từ các định lý hội tụ.

1. Cho $(f_n)$ là một dãy Cauchy đối với $d_1$. Chọn $n_1 < n_2 < \dots$ với $d_1(f_{n_k}, f_{n_{k+1}}) < 2^{-k}$.
2. Đặt $g_m = |f_{n_1}| + \sum_{k < m} |f_{n_{k+1}} - f_{n_k}|$. Dùng @thm:leb-monotone-convergence để chứng minh rằng $g_m \to g$ hầu khắp nơi, với một hàm khả tích Lebesgue $g$.
3. Suy ra $f_{n_k}$ hội tụ hầu khắp nơi tới một hàm $f$ với $|f| \le g$. Dùng @thm:leb-dominated-convergence với chặn $|f_{n_k} - f| \le 2 g$ để chứng minh rằng $f$ khả tích và $d_1(f_{n_k}, f) \to 0$.
4. Chứng minh rằng $d_1(f_n, f) \to 0$ với toàn bộ dãy.
5. Cho $u$ là một hàm trên với các hàm bậc thang $\varphi_n \uparrow u$. Chứng minh rằng $d_1(\varphi_n, u) \to 0$. Suy ra các hàm bậc thang trù mật trong $L^1[a, b]$.
:::
