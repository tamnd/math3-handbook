---
title: "Bài tập"
source: content/N12-spectral-theory/07-perturbation-theory/exercises.md
source_hash: "f767a35b"
translator: agent
reviewed_by: ""
---

::: exercise exr:krel-bounded {level=1}
Chứng minh rằng một toán tử bị chặn $B$ trên $\mathcal{H}$ là $A$-bị chặn với cận tương đối $0$ với mọi $A$ xác định trù mật. Chứng minh rằng nếu $A$ bị chặn và $D(A) = \mathcal{H}$ thì mọi $B$ là $A$-bị chặn đều bị chặn.
:::

::: exercise exr:krel-derivative {level=1}
Cho $A = -\frac{d^2}{dx^2}$ trên $H^2(\mathbb{R})$. Dùng biến đổi Fourier, chứng minh rằng $\lVert u' \rVert \le \varepsilon \lVert u'' \rVert + \frac{1}{4\varepsilon} \lVert u \rVert$ với mọi $\varepsilon > 0$, nên $\frac{d}{dx}$ có cận tương đối $0$. Với $u_\lambda(x) = u(\lambda x)$, chứng minh rằng không có bất đẳng thức $\lVert u' \rVert \le a \lVert u'' \rVert$ nào đúng với $b = 0$.
:::

::: exercise exr:krel-riesz-matrix {level=1}
Cho $A = \begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix}$ và $\Gamma$ là đường tròn $|z - 1| = \frac12$. Tính $P_\Gamma$ từ @eq:krel-riesz. Kiểm tra rằng $P_\Gamma^2 = P_\Gamma$, rằng $P_\Gamma$ không phải là một phép chiếu trực giao, và ảnh cùng hạt nhân của nó là các không gian riêng của $1$ và $2$.
:::

::: exercise exr:krel-linear-series {level=1}
Cho $H_0 = H_{osc}$ và $B = x$, là $H_0$-bị chặn theo @ex:krel-oscillator-x. Với $\langle g_{n-1}, x g_n \rangle = \sqrt{n/2}$, tìm $E_1$ và $E_2$ của @prop:krel-rayleigh-schrodinger cho trạng thái cơ bản của $H_0 + \beta x$.
:::

