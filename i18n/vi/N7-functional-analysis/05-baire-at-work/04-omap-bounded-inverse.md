---
title: Định lý toán tử ngược bị chặn
source: content/N7-functional-analysis/05-baire-at-work/04-omap-bounded-inverse.md
source_hash: "bea4d986"
translator: agent
reviewed_by: ""
---

Chương 3 đã dựng nghịch đảo của các toán tử bằng tay, và đã gặp những toán tử đơn ánh như $V$ có nghịch đảo không bị chặn. Trong các ví dụ đó, ảnh không đóng. Định lý ánh xạ mở chỉ ra rằng một nghịch đảo xác định trên toàn bộ một không gian Banach luôn bị chặn.

::: theorem thm:omap-bounded-inverse (Định lý toán tử ngược bị chặn)
Cho $X$ và $Y$ là các không gian Banach, và cho $T \in B(X, Y)$.

1. Nếu $T$ là song ánh, thì $T^{-1}$ bị chặn.
2. Nếu $T$ là đơn ánh và ảnh của nó đóng, thì $T$ bị chặn dưới.
:::

::: proof
1. Theo phần 2 của @thm:omap-open-mapping, $x = T^{-1} y$ thỏa $\lVert x \rVert \le c \lVert y \rVert$.
2. Ảnh $R$ là một không gian con đóng của $Y$, nên nó là một không gian Banach. Phần 1 áp dụng được cho $T \colon X \to R$, và $\lVert x \rVert \le \lVert T^{-1} \rVert \, \lVert T x \rVert$.
:::

::: lean thm:omap-bounded-inverse
:::

Phần 1 là **định lý toán tử ngược bị chặn**, và phần 2 là chiều ngược lại của @thm:bop-closed-range đã được hứa trong Chương 3. Gộp lại, chúng nói rằng một toán tử đơn ánh giữa các không gian Banach có ảnh đóng đúng khi nó bị chặn dưới. Khi $T$ có hạt nhân không tầm thường, phần 2 của @thm:omap-open-mapping chọn một nghiệm tốt trong mỗi lớp $x + \ker T$. Trong ví dụ của Mục 5.3, hạt nhân của $D$ gồm các hằng số, và hằng số tốt nhất $\frac32$ đến từ lựa chọn tốt nhất trong mỗi lớp $V g + C$.

Chẳng hạn, cho $\varphi \in C[0, 1]$, và đặt $(M_\varphi f)(x) = \varphi(x) f(x)$ trên $L^2[0, 1]$. Nếu tập các không điểm của $\varphi$ có độ đo không, thì $M_\varphi$ là đơn ánh. Nếu $|\varphi| \ge c > 0$ trên $[0, 1]$, thì $\lVert M_\varphi f \rVert \ge c \lVert f \rVert$, và ảnh đóng. Bây giờ giả sử tập các không điểm của $\varphi$ có độ đo không, và $\varphi(x_0) = 0$. Khi đó với mỗi $\varepsilon > 0$ có một khoảng $I$ chứa $x_0$ với $|\varphi| < \varepsilon$ trên $I$. Hàm $f = \mathbb{1}_I / \sqrt{|I|}$ có $\lVert f \rVert = 1$ và $\lVert M_\varphi f \rVert \le \varepsilon$. Vậy $M_\varphi$ không bị chặn dưới, và theo phần 2, ảnh của nó không đóng. Toán tử $M$ của Chương 3 là trường hợp $\varphi(x) = x$.

## So sánh các chuẩn

Hai chuẩn trên một không gian vectơ là tương đương nếu mỗi chuẩn bị chặn bởi một hằng số nhân với chuẩn kia.

::: proposition prop:omap-equivalent-norms (Hai chuẩn đầy đủ)
Cho $\lVert \cdot \rVert_a$ và $\lVert \cdot \rVert_b$ là các chuẩn trên một không gian vectơ $X$, và giả sử $X$ đầy đủ với cả hai chuẩn. Nếu $\lVert x \rVert_b \le C \lVert x \rVert_a$ với mọi $x$, thì hai chuẩn tương đương.
:::

