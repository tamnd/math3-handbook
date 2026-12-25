---
title: "Bậc của một phân thớ đường"
source: content/G6-riemann-surfaces/05-divisors-line-bundles/05-divl-degree.md
source_hash: "50e25648"
translator: agent
reviewed_by: ""
---

Bậc của một phân thớ đường đếm số không điểm trừ số cực điểm của một lát cắt. Mục này chứng tỏ rằng cùng số đó là một tích phân trên mặt, không cần đến lát cắt nào.

## Bậc

::: definition def:divl-bundle-degree (Bậc của một phân thớ đường) {lean="none: định nghĩa cần một lát cắt phân hình của phân thớ, và Mathlib không có định lý rằng lát cắt đó tồn tại"}
Cho $L$ là một phân thớ đường chỉnh hình trên một mặt Riemann compact $X$, và cho $s$ là một lát cắt phân hình khác không của $L$. Số $\deg L = \deg(\operatorname{div} s)$ là **bậc của phân thớ đường** $L$.
:::

Bậc không phụ thuộc vào $s$. Thật vậy, một lát cắt khác không khác có dạng $t = f s$ với một hàm phân hình $f$, thương của các tọa độ, và $\deg(\operatorname{div} f) = 0$ theo @thm:divl-principal-degree. Với một $L$ tổng quát, lát cắt $s$ tồn tại theo @thm:divl-meromorphic-section, định lý mà ta không chứng minh. Phân thớ $O(D)$ có lát cắt với ước $D$, nên
$$ \deg O(D) = \deg D $$ {#eq:divl-degree-od}
mà không cần định lý đó. Nếu $s$ và $t$ là các lát cắt phân hình khác không của $L$ và $M$ thì $\operatorname{div}(s \otimes t) = \operatorname{div} s + \operatorname{div} t$, nên $\deg(L \otimes M) = \deg L + \deg M$. Phân thớ chính tắc có bậc $2g - 2$, và trên $\mathbb{P}^1$ phân thớ tự nhiên có bậc $-1$. Nếu $\deg L < 0$ thì $L$ không có lát cắt chỉnh hình nào ngoài $0$, vì ước của một lát cắt chỉnh hình là ước hữu hiệu.

## Mêtric Hermite và độ cong

Một mêtric Hermite trên $L$ là một tích trong Hermite trên mỗi thớ $L_p$ phụ thuộc trơn vào $p$. Trong các tọa độ trên $U_i$, nó là một hàm trơn $h_i > 0$ trên $U_i$, và một lát cắt $s$ có độ dài
$$ |s|^2 = h_i \, |s_i|^2 , \qquad h_j = |g_{ij}|^2 \, h_i \quad \text{trên } U_i \cap U_j . $$ {#eq:divl-metric}
Phương trình thứ hai suy ra từ $s_i = g_{ij} s_j$. Mọi $L$ đều có mêtric: ta lấy các mêtric $|s_i|^2$ trên các $U_i$ và cộng chúng lại bằng một phân hoạch đơn vị (@thm:pou-partition-exists).

Độ cong của mêtric là $2$-dạng
$$ \Theta = \bar{\partial} \partial \log h_i . $$ {#eq:divl-curvature}
Nó không phụ thuộc vào $i$. Đặt $g = g_{ij}$, một hàm chỉnh hình không có không điểm. Về mặt địa phương, $\log |g|^2 = \log g + \log \bar{g}$, nên $\partial \log |g|^2 = dg/g$ chỉnh hình, và $\bar{\partial}$ của nó bằng $0$. Do đó $\bar{\partial} \partial \log h_j = \bar{\partial} \partial \log h_i$ trên phần giao, và $\Theta$ là một $2$-dạng trơn trên toàn $X$. Trong một bản đồ $z = x + iy$, @eq:sdf-laplace và $\bar{\partial} \partial = - \partial \bar{\partial}$ cho $\Theta = \frac{i}{2} (\Delta \log h_i) \, dx \wedge dy$.

::: theorem thm:divl-degree-curvature (Bậc như một tích phân) {lean="none: Mathlib không có dạng độ cong và không có tích phân các dạng trên một mặt"}
Cho $L$ là một phân thớ đường chỉnh hình có một mêtric Hermite trên một mặt Riemann compact $X$, và có một lát cắt phân hình khác không. Khi đó
$$ \deg L = \frac{i}{2 \pi} \int_X \Theta . $$ {#eq:divl-degree-curvature}
Đặc biệt, tích phân này là cùng một số nguyên với mọi mêtric trên $L$.
:::

::: proof
Cho $s$ là một lát cắt phân hình khác không, và cho $p_1, \dots, p_m$ là các không điểm và cực điểm của nó, với các cấp $n_1, \dots, n_m$. Trên $X \setminus \{ p_1, \dots, p_m \}$, hàm $\log |s|^2$ trơn. Ở đó $\log |s|^2 = \log h_i + \log |s_i|^2$ và $\bar{\partial} \partial \log |s_i|^2 = 0$, giống như với $g$ ở trên. Vậy dạng $\alpha = \partial \log |s|^2$ kiểu $(1, 0)$ thỏa mãn
$$ d \alpha = \bar{\partial} \alpha = \Theta . $$

Chọn các bản đồ $z_k$ có tâm tại $p_k$, và cho $X_\varepsilon$ là $X$ bỏ đi các đĩa $|z_k| < \varepsilon$, các đĩa này rời nhau khi $\varepsilon$ nhỏ. Là biên của $X_\varepsilon$, mỗi đường tròn $|z_k| = \varepsilon$ chạy theo chiều kim đồng hồ, vì $X_\varepsilon$ nằm ở phía ngoài nó. Theo định lý Stokes (@thm:stk-stokes)
$$ \int_{X_\varepsilon} \Theta = - \sum_{k=1}^m \oint_{|z_k| = \varepsilon} \alpha , $$ {#eq:divl-stokes}
trong đó các đường tròn ở vế phải chạy ngược chiều kim đồng hồ. Gần $p_k$ ta có $s_i = z_k^{n_k} u$ với $u$ chỉnh hình và không có không điểm, nên
$$ \alpha = \partial \log h_i + \frac{ds_i}{s_i} = n_k \, \frac{dz_k}{z_k} + \frac{du}{u} + \partial \log h_i . $$
Hai số hạng cuối trơn tại $p_k$, và tích phân của chúng dần tới $0$ cùng với $\varepsilon$. Vậy $\oint \alpha \to 2 \pi i \, n_k$. Cho $\varepsilon \to 0$, ta được $\int_X \Theta = - 2 \pi i \sum_k n_k = - 2 \pi i \deg L$. Nhân với $i/(2 \pi)$.
:::

Việc tích phân không phụ thuộc vào mêtric cũng có thể thấy được mà không cần lát cắt. Hai mêtric sai khác nhau một thừa số $e^{\varphi}$ với một hàm trơn $\varphi$ trên $X$. Khi đó $\Theta$ thay đổi một lượng $\bar{\partial} \partial \varphi = d(\partial \varphi)$, mà tích phân trên $X$ của nó bằng $0$ theo @eq:sdf-stokes. Vậy vế phải của @eq:divl-degree-curvature được xác định với mọi phân thớ đường trên $X$, kể cả khi không dùng @thm:divl-meromorphic-section.

## Mêtric Fubini-Study

::: proposition prop:divl-fubini-study (Mêtric Fubini-Study trên O(1)) {lean="none: thư viện này chưa phát biểu mêtric trên O(1) và dạng độ cong của nó"}
Trên phân thớ $O(1)$ trên $\mathbb{P}^1$, hàm $h_0 = 1/(1 + |z|^2)$ xác định một mêtric Hermite. Độ cong của nó thỏa mãn
$$ \frac{i}{2 \pi} \Theta = \frac{1}{\pi} \, \frac{dx \wedge dy}{(1 + |z|^2)^2} , \qquad \frac{1}{\pi} \int_{\mathbb{C}} \frac{dx \, dy}{(1 + x^2 + y^2)^2} = 1 . $$ {#eq:divl-fubini-study}
:::

::: proof
Theo @eq:divl-on với $n = 1$, ta có $g_{01} = z$. Vậy @eq:divl-metric cho $h_1 = |z|^2/(1 + |z|^2) = 1/(1 + |w|^2)$ trên $U_0 \cap U_1$, và hàm này mở rộng thành một hàm trơn dương trên $U_1$. Đây là một mêtric. Tiếp theo, $\log h_0 = - \log(1 + z \bar{z})$, nên
$$ \partial \log h_0 = - \frac{\bar{z} \, dz}{1 + z \bar{z}} , \qquad \Theta = - \frac{d\bar{z} \wedge dz}{(1 + |z|^2)^2} = \frac{dz \wedge d\bar{z}}{(1 + |z|^2)^2} = \frac{-2i \, dx \wedge dy}{(1 + |z|^2)^2} , $$
với $\frac{\partial}{\partial \bar{z}} \frac{\bar{z}}{1 + z \bar{z}} = \frac{1}{(1 + z \bar{z})^2}$ và @eq:sdf-area. Nhân với $i/(2 \pi)$, ta được công thức thứ nhất. Trong tọa độ cực, tích phân trên đĩa $|z| < R$ là
$$ \frac{1}{\pi} \int_0^{2 \pi} \int_0^R \frac{r \, dr \, d\theta}{(1 + r^2)^2} = \Big[ - \frac{1}{1 + r^2} \Big]_0^R = \frac{R^2}{1 + R^2} , $$ {#eq:divl-fs-disc}
và nó dần tới $1$ khi $R \to \infty$.
:::

Vậy $\deg O(1) = 1$, đúng như @eq:divl-degree-od nói. Mêtric này là tự nhiên: trên phân thớ tự nhiên $O(-1)$, vectơ $(z, 1)$ có bình phương độ dài $|z|^2 + 1$ trong $\mathbb{C}^2$, và mêtric đối ngẫu là $h_0$. Mật độ trong @eq:divl-fubini-study là diện tích của mặt cầu đơn vị qua phép chiếu nổi, chia cho tổng diện tích $4 \pi$. @fig:divl-fubini-study vẽ mật độ đó. Mêtric $h_0^n$ trên $O(n)$ có độ cong gấp $n$ lần, nên tích phân của nó bằng $n$.

::: figure fig:divl-fubini-study {fig=g6-divl-fubini-study width=0.95}
(a) Mật độ $1/(\pi (1 + |z|^2)^2)$ dọc trục thực. Trên toàn mặt phẳng, tích phân của nó là $1 = \deg O(1)$. (b) Phần $R^2/(1 + R^2)$ của tích phân trên đĩa $|z| < R$. Đĩa đơn vị, một nửa mặt cầu $\mathbb{P}^1$, nhận phần $\frac{1}{2}$.
:::

::: check chk:divl-degree
1. Tìm bậc của phân thớ trên $\mathbb{P}^1$ có hàm chuyển $g_{10} = 5 z^3$.
2. Cho $L$ có bậc $0$ trên một mặt compact và có một lát cắt chỉnh hình $s \neq 0$. Chứng minh rằng $L$ tầm thường.
3. Chứng minh rằng $h = 1$ xác định một mêtric trên phân thớ chính tắc của $\mathbb{C}/\Lambda$ với $|dz| = 1$, và tìm độ cong của nó.
:::
