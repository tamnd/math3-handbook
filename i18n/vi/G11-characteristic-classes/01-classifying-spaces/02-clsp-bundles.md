---
title: "Phân thớ liên tục"
source: content/G11-characteristic-classes/01-classifying-spaces/02-clsp-bundles.md
source_hash: "9f25cbc3"
translator: agent
reviewed_by: ""
---

G4 có các phân thớ trơn trên các đa tạp. Việc phân loại cần các phân thớ trên những không gian không phải là đa tạp, chẳng hạn các đa tạp Grassmann vô hạn chiều, và trên các tích như $X \times [0, 1]$. Vì vậy ta bắt đầu lại với các phân thớ liên tục trên một không gian bất kỳ. Trường $\mathbb{F}$ là $\mathbb{R}$ hoặc $\mathbb{C}$, và $d = \dim_{\mathbb{R}} \mathbb{F}$ bằng $1$ hoặc $2$.

## Phân thớ trên một không gian

::: definition def:clsp-bundle (Phân thớ vectơ trên một không gian) {lean="none: đây là lớp VectorBundle của Mathlib cùng với Bundle.Trivialization của nó, trên một trường có chuẩn; chương này chỉ phát biểu nó bằng lời"}
Cho $B$ là một không gian tôpô và $k \geq 0$ là một số nguyên. Một *phân thớ vectơ* hạng $k$ trên $B$ là một không gian $E$ cùng với một ánh xạ liên tục $p \colon E \to B$ sao cho:

1. mỗi thớ $E_b = p^{-1}(b)$ là một không gian vectơ trên $\mathbb{F}$ có số chiều $k$;
2. mỗi điểm của $B$ có một lân cận mở $U$ với một phép đồng phôi $\Phi \colon p^{-1}(U) \to U \times \mathbb{F}^k$ biến mỗi thớ $E_b$, $b \in U$, lên $\{ b \} \times \mathbb{F}^k$ bằng một đẳng cấu tuyến tính $\Phi_b$.

Ánh xạ $\Phi$ là một *tầm thường hóa địa phương*. Một *đồng cấu* $u \colon E \to F$ giữa các phân thớ trên $B$ là một ánh xạ liên tục với $p_F \circ u = p_E$ và tuyến tính trên mỗi thớ. Một *đẳng cấu* là một đồng cấu có nghịch đảo cũng là một đồng cấu.
:::

Ta nói phân thớ thực hay phân thớ phức khi trường có vai trò. *Phân thớ tầm thường* là $\varepsilon^k = B \times \mathbb{F}^k$. Một *lát cắt* là một ánh xạ liên tục $s \colon B \to E$ với $p \circ s = \mathrm{id}$, và một *khung* trên $U$ là một họ gồm $k$ lát cắt trên $U$ tạo thành một cơ sở trong mỗi thớ.

Các định nghĩa của G4 vẫn dùng được khi thay từ "trơn" bằng từ "liên tục". Với hai tầm thường hóa địa phương, đẳng thức $\Phi_\alpha \circ \Phi_\beta^{-1}(b, v) = (b, g_{\alpha\beta}(b) v)$ định nghĩa hàm chuyển $g_{\alpha\beta} \colon U_\alpha \cap U_\beta \to \mathrm{GL}_k(\mathbb{F})$, và hàm này liên tục. Phân thớ kéo lùi của $E$ theo một ánh xạ liên tục $f \colon X \to B$ là tập $f^*E$ của @eq:vbd-pullback với tôpô con của $X \times E$. Thu hẹp lên một không gian con $A$ là $E|_A$, tức là phân thớ kéo lùi theo phép bao hàm.

Bốn chứng minh sau đây của G4 đúng nguyên văn, nếu ta bỏ đi các bước làm cho một không gian toàn phần trở thành đa tạp.

1. Định lý đối chu trình của G4 (@thm:vbd-cocycle): các ánh xạ liên tục $g_{\alpha\beta}$ thỏa mãn điều kiện đối chu trình @eq:vbd-cocycle trên một phủ mở của $B$ là các hàm chuyển của một phân thớ.
2. Phân thớ kéo lùi $f^*E$ là một phân thớ với các hàm chuyển $g_{\alpha\beta} \circ f$ (@def:vbd-pullback).
3. Một đồng cấu trên $B$ là đẳng cấu tuyến tính trên mỗi thớ thì là một đẳng cấu (@lem:vbd-fibrewise-iso). Trong một tầm thường hóa địa phương, nghịch đảo là $(b, w) \mapsto (b, A(b)^{-1} w)$, và ma trận nghịch đảo phụ thuộc liên tục vào $A(b)$.
4. Một khung trên $U$ cho đúng một tầm thường hóa địa phương trên $U$ biến khung đó thành cơ sở chính tắc (@thm:vbd-frame-trivial).

