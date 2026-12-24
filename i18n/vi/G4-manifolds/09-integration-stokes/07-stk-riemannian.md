---
title: Tích phân trên đa tạp Riemann
source: content/G4-manifolds/09-integration-stokes/07-stk-riemannian.md
source_hash: "2add344c"
translator: agent
reviewed_by: ""
---

Mặt cầu bán kính $r$ trong bản đồ tọa độ cầu có mêtric cảm sinh $g = r^2 \, d\varphi^2 + r^2 \sin^2\varphi \, d\theta^2$. Một hình chữ nhật tọa độ nhỏ có các cạnh $r \, d\varphi$ và $r \sin\varphi \, d\theta$, vuông góc với nhau, nên diện tích của nó là $r^2 \sin\varphi \, d\varphi \, d\theta$, và $\sqrt{\det g} = r^2 \sin\varphi$. Trên một đa tạp Riemann định hướng, thừa số này cho một dạng thể tích, và với dạng đó ta tích phân các hàm, đo thể tích, và chứng minh một định lý divergence không cần tọa độ.

## Dạng thể tích Riemann

::: definition def:stk-riemannian-volume (Dạng thể tích Riemann) {lean="none: thư viện này có định hướng và dạng thể tích, nhưng không có dạng thể tích Riemann"}
Cho $(M, g)$ là một đa tạp Riemann định hướng có số chiều $n \ge 1$ (@def:tlie-riemannian-metric). **Dạng thể tích Riemann** $dV_g$ của nó là $n$-dạng với $dV_g(e_1, \dots, e_n) = 1$ với mỗi cơ sở trực chuẩn dương của mỗi không gian tiếp xúc. Thể tích của $M$ là $\operatorname{Vol}(M) = \int_M dV_g$, và một hàm $f$ có giá compact có tích phân $\int_M f \, dV_g$.
:::

