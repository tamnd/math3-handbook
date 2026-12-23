---
title: Thể tích và toán tử sao Hodge
source: content/A2-advanced-linear-algebra/12-exterior-algebra/06-wedge-volume.md
source_hash: "dc8249b8"
translator: agent
reviewed_by: ""
---

Trong mục này, $V$ là một không gian tích trong thực có số chiều hữu hạn $n$, như trong A1. Tích trong của các vectơ cho một tích trong của các $k$-vectơ, và khi đó độ dài của $v_1 \wedge \dots \wedge v_k$ là thể tích $k$ chiều của hình hộp dựng trên các $v_i$.

::: proposition prop:wedge-inner (Tích trong của các $k$-vectơ) {lean="none: Mathlib có dạng song tuyến tính trên các lũy thừa ngoài từ một dạng song tuyến tính, nhưng không có cơ sở trực chuẩn e_S cho một tích trong"}
Có đúng một tích trong trên $\Lambda^k V$ với
$$ \langle u_1 \wedge \dots \wedge u_k , \, v_1 \wedge \dots \wedge v_k \rangle = \det \big[ \langle u_i, v_j \rangle \big]_{i, j = 1}^{k} $$ {#eq:wedge-inner}
với mọi $u_1, \dots, u_k, v_1, \dots, v_k \in V$. Nếu $e_1, \dots, e_n$ là một cơ sở trực chuẩn của $V$ thì các $e_S$ lập thành một cơ sở trực chuẩn của $\Lambda^k V$.
:::

::: proof
Vế phải của @eq:wedge-inner là đa tuyến tính và thay phiên theo các $u_i$, nằm ở các hàng, và theo các $v_j$, nằm ở các cột. Tính chất phổ dụng, dùng hai lần như trong @prop:wedge-product-exists, cho đúng một dạng song tuyến tính $B$ có các giá trị này. Với các tập $S \ne T$, ma trận $[\langle e_{s_i}, e_{t_j} \rangle]$ có một hàng không, và với $S = T$ nó là ma trận đơn vị. Vậy các $e_S$ trực chuẩn đối với $B$, và $B$ là một tích trong. @exr:wedge-inner-proof yêu cầu bạn viết các chi tiết.
:::

Vậy chuẩn $|\alpha|$ của một $k$-vectơ là độ dài của danh sách các hệ số của nó trong một cơ sở trực chuẩn $e_S$.

::: theorem thm:wedge-gram-volume (Thể tích từ một tích ngoài) {lean="none: chứng minh cần tích trong của các k-vectơ và công thức Cauchy-Binet, mà Mathlib không có"}
Cho $v_1, \dots, v_k \in V$, cho $G = [\langle v_i, v_j \rangle]$ là ma trận Gram của chúng, và cho $A$ là ma trận $n \times k$ gồm các tọa độ của chúng trong một cơ sở trực chuẩn. Khi đó
$$ |v_1 \wedge \dots \wedge v_k|^2 = \det G = \sum_{S} \det(A_S)^2 , $$ {#eq:wedge-gram-volume}
trong đó $S$ chạy trên các tập con $k$ phần tử của $\{1, \dots, n\}$. Nếu các $v_i$ độc lập thì $|v_1 \wedge \dots \wedge v_k|$ là thể tích $k$ chiều của hình hộp nhiều chiều có các cạnh $v_1, \dots, v_k$. Nếu chúng phụ thuộc thì cả ba vế đều bằng 0.
:::

::: proof
Đẳng thức thứ nhất là @eq:wedge-inner với $u_i = v_i$. Với đẳng thức thứ hai, @eq:wedge-coords cho các hệ số $\det(A_S)$ của tích ngoài trong cơ sở trực chuẩn $e_S$ của @prop:wedge-inner, và bình phương chuẩn là tổng các bình phương của chúng. Theo tọa độ, $G = A^{\mathsf T} A$, nên với các $v_i$ độc lập, khẳng định về thể tích chính là @prop:lsq-gram-determinant. Với các $v_i$ phụ thuộc, tích ngoài bằng 0 theo @thm:wedge-independence.
:::

Đẳng thức thứ hai cũng là công thức Cauchy-Binet @eq:wedge-cauchy-binet cho $A^{\mathsf T} A$. Nói bằng lời: bình phương của một thể tích $k$ chiều là tổng các bình phương thể tích của các bóng của nó trên các mặt phẳng tọa độ $k$ chiều. Với $k = 1$, đây là định lý Pythagore, $|v|^2 = \sum_i v_i^2$, và với $k = 2$, nó là đồng nhất thức Lagrange
$$ |u|^2 |v|^2 - \langle u, v \rangle^2 = \sum_{i < j} (u_i v_j - u_j v_i)^2 . $$ {#eq:wedge-lagrange}
Vế trái là $|u|^2 |v|^2 (1 - \cos^2 \theta) = (|u|\, |v| \sin \theta)^2$, trong đó $\theta$ là góc giữa $u$ và $v$, và đây là bình phương của tích đáy nhân chiều cao, như trong @fig:wedge-gram.

::: figure fig:wedge-gram {fig=a2-wedge-gram width=0.55}
Hình bình hành dựng trên $u = (2.2, 0)$ và $v = (0.9, 1.3)$, vẽ trong mặt phẳng của hai vectơ. Chiều cao của nó so với $u$ là $h = |v| \sin \theta = 1.3$, và diện tích của nó là $|u|\, h = 2.86$. Định thức Gram là $|u|^2 |v|^2 - \langle u, v \rangle^2 = 4.84 \cdot 2.5 - 1.98^2 = 8.1796 = 2.86^2$.
:::

## Định hướng và phần tử thể tích

Đường thẳng $\Lambda^n V$ bỏ đi điểm 0 có hai nửa, và một định hướng của $V$ là việc chọn một trong hai nửa đó. Một cơ sở có thứ tự là dương nếu tích ngoài của nó nằm trong nửa đã chọn. Với $\mathbb{R}^n$, ta chọn nửa chứa tích ngoài của cơ sở chính tắc. Theo @prop:wedge-subspace, một cơ sở khác là dương khi và chỉ khi phép đổi cơ sở có định thức dương.

Hai cơ sở trực chuẩn dương khác nhau một ma trận trực giao có định thức 1, nên theo phần 1 của @prop:wedge-subspace, chúng có cùng tích ngoài. Vậy một không gian tích trong có định hướng có một phần tử
$$ \mathrm{vol} = e_1 \wedge \dots \wedge e_n , \quad e_1, \dots, e_n \text{ là một cơ sở trực chuẩn dương bất kỳ} , $$
gọi là phần tử thể tích. Nó có chuẩn 1, và $v_1 \wedge \dots \wedge v_n$ bằng thể tích có dấu của hình hộp nhân với $\mathrm{vol}$.

## Toán tử sao Hodge

Theo @thm:wedge-basis, $\Lambda^k V$ và $\Lambda^{n - k} V$ có cùng số chiều. Một tích trong và một định hướng cho một đẳng cấu giữa chúng. Với một tập $k$ phần tử $S \subseteq \{1, \dots, n\}$, viết $S'$ cho phần bù của nó, và $\varepsilon(S) = \pm 1$ cho dấu thỏa mãn
$$ e_S \wedge e_{S'} = \varepsilon(S) \, \mathrm{vol} . $$
Theo phần 4 của @prop:wedge-product-rules, $\varepsilon(S) = (-1)^m$, trong đó $m$ là số cặp $s \in S$, $t \in S'$ với $s > t$.

::: proposition prop:wedge-hodge-exists (Toán tử sao Hodge tồn tại) {lean="none: Mathlib có một toán tử sao Hodge trên các lũy thừa ngoài, nhưng không có đẳng thức alpha nhân ngoài sao beta bằng tích trong của alpha và beta nhân vol"}
Cho $V$ là một không gian tích trong thực có định hướng với số chiều $n$, và $0 \le k \le n$. Có đúng một ánh xạ tuyến tính $\star : \Lambda^k V \to \Lambda^{n - k} V$ với
$$ \alpha \wedge \star \beta = \langle \alpha, \beta \rangle \, \mathrm{vol} \quad \text{với mọi } \alpha, \beta \in \Lambda^k V . $$ {#eq:wedge-hodge}
Trong một cơ sở trực chuẩn dương, nó là $\star e_S = \varepsilon(S)\, e_{S'}$.
:::

::: proof
Định nghĩa $\star$ trên cơ sở bởi $\star e_T = \varepsilon(T)\, e_{T'}$. Cả hai vế của @eq:wedge-hodge đều song tuyến tính, nên chỉ cần lấy $\alpha = e_S$ và $\beta = e_T$. Nếu $S \ne T$ thì $S$ giao với $T'$, nên $e_S \wedge e_{T'} = 0 = \langle e_S, e_T \rangle$. Nếu $S = T$ thì cả hai vế bằng $\mathrm{vol}$. Về tính duy nhất, hiệu $\gamma$ của hai giá trị thỏa mãn $e_S \wedge \gamma = 0$ với mọi $S$, và điều này buộc mọi hệ số của $\gamma$ bằng 0 (@exr:wedge-hodge-unique).
:::

::: definition def:wedge-hodge-star (Toán tử sao Hodge) {lean="none: định nghĩa là ánh xạ của mệnh đề về sự tồn tại của toán tử sao Hodge, vốn cần một đẳng thức mà Mathlib không có"}
Ánh xạ $\star$ của @prop:wedge-hodge-exists là **toán tử sao Hodge** của $V$.
:::

Công thức trong cơ sở cho thấy $\star$ biến cơ sở trực chuẩn $e_S$ thành cơ sở trực chuẩn $e_{S'}$, sai khác các dấu, nên $\star$ bảo toàn tích trong. Ở hai đầu, $\star 1 = \mathrm{vol}$ và $\star \mathrm{vol} = 1$. Áp dụng hai lần, $\star \star e_S = \varepsilon(S)\, \varepsilon(S')\, e_S$, và $e_{S'} \wedge e_S = (-1)^{k(n - k)} e_S \wedge e_{S'}$ theo phần 2 của @prop:wedge-product-rules, nên
$$ \star \star \alpha = (-1)^{k (n - k)} \alpha \quad \text{với } \alpha \in \Lambda^k V . $$

::: example ex:wedge-cross (Tích có hướng)
Cho $V = \mathbb{R}^3$. Khi đó $\star e_1 = e_2 \wedge e_3$, $\star e_2 = -e_1 \wedge e_3$, $\star e_3 = e_1 \wedge e_2$, và trên $\Lambda^2 \mathbb{R}^3$
$$ \star (e_1 \wedge e_2) = e_3 , \qquad \star (e_1 \wedge e_3) = -e_2 , \qquad \star (e_2 \wedge e_3) = e_1 . $$
Với $u \wedge v = p_{12}\, e_1 \wedge e_2 + p_{13}\, e_1 \wedge e_3 + p_{23}\, e_2 \wedge e_3$, trong đó $p_{ij} = u_i v_j - u_j v_i$, điều này cho
$$ \star (u \wedge v) = (p_{23}, -p_{13}, p_{12}) = (u_2 v_3 - u_3 v_2, \; u_3 v_1 - u_1 v_3, \; u_1 v_2 - u_2 v_1) = u \times v , $$
tích có hướng của @def:cross-product. Độ dài của nó là $|u \wedge v|$, diện tích của hình bình hành, vì $\star$ bảo toàn chuẩn. Vì ở đây $\star \star = 1$, @eq:wedge-hodge cho $w \wedge u \wedge v = \langle w, u \times v \rangle \, \mathrm{vol}$. Vế trái bằng 0 khi $w = u$ và khi $w = v$, nên $u \times v$ trực giao với $u$ và $v$.
:::

@fig:wedge-hodge cho thấy ảnh qua toán tử sao Hodge của một hình bình hành trong không gian.

::: figure fig:wedge-hodge {fig=a2-wedge-hodge width=0.55}
Toán tử sao Hodge trong $\mathbb{R}^3$. Hình bình hành dựng trên $u = (1.2, 0.2, 0)$ và $v = (0.3, 1, 0.4)$ có $u \wedge v = 1.14\, e_1 \wedge e_2 + 0.48\, e_1 \wedge e_3 + 0.08\, e_2 \wedge e_3$, và $\star (u \wedge v) = (0.08, -0.48, 1.14) = u \times v$. Vectơ này trực giao với hình bình hành, và độ dài của nó bằng diện tích.
:::

::: pitfall pit:wedge-cross-only-3 (Tích có hướng chỉ sống trong số chiều 3)
Trong $\mathbb{R}^n$, ảnh qua toán tử sao của $u \wedge v$ nằm trong $\Lambda^{n - 2} \mathbb{R}^n$, và đây là một không gian các vectơ chỉ khi $n = 3$. Trong $\mathbb{R}^4$, $\star (e_1 \wedge e_2) = e_3 \wedge e_4$ là một mặt phẳng, không phải một vectơ. Điều còn đúng với mọi $n$ là chính tích ngoài $u \wedge v$, với độ dài và mặt phẳng của nó.
:::

Trong `examples/A2/exterior`, hàm `Hodge` áp dụng $\star e_S = \varepsilon(S)\, e_{S'}$ cho từng số hạng, với dấu lấy từ hàm `merge` của @sec:wedge-algebra.

::: check chk:wedge-volume
1. Tìm diện tích của hình bình hành dựng trên $(1, 1, 1)$ và $(1, 0, -1)$ theo hai cách: bằng định thức Gram và bằng các hệ số của tích ngoài.
2. Trong $\mathbb{R}^4$, tìm $\star e_1$ và $\star (e_1 \wedge e_3)$.
3. $\star \star$ trên $\Lambda^1 \mathbb{R}^4$ là gì, và trên $\Lambda^2 \mathbb{R}^4$ là gì?
:::
