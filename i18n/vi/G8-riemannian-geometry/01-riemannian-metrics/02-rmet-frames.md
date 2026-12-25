---
title: "Mêtric và khung"
source: content/G8-riemannian-geometry/01-riemannian-metrics/02-rmet-frames.md
source_hash: "de806792"
translator: agent
reviewed_by: ""
---

Cho $x = (x^1, \dots, x^n)$ là một bản đồ trên $U \subseteq M$, với các trường tọa độ $\partial_i = \frac{\partial}{\partial x^i}$. Trên $U$, mêtric là ma trận đối xứng xác định dương $G = (g_{ij})$ với các phần tử trơn $g_{ij} = \langle \partial_i, \partial_j \rangle$. Khi đó $g = \sum_{i, j} g_{ij} \, dx^i \, dx^j$ và $\langle X, Y \rangle = \sum_{i, j} g_{ij} X^i Y^j$. Nếu $y$ là một bản đồ thứ hai và $J$ là ma trận các đạo hàm $\frac{\partial x^i}{\partial y^j}$, thì trong bản đồ $y$, mêtric $g$ có ma trận
$$ \tilde{G} = J^{\mathsf T} G J . $$ {#eq:rmet-change}
Trong tọa độ cực của mặt phẳng, công thức này biến $dx^2 + dy^2$ thành $dr^2 + r^2 d\theta^2$.

Tại mỗi điểm, các vectơ $w$ với $|w| \le \rho$ tạo thành một ellipsoid, và với $n = 2$ là một hình elip. Trong bản đồ, nó được cho bởi $w^{\mathsf T} G w \le \rho^2$. Nó lớn ở nơi mà bản đồ thu nhỏ đa tạp. @fig:rmet-ellipses vẽ các hình elip này cho hai mêtric.

::: figure fig:rmet-ellipses {fig=g8-rmet-ellipses width=0.95}
Các hình cầu $|w| \le 0.2$ trong các không gian tiếp xúc, vẽ trong hai bản đồ. (a) Mặt cầu đơn vị theo kinh độ $u$ và vĩ độ $v$, với $g = \cos^2 v \, du^2 + dv^2$. (b) Nửa mặt phẳng với $g = \frac{dx^2 + dy^2}{y^2}$, trong đó các hình cầu là các đĩa bán kính $0.2 y$.
:::

## Khung trực chuẩn

Các trường tọa độ hiếm khi trực chuẩn.

::: definition def:rmet-frame (Trường khung trực chuẩn)
Một **trường khung trực chuẩn** trên một tập mở $U \subseteq M$ là một họ các trường vectơ trơn $E_1, \dots, E_n$ trên $U$ sao cho $E_1(p), \dots, E_n(p)$ là một cơ sở trực chuẩn của $T_pM$ với mỗi $p \in U$.
:::

::: proposition prop:rmet-frames (Khung trực chuẩn tồn tại địa phương)
Mỗi điểm của $M$ có một lân cận với một trường khung trực chuẩn. Chính xác hơn, cho $X_1, \dots, X_n$ là các trường trơn trên $U$ tạo thành một cơ sở của $T_pM$ tại mỗi $p \in U$. Khi đó có đúng một trường khung trực chuẩn $E_1, \dots, E_n$ trên $U$ sao cho mỗi $E_k$ là một tổ hợp của $X_1, \dots, X_k$ với hệ số của $X_k$ dương.
:::

::: proof
Ta dùng quá trình Gram-Schmidt tại mỗi điểm. Đặt
$$ V_k = X_k - \sum_{i < k} \langle X_k, E_i \rangle E_i , \qquad E_k = \frac{V_k}{|V_k|} , \qquad k = 1, \dots, n . $$
Nếu $E_1, \dots, E_{k-1}$ trơn, thì $V_k$ cũng trơn. Trường này không bằng $0$ tại điểm nào, vì $X_k$ không nằm trong không gian sinh bởi $X_1, \dots, X_{k-1}$. Vậy $|V_k|$ là một hàm trơn dương, và $E_k$ trơn. Tại mỗi điểm, $E_k$ là vectơ đơn vị trong không gian sinh bởi $X_1, \dots, X_k$, trực giao với $X_1, \dots, X_{k-1}$ và có hệ số của $X_k$ dương. Điều này cho tính duy nhất. Với mệnh đề thứ nhất, hãy lấy các trường tọa độ.
:::

Đối khung đối ngẫu là họ các trường đối vectơ $\omega^1, \dots, \omega^n$ với $\omega^i(E_j) = \delta^i_j$. Khi thay các $E_j$ vào, ta thấy $g = \sum_i \omega^i \otimes \omega^i$ và $X = \sum_i \langle X, E_i \rangle E_i$. Ngược lại, khi $g$ là tổng các bình phương của $n$ trường đối vectơ, các trường này tạo thành một đối khung trực chuẩn.

::: example ex:rmet-polar-frame (Một khung không phải là khung tọa độ)
Trên mặt phẳng bỏ đi $0$, ta có $g = dr^2 + (r \, d\theta)^2$. Vậy $\omega^1 = dr$, $\omega^2 = r \, d\theta$ là một đối khung trực chuẩn, với khung $E_1 = \partial_r$, $E_2 = \frac1r \partial_\theta$. Nếu $E_1, E_2$ là các trường tọa độ của một bản đồ $(y^1, y^2)$, thì $\omega^2 = dy^2$ sẽ có $d\omega^2 = 0$. Nhưng $d(r \, d\theta) = dr \wedge d\theta \ne 0$.
:::

Một bản đồ có các trường tọa độ trực chuẩn chỉ tồn tại nếu mêtric phẳng, vì khi đó $g = \sum_i (dx^i)^2$.

## Vectơ và đối vectơ

Mêtric đồng nhất $T_pM$ với $T_p^*M$: một vectơ $v$ cho đối vectơ $v^\flat = \langle v, \cdot \rangle$, và một đối vectơ $\omega$ cho vectơ $\omega^\sharp$ với $\langle \omega^\sharp, w \rangle = \omega(w)$. Trong một bản đồ, đây là phép nhân với $G$ và với $G^{-1} = (g^{ij})$ (@eq:tlie-musical). Trong một khung trực chuẩn, ta có $E_i^\flat = \omega^i$, nên $v$ và $v^\flat$ có cùng các thành phần.

Trong một khung trực chuẩn, gradient $\nabla f = (df)^\sharp$ (@def:tlie-gradient) là $\sum_i (E_i f) E_i$.

::: pitfall
Các số $X^i$ trong một bản đồ và các số $\langle X, E_i \rangle$ trong một khung trực chuẩn là các thành phần khác nhau của cùng một vectơ. Chỉ với loại thứ hai, độ dài mới là căn bậc hai của tổng các bình phương của chúng.
:::

## Phép đẳng cự địa phương

Một phép đẳng cự địa phương $F \colon (M, g) \to (N, h)$ thỏa mãn $F^*h = g$ (@def:tlie-isometry). Nói cách khác, với mỗi $p$, $dF_p$ biến một cơ sở trực chuẩn của $T_pM$ thành một cơ sở trực chuẩn của $T_{F(p)}N$. Với các mặt trong $\mathbb{R}^3$, đây là định nghĩa của G3.

Một phép đẳng cự địa phương bảo toàn độ dài của mỗi đường cong, nên $d_h(F(p), F(q)) \le d_g(p, q)$. Một phép đẳng cự bảo toàn khoảng cách, vì ánh xạ nghịch đảo của nó thỏa mãn cùng bất đẳng thức đó. Một phép đẳng cự địa phương có thể rút ngắn khoảng cách: ánh xạ $t \mapsto (\cos t, \sin t)$ từ $\mathbb{R}$ lên đường tròn đơn vị biến $0$ và $2\pi$ thành cùng một điểm.

::: check chk:rmet-frames
1. Mêtric trên một tập mở của mặt phẳng là $dx^2 + 2x \, dx \, dy + (1 + x^2) \, dy^2$. Viết nó thành tổng của hai bình phương, và tìm một khung trực chuẩn.
2. Cho $g = e^{2x}(dx^2 + dy^2)$. Tính $|\nabla x|$.
:::
