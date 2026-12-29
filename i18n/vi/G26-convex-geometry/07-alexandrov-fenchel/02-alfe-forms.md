---
title: "Các dạng có một hướng dương"
source: content/G26-convex-geometry/07-alexandrov-fenchel/02-alfe-forms.md
source_hash: "5e121d3f"
translator: agent
reviewed_by: ""
---

## Bốn điều kiện

Trong mục này $E$ là một không gian vectơ thực hữu hạn chiều, và $Q$ là một dạng song tuyến tính đối xứng trên $E$. Ta nói $Q$ xác định dương trên một không gian con $U$ nếu $Q(x, x) > 0$ với mọi $x \in U$ khác không.

::: definition def:alfe-one-positive (Dạng có một hướng dương) {lean="none: Mathlib có QuadraticForm nhưng không có phép đếm dấu kiểu này"}
Một dạng song tuyến tính đối xứng $Q$ trên $E$ là một **dạng toàn phương có một hướng dương** nếu $Q(w, w) > 0$ với một $w \in E$ nào đó và $Q$ không xác định dương trên bất kỳ không gian con nào có số chiều $2$.
:::

Dạng $x_1^2 - x_2^2 - x_3^2$ trên $\mathbb{R}^3$ có một hướng dương. Nón $Q(x, x) > 0$ của nó là phần bên trong của nón kép trong @fig:alfe-cone. Mỗi mặt phẳng đi qua $0$ cắt miền đóng $Q(x, x) \le 0$ tại những điểm khác gốc tọa độ, nên $Q$ không xác định dương trên mặt phẳng nào. Với $w = e_1$, mặt phẳng $\{x : Q(x, w) = 0\}$ là mặt phẳng $x_1 = 0$, và trên đó $Q(x, x) = -x_2^2 - x_3^2 \le 0$.

::: figure fig:alfe-cone {fig=g26-alfe-cone width=0.9}
(a) Nón kép $x_1^2 = x_2^2 + x_3^2$ của dạng $Q(x, x) = x_1^2 - x_2^2 - x_3^2$ với trục $w = e_1$. Bên trong nón ta có $Q > 0$; trên mặt phẳng $x_1 = 0$ (được tô màu) ta có $Q \le 0$. (b) Một thiết diện qua $w$: một đường thẳng đi qua một điểm $y$ với $Q(y, y) > 0$ đi ra khỏi nón, và hai điểm mà nó cắt nón cho hai nghiệm thực của $t \mapsto Q(y + tx, y + tx)$.
:::

::: lemma lem:alfe-hyperbolic (Các dạng có một hướng dương) {lean="none: Mathlib không có bổ đề về các dạng có một hướng dương"}
Cho $Q$ là một dạng song tuyến tính đối xứng trên $E$, và cho $w \in E$ với $Q(w, w) > 0$. Các điều kiện sau tương đương.

1. $Q$ có một hướng dương.
2. $Q(x, x) \le 0$ với mọi $x$ thỏa mãn $Q(x, w) = 0$.
3. $Q(x, w)^2 \ge Q(x, x) \, Q(w, w)$ với mọi $x \in E$.
4. $Q(x, y)^2 \ge Q(x, x) \, Q(y, y)$ với mọi $x, y \in E$ thỏa mãn $Q(y, y) \ge 0$.

Nếu $E = \mathbb{R}^N$ và $Q(x, y) = x^{\mathsf T} M y$ với một ma trận đối xứng $M$, thì chúng cũng tương đương với điều kiện tiếp theo.

5. Đúng một trị riêng của $M$ dương, tính cả bội.
:::

::: proof
1 suy ra 4. Cho $Q(y, y) \ge 0$. Nếu $Q(y, y) = 0$, vế phải của 4 bằng $0$, và 4 đúng. Cho $Q(y, y) > 0$, và giả sử $Q(x, y)^2 < Q(x, x) Q(y, y)$. Khi đó $Q(x, x) > 0$. Ngoài ra $x$ và $y$ độc lập, vì $x = ty$ sẽ cho dấu bằng. Hàm
$$ g(s, t) = Q(sx + ty, sx + ty) = s^2 Q(x, x) + 2st \, Q(x, y) + t^2 Q(y, y) $$
là một dạng toàn phương hai biến có hệ số đầu dương và biệt thức âm $4Q(x, y)^2 - 4Q(x, x)Q(y, y)$. Vậy $g(s, t) > 0$ với $(s, t) \ne (0, 0)$, và $Q$ xác định dương trên mặt phẳng sinh bởi $x$ và $y$. Điều này mâu thuẫn với 1.

