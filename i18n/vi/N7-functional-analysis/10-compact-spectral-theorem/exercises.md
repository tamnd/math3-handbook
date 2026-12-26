---
title: "Bài tập"
source: content/N7-functional-analysis/10-compact-spectral-theorem/exercises.md
source_hash: "e27c22d5"
translator: agent
reviewed_by: ""
---

::: exercise exr:cst-kernel-quadratic {level=1}
Cho $T$ là toán tử tích phân trên $L^2[0, 1]$ với nhân $x^2 + y^2$.

1. Chứng minh rằng ảnh của $T$ là bao tuyến tính của $1$ và $x^2$, và tìm hai trị riêng khác không của $T$ cùng các hàm riêng của chúng.
2. Kiểm tra rằng tổng các trị riêng bằng $\int_0^1 k(x, x) \, dx$, và tổng bình phương của chúng bằng $\lVert k \rVert_{L^2}^2$.
3. $k$ có phải là một hạch Mercer không?
:::

::: exercise exr:cst-hs-volterra {level=1}
Tính $\lVert V^* V \rVert_{\mathrm{HS}}$ từ nhân $1 - \max(x, y)$, và suy ra $\sum_{n \ge 1} (2n - 1)^{-4} = \pi^4/96$.
:::

::: exercise exr:cst-rayleigh-second {level=1}
Cho $f(x) = x (1 - x)(1 - 2x)$.

1. Chứng minh rằng $f$ trực giao với mỗi $\sin(n \pi x)$ với $n$ lẻ.
2. Tính $R_K(f)$, và chứng minh rằng nó là một cận dưới của $\mu_2 = 1/(4 \pi^2)$. Cận đó sát đến mức nào?
:::

::: exercise exr:cst-volterra-square {level=2}
Cho $T = V^2$, nên $T f(x) = \int_0^x (x - t) f(t) \, dt$.

1. Chứng minh rằng $T^* T u = \mu u$ với $\mu > 0$ dẫn tới $u'''' = u/\mu$ với $u(1) = u'(1) = 0$ và $u''(0) = u'''(0) = 0$.
2. Suy ra rằng $s_n(T) = 1/\kappa_n^2$, trong đó $\kappa_1 < \kappa_2 < \cdots$ là các nghiệm dương của $1 + \cos\kappa \cosh\kappa = 0$.
3. Tính bằng số $\kappa_1$, $s_1(T)$ và $s_2(T)$, và so sánh $\lVert V^2 \rVert$ với $\lVert V \rVert^2$.
:::

::: exercise exr:cst-exp-kernel {level=2}
Cho $k(x, y) = e^{-|x - y|}$ trên $[0, 1]^2$.

1. Chứng minh rằng $u = T_k f$ thỏa $-u'' + u = 2 f$, $u'(0) = u(0)$ và $u'(1) = -u(1)$, với $f$ liên tục.
2. Suy ra rằng các trị riêng là $\mu = 2/(1 + \omega^2)$, trong đó $\omega > 0$ là nghiệm của $\tan\omega = 2\omega/(\omega^2 - 1)$, và tìm các hàm riêng.
3. Tính năm trị riêng đầu tiên, và so sánh tổng của chúng với vết $\int_0^1 k(x, x) \, dx$.
:::

::: exercise exr:cst-periodic-kernel {level=2}
Cho $g(t) = \frac12 (t^2 - t + \frac16)$ với $0 \le t \le 1$, thác triển tuần hoàn với chu kỳ $1$, và cho $k(x, y) = g(x - y)$ trên $[0, 1]^2$.

1. Chứng minh rằng $g(t) = \sum_{n \ge 1} \cos(2 \pi n t)/(2 \pi^2 n^2)$.
2. Tìm các trị riêng và các hàm riêng của $T_k$, cùng với bội của chúng.
3. Tính $\lVert k \rVert_{L^2}$, và một lần nữa suy ra $\sum_n 1/n^4 = \pi^4/90$.
:::

::: exercise exr:cst-sqrt-k {level=2}
1. Tìm các trị riêng và các hàm riêng của $\sqrt{K}$.
2. Chứng minh rằng $\sqrt{K}$ là một toán tử Hilbert-Schmidt nhưng không thuộc lớp vết.
3. Dùng $\sum_{n \ge 1} \cos(n\theta)/n = -\log|2 \sin(\theta/2)|$ trong $L^2[-\pi, \pi]$ để chứng minh rằng $\sqrt{K}$ là toán tử tích phân với nhân $\frac1\pi \log \big| \sin(\frac{\pi (x + y)}{2}) / \sin(\frac{\pi (x - y)}{2}) \big|$.
:::

