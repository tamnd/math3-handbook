---
title: "Bài tập"
source: content/N7-functional-analysis/12-schwartz-distributions/exercises.md
source_hash: "ec95494b"
translator: agent
reviewed_by: ""
---

::: exercise exr:lcvx-seminorm-examples {level=1}
Những hàm nào sau đây là nửa chuẩn trên $C^1[0, 1]$? Những nửa chuẩn nào là chuẩn?

1. $|f(0)| + |f'(0)|$.
2. $\sup |f'|$.
3. $|f(0)|^2$.
4. $\big| \int_0^1 f(x) \, dx \big|$.
:::

::: exercise exr:lcvx-jump {level=1}
Cho $a_1 < \dots < a_k$, với $a_0 = -\infty$ và $a_{k+1} = \infty$. Cho $g$ là một hàm trên $\mathbb{R}$ mà hạn chế của nó trên mỗi khoảng mở $(a_i, a_{i+1})$ mở rộng được thành một hàm $C^1$ trên bao đóng của khoảng đó (một nửa đường thẳng đóng ở hai đầu). Cho $\{ g' \}$ là đạo hàm theo từng điểm, xác định với $x \ne a_i$. Chứng tỏ rằng
$$ g' = \{ g' \} + \sum_{i = 1}^k \big( g(a_i +) - g(a_i -) \big) \, \delta_{a_i} . $$
Tính đạo hàm của $g(x) = (x + 1) \, \mathbf{1}_{[0, 1]}(x)$.
:::

::: exercise exr:lcvx-max {level=1}
Tính đạo hàm cấp một, cấp hai và cấp ba của $\max(x, 0)$ trên $\mathbb{R}$ theo nghĩa phân bố.
:::

::: exercise exr:lcvx-delta-support {level=1}
1. Tìm giá của $\delta_a$, của $\delta'$ và của $H$.
2. Chứng tỏ rằng $x \delta' = - \delta$. Vậy một hàm trơn triệt tiêu trên giá của $u$ không nhất thiết cho $a u = 0$.
:::

::: exercise exr:lcvx-pv-derivative {level=2}
Chứng tỏ rằng với mỗi hàm thử $\varphi$ trên $\mathbb{R}$,
$$ \Big\langle \Big( \operatorname{pv} \frac1x \Big)' , \varphi \Big\rangle = - \lim_{\varepsilon \to 0} \Big( \int_{|x| \ge \varepsilon} \frac{\varphi(x)}{x^2} \, dx - \frac{2 \varphi(0)}{\varepsilon} \Big) = - \int_0^\infty \frac{\varphi(x) + \varphi(-x) - 2 \varphi(0)}{x^2} \, dx . $$
:::

::: exercise exr:lcvx-x-pv {level=2}
Chứng tỏ rằng $x \operatorname{pv} \frac1x = 1$. Chứng tỏ rằng $u = \operatorname{pv} \frac1x + c \, \delta$ cũng giải $x u = 1$, với mỗi hằng số $c$.
:::

::: exercise exr:lcvx-delta-prime-order {level=2}
Chứng tỏ rằng $\delta'$ có cấp đúng bằng $1$.
:::

::: exercise exr:lcvx-approx-identity {level=2}
1. Cho $g \in L^1(\mathbb{R})$ với $\int g = 1$, và $g_\varepsilon(x) = g(x/\varepsilon)/\varepsilon$. Chứng tỏ rằng $g_\varepsilon \to \delta$ khi $\varepsilon \to 0$. Suy ra giới hạn của các hàm Gauss trong @fig:lcvx-delta.
2. Chứng tỏ rằng $n^2 \big( \mathbf{1}_{[-1/n, 0]} - \mathbf{1}_{[0, 1/n]} \big) \to \delta'$.
:::

::: exercise exr:lcvx-smooth-no-norm {level=2}
Chứng tỏ rằng không có chuẩn nào trên $C^\infty[0, 1]$ cho tôpô của các chuẩn $q_k$ trong Mục 12.1.
:::

::: exercise exr:lcvx-constant {level=2}
Cho $u \in \mathcal{D}'(\mathbb{R})$ với $u' = 0$. Chứng tỏ rằng $u$ là một hàm hằng. Gợi ý: cố định một hàm thử $\theta$ với $\int \theta = 1$, và chứng tỏ rằng một hàm thử có tích phân $0$ là đạo hàm của một hàm thử.
:::

