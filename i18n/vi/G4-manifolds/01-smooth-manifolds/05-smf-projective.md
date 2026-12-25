---
title: Không gian xạ ảnh và đa tạp Grassmann
source: content/G4-manifolds/01-smooth-manifolds/05-smf-projective.md
source_hash: "1c177779"
translator: agent
reviewed_by: ""
---

Mỗi điểm của mặt phẳng xạ ảnh của @sec:smf-four-examples là một đường thẳng. Mục này cho nó, và cho các không gian gồm các không gian con $k$ chiều, những cấu trúc trơn xuất phát từ chính tọa độ của chúng.

## Không gian xạ ảnh thực

::: definition def:smf-real-projective-space (Không gian xạ ảnh thực)
**Không gian xạ ảnh thực** $\mathbb{R}P^n$ là tập các đường thẳng qua $0$ trong $\mathbb{R}^{n+1}$. Ta viết $[\mathbf{x}] = [x^1 : \dots : x^{n+1}]$ cho đường thẳng qua $\mathbf{x} \ne \mathbf{0}$, nên $[\mathbf{x}] = [\lambda\mathbf{x}]$ với mỗi $\lambda \ne 0$. Tôpô của nó là tôpô của không gian quỹ đạo $S^n/\{ \pm 1 \}$ trong G1, qua song ánh $\{ \pm \mathbf{x} \} \mapsto [\mathbf{x}]$ với $\mathbf{x} \in S^n$.
:::

::: lean def:smf-real-projective-space
:::