::: exercise exr:cst-weyl-square {level=2}
Trên hình vuông đơn vị $Q = [0, 1]^2$, các hàm $2 \sin(m \pi x) \sin(n \pi y)$, $m, n \ge 1$, tạo thành một hệ trực chuẩn đầy đủ của $L^2(Q)$, theo chứng minh của @thm:cst-hilbert-schmidt-kernel. Chúng là các hàm riêng của $-\Delta u = \lambda u$ với $u = 0$ trên biên.

1. Tìm các trị riêng, và chứng minh rằng $N(t)$ là số các điểm $(m, n)$ với $m, n \ge 1$ nằm trong đĩa bán kính $\sqrt t/\pi$.
2. Chứng minh rằng $N(t) \sim t/(4 \pi)$, chính là @eq:cst-weyl với $|Q| = 1$.
3. Chứng minh rằng trị riêng $5 \pi^2$ là trị riêng kép, và tìm một trị riêng có bội $3$ trở lên.
:::

::: exercise exr:cst-resonance {level=2}
Xét $f - \lambda K f = 1$.

1. Khi $\sqrt\lambda/2$ không phải là một bội lẻ của $\pi/2$, chứng minh rằng $f(x) = \cos(\sqrt\lambda (x - \frac12)) / \cos(\sqrt\lambda/2)$.
2. Viết nghiệm @eq:cst-solution với $\lambda = 5$, và tính các tổng riêng của nó tại $x = \frac12$ để so với $f(\frac12)$.
3. Với những $\lambda = n^2 \pi^2$ nào thì phương trình giải được? Tìm mọi nghiệm với $\lambda = 4 \pi^2$.
:::

::: exercise exr:cst-normal {level=3}
Cho $H$ là một không gian Hilbert phức, và cho $T \in B(H)$ compact và chuẩn tắc. Chứng minh rằng có một dãy trực chuẩn $(e_n)$ và các số phức $\lambda_n \ne 0$, với $|\lambda_n| \to 0$ khi dãy là vô hạn, sao cho $T x = \sum_n \lambda_n \langle e_n, x \rangle e_n$ với mỗi $x$. Dùng các toán tử tự liên hợp compact $A = \frac12 (T + T^*)$ và $B = \frac{1}{2i} (T - T^*)$, vốn giao hoán với nhau, và các không gian riêng của $A$.
:::

::: exercise exr:cst-min-max-proof {level=3}
Chứng minh @thm:cst-min-max.

1. Cho $E$ có số chiều $n$. Chứng minh rằng $E$ chứa một vectơ đơn vị trực giao với $e_1^+, \dots, e_{n-1}^+$, và rằng $R_T \le \mu_n^+$ tại vectơ này.
2. Chứng minh rằng $R_T \ge \mu_n^+$ trên bao tuyến tính của $e_1^+, \dots, e_n^+$.
3. Chứng minh rằng nếu $T$ có ít hơn $n$ trị riêng dương thì mỗi không gian $n$ chiều $E$ chứa một vectơ $x \ne 0$ với $R_T(x) \le 0$.
:::

::: exercise exr:cst-mercer-proof {level=3}
Chứng minh @thm:cst-mercer. Đặt $k_N(x, y) = k(x, y) - \sum_{n \le N} \mu_n e_n(x) \overline{e_n(y)}$.

1. Chứng minh rằng $k_N$ liên tục và $T_{k_N}$ dương.
2. Chứng minh rằng $k_N(x, x) \ge 0$. Nếu $k_N(x_0, x_0) < 0$, hãy lấy tích phân $k_N$ với một hàm dạng bướu tại $x_0$.
3. Suy ra rằng $\sum_n \mu_n |e_n(x)|^2 \le k(x, x)$, và chặn các phần đuôi của @eq:cst-mercer bằng bất đẳng thức Cauchy-Schwarz.
4. Với $x$ cố định, chứng minh rằng chuỗi hội tụ đều theo $y$, và tổng của nó là $k(x, y)$.
5. Kết luận bằng định lý Dini (@prop:nsp-dini) trên đường chéo.
:::

::: exercise exr:cst-weak-compactness {level=3}
Cho $T \in B(H)$ compact và tự liên hợp, với $H$ khả li.

1. Chứng minh rằng $x \mapsto \langle x, T x \rangle$ đạt cận trên đúng của nó trên hình cầu đơn vị đóng. Dùng @prop:fred-weak-to-norm và tính compact dãy yếu của hình cầu (Chương 7).
2. Nếu cận trên đúng là dương, chứng minh rằng nó đạt được tại một vectơ đơn vị, và vectơ này là một vectơ riêng.
3. Suy ra rằng một toán tử tự liên hợp compact không có trị riêng nào khác $0$ thì bằng $0$. Toán tử $M f(x) = x f(x)$ trên $L^2[0, 1]$ là tự liên hợp (@sec:sptr-self-adjoint) và không có trị riêng (@ex:sptr-multiplication-no-eigenvalue). Chứng minh rằng $\sup \{ \langle f, M f \rangle : \lVert f \rVert \le 1 \} = 1$ không đạt được, nên phần 1 không đúng cho $M$.
:::

