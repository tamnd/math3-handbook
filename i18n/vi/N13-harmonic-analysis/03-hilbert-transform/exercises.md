---
title: "Bài tập"
source: content/N13-harmonic-analysis/03-hilbert-transform/exercises.md
source_hash: "3588831f"
translator: agent
reviewed_by: ""
---

::: exercise exr:hht-two-blocks {level=1}
Cho $E = [0, 1] \cup [2, 3]$. Tìm $H 1_E$, và giá trị của nó tại $x = \frac32$.
:::

::: exercise exr:hht-scaling {level=1}
Chứng minh @eq:hht-symmetry với $f \in L^2(\mathbb{R})$, và chứng minh rằng $H$ giao hoán với các phép tịnh tiến.
:::

::: exercise exr:hht-even {level=1}
Cho $f \in L^2(\mathbb{R})$ chẵn. Chứng minh rằng $Hf$ lẻ. Điều gì đúng với $f$ lẻ?
:::

::: exercise exr:hht-sine {level=1}
Cho $u$ là một phân bố ôn hòa có biến đổi là một tổng hữu hạn các khối lượng điểm tại các điểm $\xi_j \ne 0$. Ta định nghĩa $Hu$ bởi $\widehat{Hu} = -i \operatorname{sgn}(\xi) \, \hat u$. Tìm $H \cos$ và $H \sin$.
:::