Các số $x^1, \dots, x^{n+1}$ là các tọa độ thuần nhất của điểm $[\mathbf{x}]$. Chúng không phải là tọa độ theo nghĩa của một bản đồ, vì mọi bội khác không của chúng đều chỉ cùng một điểm. Các bản đồ có được bằng cách chia cho một trong các tọa độ đó. Với $i = 1, \dots, n + 1$, cho
$$ U_i = \{ [\mathbf{x}] : x^i \ne 0 \} , \qquad \varphi_i[\mathbf{x}] = \Big( \frac{x^1}{x^i}, \dots, \frac{x^{i-1}}{x^i}, \frac{x^{i+1}}{x^i}, \dots, \frac{x^{n+1}}{x^i} \Big) . $$ {#eq:smf-affine-chart}
Giá trị này không phụ thuộc vào cách chọn $\mathbf{x}$ trên đường thẳng, vì thừa số $\lambda$ triệt tiêu. Điểm $\varphi_i[\mathbf{x}]$ ghi lại nơi đường thẳng cắt mặt phẳng afin $x^i = 1$, như @fig:smf-projective cho thấy với $n = 2$. Đây là các bản đồ afin của $\mathbb{R}P^n$.

::: figure fig:smf-projective {fig=g4-smf-projective width=0.6}
Các bản đồ afin của $\mathbb{R}P^2$. Một đường thẳng $\ell$ qua $0$ cắt mỗi mặt phẳng $x = 1$, $y = 1$ và $z = 1$ tại một điểm, cho ta tọa độ của nó trong ba bản đồ. Đường nét đứt $\ell'$ nằm trong mặt phẳng $x = 0$. Nó không cắt mặt phẳng $x = 1$, nên nó không nằm trong miền $U_1$.
:::

::: theorem thm:smf-projective (Không gian xạ ảnh là một đa tạp) {lean="none: Mathlib có không gian xạ ảnh của một không gian vectơ, nhưng không có cấu trúc đa tạp của nó"}
$\mathbb{R}P^n$ là một $n$-đa tạp tôpô compact, và $n + 1$ bản đồ afin tạo thành một tập bản đồ trơn của nó. Các ánh xạ chuyển của chúng là
$$ \varphi_j \circ \varphi_i^{-1}(\mathbf{u}) = \varphi_j[\mathbf{v}] , \qquad \mathbf{v} = (u^1, \dots, u^{i-1}, 1, u^i, \dots, u^n) , $$
trên tập mở các $\mathbf{u}$ với $v^j \ne 0$.
:::

::: proof
Cho $\pi \colon S^n \to \mathbb{R}P^n$, $\pi(\mathbf{x}) = [\mathbf{x}]$, là ánh xạ thương. Nó là ánh xạ mở theo @prop:spq-orbit-open, vì $\mathbb{R}P^n$ là không gian quỹ đạo của nhóm $\{ \pm 1 \}$.

*Compact, đếm được thứ hai, Hausdorff.* $\mathbb{R}P^n = \pi(S^n)$ compact, vì nó là ảnh liên tục của một không gian compact. Ảnh của các tập trong một cơ sở đếm được của $S^n$ tạo thành một cơ sở đếm được của $\mathbb{R}P^n$, vì $\pi$ mở và liên tục. Cho $[\mathbf{x}] \ne [\mathbf{y}]$ với $\mathbf{x}, \mathbf{y} \in S^n$, nên $\mathbf{y} \ne \pm\mathbf{x}$. Cho $2\varepsilon$ là số nhỏ hơn trong hai số $\lVert \mathbf{x} - \mathbf{y} \rVert$ và $\lVert \mathbf{x} + \mathbf{y} \rVert$, và cho $B_{\mathbf{x}}$ và $B_{\mathbf{y}}$ là tập các điểm của $S^n$ có khoảng cách nhỏ hơn $\varepsilon$ tới $\mathbf{x}$ và tới $\mathbf{y}$. Khi đó $\pi(B_{\mathbf{x}})$ và $\pi(B_{\mathbf{y}})$ mở. Chúng rời nhau: một điểm chung sẽ cho một $\mathbf{z} \in B_{\mathbf{x}}$ với $\mathbf{z}$ hoặc $-\mathbf{z}$ nằm trong $B_{\mathbf{y}}$, và khi đó $\lVert \mathbf{x} \mp \mathbf{y} \rVert < 2\varepsilon$.

*Bản đồ.* Tập $U_i$ mở, vì nó là ảnh của tập mở $\{ x^i \ne 0 \}$ của $S^n$. Ánh xạ $\varphi_i \circ \pi$ liên tục trên tập này. Vì $\pi$ mở, liên tục và toàn ánh, nó là một ánh xạ thương, nên $\varphi_i$ liên tục. Ánh xạ $\mathbf{u} \mapsto \pi(\mathbf{v}/\lVert \mathbf{v} \rVert)$, với $\mathbf{v}$ như trong phát biểu, liên tục từ $\mathbb{R}^n$ vào $U_i$. Nó là nghịch đảo của $\varphi_i$: đường thẳng qua $\mathbf{v}$ có tọa độ $1$ tại vị trí $i$, và các tọa độ còn lại của $\mathbf{v}$ là $\mathbf{u}$. Vậy $\varphi_i$ là một phép đồng phôi từ $U_i$ lên $\mathbb{R}^n$. Mỗi đường thẳng có một tọa độ $x^i \ne 0$ nào đó, nên các $U_i$ phủ $\mathbb{R}P^n$.

*Ánh xạ chuyển.* Công thức suy ra từ $\varphi_i^{-1}(\mathbf{u}) = [\mathbf{v}]$. Điểm $[\mathbf{v}]$ nằm trong $U_j$ khi và chỉ khi $v^j \ne 0$, một điều kiện mở. Trên tập này, $\varphi_j[\mathbf{v}]$ có các tọa độ $v^k/v^j$, là thương của các hàm afin theo $\mathbf{u}$ với mẫu khác $0$. Vậy ánh xạ chuyển trơn.
:::

::: example ex:smf-rp2-transition (Một ánh xạ chuyển của $\mathbb{R}P^2$)
Viết $[x : y : z]$ cho các điểm của $\mathbb{R}P^2$. Bản đồ $\varphi_3[x : y : z] = (x/z, y/z) = (s, t)$ và bản đồ $\varphi_1[x : y : z] = (y/x, z/x)$ có ánh xạ chuyển
$$ \varphi_1 \circ \varphi_3^{-1}(s, t) = \varphi_1[s : t : 1] = \Big( \frac{t}{s}, \frac{1}{s} \Big) , \qquad s \ne 0 , $$
như trong @sec:smf-four-examples. Định thức Jacobi của nó là $1/s^3$. Khác với ánh xạ chuyển chiếu nổi của $S^2$, định thức này dương khi $s > 0$ và âm khi $s < 0$. Chương 9 chứng minh rằng không thể tránh được sự đổi dấu này, vì $\mathbb{R}P^2$ không định hướng được.
:::

Với $n = 1$, không gian $\mathbb{R}P^1$ có hai bản đồ afin $[x : y] \mapsto y/x$ và $[x : y] \mapsto x/y$, với ánh xạ chuyển $s \mapsto 1/s$ trên $s \ne 0$. Đây là các bản đồ của một đường tròn: các bản đồ chiếu nổi của $S^1$ cũng có ánh xạ chuyển $u \mapsto 1/u$. G1 đã tìm ra phép đồng phôi $\mathbb{R}P^1 \cong S^1$, và @exr:smf-rp1 biến nó thành một vi phôi theo nghĩa của Chương 2.

## Đa tạp Grassmann

Một đường thẳng qua $0$ là một không gian con có số chiều $1$. Các ý tưởng trên cũng dùng được cho các không gian con có số chiều bất kỳ.

::: definition def:smf-grassmannian (Đa tạp Grassmann)
Cho $0 < k < n$. **Đa tạp Grassmann** $\mathrm{Gr}(k, \mathbb{R}^n)$ là tập các không gian con tuyến tính $k$ chiều của $\mathbb{R}^n$.
:::

::: lean def:smf-grassmannian
:::

Vậy $\mathrm{Gr}(1, \mathbb{R}^{n+1})$ là tập $\mathbb{R}P^n$. Để tìm các bản đồ, ta cố định một phân tích $\mathbb{R}^n = P \oplus Q$ với $\dim P = k$ và $\dim Q = n - k$. Cho $U_Q$ là tập các không gian con $k$ chiều $S$ với $S \cap Q = \{ \mathbf{0} \}$. Mỗi $S$ như vậy là đồ thị của đúng một ánh xạ tuyến tính $A \colon P \to Q$:
$$ S = \{ \mathbf{p} + A\mathbf{p} : \mathbf{p} \in P \} . $$ {#eq:smf-grassmann-graph}
Thật vậy, phép chiếu $S$ lên $P$ dọc theo $Q$ là đơn ánh, vì hạt nhân của nó là $S \cap Q = \{ \mathbf{0} \}$, nên theo số chiều nó là toàn ánh lên $P$. Ánh xạ $A$ đưa $\mathbf{p}$ tới phần $Q$ của điểm của $S$ nằm trên $\mathbf{p}$. Ngược lại, đồ thị của mỗi ánh xạ tuyến tính $A \colon P \to Q$ nằm trong $U_Q$. Cho $\varphi_{P,Q}(S) = A$, và đồng nhất không gian các ánh xạ tuyến tính từ $P$ vào $Q$ với $\mathbb{R}^{k(n-k)}$ nhờ các cơ sở của $P$ và $Q$.

Trong tọa độ, ta chọn $k$ trong $n$ chỉ số, một tập $I$, và cho $P$ được sinh bởi các vectơ tọa độ $\mathbf{e}_i$ với $i \in I$, còn $Q$ được sinh bởi các vectơ còn lại. Một không gian con $S$ là không gian cột của một ma trận $X$ cỡ $n \times k$ có hạng $k$. Khi đó $S \in U_Q$ khi và chỉ khi ma trận $X_I$ cỡ $k \times k$ gồm các hàng có chỉ số trong $I$ là khả nghịch. Ma trận $X X_I^{-1}$ cũng sinh ra $S$, và các hàng có chỉ số trong $I$ của nó tạo thành ma trận đơn vị. $n - k$ hàng còn lại của nó tạo thành ma trận cỡ $(n - k) \times k$ của $A$.

::: proposition prop:smf-grassmannian-dimension (Đa tạp Grassmann là một đa tạp có số chiều $k(n - k)$) {lean="none: Mathlib không có cấu trúc trơn trên đa tạp Grassmann"}
Các bản đồ $(U_Q, \varphi_{P,Q})$, với mọi phân tích $\mathbb{R}^n = P \oplus Q$ có $\dim P = k$, thỏa các điều kiện của @thm:smf-chart-lemma. Vậy $\mathrm{Gr}(k, \mathbb{R}^n)$ là một đa tạp trơn có số chiều $k(n - k)$. Với $k = 1$, nó là $\mathbb{R}P^{n-1}$, với cùng tôpô và cùng cấu trúc trơn.
:::

::: proof
Điều kiện 1 thỏa: $\varphi_{P,Q}$ là một song ánh từ $U_Q$ lên toàn bộ không gian các ánh xạ tuyến tính $P \to Q$.

Các điều kiện 2 và 3. Cho $S \in U_Q$ là đồ thị của $A$, và cho $\mathbb{R}^n = P' \oplus Q'$ là một phân tích thứ hai, với các phép chiếu $\pi_{P'}$ và $\pi_{Q'}$. Ánh xạ $L_A = \pi_{P'} \circ (\mathrm{id} + A) \colon P \to P'$ đưa $\mathbf{p}$ tới phần $P'$ của điểm $\mathbf{p} + A\mathbf{p}$ của $S$. Hạt nhân của nó là tập các $\mathbf{p}$ với $\mathbf{p} + A\mathbf{p} \in Q'$, nên $S \in U_{Q'}$ khi và chỉ khi $L_A$ khả nghịch, tức là khi $\det L_A \ne 0$ trong các cơ sở. Đây là một điều kiện mở theo $A$, vì $\det L_A$ là một đa thức theo các phần tử của $A$. Trên tập này,
$$ \varphi_{P',Q'} \circ \varphi_{P,Q}^{-1}(A) = \pi_{Q'} \circ (\mathrm{id} + A) \circ L_A^{-1} , $$
vì một điểm của $S$ có phần $P'$ là $\mathbf{p}'$ thì bằng $(\mathrm{id} + A) L_A^{-1} \mathbf{p}'$. Theo quy tắc Cramer, các phần tử của $L_A^{-1}$ là các đa thức theo các phần tử của $A$ chia cho $\det L_A$. Vậy ánh xạ chuyển trơn.

Điều kiện 4 thỏa: riêng $\binom{n}{k}$ bản đồ tọa độ đã phủ, vì mỗi ma trận cỡ $n \times k$ có hạng $k$ có một ma trận con khả nghịch cỡ $k \times k$ gồm các hàng.

Điều kiện 5. Cho $S, S'$ là các không gian con $k$ chiều. Ta chọn từng bước một cơ sở $\mathbf{q}_1, \dots, \mathbf{q}_{n-k}$ của một không gian con $Q$. Trước bước $m$, các tổng $S + \mathrm{span}(\mathbf{q}_1, \dots, \mathbf{q}_{m-1})$ và $S' + \mathrm{span}(\mathbf{q}_1, \dots, \mathbf{q}_{m-1})$ có số chiều $k + m - 1 < n$. Một không gian vectơ thực không phải là hợp của hai không gian con thực sự (@exr:smf-two-subspaces), nên có một $\mathbf{q}_m$ không nằm trong cả hai. Cuối cùng, $Q$ chỉ gặp $S$ và $S'$ tại $\mathbf{0}$. Với một $P$ bất kỳ bù với $Q$, miền bản đồ duy nhất $U_Q$ chứa cả $S$ và $S'$.

Với $k = 1$ và $n + 1$ thay cho $n$, các bản đồ tọa độ với $I = \{ i \}$ là các bản đồ afin @eq:smf-affine-chart: đường thẳng qua $\mathbf{x}$ với $x^i \ne 0$ được sinh bởi $\mathbf{x}/x^i$. Chúng là các phép đồng phôi trong tôpô của @thm:smf-projective. Chứng minh của @thm:smf-chart-lemma cho thấy một tôpô trong đó miền của một họ bản đồ phủ toàn không gian là mở và các bản đồ là phép đồng phôi chính là tôpô của bổ đề. Vậy hai tôpô trùng nhau, và hai cấu trúc trơn cũng vậy.
:::

Ví dụ mới nhỏ nhất là $\mathrm{Gr}(2, \mathbb{R}^4)$, các mặt phẳng qua $0$ trong $\mathbb{R}^4$, một đa tạp có số chiều $2 \cdot 2 = 4$. Các mặt phẳng qua $0$ trong $\mathbb{R}^3$ không cho gì mới: một mặt phẳng được xác định bởi đường pháp tuyến của nó, và $\mathrm{Gr}(2, \mathbb{R}^3)$ lại là $\mathbb{R}P^2$ (@exr:smf-gr-dual). Mỗi đa tạp Grassmann đều compact (@exr:smf-gr-compact).

::: check chk:smf-projective
1. Tìm tọa độ của đường thẳng qua $(2, -4, 2)$ trong mỗi bản đồ afin của $\mathbb{R}P^2$.
2. Những điểm nào của $\mathbb{R}P^2$ không nằm trong bản đồ nào trong hai bản đồ $U_1$ và $U_2$?
3. Tìm ma trận của bản đồ $I = \{ 1, 2 \}$ của $\mathrm{Gr}(2, \mathbb{R}^4)$ tại mặt phẳng sinh bởi $(1, 1, 0, 1)$ và $(0, 1, 1, 0)$.
:::
