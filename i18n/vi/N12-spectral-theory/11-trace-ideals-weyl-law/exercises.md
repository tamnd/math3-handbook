---
title: "Bài tập"
source: content/N12-spectral-theory/11-trace-ideals-weyl-law/exercises.md
source_hash: "ea08a6e7"
translator: agent
reviewed_by: ""
---

::: exercise exr:trid-diagonal {level=1}
Cho $A e_k = a_k e_k$ trên $\ell^2$ với $a_k \to 0$. Chứng minh rằng các giá trị kỳ dị của $A$ là các số $|a_k|$ xếp theo thứ tự giảm, nên $\lVert A \rVert_{\mathcal{S}_p} = (\sum_k |a_k|^p)^{1/p}$. Nếu $A \in \mathcal{S}_{p_0}$, chứng minh rằng $\lVert A \rVert_{\mathcal{S}_p}$ giảm theo $p \ge p_0$ và dần tới $\lVert A \rVert$ khi $p \to \infty$.
:::

::: exercise exr:trid-no-schatten {level=1}
Chứng minh rằng $A e_k = e_k / \log(k + 1)$ xác định một toán tử compact trên $\ell^2$ không thuộc $\mathcal{S}_p$ nào với $p < \infty$.
:::

::: exercise exr:trid-projection {level=1}
Cho $P$ là phép chiếu trực giao lên một không gian con có số chiều $n$. Chứng minh rằng $\operatorname{tr} P = n$ trong mọi cơ sở trực chuẩn, và $\lVert P \rVert_{\mathcal{S}_p} = n^{1/p}$.
:::

::: exercise exr:trid-interval-trace {level=1}
Các trị riêng Dirichlet của $(0, L)$ là $(k\pi/L)^2$. Dùng @thm:psum-theta để chứng minh
$$ \operatorname{tr} e^{t\Delta} = \frac{L}{\sqrt{4\pi t}} - \frac12 + \frac{L}{\sqrt{\pi t}} \sum_{j \ge 1} e^{-j^2 L^2/t} , $$
và từ đó suy ra ba số hạng của @eq:trid-square-trace.
:::

::: exercise exr:trid-triangle {level=2}
Cho $1 < p < \infty$ và $\frac1p + \frac1q = 1$. Với $C = \sum_n s_n \langle x_n, \cdot \rangle y_n$ compact, tìm $B_N$ có hạng $N$ với $\lVert B_N \rVert_{\mathcal{S}_q} = 1$ và $\operatorname{tr}(C B_N) = (\sum_{n \le N} s_n^p)^{1/p}$. Suy ra $\lVert C \rVert_{\mathcal{S}_p} = \sup |\operatorname{tr}(CB)|$ trên các $B$ có hạng hữu hạn với $\lVert B \rVert_{\mathcal{S}_q} \le 1$, và một chứng minh thứ hai cho bất đẳng thức tam giác của @thm:trid-ideal.
:::

::: exercise exr:trid-trace-holder {level=2}
Chứng minh @prop:trid-trace-holder mà không dùng bất đẳng thức Horn. Cho $A = \sum_n s_n(A) \langle x_n, \cdot \rangle y_n$ và $B \in \mathcal{S}_q$. Chứng minh rằng $\operatorname{tr}(AB) = \sum_n s_n(A) \langle x_n, B y_n \rangle$. Dùng @eq:trid-ky-fan-sup và phép lấy tổng từng phần để được $|\operatorname{tr}(AB)| \le \sum_n s_n(A) s_n(B)$, và kết thúc bằng bất đẳng thức Hölder cho các dãy.
:::

::: exercise exr:trid-kss-torus {level=2}
Trên $L^2(\mathbb{T})$ với $\mathbb{T} = \mathbb{R}/\mathbb{Z}$ và $e_k(x) = e^{2\pi i k x}$, đặt $g(D) e_k = g(k) e_k$ với $g \in \ell^2(\mathbb{Z})$, và cho $f \in L^2(\mathbb{T})$. Chứng minh rằng $\lVert f g(D) \rVert_{\mathcal{S}_2} = \lVert f \rVert_2 \lVert g \rVert_{\ell^2}$ bằng hai cách: từ các vectơ $f g(D) e_k$, và từ nhân của $f g(D)$.
:::

::: exercise exr:trid-bathtub-equality {level=2}
Chứng minh rằng đẳng thức trong @lem:trid-bathtub chỉ xảy ra khi $F = m \mathbf{1}_{|\xi| \le R}$ hầu khắp nơi. Từ tính liên tục của $\hat\varphi_k$, suy ra rằng @eq:trid-li-yau là bất đẳng thức ngặt.
:::

::: exercise exr:trid-volterra {level=2}
Cho $J f(x) = \int_0^x f$ trên $L^2[0, 1]$. Chứng minh rằng $J J^*$ có nhân $\min(x, y)$, các hàm riêng của nó là $\sin((k - \frac12)\pi x)$, và $s_k(J) = \frac{2}{(2k - 1)\pi}$.
:::

::: exercise exr:trid-rectangle {level=3}
Chứng minh rằng vết nhiệt của hình chữ nhật $(0, a) \times (0, b)$ là $\frac{ab}{4\pi t} - \frac{a + b}{4\sqrt{\pi t}} + \frac14$ với sai số $O(t^{-1/2} e^{-c/t})$ cho một $c > 0$ nào đó. Suy ra rằng vết nhiệt xác định hình chữ nhật, sai khác một phép dời hình.
:::

