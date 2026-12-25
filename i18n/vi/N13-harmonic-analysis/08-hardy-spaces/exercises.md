---
title: "Bài tập"
source: content/N13-harmonic-analysis/08-hardy-spaces/exercises.md
source_hash: "6c13ac63"
translator: agent
reviewed_by: ""
---

::: exercise exr:hhs-which {level=1}
Cho các hàm sau trên đường thẳng: $f_1 = 1_{[0, 1)} - 1_{[1, 2)}$, $f_2(x) = \frac x2 \, 1_{[-1, 1]}(x)$, $f_3 = \frac12 \, 1_{[0, 1)}$ và $f_4 = \frac14 (1_{[0, 1)} - 1_{[3, 4)})$. Hàm nào là nguyên tử $H^1$?
:::

::: exercise exr:hhs-scaling {level=1}
Cho $f \in H^1(\mathbb{R}^n)$, $r > 0$, $h \in \mathbb{R}^n$ và $g(x) = f(rx - h)$. Chứng minh rằng $\lVert g \rVert_{H^1} = r^{-n} \lVert f \rVert_{H^1}$.
:::

::: exercise exr:hhs-integral {level=1}
Chứng minh rằng $\int f \, dx = 0$ với mọi $f \in H^1(\mathbb{R}^n)$. Những $f \in H^1$ nào thỏa mãn $f \ge 0$? Với $c$ nào thì $1_{[0, 2]} - c \, 1_{[0, 1]}$ thuộc $H^1(\mathbb{R})$?
:::

::: exercise exr:hhs-constant {level=1}
Cho $f = 1_{[0, 1)} - 1_{[1, 2)}$. Với những $c \in \mathbb{C}$ nào thì $cf$ là một nguyên tử? Chứng minh rằng $\lVert f \rVert_{H^1} = 2$.
:::

::: exercise exr:hhs-bounded {level=2}
Cho $f$ bị chặn và bằng $0$ ở ngoài một hình lập phương $Q$, với $\int f = 0$. Chứng minh rằng $f \in H^1$ và $\lVert f \rVert_{H^1} \le |Q| \, \lVert f \rVert_\infty$. So sánh cận này với @ex:hhs-telescoping cho $1_{[0, 1)} - 1_{[N, N+1)}$.
:::

::: exercise exr:hhs-tail {level=2}
Cho $f(x) = \frac{1}{x \log^2 x}$ với $x > e$, $f = -1$ trên $[0, 1]$, và $f = 0$ ở những nơi khác. Chứng minh rằng $f \in L^1(\mathbb{R})$, $\int f = 0$ và $f \notin H^1(\mathbb{R})$.
:::

::: exercise exr:hhs-fourier {level=2}
Chứng minh rằng với mọi $f \in H^1(\mathbb{R}^n)$, hàm $\hat f$ liên tục và $\hat f(0) = 0$. Với $\xi_0 \ne 0$, tìm $f \in H^1(\mathbb{R}^n)$ có $\hat f(\xi_0) \ne 0$.
:::

::: exercise exr:hhs-two-blocks {level=2}
Cho $N \ge 1$ là một số thực. Chứng minh rằng $\lVert 1_{[0, 1)} - 1_{[N, N+1)} \rVert_{H^1} \le 2 + 2 \log_2 (N + 1)$.
:::

::: exercise exr:hhs-l2-atoms {level=2}
Chứng minh @prop:hhs-l2-atoms.
:::

::: exercise exr:hhs-hardy-inequality {level=3}
Chứng minh bất đẳng thức Hardy: với $f \in H^1(\mathbb{R})$ ta có $\int_{\mathbb{R}} \frac{|\hat f(\xi)|}{|\xi|} \, d\xi \le (\pi + \sqrt2) \, \lVert f \rVert_{H^1}$.
:::

::: exercise exr:hhs-llogl {level=3}
Cho $f \in L^1(\mathbb{R}^n)$ bằng $0$ ở ngoài một hình cầu, với $\int f = 0$, và cho $|f| \log^+ |f|$ khả tích. Chứng minh rằng $f \in H^1(\mathbb{R}^n)$.
:::