::: exercise exr:cst-trace-basis {level=3}
Cho $T \in B(H)$ compact, tự liên hợp, dương và thuộc lớp vết, với $H$ khả li.

1. Chứng minh rằng $\sum_n \langle u_n, T u_n \rangle = \lVert \sqrt T \rVert_{\mathrm{HS}}^2 = \operatorname{tr} T$ với mỗi hệ trực chuẩn đầy đủ đếm được $(u_n)$.
2. Với $K$ và hệ $1$, $\sqrt2 \cos(n \pi x)$, tính $\langle u_n, K u_n \rangle$, và kiểm tra rằng tổng bằng $\frac16$.
3. Chứng minh rằng một toán tử compact dương $T$ với $\sum_n \langle u_n, T u_n \rangle < \infty$ đối với một hệ trực chuẩn đầy đủ nào đó thì thuộc lớp vết.
:::

::: exercise exr:cst-schmidt-best {level=4 source=schmidt1907}
Cho $T \colon H_1 \to H_2$ compact với các giá trị kỳ dị $s_n$.

1. Cho $F$ có hạng không quá $N$. Chứng minh rằng có một vectơ đơn vị trong bao tuyến tính của $e_1, \dots, e_{N+1}$ nằm trong $\ker F$, và suy ra $\lVert T - F \rVert \ge s_{N+1}$.
2. Chứng minh rằng $N$ số hạng đầu tiên của @eq:cst-schmidt đạt cận này.
3. Với $T$ là toán tử Hilbert-Schmidt, chứng minh rằng $\lVert T - F \rVert_{\mathrm{HS}}^2 \ge \sum_{n > N} s_n^2$. Dùng $s_{m+n-1}(A + B) \le s_m(A) + s_n(B)$, là hệ quả của phần 1.
4. Suy ra rằng với $k \in L^2([0, 1]^2)$, xấp xỉ tốt nhất trong $L^2$ bởi $\sum_{j \le N} a_j(x) b_j(y)$ là tổng của $N$ số hạng đầu tiên trong khai triển Schmidt của $T_k$.
:::

::: exercise exr:cst-mercer-positive {level=4 source=mercer1909}
Cho $k$ liên tục trên $[a, b]^2$ với $k(y, x) = \overline{k(x, y)}$, và giả sử $T_k$ dương. Chứng minh rằng $k$ là một hạch Mercer. Với các điểm phân biệt $x_i$ và các số $c_i$ cho trước, lấy $f = \sum_i c_i \varphi_{\varepsilon, i}$, trong đó $\varphi_{\varepsilon, i} \ge 0$ có tích phân bằng $1$ và triệt tiêu ngoài khoảng cách $\varepsilon$ quanh $x_i$, rồi cho $\varepsilon \to 0$.
:::

::: exercise exr:cst-compute {level=2 compute=true}
Rời rạc hóa $K$ bằng @alg:cst-kernel với $n = 10$, $100$ và $1000$ khoảng.

1. So sánh ba trị riêng lớn nhất với $1/(k^2 \pi^2)$. Sai số phụ thuộc vào $n$ thế nào?
2. So sánh tổng mọi trị riêng với $\frac16$.
3. Chứng minh rằng ma trận của các nút trong là nghịch đảo của $n^2$ nhân với ma trận sai phân cấp hai, và tìm các trị riêng của nó ở dạng hiển. Giải thích các kết quả của phần 1 và 2.
:::

::: exercise exr:cst-lean {level=1 lean=true}
Trong Lean với Mathlib, cho `T : E →L[ℂ] E` compact trên một không gian Hilbert phức `E`, với `(T : E →ₗ[ℂ] E).IsSymmetric`. Chứng minh rằng bao đóng của tổng các không gian riêng của `T` là toàn bộ không gian. Dùng `ContinuousLinearMap.orthogonalComplement_iSup_eigenspaces_eq_bot` và `Submodule.topologicalClosure_eq_top_iff`. Sau đó chứng minh rằng `T = 0` nếu mỗi trị riêng của `T` bằng $0$, với `ContinuousLinearMap.eq_zero_of_forall_hasEigenvalue_eq_zero`. Các phát biểu này là phần nào của @thm:cst-spectral?
:::

::: lean exr:cst-lean
:::