Phân thớ kéo lùi còn có hai tính chất nữa, suy ra từ định nghĩa. Ánh xạ $x \mapsto (x, e)$ đồng nhất $(f \circ h)^* E$ với $h^* f^* E$, và $\mathrm{id}^* E$ là $E$. Một đẳng cấu $E \to E'$ cho một đẳng cấu $f^*E \to f^*E'$.

Một *phân thớ con* hạng $l$ là một tập con $F \subseteq E$ sao cho mỗi điểm của $B$ có một tầm thường hóa địa phương $\Phi$ của $E$ trên một tập $U$ với $\Phi(F \cap p^{-1}(U)) = U \times (\mathbb{F}^l \times 0)$. Khi đó $F$ là một phân thớ với các thu hẹp của các ánh xạ này.

Một *định hướng* của một phân thớ thực là một định hướng của mỗi thớ sao cho mỗi điểm có một tầm thường hóa địa phương bảo toàn định hướng của mọi thớ trên miền xác định của nó. Chương 3 nghiên cứu các phân thớ có định hướng. Ở đây ta chỉ cần từ này, và sự kiện rằng các hàm chuyển giữa các tầm thường hóa như vậy có định thức dương.

## Phân thớ mới từ phân thớ cũ

Mỗi phép dựng của đại số tuyến tính cho một phép dựng phân thớ. Một phép dựng có thể dùng nhiều không gian cùng lúc, và nó có thể phản biến theo một số không gian trong đó, như $\operatorname{Hom}(V, W)$ phản biến theo $V$. Ta mô tả phép dựng bằng tác dụng của nó lên các đẳng cấu. Với $\operatorname{Hom}$, một cặp đẳng cấu $A \colon V \to V'$ và $C \colon W \to W'$ tác dụng bằng $h \mapsto C h A^{-1}$.

::: proposition prop:clsp-functors (Các phép dựng trên phân thớ) {lean="none: Mathlib có Bundle.ContinuousLinearMap cho phân thớ các ánh xạ và các instance VectorBundle cho các tích, nhưng không có dạng tổng quát này"}
Cho $\mathbb{F}'$ là $\mathbb{R}$ hoặc $\mathbb{C}$. Giả sử $T$ gán cho các không gian vectơ $V_1, \dots, V_n$ trên $\mathbb{F}$, có số chiều $k_1, \dots, k_n$, một không gian vectơ $T(V_1, \dots, V_n)$ trên $\mathbb{F}'$. Giả sử $T$ cũng gán cho các đẳng cấu $A_i \colon V_i \to W_i$ một đẳng cấu $T(A_1, \dots, A_n)$, với $T(\mathrm{id}, \dots, \mathrm{id}) = \mathrm{id}$ và $T(C_1 A_1, \dots, C_n A_n) = T(C_1, \dots, C_n) \, T(A_1, \dots, A_n)$. Giả sử ma trận của $T(A_1, \dots, A_n)$ trên $T(\mathbb{F}^{k_1}, \dots, \mathbb{F}^{k_n})$ phụ thuộc liên tục vào các ma trận $A_i \in \mathrm{GL}_{k_i}(\mathbb{F})$.

Khi đó với các phân thớ $E_1, \dots, E_n$ trên $B$ có một phân thớ $T(E_1, \dots, E_n)$ với các thớ $T(E_{1,b}, \dots, E_{n,b})$. Với các tầm thường hóa địa phương $\Phi_i$ của các $E_i$ trên cùng một tập $U$, các ánh xạ $T(\Phi_{1,b}, \dots, \Phi_{n,b})$ tạo thành một tầm thường hóa địa phương trên $U$. Các đẳng cấu $E_i \to E_i'$ cho một đẳng cấu $T(E_1, \dots, E_n) \to T(E_1', \dots, E_n')$, và $f^* T(E_1, \dots, E_n) \cong T(f^*E_1, \dots, f^*E_n)$.
:::