::: exercise exr:trid-images {level=3}
Cho $I = (-r, r)$. Chứng minh rằng công thức của $\varphi_k$ trong @sec:trid-heat-trace là lẻ đối với các điểm $\pm r$ trên $\mathbb{R}$, với chu kỳ $4r$. Dùng $\int K_t(x - y) \sin(a x + b) \, dx = e^{-ta^2} \sin(a y + b)$ để chứng minh rằng $p_I(t, x, y) = \sum_{j \in \mathbb{Z}} \big( K_t(x - y + 4rj) - K_t(x + y - 2r + 4rj) \big)$, và tìm lại công thức của @lem:trid-interval-kernel tại $x = y = 0$.
:::

::: exercise exr:trid-bs-ball {level=3}
Cho $V = -g \mathbf{1}_{|x| < 1}$ trong $\mathbb{R}^3$. Theo @ex:trid-square-well, không có trạng thái liên kết nào khi $g < 2$. Đặt $u(r) = r \psi(r)$ với một hàm riêng xuyên tâm $\psi$, chứng minh rằng có một trạng thái liên kết xuyên tâm đúng khi $g > \pi^2/4$. Vì sao trạng thái liên kết đầu tiên là xuyên tâm?
:::

::: exercise exr:trid-karamata-monotone {level=3}
Cho $N(\lambda) = \lambda (1 + \sin \lambda)$. Chứng minh rằng $t \int_0^\infty e^{-t\lambda} \, dN(\lambda) \to 1$ khi $t \to 0$, và $N(\lambda)/\lambda$ không có giới hạn. Giả thiết nào của @thm:trid-karamata không được thỏa mãn?
:::

::: exercise exr:trid-thin-domain {level=3}
Cho $U = \{(x, y) \in \mathbb{R}^2 : |y| < e^{-x^2}\}$. Chứng minh rằng $|U| = 2\sqrt\pi$ và $N(\lambda) \sim \lambda/(2\sqrt\pi)$. Chứng minh rằng $U$ không thỏa mãn giả thiết của @thm:trid-heat-trace.
:::

::: exercise exr:trid-polygon {level=4 source=kac1966}
Kac [@kac1966] cho biết rằng với một đa giác $U$ có các góc $\alpha_1, \ldots, \alpha_m$,
$$ \operatorname{tr} e^{t\Delta_U} = \frac{|U|}{4\pi t} - \frac{|\partial U|}{8\sqrt{\pi t}} + \sum_i \frac{\pi^2 - \alpha_i^2}{24\pi\alpha_i} + o(1) . $$

1. Kiểm tra số hạng hằng số cho hình vuông cạnh $\pi$ bằng @eq:trid-square-trace.
2. Tam giác $0 < y < x < \pi$ có các trị riêng Dirichlet $j^2 + k^2$ với $j > k \ge 1$. Tính vết nhiệt của nó với sai số $o(1)$ từ @eq:trid-square-trace, và kiểm tra cả ba số hạng của công thức, với hằng số $\frac38$.
3. Chứng minh rằng trong mọi tam giác, số hạng hằng số nhỏ nhất ở tam giác đều, tại đó nó bằng $\frac13$.
:::

::: exercise exr:trid-liyau1983 {level=4 source=liyau1983}
Li và Yau [@liyau1983] chứng minh @eq:trid-li-yau dưới dạng $\frac1N \sum_{k \le N} \lambda_k \ge \frac{n}{n + 2} C_n (N/|U|)^{2/n}$.

1. Tìm $C_n$, và chứng minh rằng nó là hằng số của định luật Weyl cho $\lambda_N$.
2. Chứng minh rằng @eq:trid-li-yau kéo theo bất đẳng thức Berezin $\sum_k (\lambda - \lambda_k)_+ \le \frac{2}{n + 2} \omega_n |U| \lambda^{1 + n/2} / (2\pi)^n$, bằng cách viết vế trái dưới dạng $\max_N (N\lambda - \sum_{k \le N} \lambda_k)$.
3. Chứng minh điều ngược lại, bằng cách chọn $\lambda$ theo $N$ cho trước.
:::

::: exercise exr:trid-compute-disk {level=2 compute=true}
Bằng `DiskEigenvalues` và `Fit` của `examples/N12/heattrace`, khớp $A$, $L$ và $c$ từ $2000$ trị riêng đầu tiên của hình tròn đơn vị trên cửa sổ $[0.0002, 0.002]$, và giải thích sự thay đổi so với @sec:trid-computing.
:::

::: exercise exr:trid-lean-trace {level=2 lean=true}
Dùng `LinearMap.IsSymmetric.trace_eq_sum_eigenvalues` của Mathlib, tức là vết bằng tổng các trị riêng, để chứng minh trong Lean rằng một toán tử đối xứng trên một không gian thực với các trị riêng không âm có vết không âm. Điều này nói gì về @exr:trid-projection?
:::

## Cùng trao đổi

- Vết nhiệt nghe được diện tích, chu vi và các góc, nhưng không nghe được hình dạng. Các trị riêng còn có thể cho bạn biết điều gì khác?
- Chứng minh của định luật Weyl không cần tính chính quy nào của $U$ nhưng không cho tốc độ hội tụ. Khi nào thì một tốc độ hội tụ đáng để thêm một giả thiết?
- Dự án: bằng `heattrace`, tính $\lambda_k / (4k)$ cho hình tròn tới $k = 10^4$ và tìm giá trị nhỏ nhất. Theo @eq:trid-polya, đã được chứng minh cho các hình tròn, nó luôn lớn hơn $1$.
