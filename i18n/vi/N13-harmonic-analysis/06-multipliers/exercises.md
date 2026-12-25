---
title: "Bài tập"
source: content/N13-harmonic-analysis/06-multipliers/exercises.md
source_hash: "3026d19e"
translator: agent
reviewed_by: ""
---

::: exercise exr:hml-symbols {level=1}
Những ký hiệu nào sau đây trong mặt phẳng thỏa mãn điều kiện Mikhlin @eq:hml-mikhlin: $\frac{\xi_1}{|\xi|}$, $\frac{1}{1 + |\xi|^2}$, $\sin \xi_1$, $\operatorname{sgn} \xi_1$, $\cos(\log |\xi|)$? Những ký hiệu nào là nhân tử $L^p$ với mọi $1 < p < \infty$?
:::

::: exercise exr:hml-translation {level=1}
Cho $a \in \mathbb{R}^n$, $a \ne 0$. Tìm các chuẩn của $e^{2\pi i a \cdot \xi}$, $\cos(2\pi a \cdot \xi)$ và $\sin(2\pi a \cdot \xi)$ trong $\mathcal{M}_p(\mathbb{R}^n)$ với $1 \le p \le \infty$.
:::

::: exercise exr:hml-fejer {level=1}
Gọi $S_N$ là tổng riêng bậc $N$ của một chuỗi Fourier trên đường tròn, và gọi $\sigma_N$ là trung bình của $S_0, \dots, S_{N-1}$. Tìm các hàm trên $\mathbb{R}$ liên tục tại các số nguyên và có các giá trị tại đó là các nhân tử của $S_N$ và $\sigma_N$. Từ đó suy ra những cận nào trên $L^p(\mathbb{T})$?
:::

::: exercise exr:hml-resolvent {level=1}
Tìm ký hiệu của $\partial_1 \partial_2 (I - \Delta)^{-1}$ trên $\mathbb{R}^n$, $n \ge 2$, và chuẩn của nó với $p = 2$. Với những $p$ nào nó là một nhân tử?
:::

::: exercise exr:hml-rules {level=2}
Chứng minh các quy tắc 1, 2, 4 và 5 của @prop:hml-rules.
:::

::: exercise exr:hml-between {level=2}
Cho $1 \le p \le \infty$, $p \ne 2$, và cho $q$ nằm giữa $p$ và $2$. Chứng minh rằng
$$ \lVert m \rVert_{\mathcal{M}_q} \le \lVert m \rVert_\infty^{1 - \theta} \lVert m \rVert_{\mathcal{M}_p}^\theta , \qquad \theta = \frac{|\frac1q - \frac12|}{|\frac1p - \frac12|} , $$
và chứng minh quy tắc 3 của @prop:hml-rules.
:::

::: exercise exr:hml-one {level=2}
Chứng minh @prop:hml-one.
:::

::: exercise exr:hml-mixed {level=2}
Cho $1 < p < \infty$ và $n \ge 2$. Chứng minh rằng $\lVert \partial_1 \partial_2 u \rVert_p \le C_p (\lVert \partial_1^2 u \rVert_p + \lVert \partial_2^2 u \rVert_p)$ với $u \in \mathcal{S}(\mathbb{R}^n)$, ở đó $C_p$ không phụ thuộc vào $n$.
:::

::: exercise exr:hml-homogeneous {level=2}
Cho $m$ trơn trên $\mathbb{R}^n \setminus \{0\}$ với $m(t\xi) = m(\xi)$ khi $t > 0$. Chứng minh rằng $m \in \mathcal{M}_p$ với $1 < p < \infty$. Chứng minh rằng $m \in \mathcal{M}_1$ chỉ khi $m$ là hằng.
:::

::: exercise exr:hml-chirp {level=3}
Chứng minh @prop:hml-chirp.
:::

::: exercise exr:hml-imaginary {level=3}
1. Chứng minh @eq:hml-imaginary.
2. Cho $k = [\frac n2] + 1$, $1 < p < \infty$ và $\varepsilon > 0$. Chứng minh rằng $\lVert \, |\xi|^{is} \rVert_{\mathcal{M}_p} \le C (1 + |s|)^{2k |\frac1p - \frac12| + \varepsilon}$, ở đó $C$ không phụ thuộc vào $s$.
:::

::: exercise exr:hml-l1 {level=3}
Cho $n \ge 2$. Chứng minh rằng không có hằng số $C$ nào sao cho $\lVert \partial_1^2 u \rVert_1 \le C \lVert \Delta u \rVert_1$ với mọi $u \in \mathcal{S}(\mathbb{R}^n)$.
:::