::: proof
Lấy một phủ mở $(U_\alpha)$ của $B$ với các tầm thường hóa địa phương $\Phi_{i,\alpha}$ của mọi $E_i$ trên $U_\alpha$, và các hàm chuyển $g^i_{\alpha\beta}$. Đặt $h_{\alpha\beta}(b) = T(g^1_{\alpha\beta}(b), \dots, g^n_{\alpha\beta}(b))$. Ánh xạ này liên tục theo giả thiết, và các quy tắc của $T$ biến điều kiện đối chu trình của các $g^i$ thành điều kiện đối chu trình của $h$. Theo định lý đối chu trình, có một phân thớ $E'$ với các tầm thường hóa địa phương $\Psi_\alpha$ mà các hàm chuyển là các $h_{\alpha\beta}$.

Với $b \in U_\alpha$, đặt $\theta_{\alpha, b} = T(\Phi_{1,\alpha,b}, \dots, \Phi_{n,\alpha,b})^{-1} \circ \Psi_{\alpha, b}$, một đẳng cấu từ $E'_b$ lên $T(E_{1,b}, \dots, E_{n,b})$. Các quy tắc của $T$ cho $\Psi_{\alpha, b} \Psi_{\beta, b}^{-1} = h_{\alpha\beta}(b) = T(\Phi_{\alpha, b}) \, T(\Phi_{\beta, b})^{-1}$, với cách viết tắt $T(\Phi_{\alpha, b})$. Vậy $\theta_{\alpha, b} = \theta_{\beta, b}$. Ta cho hợp của các không gian $T(E_{1,b}, \dots, E_{n,b})$ tôpô làm cho ánh xạ chung $\theta$ này là một phép đồng phôi từ $E'$. Khi đó $\Psi_\alpha \circ \theta^{-1}$ là tầm thường hóa địa phương của phát biểu.

Cho $u_i \colon E_i \to E_i'$ là các đẳng cấu. Trên các thớ, lấy $T(u_{1,b}, \dots, u_{n,b})$. Trong các tầm thường hóa địa phương, ánh xạ này là $(b, x) \mapsto (b, M(b) x)$, trong đó $M(b)$ là $T$ của các ma trận của các $u_{i,b}$. Vậy nó liên tục, và theo @lem:vbd-fibrewise-iso nó là một đẳng cấu. Với phân thớ kéo lùi, các tầm thường hóa của $f^*E_i$ trên $f^{-1}(U_\alpha)$ có các hàm chuyển $g^i_{\alpha\beta} \circ f$. Cả hai phân thớ có các hàm chuyển $h_{\alpha\beta} \circ f$, và ánh xạ đồng nhất trên các thớ là liên tục trong các tầm thường hóa này.
:::

Các phép dựng thông thường thỏa mãn giả thiết, vì ma trận của chúng là các đa thức theo các phần tử của các $A_i$, của các $A_i^{-1}$ và của các liên hợp phức của chúng.

1. Tổng $E \oplus F$, với ma trận $\operatorname{diag}(A, C)$. Đây là tổng Whitney của @def:vbd-whitney-sum.
2. Tích tenxơ $E \otimes F$, với tích Kronecker $A \otimes C$.
3. Phân thớ $\operatorname{Hom}(E, F)$, với $h \mapsto C h A^{-1}$.
4. Lũy thừa ngoài $\Lambda^m E$, với các định thức con cấp $m$ của $A$.
5. Phân thớ đối ngẫu $E^* = \operatorname{Hom}(E, \varepsilon^1)$, với ma trận $(A^{-1})^{\mathsf T}$.
6. Phân thớ liên hợp $\bar E$ của một phân thớ phức. Nó có cùng các thớ, với phép nhân mới $\lambda \cdot v = \bar\lambda v$, và ma trận $\bar A$.
7. Phức hóa $E \otimes \mathbb{C}$ của một phân thớ thực, với $\mathbb{F} = \mathbb{R}$ và $\mathbb{F}' = \mathbb{C}$, và ma trận thực $A$ tác dụng trên $\mathbb{C}^k$.
8. Phân thớ thực nền $E_{\mathbb{R}}$ hạng $2k$ của một phân thớ phức $E$, với ma trận thực cấp $2k$ của $A$.