4 suy ra 3: đặt $y = w$. 3 suy ra 2: nếu $Q(x, w) = 0$, thì $0 \ge Q(x, x) Q(w, w)$, và $Q(w, w) > 0$.

2 suy ra 1. Cho $U$ là một không gian con có số chiều $2$. Ánh xạ tuyến tính $x \mapsto Q(x, w)$ từ $U$ vào $\mathbb{R}$ có hạt nhân với số chiều ít nhất là $1$. Vậy có một $x \in U$ khác không với $Q(x, w) = 0$, và theo 2 thì $Q(x, x) \le 0$. Vậy $Q$ không xác định dương trên $U$. Ngoài ra $Q(w, w) > 0$.

1 và 5 tương đương. Theo @thm:spectral-real và @cor:principal-axes, có một cơ sở trực chuẩn $q_1, \dots, q_N$ gồm các vectơ riêng với các trị riêng $\lambda_1 \ge \dots \ge \lambda_N$, và $Q(x, x) = \sum_k \lambda_k y_k^2$ với $y_k = q_k \cdot x$. Nếu $\lambda_1 \le 0$, thì $Q(x, x) \le 0$ với mọi $x$, nên 1 không đúng. Nếu $\lambda_2 > 0$, thì $Q$ xác định dương trên không gian sinh bởi $q_1$ và $q_2$, nên 1 không đúng. Vậy 1 suy ra $\lambda_1 > 0 \ge \lambda_2$, tức là 5. Ngược lại, cho $\lambda_1 > 0 \ge \lambda_2$. Khi đó $Q(q_1, q_1) > 0$. Trong một không gian con $U$ có số chiều $2$ có một $x$ khác không với $y_1 = q_1 \cdot x = 0$, và khi đó $Q(x, x) = \sum_{k \ge 2} \lambda_k y_k^2 \le 0$.
:::

Các điều kiện 1, 4 và 5 không nhắc tới $w$. Vậy nếu 2 hoặc 3 đúng với một $w$ thỏa mãn $Q(w, w) > 0$, thì mọi điều kiện đều đúng với mọi $w$ như vậy. Trong các chứng minh của ta, ta kiểm tra điều kiện 3 cho một $w$ được chọn khéo, và ta dùng điều kiện 4.

Một phép đổi biến không làm thay đổi điều kiện 1. Nếu $T$ là một ánh xạ tuyến tính khả nghịch, thì $Q$ có một hướng dương khi và chỉ khi $(x, y) \mapsto Q(Tx, Ty)$ có một hướng dương, vì $T$ biến mặt phẳng thành mặt phẳng.

## Định thức Gram

