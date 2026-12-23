---
title: "Chuẩn hạt nhân"
source: content/C5-data-analysis/12-matrix-completion/02-mcp-nuclear.md
source_hash: "e54ef7d2"
translator: agent
reviewed_by: ""
---

Hạng của một ma trận đường chéo $\operatorname{diag}(x)$ là số phần tử khác không của $x$. Lasso của Chương 4 thay số đếm này bằng chuẩn 1 $\sum_i |x_i|$, vốn là hàm lồi. Với một ma trận tổng quát, cùng bước đó thay số giá trị kỳ dị khác không bằng tổng của chúng.

## Định nghĩa

Viết $\langle A, B \rangle = \operatorname{tr}(A^{\mathsf T} B)$ cho tích trong của các ma trận thực cỡ $m \times n$, để $\langle A, A \rangle = \lVert A \rVert_F^2$. Đặt $\nu = \min(m, n)$.

::: definition def:mcp-nuclear (Chuẩn hạt nhân)
Cho $A \in \mathbb{R}^{m \times n}$ có các giá trị kỳ dị $\sigma_1 \ge \dots \ge \sigma_\nu \ge 0$. **Chuẩn hạt nhân** của $A$, còn gọi là **chuẩn vết**, là
$$ \lVert A \rVert_* = \sum_{i=1}^\nu \sigma_i . $$
:::

::: lean def:mcp-nuclear
:::

