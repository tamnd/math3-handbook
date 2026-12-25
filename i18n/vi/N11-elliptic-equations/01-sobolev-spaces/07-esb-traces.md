---
title: "Giá trị biên"
source: content/N11-elliptic-equations/01-sobolev-spaces/07-esb-traces.md
source_hash: "9c959ca0"
translator: agent
reviewed_by: ""
---

## Vết

Biên $\partial U$ là một tập không, nên các giá trị của $u \in L^p(U)$ trên đó không có ý nghĩa gì. Với $u \in W^{1,p}(U)$, gradient kiểm soát tốc độ thay đổi của $u$ khi ta đi tới biên, và điều này đủ để có giá trị biên trong $L^p(\partial U)$.

::: theorem thm:esb-trace (Định lý vết)
Cho $U$ là một miền Lipschitz và $1 \le p < \infty$. Có đúng một ánh xạ tuyến tính bị chặn $T \colon W^{1,p}(U) \to L^p(\partial U)$, gọi là **toán tử vết**, với $Tu = u|_{\partial U}$ với mọi $u \in W^{1,p}(U)$ liên tục trên $\bar U$. Có một hằng số $C$ chỉ phụ thuộc vào $U$ và $p$ sao cho với mọi $u \in W^{1,p}(U)$
$$ \lVert Tu \rVert_{L^p(\partial U)}^p \le C \big( \lVert u \rVert_{L^p(U)}^p + \lVert u \rVert_{L^p(U)}^{p-1} \, \lVert \nabla u \rVert_{L^p(U)} \big) . $$ {#eq:esb-trace-bound}
:::

::: proof
Kế hoạch: tìm một trường vectơ trơn hướng ra ngoài $U$ tại mọi điểm biên, rồi dùng định lý divergence.

*Trường vectơ.* Lấy các bản đồ và các hàm của @eq:esb-partition, gọi $e^{(i)}$ là vectơ đơn vị của trục cuối trong bản đồ $i$, và đặt $X = -\sum_{i=1}^N \zeta_i \, e^{(i)}$. Trên $\partial U \cap B_i$ ta có $-e^{(i)} \cdot \nu = (1 + |\nabla \psi_i|^2)^{-1/2}$ theo @eq:esb-surface. Vậy với $L$ là hằng số Lipschitz lớn nhất trong các hằng số của các $\psi_i$
$$ X \cdot \nu \ge c \sum_{i=1}^N \zeta_i = c \quad \text{trên } \partial U , \qquad c = \frac{1}{\sqrt{1 + L^2}} . $$

*Ước lượng.* Cho $\varphi \in C_c^\infty(\mathbb{R}^n)$ và $\delta > 0$. Với $F = (\varphi^2 + \delta^2)^{p/2} X$ ta có
$$ c \int_{\partial U} |\varphi|^p \, dS \le \int_{\partial U} F \cdot \nu \, dS = \int_U \operatorname{div} F \, dx . $$
Vì $|\varphi| \le (\varphi^2 + \delta^2)^{1/2}$ nên divergence không vượt quá $(\varphi^2 + \delta^2)^{p/2} |\operatorname{div} X| + p \, (\varphi^2 + \delta^2)^{(p-1)/2} \, |\nabla \varphi| \, |X|$. Cho $\delta \to 0$. Kết quả là
$$ \int_{\partial U} |\varphi|^p \, dS \le C \int_U \big( |\varphi|^p + |\varphi|^{p-1} |\nabla \varphi| \big) \, dx , $$
và bất đẳng thức Hölder cho @eq:esb-trace-bound với $\varphi$.

*Toán tử.* Theo @eq:esb-trace-bound, ánh xạ tuyến tính $\varphi|_U \mapsto \varphi|_{\partial U}$ bị chặn theo chuẩn của $W^{1,p}(U)$. Theo @thm:esb-density-boundary, nó xác định trên một không gian con trù mật, nên nó có đúng một thác triển liên tục $T$, và cận này đúng với mọi $u$. Nếu $u$ liên tục trên $\bar U$ thì có các $\varphi_j$ hội tụ tới $u$ trong $W^{1,p}(U)$ và hội tụ đều trên $\bar U$. Vậy $Tu = u|_{\partial U}$.
:::

Ta gọi $Tu$ là **vết trên biên** của $u$, và thường viết $u$ thay cho nó trong các tích phân trên $\partial U$. Cận @eq:esb-trace-bound nói nhiều hơn việc $T$ bị chặn. Nếu $u_j$ bị chặn trong $W^{1,p}(U)$ và tiến tới $0$ trong $L^p(U)$ thì với $p > 1$ các vết tiến tới $0$ trong $L^p(\partial U)$. Chương 3 dùng điều này cho bài toán Robin.

::: corollary cor:esb-green (Tích phân từng phần)
Cho $U$ là một miền Lipschitz. Cho $u \in W^{1,p}(U)$ và $v \in W^{1,p'}(U)$ với $1 < p < \infty$, hoặc $u \in W^{1,1}(U)$ và $v$ thuộc lớp $C^1$ trên $\bar U$. Khi đó với $i = 1, \dots, n$
$$ \int_U u \, \partial_i v \, dx = -\int_U v \, \partial_i u \, dx + \int_{\partial U} u \, v \, \nu_i \, dS . $$ {#eq:esb-green}
:::

::: proof
Với $\varphi, \chi \in C_c^\infty(\mathbb{R}^n)$, đây là @eq:esb-divergence với $F = \varphi \chi \, e_i$, và điều này vẫn đúng nếu $\chi$ chỉ thuộc lớp $C^1$ trên $\bar U$. Xấp xỉ $u$, và khi $p > 1$ thì cả $v$, bằng các hàm như vậy. Theo bất đẳng thức Hölder và @thm:esb-trace, mọi tích phân đều hội tụ.
:::

## Vết bằng không

::: theorem thm:esb-trace-kernel (Hạt nhân của toán tử vết)
Cho $U$ là một miền Lipschitz, $1 \le p < \infty$ và $u \in W^{1,p}(U)$. Khi đó $u \in W_0^{1,p}(U)$ khi và chỉ khi $Tu = 0$.
:::

::: proof
Các hàm thử có vết $0$ và $T$ liên tục, nên $Tu = 0$ với $u \in W_0^{1,p}(U)$.

Bây giờ cho $Tu = 0$, và đặt $\bar u = u$ trên $U$ và $\bar u = 0$ ngoài $U$. Với $\varphi \in C_c^\infty(\mathbb{R}^n)$, @cor:esb-green cho $\int_U u \, \partial_i \varphi \, dx = -\int_U \varphi \, \partial_i u \, dx$. Vậy $\bar u \in W^{1,p}(\mathbb{R}^n)$, và gradient của nó là $\nabla u$ trên $U$ và $0$ ở ngoài.

Cho $w = \zeta_i \bar u$ trong các tọa độ của bản đồ $i$, và tịnh tiến nó vào trong $U$: $w_t(y) = w(y - t e_n)$ với $t > 0$. Hàm $w_t$ bằng $0$ ở nơi $y_n < \psi_i(y') + t$. Vậy khi $t$ nhỏ, nó bằng $0$ ngoài một tập con compact của $U \cap B_i$. Theo @prop:esb-local-approximation, $w_t \in W_0^{1,p}(U)$, và $w_t \to w$ trong $W^{1,p}(\mathbb{R}^n)$ khi $t \to 0$. Vậy $\zeta_i u \in W_0^{1,p}(U)$ với $i \ge 1$. Điều này cũng đúng với $\zeta_0 u$. Tổng của chúng là $u$.
:::

Định lý này giữ lời hứa trong tên gọi của $W_0^{1,p}(U)$. Giữa hai bước có một điều quan trọng: *một hàm trong $W_0^{1,p}(U)$, thác triển bằng $0$, thuộc $W^{1,p}(\mathbb{R}^n)$*. Điều này đúng với mọi tập mở $U$, vì nó đúng với các hàm thử và được giữ nguyên khi lấy giới hạn.

## Những hàm nào là vết

Khi $n \ge 2$ và $p > 1$, toán tử vết không phải là toàn ánh lên $L^p(\partial U)$. Với $p = 2$ và nửa không gian $\mathbb{R}^n_+ = \{ x_n > 0 \}$, $n \ge 2$, biến đổi Fourier tìm được ảnh của nó. Chứng minh của @thm:esb-trace đúng cho $\mathbb{R}^n_+$ với $X = -e_n$, vì phép tịnh tiến trong chứng minh của @thm:esb-density-boundary chỉ cần một bản đồ, và một hàm cắt xử lý $|x|$ lớn. Ta viết $x = (x', t)$ với $t = x_n$.

::: proposition prop:esb-half-trace (Các vết trên nửa không gian)
Cho $n \ge 2$, và cho $H^{1/2}(\mathbb{R}^{n-1})$ là không gian của @def:tdis-sobolev.

1. Với $u \in H^1(\mathbb{R}^n_+)$, vết thuộc $H^{1/2}(\mathbb{R}^{n-1})$, và $\lVert Tu \rVert_{H^{1/2}(\mathbb{R}^{n-1})} \le \lVert u \rVert_{H^1(\mathbb{R}^n_+)}$.
2. Mỗi $g \in H^{1/2}(\mathbb{R}^{n-1})$ là vết của một hàm $u \in H^1(\mathbb{R}^n_+)$ với $\lVert u \rVert_{H^1(\mathbb{R}^n_+)} \le 5 \lVert g \rVert_{H^{1/2}(\mathbb{R}^{n-1})}$.
:::

::: proof
*Phần 1.* Chỉ cần chứng minh cận này với $u \in C_c^\infty(\mathbb{R}^n)$. Cho $\hat u(\xi, t)$ là biến đổi Fourier theo $x'$ với $t$ cố định. Khi đó
$$ |\hat u(\xi, 0)|^2 = -\int_0^\infty \partial_t |\hat u|^2 \, dt \le 2 \int_0^\infty |\hat u| \, |\partial_t \hat u| \, dt . $$
Ta nhân với $(1 + |\xi|^2)^{1/2}$ và dùng $2ab \le a^2 + b^2$:
$$ (1 + |\xi|^2)^{1/2} \, |\hat u(\xi, 0)|^2 \le \int_0^\infty \big( (1 + |\xi|^2) \, |\hat u|^2 + |\partial_t \hat u|^2 \big) \, dt . $$
Lấy tích phân theo $\xi$. Theo định lý Plancherel, vế phải không vượt quá $\lVert u \rVert_{H^1(\mathbb{R}^n_+)}^2$, vì $|\xi|^2 |\hat u|^2 \le |2\pi \xi \, \hat u|^2$.

*Phần 2.* Đặt $m(\xi) = (1 + |\xi|^2)^{1/2}$. Trước hết cho $\hat g$ bị chặn và có giá compact, và cho $u(x', t)$ có biến đổi $\hat u(\xi, t) = \hat g(\xi) \, e^{-t m(\xi)}$. Ta có thể lấy đạo hàm của biến đổi ngược dưới dấu tích phân. Vậy $u$ trơn khi $t \ge 0$ với $u(x', 0) = g(x')$, và theo định lý Plancherel
$$ \lVert u \rVert_{H^1(\mathbb{R}^n_+)}^2 = \int_{\mathbb{R}^{n-1}} \int_0^\infty \big( 1 + 4\pi^2 |\xi|^2 + m^2 \big) \, e^{-2tm} \, |\hat g|^2 \, dt \, d\xi \le \frac{4\pi^2 + 1}{2} \int_{\mathbb{R}^{n-1}} m \, |\hat g|^2 \, d\xi . $$
Ở đây $\int_0^\infty e^{-2tm} \, dt = \frac{1}{2m}$ và $1 + 4\pi^2 |\xi|^2 + m^2 \le (4\pi^2 + 1) m^2$. Hằng số này nhỏ hơn $25$. Với $g$ tổng quát, cắt bỏ $\hat g$ ở nơi $|\xi|$ lớn và ở nơi $|\hat g|$ lớn. Các hàm $u$ ứng với những biến đổi đã cắt tạo thành một dãy Cauchy trong $H^1(\mathbb{R}^n_+)$, và vết của giới hạn là $g$.
:::

Một vết của $H^1$ có nửa đạo hàm trong $L^2$, và nửa đạo hàm bị mất tại biên. Với một miền bị chặn có biên trơn, các bản đồ cho phép chuyển kết quả này sang biên của miền: các vết của $H^1(U)$ là những hàm thuộc $H^{1/2}$ trong mỗi bản đồ. Ta chỉ cần điều này cho đĩa, và @sec:esb-computing có một chứng minh trực tiếp cho trường hợp đó. Với $p \ne 2$, Gagliardo đã tìm ra các vết của $W^{1,p}$, và @exr:esb-gagliardo trình bày định lý của ông.

::: check chk:esb-traces
1. Cho $U = (0, 1)$. Tập $\partial U$ là gì, $Tu$ là gì, và @eq:esb-green nói gì?
2. Vì sao không có toán tử vết bị chặn từ $L^p(U)$ vào $L^p(\partial U)$? Hãy xét các hàm bằng $1$ gần $\partial U$ và bằng $0$ ở nơi khác.
3. Hãy tính hai vế của @eq:esb-trace-bound khi $p = 1$ với $u = 1$ trên hình cầu $B_r$ của $\mathbb{R}^n$. Hằng số xử sự thế nào khi $r \to 0$?
:::