Một đẳng cấu tự nhiên giữa hai phép dựng cho một đẳng cấu giữa các phân thớ, bằng cùng lập luận như với các $u_i$. Chẳng hạn $\operatorname{Hom}(E, F) \cong E^* \otimes F$ và $(E \oplus F)^* \cong E^* \oplus F^*$.

## Mêtric và phân thớ bù

Một *mêtric* trên $E$ là một hàm liên tục $\langle \cdot, \cdot \rangle$ trên tập các cặp $(v, w) \in E \times E$ với $p(v) = p(w)$, và nó là một tích trong trên mỗi thớ. Trong trường hợp phức, nó tuyến tính theo biến thứ nhất và tuyến tính liên hợp theo biến thứ hai. Trên $\mathbb{F}^k$, tích trong chính tắc là $\langle x, y \rangle = \sum_i x_i \bar y_i$, và ta dùng quy ước này trong cả chương.

::: proposition prop:clsp-metric (Mêtric và phần bù trực giao) {lean="none: Mathlib có PartitionOfUnity và lớp của một phân thớ Riemann, nhưng không có phát biểu này cho VectorBundle"}

1. Mỗi phân thớ trên một không gian Hausdorff paracompact có một mêtric.
2. Cho $E$ có một mêtric. Mỗi điểm có một tầm thường hóa địa phương $\Phi$ là một phép đẳng cự từ mỗi thớ lên $\mathbb{F}^k$. Các hàm chuyển giữa các ánh xạ như vậy lấy giá trị trong $\mathrm{O}(k)$ khi $\mathbb{F} = \mathbb{R}$ và trong $\mathrm{U}(k)$ khi $\mathbb{F} = \mathbb{C}$.
3. Cho $E$ có một mêtric, và cho $F \subseteq E$ là một phân thớ con. Khi đó tập $F^\perp$ gồm các vectơ trực giao với các thớ của $F$ là một phân thớ con, và $(v, w) \mapsto v + w$ là một đẳng cấu $F \oplus F^\perp \to E$.
:::

::: proof
*Phần 1.* Lấy các tầm thường hóa địa phương $\Phi_\alpha$ trên một phủ mở $(U_\alpha)$, và một phân hoạch đơn vị $(\varphi_\alpha)$ phụ thuộc phủ này (@thm:metz-partition). Đặt
$$ \langle v, w \rangle = \sum_\alpha \varphi_\alpha(b) \, \langle \Phi_{\alpha, b} v, \Phi_{\alpha, b} w \rangle , \qquad v, w \in E_b . $$
Ở đây một số hạng với $b \notin U_\alpha$ bằng $0$. Gần mỗi điểm chỉ có hữu hạn số hạng khác $0$, và mỗi số hạng đó liên tục, nên tổng liên tục. Trên mỗi thớ, nó là một tổng các tích trong với các hệ số $\varphi_\alpha(b) \geq 0$ có tổng bằng $1$, nên nó là một tích trong.

*Phần 2.* Lấy một khung $s_1, \dots, s_k$ trên $U$, chẳng hạn $s_i(b) = \Phi^{-1}(b, e_i)$ với một tầm thường hóa địa phương nào đó. Quá trình Gram-Schmidt,
$$ t_1 = \frac{s_1}{\lVert s_1 \rVert} , \qquad t_j = \frac{s_j - \sum_{i < j} \langle s_j, t_i \rangle t_i}{\lVert s_j - \sum_{i < j} \langle s_j, t_i \rangle t_i \rVert} , $$
cho các lát cắt liên tục, vì các chuẩn ở mẫu số không bao giờ bằng $0$. Các $t_j$ tạo thành một khung trực chuẩn. Tầm thường hóa địa phương biến khung này thành cơ sở chính tắc là một phép đẳng cự trên mỗi thớ. Ánh xạ $\Phi_{\alpha, b} \Phi_{\beta, b}^{-1}$ giữa hai tầm thường hóa như vậy là một phép đẳng cự của $\mathbb{F}^k$, nên nó thuộc $\mathrm{O}(k)$ hoặc $\mathrm{U}(k)$.