::: exercise exr:hhs-positive {level=3}
Cho $f \in H^1(\mathbb{R}^n)$ và $f \ge 0$ trên một hình cầu $B_R(z)$. Chứng minh rằng $f \log^+ f$ khả tích trên $B_{R'}(z)$ với mỗi $R' < R$. Chặn các trung bình của $f$ trên các hình cầu nhỏ bởi $M_\Phi f$ với $\Phi \ge 0$.
:::

::: exercise exr:hhs-not-reflexive {level=3}
Cho $a_j = \frac j2 \operatorname{sgn}(x) \, 1_{\{|x| < 1/j\}}$. Chứng minh rằng không dãy con nào của $(a_j)$ hội tụ yếu trong $H^1(\mathbb{R})$. Suy ra rằng $H^1(\mathbb{R})$ không phản xạ.
:::

::: exercise exr:hhs-poincare-cubes {level=3}
Chứng minh @lem:hhs-poincare cho các hình lập phương $Q$ thay cho các hình cầu, với $\ell(Q)$ thay cho $t$.
:::

::: exercise exr:hhs-riesz-higher {level=4 source=feffermanstein1972}
1. Cho $A$ là một ma trận thực đối xứng có $n + 1$ hàng và có vết $0$, và cho $e$ là một vectơ đơn vị. Chứng minh rằng $|Ae|^2 \le \frac{n}{n+1} \lVert A \rVert^2$, trong đó $\lVert A \rVert^2$ là tổng các bình phương của các phần tử.
2. Cho $h$ thực và điều hòa trên một tập mở trong $\mathbb{R}^{n+1}$ và $F = \nabla h$. Chứng minh rằng $\Delta |F|^q \ge 0$ ở nơi $F \ne 0$, với $q \ge \frac{n-1}{n}$.
3. Cho $n \ge 2$, và cho $f \in L^1 \cap L^2(\mathbb{R}^n)$ là thực với $R_1 f, \dots, R_n f \in L^1$. Chứng minh bất đẳng thức thứ nhất của @eq:hhs-riesz.
:::

::: exercise exr:hhs-latter {level=4 source=latter1978}
Cho $0 < p \le 1$ và $f \in L^1(\mathbb{R}^n)$ với $\mathcal{G} f \in L^p$. Chứng minh rằng $f = \sum_j c_j a_j$ theo nghĩa phân bố, trong đó $\int a_j = 0$, $a_j = 0$ ở ngoài một hình lập phương $Q_j$, $|a_j| \le |Q_j|^{-1/p}$ và $\sum_j |c_j|^p \le C \lVert \mathcal{G} f \rVert_p^p$. Với những $p$ nào thì $\lVert \mathcal{G} a \rVert_p$ bị chặn bởi cùng một hằng số cho mọi hàm $a$ như vậy?
:::

::: exercise exr:hhs-compute {level=2 compute=true}
Tính $\lVert Hf_N \rVert_1$ với $N = 1, 10, \dots, 10^6$ bằng @alg:hhs-hilbert-l1. Dùng $F$ để tìm phần của chuẩn đến từ $|x| > 2N$, và giới hạn của nó khi $N \to \infty$. Sự tăng nằm ở đâu?
:::

::: exercise exr:hhs-lean {level=2 lean=true}
Cho $\mu$ là một độ đo, và cho $a_1, \dots, a_m$ khả tích với $\int a_j \, d\mu = 0$ và $\int |a_j| \, d\mu \le 1$. Chứng minh trong Lean rằng $\sum_j c_j a_j$ có tích phân $0$ và có chuẩn trong $L^1$ không quá $\sum_j |c_j|$. Trong Mathlib tích phân của một hàm không khả tích là $0$. Có thể bỏ từ “khả tích” không?
:::

::: lean exr:hhs-lean
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao $\lVert f_N \rVert_{H^1}$ tăng như $\log N$ mà không tăng như $N$.
- Thảo luận: ở đâu trong chương này một cận cho các nguyên tử dẫn tới một cận trong $H^1$, và mỗi lần ta dùng thêm kết quả thứ hai nào?
- Dự án: lấy một hàng của một ảnh xám, trừ đi trung bình của nó, và tìm các nguyên tử nhị phân của nó bằng @alg:hhs-atoms. Những nguyên tử nào nằm ở mép của các vật thể?