::: proof
Ánh xạ đồng nhất từ $(X, \lVert \cdot \rVert_a)$ vào $(X, \lVert \cdot \rVert_b)$ là một song ánh bị chặn giữa các không gian Banach. Theo @thm:omap-bounded-inverse, nghịch đảo của nó bị chặn, nên $\lVert x \rVert_a \le C' \lVert x \rVert_b$.
:::

::: lean prop:omap-equivalent-norms
:::

Trên $C[0, 1]$ ta có $\lVert f \rVert_1 \le \lVert f \rVert_\infty$, và chuẩn max đầy đủ. Vậy mệnh đề có thể quyết định tính đầy đủ của $\lVert \cdot \rVert_1$ trên $C[0, 1]$, như @exr:omap-l1-incomplete yêu cầu bạn kiểm tra.

## Hệ số Fourier của một hàm khả tích

Với $f \in L^1[-\pi, \pi]$, gọi $a_k$ và $b_k$ là các hệ số Fourier của nó, với thừa số $\frac{1}{\pi}$ như trong N3, và đặt $F f = (a_0, a_1, b_1, a_2, b_2, \ldots)$. Khi đó $|a_k|, |b_k| \le \frac{1}{\pi} \lVert f \rVert_1$, nên $F$ là một toán tử bị chặn vào $\ell^\infty$ với $\lVert F \rVert \le \frac{1}{\pi}$.

::: proposition prop:omap-fourier-not-onto (Ánh xạ Fourier không phải là toàn ánh)
Ánh xạ $F$ là một toán tử đơn ánh từ $L^1[-\pi, \pi]$ vào $c_0$, và nó không phải là toàn ánh lên $c_0$.
:::

::: proof
*Vào $c_0$.* Hàm chỉ thị của một khoảng $[c, d]$ có $a_k = (\sin k d - \sin k c)/(k \pi)$ và $b_k = (\cos k c - \cos k d)/(k \pi)$ với $k \ge 1$, và các hệ số này dần tới $0$. Vậy $F$ biến các hàm bậc thang vào $c_0$. Các hàm bậc thang trù mật trong $L^1[-\pi, \pi]$ theo @thm:lsp-dense, $F$ bị chặn, và $c_0$ đóng trong $\ell^\infty$. Vậy $F$ biến $L^1[-\pi, \pi]$ vào $c_0$.

*Đơn ánh.* Cho $F f = 0$, và đặt $G(x) = \int_{-\pi}^x f$. Khi đó $G$ liên tục với $G(-\pi) = 0 = \pi a_0 = G(\pi)$. Tích phân từng phần cho thấy các hệ số $a_k$ và $b_k$ của $G$ bằng $0$ với $k \ge 1$. Theo @thm:hilb-trig-complete, $G$ là hằng số, nên $G = 0$, và $f = G' = 0$ hầu khắp nơi theo @thm:ldiff-lebesgue-differentiation. @exr:omap-fourier-injective trình bày chi tiết.

*Không phải toàn ánh.* Nếu $F$ là toàn ánh lên $c_0$, thì @thm:omap-bounded-inverse sẽ cho một hằng số $C$ với $\lVert f \rVert_1 \le C \lVert F f \rVert_\infty$ với mọi $f$. Nhân Dirichlet $D_n = 1 + 2 \sum_{k=1}^n \cos k t$ của @eq:baire-dirichlet-kernel có $a_k = 2$ với $0 \le k \le n$ và mọi hệ số khác bằng $0$. Vậy $\lVert F D_n \rVert_\infty = 2$, trong khi $\lVert D_n \rVert_1 = 2 \pi L_n \to \infty$ theo @eq:baire-lebesgue-constants.
:::

::: lean prop:omap-fourier-not-onto
:::