*Phần 3.* Cho $b_0 \in B$, và lấy một tầm thường hóa địa phương $\Phi$ trên $U \ni b_0$ biến $F$ thành $U \times (\mathbb{F}^l \times 0)$. Các lát cắt $s_i(b) = \Phi^{-1}(b, e_i)$ tạo thành một khung của $E$, và $s_1, \dots, s_l$ tạo thành một khung của $F$. Quá trình Gram-Schmidt cho $t_1, \dots, t_k$. Mỗi $t_j$ với $j \leq l$ là một tổ hợp của $s_1, \dots, s_j$, nên $t_1, \dots, t_l$ là một cơ sở trực chuẩn của mỗi thớ của $F$. Khi đó $t_{l+1}, \dots, t_k$ trực chuẩn và trực giao với $F_b$, nên chúng tạo thành một cơ sở của $F^\perp_b$, không gian có số chiều $k - l$. Tầm thường hóa biến các $t_j$ thành cơ sở chính tắc sẽ mang $F^\perp$ lên $U \times (0 \times \mathbb{F}^{k-l})$. Sau một phép hoán vị các tọa độ, điều này chứng tỏ $F^\perp$ là một phân thớ con. Trong các tầm thường hóa này, ánh xạ $F \oplus F^\perp \to E$ là $(b, x, y) \mapsto (b, (x, y))$, nên nó là một đồng cấu. Nó là đẳng cấu trên mỗi thớ, nên nó là một đẳng cấu.
:::

Phần 2 nói rằng một mêtric thu gọn các hàm chuyển về nhóm trực giao hoặc nhóm unita. Với một phân thớ thực có định hướng, ta còn có thể lấy các khung có định hướng, và khi đó các hàm chuyển lấy giá trị trong $SO(k)$.

::: proposition prop:clsp-complement (Mỗi phân thớ trên một không gian compact có một phân thớ bù) {lean="none: Mathlib có VectorBundle và phân thớ tầm thường Bundle.Trivial, nhưng không có phát biểu này"}
Cho $B$ là một không gian Hausdorff compact, và cho $E$ là một phân thớ hạng $k$ trên $B$. Khi đó có một đồng cấu $\iota \colon E \to \varepsilon^N$, với một $N$ nào đó, đơn ánh trên mỗi thớ. Ảnh $\iota(E)$ của nó là một phân thớ con, và $\iota$ là một đẳng cấu lên ảnh đó. Có một phân thớ $E'$ với $E \oplus E' \cong \varepsilon^N$.
:::

::: proof
Một không gian compact là paracompact, vì một phủ con hữu hạn là một phủ mịn hơn hữu hạn địa phương. Lấy các tầm thường hóa địa phương $\Phi_1, \dots, \Phi_m$ trên các tập mở $U_1, \dots, U_m$ phủ $B$, và một phân hoạch đơn vị $(\varphi_i)$ phụ thuộc phủ này (@thm:metz-partition). Đặt $N = km$, và đặt
$$ \iota(v) = \big( b, \ \varphi_1(b) \, \Phi_{1,b}(v), \ \dots, \ \varphi_m(b) \, \Phi_{m,b}(v) \big) , \qquad v \in E_b , $$
trong đó một số hạng với $b \notin U_i$ bằng $0$. Ánh xạ này liên tục, vì $\varphi_i$ bằng $0$ ở gần mỗi điểm nằm ngoài $U_i$. Nó tuyến tính trên mỗi thớ. Nó đơn ánh trên đó, vì $\varphi_i(b) > 0$ với một $i$ nào đó, và khi đó $\Phi_{i,b}$ là đơn ánh.

Cho $b_0 \in B$, và cho $s_1, \dots, s_k$ là một khung của $E$ trên một lân cận của $b_0$. Các vectơ $\iota(s_1(b_0)), \dots, \iota(s_k(b_0))$ độc lập tuyến tính trong $\mathbb{F}^N$. Thêm các vectơ $w_{k+1}, \dots, w_N$ để có một cơ sở. Gọi $M(b)$ là ma trận với các cột $\iota(s_1(b)), \dots, \iota(s_k(b)), w_{k+1}, \dots, w_N$. Định thức của nó liên tục và khác $0$ tại $b_0$, nên nó khác $0$ trên một lân cận $V$ của $b_0$. Khi đó $(b, x) \mapsto (b, M(b)^{-1} x)$ là một tầm thường hóa địa phương của $\varepsilon^N$ trên $V$, và nó biến $\iota(E)$ lên $V \times (\mathbb{F}^k \times 0)$. Vậy $\iota(E)$ là một phân thớ con. Ánh xạ $\iota \colon E \to \iota(E)$ là một đồng cấu và là một song ánh trên mỗi thớ, nên nó là một đẳng cấu. Theo phần 3 của @prop:clsp-metric, với mêtric chính tắc trên $\varepsilon^N$, ta có thể lấy $E' = \iota(E)^\perp$.
:::