Với $x, y \in E$, gọi $G(x, y)$ là ma trận có các hàng $(Q(x, x), Q(x, y))$ và $(Q(y, x), Q(y, y))$. Nếu $u = ax + by$ và $v = cx + dy$, thì $G(u, v) = T \, G(x, y) \, T^{\mathsf T}$ với $T = \begin{bmatrix} a & b \\ c & d \end{bmatrix}$. Lấy định thức hai vế:
$$ Q(u, v)^2 - Q(u, u) Q(v, v) = (ad - bc)^2 \big( Q(x, y)^2 - Q(x, x) Q(y, y) \big) . $$ {#eq:alfe-gram}
Vậy dấu của bất đẳng thức đảo chiều cho một cặp vectơ chỉ phụ thuộc vào mặt phẳng mà cặp đó sinh ra. Ta dùng đẳng thức này trong Mục 7.4 và Mục 7.5.

## Ma trận có các phần tử ngoài đường chéo không âm

Ta gọi một ma trận đối xứng $M$ cỡ $N \times N$ là bất khả quy nếu đồ thị trên $\{1, \dots, N\}$, có một cạnh giữa $i \ne j$ mỗi khi $M_{ij} \ne 0$, là liên thông. Ta gọi một vectơ là dương nếu mọi tọa độ của nó dương. Với một vectơ $x$, gọi $|x|$ là vectơ có các tọa độ $|x_i|$.

Ví dụ, ma trận $M$ với $M_{12} = M_{21} = M_{23} = M_{32} = 1$ và mọi phần tử khác bằng $0$ là bất khả quy, vì đồ thị của nó là đường đi $1, 2, 3$. Các trị riêng của nó là $\sqrt 2$, $0$ và $-\sqrt 2$, và $(1, \sqrt 2, 1)$ là một vectơ riêng dương ứng với $\sqrt 2$. Ma trận đơn vị cỡ $2$ không bất khả quy, và trị riêng lớn nhất $1$ của nó không đơn.

::: lemma lem:alfe-perron (Bổ đề Perron cho ma trận đối xứng) {lean="none: Mathlib không có định lý Perron-Frobenius"}
Cho $M$ là một ma trận đối xứng bất khả quy cỡ $N \times N$ với $M_{ij} \ge 0$ với mọi $i \ne j$, và cho $\lambda_1$ là trị riêng lớn nhất của nó.

1. Trị riêng $\lambda_1$ là trị riêng đơn, và nó có một vectơ riêng dương.
2. Nếu $y$ là một vectơ dương và $My = \mu y$, thì $\mu = \lambda_1$.
:::

::: proof
Trước hết ta chứng minh rằng mỗi vectơ riêng $x$ ứng với $\lambda_1$ có $|x|$ dương. Cho $x$ là một vectơ như vậy với $\lVert x \rVert = 1$, và đặt $z = |x|$. Khi đó $x^{\mathsf T} M x = \lambda_1$, và
$$ z^{\mathsf T} M z = \sum_i M_{ii} x_i^2 + \sum_{i \ne j} M_{ij} |x_i| |x_j| \ge \sum_{i, j} M_{ij} x_i x_j = \lambda_1 , $$
vì $M_{ij} \ge 0$ với $i \ne j$. Theo @thm:rayleigh, $z^{\mathsf T} M z \le \lambda_1$, nên $z^{\mathsf T} M z = \lambda_1$. Trong các tọa độ của @cor:principal-axes, $\sum_k (\lambda_1 - \lambda_k) y_k^2 = 0$, nên $y_k = 0$ mỗi khi $\lambda_k < \lambda_1$. Vậy $z$ là một vectơ riêng ứng với $\lambda_1$. Đặt $Z = \{k : z_k = 0\}$, và giả sử $Z$ khác rỗng. Tập này không phải là toàn bộ $\{1, \dots, N\}$, vì $\lVert z \rVert = 1$. Đồ thị liên thông, nên có $k \in Z$ và $l \notin Z$ với $M_{kl} > 0$. Khi đó
$$ 0 = \lambda_1 z_k = (Mz)_k = \sum_{j \ne k} M_{kj} z_j \ge M_{kl} z_l > 0 , $$
điều này sai. Vậy $z$ dương.

1. Một vectơ riêng dương tồn tại: lấy $|x|$ với một vectơ riêng $x$ bất kỳ. Giả sử $\lambda_1$ không phải là trị riêng đơn. Khi đó không gian riêng của nó chứa hai vectơ độc lập $x$ và $y$, với $y$ dương. Vectơ $x - (x_1 / y_1) y$ là một vectơ riêng khác không ứng với $\lambda_1$ có tọa độ thứ nhất bằng $0$, điều này mâu thuẫn với đoạn đầu.
2. Cho $z$ là một vectơ riêng dương ứng với $\lambda_1$. Nếu $\mu \ne \lambda_1$, thì $z \cdot y = 0$ theo @thm:symmetric-real-eigenvalues. Nhưng $z \cdot y > 0$, vì cả hai vectơ đều dương.
:::

Các ma trận trong Mục 7.4 và Mục 7.6 không đối xứng. Chúng có dạng $A = P^{-1} M$ với $M$ đối xứng và $P$ là ma trận chéo có các phần tử dương $p_i$. Một ma trận như vậy đối xứng đối với tích vô hướng $\langle x, y \rangle_p = \sum_i p_i x_i y_i$, vì $\langle x, Ay \rangle_p = x^{\mathsf T} M y$. Ma trận $S = P^{-1/2} M P^{-1/2}$ đối xứng và bằng $P^{1/2} A P^{-1/2}$. Vậy $A$ và $S$ có cùng các trị riêng, và $x$ là một vectơ riêng của $A$ khi và chỉ khi $P^{1/2} x$ là một vectơ riêng của $S$. Các phần tử ngoài đường chéo của $S$ có cùng dấu với các phần tử tương ứng của $M$, nên @lem:alfe-perron áp dụng được cho $S$ khi nó áp dụng được cho $M$.

::: check chk:alfe-forms

1. Dạng $x_1 y_1 - x_2 y_2 - x_3 y_3 + x_4 y_4$ trên $\mathbb{R}^4$ có một hướng dương không?
2. Kiểm tra @eq:alfe-gram với $q(x, y) = x_1 y_1 - x_2 y_2$, $x = e_1$, $y = e_2$, $u = x + y$ và $v = x - y$.
3. Vì sao @lem:alfe-perron không đúng với $M = \begin{bmatrix} 0 & -1 \\ -1 & 0 \end{bmatrix}$?
:::