Phần thứ nhất là bổ đề Riemann-Lebesgue. Chứng minh rằng $F$ không phải là toàn ánh không chỉ ra một dãy dần về 0 cụ thể nào nằm ngoài ảnh của $F$. Hệ số của các hàm trong $L^1$ dần tới $0$ với nhiều tốc độ khác nhau, như @fig:omap-fourier cho thấy.

::: figure fig:omap-fourier {fig=n7-omap-fourier width=0.7}
Số lớn hơn trong hai số $|a_k|$ và $|b_k|$ với ba hàm của $L^1[-\pi, \pi]$, trên thang lôgarit: $|t|$ (cỡ $1/k^2$), hàm chỉ thị của $[0, \pi]$ (cỡ $1/k$) và $|t|^{-1/2}$ (cỡ $1/\sqrt{k}$). Dãy dần về 0 là $1 / \log(k + 1)$ dần tới $0$ chậm hơn cả ba dãy đó. Hình vẽ không khẳng định rằng dãy này nằm ngoài ảnh.
:::

## Mỗi không gian Banach khả li là một thương của $\ell^1$

::: proposition prop:omap-quotient-ell1 (Các thương của $\ell^1$)
Cho $X \ne \{0\}$ là một không gian Banach khả li. Có một không gian con đóng $M$ của $\ell^1$ sao cho $\ell^1 / M$ đẳng cấu với $X$.
:::

::: proof
Mặt cầu đơn vị của $X$ khả li, vì nó là một tập con của một không gian mêtric khả li. Cho $(x_k)$ trù mật trong mặt cầu này, và đặt $T a = \sum_k a_k x_k$ với $a \in \ell^1$. Chuỗi này hội tụ tuyệt đối, và $\lVert T a \rVert \le \lVert a \rVert_1$. Cho $y \in B_X$ với $y \ne 0$, và cho $\varepsilon > 0$. Chọn $k$ với $\lVert x_k - y / \lVert y \rVert \rVert < \varepsilon$. Khi đó $a = \lVert y \rVert e_k$ nằm trong hình cầu đơn vị của $\ell^1$, và $\lVert T a - y \rVert < \varepsilon$. Vậy bao đóng của $T(B_{\ell^1})$ chứa $B_X$, và bước 2 của chứng minh @thm:omap-open-mapping, với $\delta = 1$, chỉ ra rằng $T$ là toàn ánh.

Gọi $M$ là hạt nhân của $T$, một không gian con đóng. Ánh xạ $\tilde T [a] = T a$ xác định tốt trên $\ell^1 / M$, tuyến tính và song ánh. Nó bị chặn, vì $\lVert T a \rVert = \lVert T (a - m) \rVert \le \lVert a - m \rVert_1$ với mỗi $m \in M$. Không gian $\ell^1 / M$ là một không gian Banach theo @thm:bsp-ellp-complete và @thm:bsp-quotient-banach. Theo @thm:omap-bounded-inverse, $\tilde T$ là một đẳng cấu (@def:bsp-isomorphism).
:::

::: lean prop:omap-quotient-ell1
:::

Thực ra $\tilde T$ bảo toàn chuẩn (@exr:omap-quotient-isometric).

::: check chk:omap-bounded-inverse
1. Toán tử Volterra $V$ trên $L^2[0, 1]$ bị chặn và là đơn ánh, và nghịch đảo của nó không bị chặn. Vì sao điều này không mâu thuẫn với @thm:omap-bounded-inverse?
2. Trên $\ell^1$, $\lVert x \rVert_\infty \le \lVert x \rVert_1$. Chứng minh rằng hai chuẩn này không tương đương. Từ đó suy ra điều gì về $(\ell^1, \lVert \cdot \rVert_\infty)$?
3. Cho $D x = (x_k / k)$ trên $\ell^2$. Chứng minh rằng $D$ là đơn ánh với ảnh trù mật. Nó có phải là toàn ánh không?
:::