::: exercise exr:krel-relative-resolvent {level=2}
Chứng minh phần 3 của @prop:krel-relative-resolvent. Trước hết chứng minh $\lVert (A - i\mu) (A - i\mu')^{-1} \rVert \le 1$ với $|\mu'| \ge |\mu|$, và suy ra rằng $c(\mu)$ không tăng khi $|\mu|$ tăng. Sau đó dùng các phần 1 và 2.
:::

::: exercise exr:krel-sobolev-infinity {level=2}
Chứng minh @lem:krel-sobolev-infinity. Chứng minh rằng $\int_{\mathbb{R}^3} (4\pi^2 |\xi|^2 + \gamma^2)^{-2} \, d\xi = \frac{1}{8\pi\gamma}$, chặn $\lVert \hat u \rVert_1$ bằng bất đẳng thức Cauchy-Schwarz, dùng @thm:ftr-inversion, và chọn $\gamma$ như một hàm của $a$.
:::

::: exercise exr:krel-delta {level=2}
Chứng minh @prop:krel-delta. Dùng cận của $|u(0)|^2$ ở trước @prop:krel-delta và @thm:krel-klmn cho dạng, rồi lấy tích phân từng phần trên mỗi nửa đường thẳng để tìm toán tử. Sau đó chứng minh rằng với $\alpha < 0$, $-\frac{\alpha^2}{4}$ là trị riêng âm duy nhất của $H_\alpha$ (@ex:krel-delta-bound-state cho thấy nó là một trị riêng).
:::

::: exercise exr:krel-hellmann-feynman {level=2}
Chứng minh @prop:krel-hellmann-feynman. Lấy tích trong của $(A + \beta B) \psi(\beta) = E(\beta) \psi(\beta)$ với $\psi(\beta_0)$, dùng tính tự liên hợp của $A + \beta_0 B$, chia cho $\beta - \beta_0$ và cho $\beta \to \beta_0$.
:::

::: exercise exr:krel-strong-functions {level=2}
Chứng minh @prop:krel-strong-functions. Trước hết lấy $f(t) = (z - t)^{-1}$ và các tích của những hàm này. Dùng định lý Stone-Weierstrass phức (@thm:sw-complex) trên compact hóa một điểm của $\mathbb{R}$ cho các hàm liên tục $f$ triệt tiêu tại vô cực. Với $f$ liên tục và bị chặn, cắt cụt bằng $g_k(t) = g(t/k)$, trong đó $g$ liên tục với giá compact và $g = 1$ trên $[-1, 1]$.
:::

::: exercise exr:krel-bender-wu {level=3}
Kiểm tra đẳng thức ở trước @eq:krel-bender-wu-recursion, và tính tay $E_1$, $E_2$ và $E_3$ của @eq:krel-anharmonic-series. Tìm $P_1$.
:::

::: exercise exr:krel-linear-exact {level=3}
Chứng minh rằng $H_{osc} + \beta x$ tương đương unita với $H_{osc} - \frac{\beta^2}{4}$, nên các trị riêng của nó là $2n + 1 - \frac{\beta^2}{4}$. So sánh với @exr:krel-linear-series: chuỗi Rayleigh-Schrödinger dừng lại sau số hạng $\beta^2$.
:::

::: exercise exr:krel-power {level=3}
Với những $p > 0$ nào thì $|x|^{-p}$ thuộc $L^2(\mathbb{R}^3) + L^\infty(\mathbb{R}^3)$? Với các $p$ này và mọi $c$ thực, @thm:krel-kato nói gì về $-\Delta + c|x|^{-p}$? So sánh trường hợp $p = 2$ với @ex:krel-inverse-square.
:::

::: exercise exr:krel-half-line {level=3}
Chứng minh $\int_0^\infty |u|^2 x^{-2} \, dx \le 4 \int_0^\infty |u'|^2 \, dx$ với $u \in C_c^\infty(0, \infty)$, như trong phép chứng minh @thm:krel-hardy. Suy ra rằng $-\frac{d^2}{dx^2} - \frac{c}{x^2}$ trên $C_c^\infty(0, \infty)$ bị chặn dưới với $c \le \frac14$, và chứng minh rằng nó không bị chặn dưới với $c > \frac14$. Liên hệ $\frac14$ với các số mũ @eq:sadj-inverse-square-exponents của @prop:sadj-inverse-square khi $q = -c/x^2$.
:::

::: exercise exr:krel-strong-not-spectrum {level=3}
Cho $A_n = \frac1n M_x$ trên $L^2(\mathbb{R})$ và $A = 0$. Chứng minh rằng $A_n \to A$ theo nghĩa mạnh của giải thức, nhưng $\sigma(A_n) = \mathbb{R}$ với mọi $n$ và $\sigma(A) = \{ 0 \}$. Phần nào của @thm:krel-spectral-continuity không còn đúng với hội tụ mạnh?
:::

::: exercise exr:krel-atoms {level=4 source=kato1951}
Cho
$$ H = \sum_{j=1}^N \Big( -\Delta_j - \frac{Z}{|x_j|} \Big) + \sum_{j < k} \frac{1}{|x_j - x_k|} \quad \text{trên } L^2(\mathbb{R}^{3N}) , $$
với $x_j \in \mathbb{R}^3$ và $Z > 0$. Chứng minh rằng mỗi số hạng của thế có cận tương đối $0$ đối với $-\Delta$ trên $H^2(\mathbb{R}^{3N})$: áp dụng @eq:krel-kato-bound theo biến $x_j$, dùng $\lVert \Delta_j u \rVert \le \lVert \Delta u \rVert$, và với $|x_j - x_k|^{-1}$ thì đổi biến trước. Suy ra rằng $H$ tự liên hợp trên $H^2(\mathbb{R}^{3N})$ và bị chặn dưới.
:::

::: exercise exr:krel-divergence {level=4 source=benderwu1969}
Bender và Wu [@benderwu1969] đã tìm ra độ tăng @eq:krel-bender-wu.

1. Dùng @alg:krel-bender-wu, tính $E_k$ với $k \le 30$, và so sánh $E_{k+1}/E_k$ với $-\frac32 (k + \frac12)$.
2. Giả sử @eq:krel-bender-wu, chứng minh rằng chuỗi có bán kính $0$.
3. Cho $u_t(x) = g_0(x - t)$. Chứng minh rằng $\langle u_t, H_{osc} u_t \rangle + \beta \lVert x^2 u_t \rVert^2 = 1 + t^2 + \beta (t^4 + 3t^2 + \frac34)$, nên với $\beta < 0$ dạng không bị chặn dưới.
:::

::: exercise exr:krel-ground-states {level=2 compute=true}
Dùng hàm `GroundState` của `examples/N12/perturbation`, tính $E(\beta)$ với $60$ hàm cho $\beta = 0.02, 0.04, \ldots, 1$. So sánh với các tổng riêng bậc $1$, $2$ và $3$ của @eq:krel-anharmonic-series. Với mỗi bậc, tìm $\beta$ lớn nhất của lưới mà tới đó sai số vẫn nhỏ hơn $10^{-3}$.
:::

::: exercise exr:krel-lean-step {level=2 lean=true}
Chứng minh trong Lean với Mathlib bước về số thực của phần 1 trong @prop:krel-relative-resolvent: với $a, b, x, y \ge 0$ và $\mu > 0$,
$$ a x + b y \le \Big( a + \frac{b}{\mu} \Big) \sqrt{x^2 + \mu^2 y^2} , $$
dùng `Real.le_sqrt` và `nlinarith`. Với $x = \lVert A u \rVert$ và $y = \lVert u \rVert$, giải thích vì sao nó cho $\lVert B u \rVert \le (a + b/\mu) \lVert (A - i\mu) u \rVert$.
:::

## Cùng trao đổi

- Kato-Rellich cần một cận tương đối nhỏ hơn $1$, KLMN cần một cận theo dạng nhỏ hơn $1$. Định lý nào bao gồm nhiều thế hơn, và mỗi định lý cho biết gì về miền xác định?
- Một chuỗi có bán kính $0$ đã cho Schrödinger các độ dịch chuyển Stark đúng. Chuỗi đó đúng theo nghĩa nào?
- Dự án: dùng `GroundState`, tính năm trị riêng đầu tiên của $-\frac{d^2}{dx^2} + x^4$ và so sánh chúng với các giá trị $\big( \frac{\pi}{2K} (n + \frac12) \big)^{4/3}$ của phương pháp WKB, trong đó $K = \int_0^1 (1 - t^4)^{1/2} \, dt$.