## Đáy tốt

Phép phân loại áp dụng được cho các không gian Hausdorff paracompact. Đối đồng điều, từ Chương 2 trở đi, làm việc tốt nhất với các phức CW. Vì vậy ta cố định một lớp không gian có cả hai tính chất.

::: definition def:clsp-base (Đáy tốt) {lean="none: Mathlib có ParacompactSpace, T2Space và Topology.CWComplex, nhưng không có định nghĩa này"}
Một *đáy tốt* là một không gian Hausdorff paracompact tương đương đồng luân với một phức CW.
:::

Cả @def:cw-complex lẫn @def:metz-paracompact đều không đòi hỏi tính Hausdorff. Vì vậy tính chất này là một phần của định nghĩa. Các Mục 1.2 đến 1.5 chỉ cần các không gian Hausdorff paracompact, nên các định lý của chúng cũng đúng với mỗi không gian mêtric compact. Các Chương 2 đến 5 dùng một cấu trúc CW, và chúng chỉ nói về các đáy tốt. Mệnh đề sau chứng tỏ rằng mỗi phức CW là một đáy tốt.

::: proposition prop:clsp-cw-paracompact (Phức CW là paracompact) {lean="none: Mathlib có ParacompactSpace và PartitionOfUnity, còn các phức CW của nó chưa có định lý này"}
Cho $X$ là một phức CW, và cho $(U_\beta)$ là một phủ mở của $X$.

1. Có các hàm liên tục $\lambda_j \colon X \to [0, 1]$, với $j$ thuộc một tập $J$, cùng với các chỉ số $\beta(j)$, sao cho $\{ \lambda_j > 0 \} \subseteq U_{\beta(j)}$ và $\sum_j \lambda_j = 1$. Mỗi điểm của $X$ có một lân cận chỉ giao $\{ \lambda_j > 0 \}$ với hữu hạn $j$.
2. Các điểm của $X$ là đóng, và $X$ là Hausdorff.
3. Không gian $X$ là paracompact. Vậy mỗi phức CW là một đáy tốt, và mỗi phủ mở của $X$ có một phân hoạch đơn vị phụ thuộc phủ đó.
:::

::: proof
*Kế hoạch.* Ta dựng các hàm trên các khung $n$ chiều $X^n$ bằng quy nạp, và mở rộng chúng qua mỗi ô mới với một hàm cắt ở gần biên của ô. Hàm cắt làm cho tính hữu hạn địa phương đúng trên toàn bộ $X$. Sau đó hai hàm tách hai điểm, và các tập $\{ \lambda_j > 0 \}$ tạo thành phủ mịn hơn.

*Phần 1.* Với một tập $K \subseteq S^n$ và $a \in [0, 1]$, ta viết $[a, 1] K$ cho tập các điểm $r y$ của $D^{n+1}$ với $a \leq r \leq 1$ và $y \in K$. Ta dựng các hàm $\lambda^n_j \colon X^n \to [0, 1]$, $j \in J_n$, có các tính chất sau. Ở đây $P^n_j = \{ \lambda^n_j > 0 \}$.

(a) Bao đóng của $P^n_j$ trong $X^n$ nằm trong $U_{\beta(j)}$.

(b) Ta có $\sum_j \lambda^n_j = 1$ trên $X^n$.

(c) Mỗi điểm của $X^n$ có một lân cận mở trong $X^n$ chỉ giao $P^n_j$ với hữu hạn $j$.

(d) Ta có $J_{n-1} \subseteq J_n$, hàm $\lambda^n_j$ mở rộng $\lambda^{n-1}_j$ với $j \in J_{n-1}$, và $\lambda^n_j = 0$ trên $X^{n-1}$ với các $j$ còn lại.

Với $n = 0$, không gian $X^0$ là rời rạc. Với mỗi điểm $x$, cho $\lambda^0_x$ bằng $1$ tại $x$ và bằng $0$ ở những nơi khác, và chọn $\beta(x)$ với $x \in U_{\beta(x)}$.