::: exercise exr:lcvx-smooth-complete {level=3}
Chứng tỏ rằng $C^\infty[0, 1]$ với các chuẩn $q_k$ là đầy đủ, nên nó là một không gian Fréchet.
:::

::: exercise exr:lcvx-density-c1 {level=3}
Cho $C^1_0(\mathbb{R})$ là không gian các hàm $C^1$ $g$ với $g(x) \to 0$ và $g'(x) \to 0$ khi $|x| \to \infty$, với chuẩn $\sup |g| + \sup |g'|$. Chứng tỏ rằng $C_c^\infty(\mathbb{R})$ trù mật trong $C^1_0(\mathbb{R})$.
:::

::: exercise exr:lcvx-heat {level=3}
Trên $\mathbb{R}^2$ với các điểm $(t, x)$, đặt $E(t, x) = H(t) \, (4 \pi t)^{-1/2} e^{-x^2/(4 t)}$. Chứng tỏ rằng $E$ khả tích địa phương và rằng $(\partial_t - \partial_x^2) E = \delta$.
:::

::: exercise exr:lcvx-x-power {level=3}
Cho $k \ge 1$. Chứng tỏ rằng $u \in \mathcal{D}'(\mathbb{R})$ thỏa mãn $x^k u = 0$ khi và chỉ khi $u = \sum_{j < k} c_j \, \delta^{(j)}$ với các hằng số $c_j$ nào đó.
:::

::: exercise exr:lcvx-schwartz1950 {level=4 source=schwartz1950}
Cho $u \in \mathcal{D}'(\mathbb{R})$, và cho $I$ là một khoảng mở bị chặn. Chứng tỏ rằng có một hàm liên tục $G$ trên $\mathbb{R}$ và một số nguyên $N$ với $u = G^{(N)}$ trên $I$, tức là $\langle u, \varphi \rangle = (-1)^N \int G \varphi^{(N)} \, dx$ với mỗi $\varphi$ có giá nằm trong $I$. Gợi ý: chặn $p_m(\varphi)$ bởi $\int |\varphi^{(m+1)}|$, và dùng định lý Hahn-Banach cùng đối ngẫu của $L^1$.
:::

::: exercise exr:lcvx-malgrange1956 {level=4 source=malgrange1956}
Cho $P(z) = z^k + a_{k-1} z^{k-1} + \dots + a_0$ với $a_j$ phức, và đặt $D = d/dx$.

1. Với $\lambda \in \mathbb{C}$, chứng tỏ rằng $(D - \lambda)(H e^{\lambda x}) = \delta$.
2. Cho $y$ là nghiệm của $P(D) y = 0$ với $y(0) = \dots = y^{(k-2)}(0) = 0$ và $y^{(k-1)}(0) = 1$. Chứng tỏ rằng $P(D)(H y) = \delta$.
3. Nếu $P$ có các nghiệm phân biệt $\lambda_1, \dots, \lambda_k$, chứng tỏ rằng $y = \sum_j e^{\lambda_j x} / P'(\lambda_j)$.
4. Tìm một nghiệm cơ bản của $D^2 + 1$.
:::

::: exercise exr:lcvx-rates {level=2 compute=true}
Cho $\psi$ là hàm bướu trên $\mathbb{R}$, $a_n = n \int_0^{1/n} \psi(x) \, dx$, và $b_n = \int x \psi(x) \sin(n x) \, dx$.

1. Tính $a_n - 1/e$ với $n = 10$, $100$ và $1000$. Chứng tỏ rằng $n^2 (a_n - 1/e)$ gần một hằng số, tìm hằng số đó từ công thức Taylor, và tìm hệ số góc của $\log |a_n - 1/e|$ theo $\log n$.
2. Vì sao $x \psi(x)$ được dùng trong $b_n$ mà không phải $\psi$? Tính $b_n$ với $n = 20, 40, \dots, 640$, và các số $k_n = \log_2 |b_n / b_{2n}|$. Giải thích vì sao các $k_n$ với $n = 20 \cdot 2^i$, $i \ge 0$, không bị chặn.
:::

::: exercise exr:lcvx-lean {level=1 lean=true}
Trong Lean với Mathlib, cho `p : Seminorm ℝ E` trên một không gian vectơ thực `E`. Chứng minh `p (x + y) ≤ p x + p y` bằng `map_add_le_add p x y`, và chứng minh `p 0 = 0`.
:::

::: lean exr:lcvx-lean
:::