Nó là chuẩn Schatten 1 của @def:cond-schatten, nên nó là một chuẩn bất biến unita, và @cor:eym-nuclear cho các xấp xỉ hạng thấp tốt nhất theo chuẩn này. Với $B$ thỏa $\lVert B \rVert_2 \le 1$, bất đẳng thức vết @eq:cond-trace-inequality cho $|\langle B, A \rangle| \le \sum_i \sigma_i(A) \sigma_i(B) \le \lVert A \rVert_*$. Nếu $A = U \Sigma V^{\mathsf T}$, ma trận $B = U V^{\mathsf T}$ đạt được cận này. Vậy, như trong phép đối ngẫu của C3,
$$ \lVert A \rVert_* = \max \{ \langle B, A \rangle : \lVert B \rVert_2 \le 1 \} , $$ {#eq:mcp-dual}
và chuẩn hạt nhân là chuẩn đối ngẫu (@def:cond-dual-norm) của chuẩn phổ. Một ma trận nửa xác định dương có các trị riêng của nó làm các giá trị kỳ dị, nên chuẩn hạt nhân của nó là vết của nó (@exr:mcp-psd-trace). Điều này giải thích cái tên thứ hai.

Kết quả tiếp theo nói rằng trên quả cầu đơn vị của chuẩn phổ, không có hàm lồi nào nằm dưới hạng lại lớn hơn chuẩn hạt nhân. Ta phát biểu nó mà không chứng minh.

::: proposition prop:mcp-fazel (Bao lồi của hạng) {lean="none: Mathlib has no singular value decomposition of a rectangular matrix, so no nuclear norm and no spectral norm"}
Cho $\mathcal{B} = \{ A \in \mathbb{R}^{m \times n} : \lVert A \rVert_2 \le 1 \}$. Nếu $g \colon \mathcal{B} \to \mathbb{R}$ lồi và $g(A) \le \operatorname{rank} A$ với mọi $A \in \mathcal{B}$, thì $g(A) \le \lVert A \rVert_*$ với mọi $A \in \mathcal{B}$ [@fazel2002].
:::

Bản thân chuẩn hạt nhân là một hàm $g$ như vậy: trên $\mathcal{B}$ mỗi $\sigma_i(A) \le 1$, nên $\lVert A \rVert_* = \sum_{i \le \operatorname{rank} A} \sigma_i(A) \le \operatorname{rank} A$. Vậy nó là hàm lồi lớn nhất nằm dưới hạng trên $\mathcal{B}$, tức bao lồi của hạng.

@fig:mcp-balls so sánh các quả cầu đơn vị trên các ma trận đối xứng $2 \times 2$. Trên các ma trận đường chéo, quả cầu hạt nhân là hình vuông $|x| + |z| \le 1$, với các đỉnh nằm trên các trục, nơi chứa các ma trận hạng một. Một quả cầu nhỏ gặp một đường thẳng ở vị trí tổng quát sẽ chạm vào đường thẳng đó trước tiên tại một đỉnh, nên nó chọn ra một ma trận hạng một.

::: figure fig:mcp-balls {fig=c5-mcp-balls width=0.95}
Các quả cầu đơn vị của chuẩn hạt nhân (tô bóng), chuẩn Frobenius và chuẩn phổ (nét đứt) trên các ma trận đối xứng $2 \times 2$. (a) Các ma trận đường chéo $\operatorname{diag}(x, z)$. (b) Các ma trận có vết $\frac12$, trong một hệ tọa độ mà ở đó các quả cầu là các hình tròn bán kính $\frac12$, $\frac{\sqrt 7}{4}$ và $\frac34$, còn các ma trận hạng một tạo thành đường tròn bán kính $\frac14$. Hình tròn đậm hơn bên trong đường tròn đó chứa các ma trận nửa xác định dương, nơi chuẩn hạt nhân bằng vết $\frac12$.
:::

## Dưới vi phân

Chuẩn hạt nhân không khả vi tại một ma trận hạng thấp, cũng như $|x|$ tại 0. Dưới vi phân (@def:cvxf-subgradient) của nó là một tập hợp.

::: theorem thm:mcp-subdifferential (Dưới vi phân của chuẩn hạt nhân) {lean="none: Mathlib has no singular value decomposition of a rectangular matrix, so no nuclear and spectral norms, from which the subdifferential is built"}
Cho $A \in \mathbb{R}^{m \times n}$ có hạng $r$ và SVD rút gọn $A = U_r \Sigma_r V_r^{\mathsf T}$, với $U_r \in \mathbb{R}^{m \times r}$ và $V_r \in \mathbb{R}^{n \times r}$. Khi đó
$$ \partial \lVert A \rVert_* = \{ G : \lVert G \rVert_2 \le 1 , \ \langle G, A \rangle = \lVert A \rVert_* \} = \{ U_r V_r^{\mathsf T} + W : U_r^{\mathsf T} W = 0 , \ W V_r = 0 , \ \lVert W \rVert_2 \le 1 \} . $$
:::

::: proof
*Tập thứ nhất.* $G$ là một dưới gradient khi $\lVert B \rVert_* \ge \lVert A \rVert_* + \langle G, B - A \rangle$ với mọi $B$. Nếu $\lVert G \rVert_2 \le 1$ và $\langle G, A \rangle = \lVert A \rVert_*$, vế phải bằng $\langle G, B \rangle \le \lVert B \rVert_*$ theo @eq:mcp-dual. Ngược lại, $B = 0$ cho $\langle G, A \rangle \ge \lVert A \rVert_*$ và $B = 2A$ cho $\langle G, A \rangle \le \lVert A \rVert_*$. Khi đó bất đẳng thức trở thành $\langle G, B \rangle \le \lVert B \rVert_*$, và $B = x y^{\mathsf T}$ với các vectơ đơn vị $x, y$ cho $x^{\mathsf T} G y \le 1$, nên $\lVert G \rVert_2 \le 1$.

*Tập thứ hai.* Cho $G$ thuộc tập thứ nhất, với các cột $u_i$ của $U_r$ và $v_i$ của $V_r$. Khi đó $\sum_{i \le r} \sigma_i \, u_i^{\mathsf T} G v_i = \langle G, A \rangle = \sum_{i \le r} \sigma_i$, mỗi $u_i^{\mathsf T} G v_i \le 1$, và mỗi $\sigma_i > 0$. Vậy $u_i^{\mathsf T} G v_i = 1$. Vì $\lVert G v_i \rVert \le 1$, đẳng thức trong bất đẳng thức Cauchy-Schwarz cho $G v_i = u_i$, và tương tự $G^{\mathsf T} u_i = v_i$. Đặt $W = G - U_r V_r^{\mathsf T}$. Khi đó $W V_r = U_r - U_r = 0$ và $U_r^{\mathsf T} W = V_r^{\mathsf T} - V_r^{\mathsf T} = 0$. Với $P = V_r V_r^{\mathsf T}$, $W = W(I - P) = G(I - P)$, nên $\lVert W \rVert_2 \le 1$.

Ngược lại, cho $G = U_r V_r^{\mathsf T} + W$ như trong tập thứ hai. Khi đó $\langle W, A \rangle = \operatorname{tr}(W^{\mathsf T} U_r \Sigma_r V_r^{\mathsf T}) = 0$ và $\langle U_r V_r^{\mathsf T}, A \rangle = \operatorname{tr} \Sigma_r = \lVert A \rVert_*$. Viết một vectơ dưới dạng $x = V_r a + y$ với $V_r^{\mathsf T} y = 0$. Khi đó $G x = U_r a + W y$, và hai số hạng này trực giao vì $U_r^{\mathsf T} W = 0$. Vậy $\lVert G x \rVert^2 = \lVert a \rVert^2 + \lVert W y \rVert^2 \le \lVert a \rVert^2 + \lVert y \rVert^2 = \lVert x \rVert^2$.
:::

Tại $A = 0$ dưới vi phân là quả cầu đơn vị của chuẩn phổ. Với $A$ có hạng đầy đủ $\nu$, $U_r$ hoặc $V_r$ là ma trận vuông và trực giao, nên $W = 0$ và chuẩn hạt nhân có gradient $U_r V_r^{\mathsf T}$.

## Một dạng biến phân

Một ma trận hạng không quá $k$ là một tích $U V^{\mathsf T}$ với $k$ cột trong mỗi nhân tử. Chuẩn hạt nhân là chi phí nhỏ nhất của một tích như vậy.

::: theorem thm:mcp-variational (Dạng biến phân của chuẩn hạt nhân) {lean="none: Mathlib has no singular value decomposition of a rectangular matrix, so no nuclear norm"}
Cho $Z \in \mathbb{R}^{m \times n}$ và $k \ge \operatorname{rank} Z$. Khi đó
$$ \lVert Z \rVert_* = \min \Big\{ \tfrac12 \big( \lVert U \rVert_F^2 + \lVert V \rVert_F^2 \big) : U \in \mathbb{R}^{m \times k} , \ V \in \mathbb{R}^{n \times k} , \ U V^{\mathsf T} = Z \Big\} . $$ {#eq:mcp-variational}
:::

::: proof
Cho $Z = U_z \Sigma V_z^{\mathsf T}$ là một SVD rút gọn hạng $r$. Nếu $U V^{\mathsf T} = Z$, thì
$$ \lVert Z \rVert_* = \operatorname{tr}(U_z^{\mathsf T} Z V_z) = \langle U^{\mathsf T} U_z , V^{\mathsf T} V_z \rangle \le \lVert U^{\mathsf T} U_z \rVert_F \, \lVert V^{\mathsf T} V_z \rVert_F \le \lVert U \rVert_F \, \lVert V \rVert_F \le \tfrac12 \big( \lVert U \rVert_F^2 + \lVert V \rVert_F^2 \big) , $$
theo bất đẳng thức Cauchy-Schwarz, vì $U_z$ và $V_z$ có các cột trực chuẩn, và theo $2st \le s^2 + t^2$. Lấy $U = [U_z \Sigma^{1/2}, 0]$ và $V = [V_z \Sigma^{1/2}, 0]$, với $k - r$ cột không. Khi đó $U V^{\mathsf T} = Z$ và $\lVert U \rVert_F^2 = \lVert V \rVert_F^2 = \operatorname{tr} \Sigma = \lVert Z \rVert_*$, nên giá trị nhỏ nhất đạt được.
:::

Định lý này biến một số hạng phạt theo chuẩn hạt nhân thành một số hạng phạt kiểu ridge trên hai nhân tử. @sec:mcp-als dùng nó.

::: check chk:mcp-nuclear
1. Tìm chuẩn hạt nhân của $\operatorname{diag}(3, -4)$ và của ma trận $2 \times 2$ có mọi phần tử bằng 1.
2. Cho một dưới gradient của $\lVert \cdot \rVert_*$ tại $e_1 e_1^{\mathsf T} \in \mathbb{R}^{2 \times 2}$ khác $e_1 e_1^{\mathsf T}$.
3. Với $Z$ có các hàng $(1, 2)$ và $(2, 4)$, tìm $U$ và $V$ có một cột đạt giá trị nhỏ nhất trong @eq:mcp-variational.
:::