Bây giờ cho $\gamma$ là một ô $(n+1)$ chiều với ánh xạ đặc trưng $\Phi_\gamma$. Mặt cầu $S^n$ compact, nên theo (c) chỉ có hữu hạn $j$ với $\lambda^n_j \Phi_\gamma \neq 0$ trên $S^n$. Với các $j$ này, gọi $K_{\gamma, j}$ là bao đóng của $\{ y \in S^n : \lambda^n_j \Phi_\gamma(y) > 0 \}$. Nó compact, và $\Phi_\gamma(K_{\gamma, j})$ nằm trong bao đóng của $P^n_j$, nên nằm trong $U_{\beta(j)}$. Vì $K_{\gamma, j}$ compact, có một $\varepsilon_\gamma \in (0, 1)$ với $\Phi_\gamma([1 - \varepsilon_\gamma, 1] K_{\gamma, j}) \subseteq U_{\beta(j)}$ cho hữu hạn $j$ này. Cho $\rho \colon [0, 1] \to [0, 1]$ là một hàm liên tục, với $\rho = 0$ trên $[0, 1 - \varepsilon_\gamma]$ và $\rho = 1$ trên $[1 - \varepsilon_\gamma/2, 1]$. Các tập $\Phi_\gamma^{-1}(U_\beta)$ phủ đĩa compact, nên @thm:metz-partition, áp dụng với một phủ con hữu hạn, cho một phân hoạch đơn vị hữu hạn $(\mu_{\gamma, i})$ trên $D^{n+1}$ với $\operatorname{supp} \mu_{\gamma, i} \subseteq \Phi_\gamma^{-1}(U_{\beta(\gamma, i)})$. Trên ô đóng, ta đặt
$$ \lambda^{n+1}_j(\Phi_\gamma(r y)) = \rho(r) \, \lambda^n_j(\Phi_\gamma(y)) , \qquad \lambda^{n+1}_{\gamma, i}(\Phi_\gamma(z)) = (1 - \rho(\lvert z \rvert)) \, \mu_{\gamma, i}(z) . $$
Công thức thứ nhất bằng $0$ khi $r \leq 1 - \varepsilon_\gamma$, nên nó cũng được xác định tại $z = 0$. Ở ngoài ô mở $e_\gamma$, hàm mới $\lambda^{n+1}_{\gamma, i}$ bằng $0$. Tại $r = 1$, công thức thứ nhất cho các giá trị cũ, và $\Phi_\gamma$ đơn ánh trên đĩa mở. Vậy các hàm được xác định tốt, và chúng liên tục, vì $X^{n+1}$ có tôpô cuối theo $X^n$ và các ánh xạ $\Phi_\gamma$. Chúng thỏa mãn (d), và trên ô, tổng của chúng là $\rho + (1 - \rho) = 1$.

Để có (a), gọi $C_j$ là hợp của bao đóng của $P^n_j$ trong $X^n$ và các tập $\Phi_\gamma([1 - \varepsilon_\gamma, 1] K_{\gamma, j})$ với mọi $\gamma$. Giao của nó với $X^n$ là bao đóng của $P^n_j$. Nghịch ảnh của nó qua mỗi $\Phi_\delta$ là hợp của $[1 - \varepsilon_\delta, 1] K_{\delta, j}$ và một tập con đóng của $S^n$, vì $\Phi_\gamma$ biến đĩa mở vào $e_\gamma$. Vậy $C_j$ đóng trong $X^{n+1}$. Nó chứa $P^{n+1}_j$ và nằm trong $U_{\beta(j)}$. Tương tự, $\Phi_\gamma(\operatorname{supp} \mu_{\gamma, i} \cap \{ \lvert z \rvert \leq 1 - \varepsilon_\gamma/2 \})$ đóng, chứa $P^{n+1}_{\gamma, i}$ và nằm trong $U_{\beta(\gamma, i)}$.