::: exercise exr:hht-transpose {level=2}
Chứng minh rằng $\int (Hf) \, g \, dx = - \int f \, (Hg) \, dx$ với $f \in L^p(\mathbb{R})$ và $g \in L^{p'}(\mathbb{R})$, trong đó $1 < p < \infty$.
:::

::: exercise exr:hht-mean-zero {level=2}
Cho $f \in L^1(\mathbb{R})$ và $Hf \in L^1(\mathbb{R})$. Chứng minh rằng $\int f \, dx = 0$. Nếu $I = \int f \ne 0$, hãy so sánh $Hf$ với $\frac{I}{\pi x}$ trên các tập $T < |x| < 2T$.
:::

::: exercise exr:hht-square {level=2}
Chứng minh @lem:hht-square. Đặt $m(\eta) = -i \operatorname{sgn} \eta$. Trước hết chứng minh rằng $m(\eta) m(\xi - \eta) = 1 + m(\xi) \big( m(\eta) + m(\xi - \eta) \big)$ nếu $\xi$, $\eta$ và $\xi - \eta$ khác $0$.
:::

::: exercise exr:hht-dual-norm {level=2}
Cho $1 < p < \infty$. Chứng minh rằng chuẩn của $H$ trên $L^p(\mathbb{R})$ bằng chuẩn của nó trên $L^{p'}(\mathbb{R})$.
:::

::: exercise exr:hht-l1-divergence {level=2}
Chứng minh rằng có $f \in L^1(\mathbb{T})$ sao cho các tổng riêng $S_N f$ không hội tụ trong $L^1(\mathbb{T})$. Áp dụng $S_N$ cho các nhân Fejér.
:::

::: exercise exr:hht-characterization {level=3}
Chứng minh @prop:hht-characterization. Đặt $g(x) = e^{-\pi x^2}$, và chứng minh rằng $T$ là phép nhân biến đổi với $m = \widehat{Tg} / \hat g$.
:::

::: exercise exr:hht-growth {level=3}
Cho $E$ có độ đo hữu hạn và cho $1 < p < \infty$. Chứng minh rằng
$$ \lVert H 1_E \rVert_p^p = \frac{4 \, \Gamma(p + 1)}{\pi^p} \, |E| \sum_{j \ge 0} \frac{1}{(2j + 1)^p} . $$
Suy ra rằng $N_p \ge \frac{p}{e \pi}$. Bạn được giá trị nào với $p = 2$ và $p = 4$?
:::

::: exercise exr:hht-two-intervals {level=3}
Cho $E = [0, 1] \cup [2, 3]$ và $k = e^{\pi \alpha}$ với $\alpha > 0$. Tìm tường minh bốn khoảng của $\{ H 1_E > \alpha \}$. Đếm số nghiệm của mỗi phương trình bằng dấu tại các đầu mút, và kiểm tra @thm:hht-stein-weiss với $E$.
:::

::: exercise exr:hht-cotangent {level=3}
Cho $f$ khả vi liên tục hai lần trên $\mathbb{T}$. Chứng minh rằng
$$ \tilde f(x) = \lim_{\varepsilon \to 0} \int_{\varepsilon < |y| < 1/2} f(x - y) \cot(\pi y) \, dy . $$
:::

::: exercise exr:hht-rademacher {level=3}
Cho $r_j(x) = \operatorname{sgn} \sin(2^j \pi x)$ trên $(0, 1)$ với $j \ge 1$, và cho $\sum |a_j|^2 < \infty$. Chứng minh rằng $\sum_j a_j r_j$ hội tụ hầu khắp nơi. So sánh với @thm:hht-rademacher-menshov.
:::

::: exercise exr:hht-best-constants {level=4 source=pichorides1972}
Chứng minh rằng $N_p \ge \tan \frac{\pi}{2p}$ với $1 < p < 2$ và $N_p \ge \cot \frac{\pi}{2p}$ với $p > 2$. Với $0 < a < \frac1p$ hãy dùng các giá trị biên của $G(z) = \big( i \frac{z + 1}{z - 1} \big)^a - i^a$ trên đường thẳng thực, với nhánh chính của lũy thừa.
:::

::: exercise exr:hht-kolmogorov-proof {level=4}
Đây là một chứng minh của @eq:hht-weak bằng các hàm giải tích. Cho $f \ge 0$ bị chặn với giá compact, $F(z) = \frac{i}{\pi} \int \frac{f(y)}{z - y} \, dy$ với $\operatorname{Im} z > 0$, và $\Phi = \frac{F}{F + \alpha}$. Chứng minh rằng $\operatorname{Re} \Phi \ge 0$, và $\operatorname{Re} \Phi \ge \frac12$ tại những điểm có $|F| \ge \alpha$. Lấy tích phân của $\Phi$ trên một đường nằm ngang, và chứng minh $|\{ |Hf| > \alpha \}| \le \frac2\alpha \lVert f \rVert_1$. Hằng số nào suy ra được với $f$ thực?
:::

::: exercise exr:hht-compute {level=2 compute=true}
Với $n = 16, 64, 256$ chọn các số ngẫu nhiên $a_1, \dots, a_n$ với $|a_k| = n^{-1/2}$ và argument ngẫu nhiên, và đặt $f = \sum_{k=1}^n a_k e_k$. Tính chuẩn trong $L^2(\mathbb{T})$ của hàm cực đại $\max_{j \le n} \big| \sum_{k \le j} a_k e_k \big|$ trên một lưới. So sánh với cận của @lem:hht-dyadic-max.
:::

::: exercise exr:hht-lean {level=2 lean=true}
Chứng minh trong Lean rằng với các số thực phân biệt $x, y, z$
$$ \frac{1}{(x - y)(y - z)} + \frac{1}{(y - z)(z - x)} + \frac{1}{(z - x)(x - y)} = 0 . $$
Đẳng thức này dẫn tới số hạng $2 H(f \, Hf)$ của @lem:hht-square như thế nào?
:::

::: lean exr:hht-lean
:::

## Cùng trao đổi

- Dạy cho một người bạn vì sao tích phân $0$ của một mảnh xấu đáng giá hơn một cận cho độ lớn của nó.
- Thảo luận: chương này có nhiều chứng minh của @thm:hht-riesz. Những chứng minh nào trong số đó có thể dùng được trong $\mathbb{R}^n$?
- Dự án: vẽ các tập mức của $H 1_E$ với một tập $E$ mà bạn tự vẽ bằng tay, và kiểm tra độ đo của chúng.
