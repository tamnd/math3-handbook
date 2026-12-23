---
title: Toán tử liên hợp
source: content/N7-functional-analysis/08-spectrum/02-sptr-adjoint.md
source_hash: "4dac7a55"
translator: agent
reviewed_by: ""
---

Trong A2, ánh xạ liên hợp của một ánh xạ tuyến tính giữa các không gian tích trong hữu hạn chiều đến từ vectơ Riesz của một phiếm hàm (@thm:cip-adjoint-exists). Cách dựng này cũng dùng được cho một toán tử bị chặn giữa các không gian Hilbert, với định lý Riesz-Fréchet (@thm:hilb-riesz-frechet) thay cho vectơ Riesz. Trong mục này, $H_1$ và $H_2$ là các không gian Hilbert phức.

## Toán tử liên hợp trong không gian Hilbert

Cho $T \in B(H_1, H_2)$ và $y \in H_2$. Phiếm hàm $x \mapsto \langle y, T x \rangle$ trên $H_1$ là tuyến tính, và nó bị chặn, vì $|\langle y, T x \rangle| \le \lVert y \rVert \lVert T \rVert \lVert x \rVert$.

::: definition def:sptr-hilbert-adjoint (Toán tử liên hợp trong không gian Hilbert)
Cho $T \in B(H_1, H_2)$. Với mỗi $y \in H_2$, gọi $T^* y$ là vectơ duy nhất của $H_1$ thỏa mãn
$$ \langle T^* y, x \rangle = \langle y, T x \rangle \quad \text{với mọi } x \in H_1 , $$ {#eq:sptr-adjoint}
vectơ này tồn tại theo @thm:hilb-riesz-frechet. Ánh xạ $T^* \colon H_2 \to H_1$ là **toán tử liên hợp trong không gian Hilbert** của $T$.
:::

::: lean def:sptr-hilbert-adjoint
:::

Lấy liên hợp phức hai vế của @eq:sptr-adjoint, ta được cùng quy tắc đó với hai vị trí đổi chỗ cho nhau, $\langle x, T^* y \rangle = \langle T x, y \rangle$. Do tính duy nhất của $T^* y$, một toán tử thỏa mãn @eq:sptr-adjoint ở vị trí của $T^*$ thì bằng $T^*$.

::: theorem thm:sptr-adjoint (Các tính chất của toán tử liên hợp)
Cho $T, T_1, T_2$ là các toán tử bị chặn sao cho các tổng và các tích dưới đây xác định, và cho $c \in \mathbb{C}$.

1. $T^*$ tuyến tính và bị chặn, và $\lVert T^* \rVert = \lVert T \rVert$.
2. $(T^*)^* = T$.
3. $(T_1 + T_2)^* = T_1^* + T_2^*$, $(c T)^* = \overline{c} \, T^*$, $(T_1 T_2)^* = T_2^* T_1^*$ và $I^* = I$.
4. $\lVert T^* T \rVert = \lVert T \rVert^2$.
5. Nếu $T \in B(H_1, H_2)$ là một song ánh có nghịch đảo bị chặn, thì $T^*$ cũng vậy, và $(T^*)^{-1} = (T^{-1})^*$.
:::

::: proof
Tính tuyến tính của $T^*$ và các quy tắc của phần 3 suy ra từ tính duy nhất trong @eq:sptr-adjoint, như trong A2 (@eq:cip-adjoint-rules). Chẳng hạn, $\langle y, T_1 T_2 x \rangle = \langle T_1^* y, T_2 x \rangle = \langle T_2^* T_1^* y, x \rangle$, nên $T_2^* T_1^*$ thỏa mãn quy tắc định nghĩa $(T_1 T_2)^*$.

Với phần 1, lấy $y \in H_2$. Theo bất đẳng thức Cauchy-Schwarz,
$$ \lVert T^* y \rVert^2 = \langle T^* y, T^* y \rangle = \langle y, T T^* y \rangle \le \lVert y \rVert \lVert T \rVert \lVert T^* y \rVert . $$
Vậy $\lVert T^* y \rVert \le \lVert T \rVert \lVert y \rVert$, và $\lVert T^* \rVert \le \lVert T \rVert$. Với phần 2, quy tắc đã đổi chỗ $\langle T x, y \rangle = \langle x, T^* y \rangle$ nói rằng $T$ thỏa mãn quy tắc định nghĩa $(T^*)^*$. Khi đó phần 1 áp dụng cho $T^*$ cho $\lVert T \rVert = \lVert T^{**} \rVert \le \lVert T^* \rVert$.

Với phần 4, $\lVert T^* T \rVert \le \lVert T^* \rVert \lVert T \rVert = \lVert T \rVert^2$. Ngược lại, với mỗi $x \in H_1$,
$$ \lVert T x \rVert^2 = \langle T x, T x \rangle = \langle T^* T x, x \rangle \le \lVert T^* T \rVert \lVert x \rVert^2 , $$
nên $\lVert T \rVert^2 \le \lVert T^* T \rVert$. Với phần 5, phần 3 cho $T^* (T^{-1})^* = (T^{-1} T)^* = I$ và $(T^{-1})^* T^* = (T T^{-1})^* = I$.
:::

::: lean thm:sptr-adjoint
:::

Phần 4 liên hệ chuẩn với tích và toán tử liên hợp. Mục 8.6 dùng nó để tìm bán kính phổ của một toán tử chuẩn tắc.

## Toán tử liên hợp của bốn toán tử

Phép dịch phải $S$ trên $\ell^2$ có toán tử liên hợp là $S^*$ của Chương 3, tức phép dịch trái. Với $x, y \in \ell^2$,
$$ \langle y, S x \rangle = \sum_{k \ge 1} \overline{y_{k+1}} \, x_k = \langle S^* y, x \rangle , \qquad S^* y = (y_2, y_3, \ldots) . $$
Toán tử nhân $M$ thỏa mãn $\langle g, M f \rangle = \int_0^1 \overline{g(x)} \, x f(x) \, dx = \langle M g, f \rangle$, vì $x$ là số thực. Vậy $M^* = M$.

::: example ex:sptr-volterra-adjoint (Toán tử liên hợp của $V$)
Cho $f, g \in L^2[0, 1]$. Hàm $\overline{g(x)} f(y)$ khả tích trên tam giác $y < x$, vì $\int_0^1 \!\! \int_0^1 |g(x)| |f(y)| \, dy \, dx = \lVert g \rVert_1 \lVert f \rVert_1 \le \lVert g \rVert \lVert f \rVert$. Theo định lý Fubini,
$$ \langle g, V f \rangle = \int_0^1 \overline{g(x)} \int_0^x f(y) \, dy \, dx = \int_0^1 \Big( \overline{\int_y^1 g(x) \, dx} \Big) f(y) \, dy . $$
Vậy $(V^* g)(y) = \int_y^1 g(x) \, dx$, tích phân của $g$ từ $y$ đến $1$. Tương tự, nhân $\min(x, y) - x y$ của $K$ là thực và đối xứng, và $K^* = K$.
:::

Chương 3 đã hứa sẽ xét toán tử $V^* V$. Với $f(x) = \cos(\pi x/2)$,
$$ V f(x) = \frac{2}{\pi} \sin \frac{\pi x}{2} , \qquad V^* V f(y) = \frac{2}{\pi} \int_y^1 \sin \frac{\pi x}{2} \, dx = \frac{4}{\pi^2} \cos \frac{\pi y}{2} . $$
Vậy $\cos(\pi x/2)$ là một hàm riêng của $V^* V$ với trị riêng $4/\pi^2$. Theo phần 4 của @thm:sptr-adjoint, $\lVert V \rVert^2 = \lVert V^* V \rVert \ge 4/\pi^2$. Kết hợp với @ex:bop-volterra-norm, ta được đúng $\lVert V^* V \rVert = 4/\pi^2$.

## Hạt nhân và ảnh

Toán tử liên hợp biến các câu hỏi về ảnh của $T$ thành các câu hỏi về hạt nhân của $T^*$, mà thường dễ trả lời hơn.

::: proposition prop:sptr-kernel-range (Hạt nhân và ảnh)
Cho $T \in B(H_1, H_2)$. Khi đó
$$ \ker T^* = T(H_1)^\perp , \qquad \overline{T(H_1)} = (\ker T^*)^\perp . $$
Điều tương tự vẫn đúng khi đổi vai trò của $T$ và $T^*$: $\ker T = T^*(H_2)^\perp$ và $\overline{T^*(H_2)} = (\ker T)^\perp$.
:::

::: proof
Một vectơ $y \in H_2$ thuộc $\ker T^*$ khi và chỉ khi $\langle T^* y, x \rangle = 0$ với mọi $x \in H_1$. Theo @eq:sptr-adjoint, điều này nghĩa là $\langle y, T x \rangle = 0$ với mọi $x$, tức là $y \in T(H_1)^\perp$. Lấy phần bù trực giao của hai vế. Theo @prop:hilb-perp-perp, $(T(H_1)^\perp)^\perp$ là bao đóng của $T(H_1)$. Hai công thức cuối suy ra bằng cách áp dụng hai công thức đầu cho $T^*$, vì $T^{**} = T$.
:::

::: lean prop:sptr-kernel-range
:::

Vậy $T$ có ảnh trù mật khi và chỉ khi $T^*$ là đơn ánh. Với phép dịch phải, $\ker S^*$ gồm các dãy $(x_1, 0, 0, \ldots)$, và quả thật ảnh của $S$ là không gian con đóng $\{ x : x_1 = 0 \}$, có phần bù được sinh bởi $e_1$. Với $V$, $V^* g = 0$ cho $\int_y^1 g = 0$ với mọi $y$, nên $g = 0$. Do đó $V$ có ảnh trù mật, như @prop:bop-volterra-range đã tìm ra bằng phép xấp xỉ.

## Toán tử liên hợp trong không gian Banach

Một không gian Banach không có tích trong, nhưng nó có đối ngẫu. Ánh xạ đối ngẫu của A2 (@def:dual-map) cho một toán tử liên hợp với mỗi toán tử bị chặn.

::: definition def:sptr-banach-adjoint (Toán tử liên hợp trong không gian Banach)
Cho $X$ và $Y$ là các không gian Banach, và cho $T \in B(X, Y)$. **Toán tử liên hợp trong không gian Banach** của $T$ là ánh xạ $T' \colon Y^* \to X^*$ với $T' g = g \circ T$, tức là $(T' g)(x) = g(T x)$.
:::

::: lean def:sptr-banach-adjoint
:::

Phiếm hàm $g \circ T$ tuyến tính và bị chặn, với $\lVert g \circ T \rVert \le \lVert g \rVert \lVert T \rVert$. Vậy $T'$ là một toán tử bị chặn, và $\lVert T' \rVert \le \lVert T \rVert$. Thực ra $\lVert T' \rVert = \lVert T \rVert$. Cho $x \in X$ với $T x \ne 0$. Các phiếm hàm đạt chuẩn của Mục 4.3, ở dạng phức (@exr:hahn-complex-real), cho một $g \in Y^*$ với $\lVert g \rVert = 1$ và $g(T x) = \lVert T x \rVert$. Khi đó $\lVert T x \rVert = |(T' g)(x)| \le \lVert T' \rVert \lVert x \rVert$.

Các quy tắc cho $T'$ là các quy tắc của ánh xạ đối ngẫu: $(T_1 + T_2)' = T_1' + T_2'$, $(T_1 T_2)' = T_2' T_1'$, và $(c T)' = c \, T'$, không có phép liên hợp. Trên một không gian Hilbert $H$, hai toán tử liên hợp sai khác nhau bởi ánh xạ $J y = \langle y, \cdot \rangle$ của @cor:hilb-dual. Với $y \in H$ và $x \in H$,
$$ (T' J y)(x) = \langle y, T x \rangle = \langle T^* y, x \rangle = (J T^* y)(x) , $$
nên $T' J = J T^*$.

::: example ex:sptr-shift-ell1 (Phép dịch phải trên $\ell^1$)
Cho $S$ là phép dịch phải trên $\ell^1$. Theo @thm:bop-dual-ell1, mỗi $g \in (\ell^1)^*$ có dạng $g(x) = \sum_k b_k x_k$ với một $b \in \ell^\infty$ nào đó. Khi đó
$$ (S' g)(x) = g(S x) = \sum_{k \ge 1} b_{k+1} x_k . $$
Vậy $S'$ là phép dịch trái trên $\ell^\infty$, $(b_1, b_2, \ldots) \mapsto (b_2, b_3, \ldots)$.
:::

::: check chk:sptr-adjoint
1. Tìm toán tử liên hợp của $i S$ và của $S^2$ trên $\ell^2$.
2. Tính $V^* 1$ và $V^* V 1$.
3. Cho $T \in B(H_1, H_2)$ là đơn ánh. $T^*$ có nhất thiết có ảnh trù mật không?
:::