Để có (c), ô mở $e_\gamma$ mở trong $X^{n+1}$, vì mọi nghịch ảnh của nó đều mở, và nó giao hữu hạn tập $P^{n+1}_j$. Cho $W$ là một tập mở của $X^n$ chỉ giao hữu hạn tập $P^n_j$. Gọi $W^+$ là hợp của $W$ và các tập $\Phi_\gamma(\{ r y : 1 - \varepsilon_\gamma/2 < r < 1, \ \Phi_\gamma(y) \in W \})$. Nghịch ảnh của nó qua $\Phi_\gamma$ mở trong $D^{n+1}$, và $W^+ \cap X^n = W$, nên $W^+$ mở trong $X^{n+1}$. Trên $W^+$ các hàm mới bằng $0$, và nếu một hàm cũ dương tại $\Phi_\gamma(r y)$ thì nó dương tại $\Phi_\gamma(y) \in W$. Vậy $W^+$ giao đúng những tập $P_j$ mà $W$ giao.

Theo (d), các hàm $\lambda^n_j$ xác định các hàm $\lambda_j$ trên $X$. Mỗi hàm như vậy liên tục trên mỗi $X^n$, nên nó liên tục theo điều kiện 3 của @def:cw-complex, và $\sum_j \lambda_j = 1$. Vì $\{ \lambda_j > 0 \} \cap X^n = P^n_j$ với mỗi $n$, ta có $\{ \lambda_j > 0 \} \subseteq U_{\beta(j)}$. Cho $x$ nằm trong một ô mở $n$ chiều $e$, và đặt $W_n = e$. Các tập $W_{m+1} = W_m^+$ là mở, và hợp $W_\infty$ của chúng giao $X^m$ theo $W_m$. Vậy $W_\infty$ là một lân cận mở của $x$ trong $X$ chỉ giao hữu hạn tập $\{ \lambda_j > 0 \}$.

*Phần 2.* Trước hết, mỗi điểm $x$ là đóng trong mỗi $X^n$ chứa nó, bằng quy nạp theo $n$. Trong $X^0$ điều này đúng vì $X^0$ rời rạc. Giả sử nó đúng trong $X^{n-1}$. Nếu $x \in X^{n-1}$, thì nghịch ảnh của nó qua mỗi $\Phi_\gamma$ với $\gamma$ có số chiều $n$ là nghịch ảnh của $\{ x \}$ qua ánh xạ dán trên $S^{n-1}$, và tập này đóng. Nếu $x$ nằm trong một ô mở $n$ chiều, thì nghịch ảnh của nó là một điểm của một đĩa. Trong cả hai trường hợp, $\{ x \}$ đóng trong $X^n$, theo tôpô thương của $X^n$. Vậy $\{ x \} \cap X^n$ đóng với mỗi $n$, và $\{ x \}$ đóng trong $X$.

Cho $x \neq y$. Khi đó $X \setminus \{ x \}$ và $X \setminus \{ y \}$ tạo thành một phủ mở. Lấy các hàm của phần 1, và gọi $f$ là tổng của các $\lambda_j$ với $U_{\beta(j)} = X \setminus \{ y \}$. Hàm này liên tục, vì gần mỗi điểm nó là một tổng hữu hạn. Mỗi số hạng của nó bằng $0$ tại $y$, nên $f(y) = 0$. Các số hạng còn lại bằng $0$ tại $x$, nên $f(x) = 1$. Các tập $\{ f > 1/2 \}$ và $\{ f < 1/2 \}$ là các tập mở rời nhau chứa $x$ và $y$.

*Phần 3.* Các tập $\{ \lambda_j > 0 \}$ là mở, chúng phủ $X$ vì tổng bằng $1$, và mỗi tập nằm trong một $U_\beta$ nào đó. Theo phần 1, chúng tạo thành một họ hữu hạn địa phương. Vậy $X$ là paracompact. Cùng với phần 2, @thm:metz-partition cho các phân hoạch đơn vị.
:::

::: check chk:clsp-bundles

1. Cho $E$ có các hàm chuyển $g_{\alpha\beta}$. Hãy viết các hàm chuyển của $E^*$, của $\Lambda^k E$ với $k$ là hạng của $E$, và của $\operatorname{Hom}(E, E)$.
2. Vì sao ta không chọn một tích trong trên mỗi thớ của $E$ một cách riêng rẽ? Điều gì có thể hỏng?
3. Trong chứng minh của @prop:clsp-cw-paracompact, giả sử các hàm cũ được mở rộng bằng $\lambda_j(\Phi_\gamma(r y)) = \lambda_j(\Phi_\gamma(y))$, không có hàm cắt $\rho$. Hai tính chất nào sẽ không còn đúng?
:::