::: exercise exr:hml-heat {level=3}
Cho $1 < p < \infty$ và $\kappa > 0$. Chứng minh rằng với $u \in \mathcal{S}(\mathbb{R}^n \times \mathbb{R})$ và $1 \le i, j \le n$
$$ \lVert \partial_t u \rVert_p + \kappa \lVert \partial_i \partial_j u \rVert_p \le C \lVert \partial_t u - \kappa \Delta u \rVert_p , $$
ở đó $C$ chỉ phụ thuộc vào $p$ và $n$.
:::

::: exercise exr:hml-boxes {level=3}
Cho $1 < p < \infty$ và $f \in L^p(\mathbb{T}^n)$.

1. Với $N \in \mathbb{N}^n$ gọi $S_N f$ là tổng của $\hat f(k) e_k$ trên mọi $k$ có $|k_i| \le N_i$ với mọi $i$. Chứng minh rằng $S_N f \to f$ trong $L^p$ khi $\min_i N_i \to \infty$.
2. Cho $P$ là một đa giác lồi compact trong mặt phẳng có $0$ ở phần trong, và $n = 2$. Chứng minh rằng các tổng trên $k \in RP$ hội tụ tới $f$ trong $L^p$ khi $R \to \infty$.
:::

::: exercise exr:hml-sharp {level=4 source=hormander1960}
Cho $\chi \ne 0$ là một hàm trơn có giá compact trong $\mathbb{R}^n \setminus \{0\}$, và đặt $m_t(\xi) = e^{it|\xi|^2} \chi(\xi)$ với $t \ge 1$.

1. Chứng minh rằng $\lVert m_t \rVert_{\mathcal{M}_p} \ge c \, t^{n |\frac1p - \frac12|}$ với $c > 0$ không phụ thuộc vào $t$.
2. Giả sử điều kiện @eq:hml-mikhlin với mọi $|\beta| \le k$ kéo theo $\lVert m \rVert_{\mathcal{M}_p} \le C_{p,n} A$ với mọi $1 < p < \infty$. Chứng minh rằng $k \ge \frac n2$. Với những $n$ nào điều này cho thấy số $[\frac n2] + 1$ là tốt nhất có thể?
:::

::: exercise exr:hml-subspace {level=4 source=deleeuw1965}
Cho $1 < p < \infty$, và cho $m \in \mathcal{M}_p(\mathbb{R}^n \times \mathbb{R}^l)$ bị chặn và liên tục tại $(\xi, 0)$ với hầu hết mọi $\xi \in \mathbb{R}^n$.

1. Chứng minh rằng $m_0(\xi) = m(\xi, 0)$ thuộc $\mathcal{M}_p(\mathbb{R}^n)$ với $\lVert m_0 \rVert_{\mathcal{M}_p} \le \lVert m \rVert_{\mathcal{M}_p}$.
2. Giả sử với một $p$ nào đó hàm chỉ thị của hình tròn đơn vị không thuộc $\mathcal{M}_p(\mathbb{R}^2)$. Điều gì suy ra cho hình cầu đơn vị của $\mathbb{R}^n$, $n \ge 3$?
:::

::: exercise exr:hml-compute {level=2 compute=true}
Chạy @alg:hml-lower-bound với $20$ bước cho hình vuông và cho hình tròn trong mặt phẳng, với $p = 4$, $6$, $8$ và $N = 2$, $4$, $8$. Chọn $M > 2pN$. Bạn biết những cận trên nào cho hình vuông? Những kết quả nào là cận dưới của chuẩn của hàm chỉ thị của hình tròn đơn vị?
:::

::: exercise exr:hml-lean {level=2 lean=true}
Mathlib có toán tử $T_g$ trên các hàm Schwartz với tên `SchwartzMap.fourierMultiplierCLM`. Chứng minh trong Lean rằng $T_g T_h = T_{gh}$ với hai ký hiệu tăng ôn hòa, và rằng $T_g$ và $T_h$ giao hoán.
:::

::: lean exr:hml-lean
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao $e^{i\xi^2}$ tệ hơn một bước nhảy, dù nó trơn.
- Thảo luận: số đạo hàm được dùng ở những chỗ nào trong chứng minh của định lý Mikhlin?
- Dạy con đường từ đường thẳng đến đường tròn với tổng riêng bậc $1$. Vì sao phép cắt phải tránh các số nguyên?
- Dự án: sửa chương trình để nó cắt bằng một đa giác đều có $k$ cạnh, và so sánh các kết quả với hình tròn khi $k$ tăng.