Dạng này tồn tại và duy nhất. Hai cơ sở trực chuẩn dương sai khác nhau một ma trận trực giao có định thức $1$, nên giá trị $1$ trên một cơ sở xác định giá trị trên mọi cơ sở. Trong một bản đồ dương, đặt $\partial_i = \sum_j A_{ji} e_j$ với một cơ sở trực chuẩn dương $(e_j)$. Khi đó $g_{ij} = (A^{\mathsf T} A)_{ij}$, nên $\det(g_{ij}) = (\det A)^2$, và $dV_g(\partial_1, \dots, \partial_n) = \det A > 0$. Vậy
$$ dV_g = \sqrt{\det(g_{ij})} \, dx^1 \wedge \dots \wedge dx^n , $$ {#eq:stk-volume-chart}
và dạng này trơn. Với một mặt định hướng trong $\mathbb{R}^3$ với mêtric cảm sinh, $dV_g$ là dạng diện tích $dA$ của @lem:stk-dictionary. Mặt cầu bán kính $r$ có diện tích $\int_0^{2\pi}\!\int_0^\pi r^2 \sin\varphi \, d\varphi \, d\theta = 4\pi r^2$, và mặt xuyến có diện tích $4\pi^2 R r$ của @prop:stk-torus-area.

::: example ex:stk-so3-volume (Thể tích của nhóm các phép quay)
Trang bị cho $SO(3)$ mêtric bất biến hai phía của @ex:tlie-so3-metric, cảm sinh từ $\mathbb{R}^9$ với $\langle A, B \rangle = \operatorname{tr}(A^{\mathsf T} B)$. Theo @prop:smf-so3-ball, phép quay $\exp(\hat w)$, một góc $t = |w|$ quanh trục $w/|w|$, cho một bản đồ trên quả cầu mở $|w| < \pi$, và bản đồ này bỏ sót các phép quay một góc $\pi$, một tập có số chiều $2$. Trong bản đồ này, mật độ của @eq:stk-volume-chart là
$$ \sqrt{\det g} = 2\sqrt{2} \cdot \frac{2(1 - \cos t)}{t^2} . $$
Tại $w = 0$ nó bằng $2\sqrt{2}$, vì $\hat e_1, \hat e_2, \hat e_3$ trực giao và có độ dài $\sqrt{2}$ trong $\mathbb{R}^9$. Thừa số $2(1 - \cos t)/t^2$ đến từ vi phân của $\exp$, và ta không suy ra nó ở đây. Thay vào đó, ta kiểm tra nó bằng tính toán số: chương trình `SO3Density` tính $\sqrt{\det g}$ từ các đạo hàm của phép quay, và kết quả khớp với công thức tới $10^{-8}$. Trong tọa độ cầu của $w$, theo @lem:stk-null-sets,
$$ \operatorname{Vol}(SO(3)) = 2\sqrt{2} \int_0^\pi \frac{2(1 - \cos t)}{t^2} \, 4\pi t^2 \, dt = 2\sqrt{2} \cdot 4\pi \cdot 2\pi = 16\sqrt{2} \, \pi^2 \approx 223.3 . $$
Với mêtric $\frac{1}{2} \operatorname{tr}(A^{\mathsf T} B)$, mà với nó $\hat e_1, \hat e_2, \hat e_3$ là trực chuẩn, thể tích bằng $8\pi^2$.
:::

## Độ phân kỳ và toán tử Laplace

Trên $\mathbb{R}^n$, độ phân kỳ đo cách một dòng làm thay đổi thể tích: $\mathcal{L}_X \mathrm{vol} = (\operatorname{div} X) \, \mathrm{vol}$ (@prop:dfm-divergence-free). Trên một đa tạp Riemann, ta lấy điều này làm định nghĩa.

::: definition def:stk-divergence (Độ phân kỳ và toán tử Laplace-Beltrami) {lean="none: định nghĩa dùng đạo hàm Lie, mà thư viện này chưa định nghĩa"}
Cho $(M, g)$ là một đa tạp Riemann định hướng, và cho $X$ là một trường vectơ trên $M$. **Độ phân kỳ trên đa tạp Riemann** của $X$ là hàm $\operatorname{div} X$ với
$$ \mathcal{L}_X dV_g = (\operatorname{div} X) \, dV_g . $$ {#eq:stk-divergence}
**Toán tử Laplace-Beltrami** biến một hàm $f$ thành $\Delta f = \operatorname{div}(\operatorname{grad} f)$.
:::

Theo công thức Cartan (@thm:dfm-cartan), $\mathcal{L}_X dV_g = d(i_X dV_g) + i_X(d \, dV_g) = d(i_X dV_g)$, vì $d \, dV_g$ là một $(n + 1)$-dạng trên một đa tạp $n$ chiều. Trong một bản đồ với $\sqrt{g} = \sqrt{\det(g_{ij})}$, @eq:dfm-interior-covectors cho $i_X dV_g = \sum_i (-1)^{i-1} \sqrt{g} X^i \, dx^1 \wedge \dots \wedge \widehat{dx^i} \wedge \dots \wedge dx^n$, và lấy $d$ của nó ta được
$$ \operatorname{div} X = \frac{1}{\sqrt{g}} \sum_{i} \frac{\partial (\sqrt{g} X^i)}{\partial x^i} , \qquad \Delta f = \frac{1}{\sqrt{g}} \sum_{i, j} \frac{\partial}{\partial x^i} \Big( \sqrt{g} \, g^{ij} \frac{\partial f}{\partial x^j} \Big) . $$ {#eq:stk-divergence-chart}
Trên $\mathbb{R}^n$, đây là độ phân kỳ và [[laplacian|toán tử Laplace]] của N2. Các công thức này không dùng định hướng, nên độ phân kỳ và $\Delta$ được định nghĩa trên mọi đa tạp Riemann.

::: theorem thm:stk-divergence (Định lý divergence trên đa tạp Riemann) {lean="none: chứng minh cần định lý Stokes trên đa tạp, mà Mathlib không có"}
Cho $(M, g)$ là một đa tạp Riemann định hướng compact có biên. Cho $\partial M$ có mêtric cảm sinh, định hướng biên và pháp tuyến đơn vị hướng ra ngoài $N$. Với mỗi trường vectơ $X$ trên $M$,
$$ \int_M (\operatorname{div} X) \, dV_g = \int_{\partial M} \langle X, N \rangle \, dV_{\partial M} . $$ {#eq:stk-divergence-theorem}
:::

::: proof
Theo @eq:stk-divergence và công thức Cartan, $(\operatorname{div} X) \, dV_g = d(i_X dV_g)$, và định lý Stokes cho $\int_M (\operatorname{div} X) \, dV_g = \int_{\partial M} \iota^*(i_X dV_g)$. Tại $p \in \partial M$, viết $X = \langle X, N \rangle N + T$ với $T$ tiếp xúc với $\partial M$. Trên $n - 1$ vectơ của $T_p\partial M$, $i_T dV_g$ bằng $0$, vì $n$ vectơ của một không gian có số chiều $n - 1$ thì phụ thuộc tuyến tính. Với một cơ sở trực chuẩn dương $(e_1, \dots, e_{n-1})$ của $T_p\partial M$, cơ sở $(N, e_1, \dots, e_{n-1})$ của $T_pM$ là dương và trực chuẩn, nên $(i_N dV_g)(e_1, \dots, e_{n-1}) = 1$. Vậy $\iota^*(i_X dV_g) = \langle X, N \rangle \, dV_{\partial M}$.
:::

::: example ex:stk-cap (Một chỏm cầu)
Cho $Y = \operatorname{grad} z = e_3 - z p$ trên $S^2$ (@eq:tlie-gradient-height). Theo @eq:dfm-gradient-lie, $\mathcal{L}_Y \omega = -2z \, \omega$, nên $\operatorname{div} Y = -2z$ và $\Delta z = -2z$. Cho $D$ là chỏm cầu $z \ge c$, với $-1 < c < 1$. Theo Archimedes, diện tích giữa các độ cao $z$ và $z + dz$ là $2\pi \, dz$, nên
$$ \int_D (\operatorname{div} Y) \, dA = \int_c^1 (-2z) \, 2\pi \, dz = -2\pi(1 - c^2) . $$
Đường tròn biên $z = c$ có độ dài $2\pi\sqrt{1 - c^2}$. Vectơ pháp tuyến hướng ra ngoài $N$ của chỏm cầu chỉ về phía nam dọc theo kinh tuyến, còn $Y$ chỉ về phía bắc với độ dài $\sqrt{1 - c^2}$, nên $\langle Y, N \rangle = -\sqrt{1 - c^2}$. Thông lượng bằng $-2\pi(1 - c^2)$, đúng như @thm:stk-divergence khẳng định. @fig:stk-divergence vẽ trường và chỏm cầu.
:::

::: figure fig:stk-divergence {fig=g4-stk-divergence width=1.0}
Định lý divergence trên một chỏm của $S^2$. (a) Trường $\operatorname{grad} z$ trên mặt cầu, chảy từ cực nam tới cực bắc, với chỏm $z \ge 0.3$ được tô bóng và đường tròn biên của nó. (b) Hàm $\operatorname{div} Y = -2z$ dọc theo một kinh tuyến, theo $z$. (c) Hai vế của @eq:stk-divergence-theorem như các hàm của $c$: tích phân của $-2z$ trên chỏm cầu dưới dạng một đường cong và thông lượng qua bờ của nó dưới dạng các chấm, cả hai đều nằm trên $-2\pi(1 - c^2)$.
:::

Trường chảy vào chỏm cầu qua bờ của nó và bị nén lại ở đó, vì độ phân kỳ âm tại nơi $z > 0$. Trên toàn mặt cầu, vốn không có biên, $\int_{S^2} (-2z) \, dA = 0$, đúng như định lý đòi hỏi.

## Các công thức Green

::: proposition prop:stk-green-identities (Các công thức Green) {lean="none: chứng minh cần định lý Stokes trên đa tạp, mà Mathlib không có"}
Cho $(M, g)$ là một đa tạp Riemann định hướng compact có biên, với pháp tuyến đơn vị hướng ra ngoài $N$ trên $\partial M$, và cho $f$ và $h$ là các hàm trơn. Khi đó
$$ \int_M \big( f \, \Delta h + \langle \operatorname{grad} f, \operatorname{grad} h \rangle \big) \, dV_g = \int_{\partial M} f \, \langle \operatorname{grad} h, N \rangle \, dV_{\partial M} , $$ {#eq:stk-green-first}
$$ \int_M (f \, \Delta h - h \, \Delta f) \, dV_g = \int_{\partial M} \big( f \, \langle \operatorname{grad} h, N \rangle - h \, \langle \operatorname{grad} f, N \rangle \big) \, dV_{\partial M} . $$
Nếu $\partial M$ rỗng thì $\int_M \Delta f \, dV_g = 0$ và $\int_M f \, \Delta f \, dV_g = -\int_M |\operatorname{grad} f|^2 \, dV_g$.
:::

::: proof
Với một trường vectơ $X$, quy tắc tích của $d$ cho $d(f \, i_X dV_g) = df \wedge i_X dV_g + f \, d(i_X dV_g)$. Vì $df \wedge dV_g = 0$, quy tắc phản đạo hàm của $i_X$ cho $df \wedge i_X dV_g = (Xf) \, dV_g$. Vậy $\operatorname{div}(fX) = Xf + f \operatorname{div} X$. Với $X = \operatorname{grad} h$ và $Xf = \langle \operatorname{grad} f, \operatorname{grad} h \rangle$, @thm:stk-divergence cho công thức thứ nhất. Đổi vai trò của $f$ và $h$ rồi trừ để được công thức thứ hai. Khi $\partial M$ rỗng, lấy $f = 1$, rồi $h = f$, trong công thức thứ nhất.
:::

Trên một đa tạp compact liên thông không có biên, một hàm với $\Delta f = 0$ có $\operatorname{grad} f = 0$ theo công thức cuối, nên nó là hằng. Trên $S^2$, $\Delta z = -2z$ cho $\int_{S^2} z \, dA = 0$ và $\int_{S^2} |\operatorname{grad} z|^2 \, dA = 2 \int_{S^2} z^2 \, dA$ (@exr:stk-green-sphere). Toán tử Laplace trên một đa tạp Riemann và các trị riêng của nó là chủ đề của G8.

::: check chk:stk-riemannian
1. Tìm $dV_g$ với mêtric $g = du^2 + \cosh^2 u \, dv^2$ trên $\mathbb{R}^2$.
2. Dùng @eq:stk-divergence-chart để tính $\Delta f$ với $f(\varphi, \theta) = \cos\varphi$ trên mặt cầu đơn vị, và so sánh với @ex:stk-cap.
3. Trên một $M$ compact định hướng không có biên, chứng minh rằng $\int_M \operatorname{div} X \, dV_g = 0$ với mọi trường vectơ $X$.
:::
