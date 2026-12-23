---
title: "Phân tích Cartan"
source: content/G12-lie-groups/11-noncompact-groups/03-ncss-cartan.md
source_hash: "d57c0631"
translator: agent
reviewed_by: ""
---

Ta cố định một phép đối hợp Cartan $\theta$ với các không gian $\mathfrak{k}$ và $\mathfrak{p}$ của nó. Cho $K$ là nhóm con Lie liên thông của $G$ có đại số Lie $\mathfrak{k}$ (@thm:lcor-subgroup).

::: theorem thm:ncss-cartan (Phân tích Cartan của một nhóm) {lean="none: chứng minh cần ánh xạ mũ của một nhóm Lie, mà Mathlib không có"}
Cho $G$ là một nhóm Lie liên thông có đại số Lie $\mathfrak{g} \ne 0$ nửa đơn.

1. $K$ đóng, nó chứa tâm $Z(G)$, và ánh xạ $K \times \mathfrak{p} \to G$, $(k, X) \mapsto k\exp X$, là một vi phôi.
2. Có đúng một tự đẳng cấu $\Theta$ của $G$ có vi phân $\theta$. Nó thỏa mãn $\Theta(k\exp X) = k\exp(-X)$, và $K = \{g : \Theta(g) = g\}$.
3. $K$ compact đúng khi $Z(G)$ hữu hạn.
:::

Công thức $g = k\exp X$, và cả cách tách $\mathfrak{g} = \mathfrak{k} \oplus \mathfrak{p}$, được gọi là **phân tích Cartan**. Với $SL(n, \mathbb{R})$ nó là phân tích cực.

*Kế hoạch:* nhóm $\operatorname{Ad}(G)$ gồm các ma trận, và với các ma trận thì ta có @thm:gsub-polar. Tâm là hạt nhân của $\operatorname{Ad}$, nên ta có thể nâng kết quả lên.

::: proof
*Nhóm phụ hợp.* Lấy một cơ sở của $\mathfrak{g}$ trực chuẩn đối với $\kappa_\theta$. Khi đó $\operatorname{Aut}(\mathfrak{g})$ là nhóm các ma trận thực khả nghịch thỏa mãn các phương trình đa thức $\varphi[X, Y] = [\varphi X, \varphi Y]$ với các vectơ của cơ sở. Với $\varphi \in \operatorname{Aut}(\mathfrak{g})$ ta có $\kappa_\theta(\varphi X, Y) = -\kappa(X, \varphi^{-1}\theta Y) = \kappa_\theta(X, \theta\varphi^{-1}\theta Y)$, nên chuyển vị $\varphi^T = \theta\varphi^{-1}\theta$ nằm trong $\operatorname{Aut}(\mathfrak{g})$. Đại số Lie của $\operatorname{Aut}(\mathfrak{g})$ gồm các phép suy dẫn, nên nó là $\operatorname{ad}\mathfrak{g}$ (@thm:kill-derivations-inner). Theo @lem:ncss-brackets, các phần tử đối xứng của nó là $\operatorname{ad}\mathfrak{p}$ và các phần tử phản đối xứng của nó là $\operatorname{ad}\mathfrak{k}$. Bây giờ @thm:gsub-polar cho một vi phôi $\widehat K \times \operatorname{ad}\mathfrak{p} \to \operatorname{Aut}(\mathfrak{g})$, $(k, x) \mapsto ke^x$, trong đó $\widehat K$ là nhóm compact gồm các tự đẳng cấu trực giao.

Nhóm liên thông $\operatorname{Ad}(G)$ có đại số Lie $\operatorname{ad}\mathfrak{g}$, nên nó là thành phần đơn vị của $\operatorname{Aut}(\mathfrak{g})$. Cho $K_1$ là thành phần đơn vị của $\widehat K$. Khi đó $K_1$ compact và liên thông, đại số Lie của nó là $\operatorname{ad}\mathfrak{k}$, và $K_1 \times \operatorname{ad}\mathfrak{p} \to \operatorname{Ad}(G)$ là một vi phôi. Hơn nữa $K_1 = \operatorname{Ad}(G) \cap \widehat K$.

*Phần 1.* Cho $K' = \operatorname{Ad}^{-1}(K_1)$. Nó là một nhóm con đóng chứa $\ker\operatorname{Ad} = Z(G)$, và đại số Lie của nó là $\mathfrak{k}$. Cho $g \in G$ và $\operatorname{Ad}(g) = k_1e^{\operatorname{ad} X}$ với $X \in \mathfrak{p}$. Khi đó $k = g\exp(-X)$ có $\operatorname{Ad}(k) = k_1$, nên $k \in K'$ và $g = k\exp X$. Nếu $g = k'\exp X'$ là một công thức khác như vậy thì $\operatorname{Ad}(k')e^{\operatorname{ad} X'} = k_1e^{\operatorname{ad} X}$. Vậy $X' = X$ và $k' = k$. Ở đây $X$ là một hàm trơn của $\operatorname{Ad}(g)$, và $k = g\exp(-X)$ cũng trơn. Do đó $K' \times \mathfrak{p} \to G$ là một vi phôi. Vì $G$ liên thông, $K'$ liên thông, nên $K' = K$.

*Phần 2.* Hai tự đẳng cấu như vậy trùng nhau trên $\exp\mathfrak{g}$, và tập này sinh ra $G$. Để chứng minh sự tồn tại, cho $p \colon \widetilde G \to G$ là nhóm phủ phổ dụng, $D = \ker p$ và $\widetilde K$ là nhóm $K$ của $\widetilde G$. Theo @thm:lcor-integrate, $\theta$ là vi phân của một tự đẳng cấu $\widetilde\Theta$ của $\widetilde G$. Trên $\widetilde K$, nhóm được sinh bởi $\exp\mathfrak{k}$, $\widetilde\Theta$ là ánh xạ đồng nhất. Theo @thm:lcor-universal-cover-group và phần 1, $D \subseteq Z(\widetilde G) \subseteq \widetilde K$. Vậy $\widetilde\Theta$ là ánh xạ đồng nhất trên $D$, và nó xác định một tự đẳng cấu $\Theta$ của $G = \widetilde G/D$. Nó thỏa mãn $\Theta(k\exp X) = k\exp(-X)$, và phần tử này bằng $k\exp X$ chỉ khi $X = 0$.

*Phần 3.* Ánh xạ $\operatorname{Ad} \colon K \to K_1$ là toàn ánh với hạt nhân rời rạc $Z(G)$, nên nó là một ánh xạ phủ (@lem:lcor-covering-hom). Nếu $Z(G)$ hữu hạn thì $K$ là một phủ hữu hạn tờ của một không gian compact, nên nó compact. Nếu $K$ compact thì tập con đóng rời rạc $Z(G)$ của nó hữu hạn.
:::

Vậy $G$ vi phôi với $K \times \mathbb{R}^{\dim\mathfrak{p}}$, và toàn bộ tôpô của $G$ nằm trong $K$.

::: example ex:ncss-groups (Các trường hợp thử)
1. Với $SL(2, \mathbb{R})$ ta có $K = SO(2)$ và $\dim\mathfrak{p} = 2$, nên nhóm là một hình xuyến đặc mở.
2. Trong $\widetilde{SL}(2, \mathbb{R})$, nhóm $K$ là phủ phổ dụng $\mathbb{R}$ của $SO(2)$. Tâm nằm trong $K$ và là cyclic vô hạn (@exr:lcor-center-sl2). Theo phần 3, điều này phù hợp với việc $K$ không compact. Nhóm này vi phôi với $\mathbb{R}^3$.
3. Nếu $\mathfrak{g}$ compact thì $\mathfrak{p} = 0$ và $K = G$.
4. Với $SL(n, \mathbb{C})$ ta có $K = SU(n)$, nên $SL(n, \mathbb{C})$ đơn liên, giống như $SU(n)$.
:::

## Các nhóm con compact {#sec:ncss-compact-subgroups}

Một nhóm ma trận compact $C$ bảo toàn trung bình của một tích vô hướng. Điều này đưa $C$ vào nhóm trực giao bằng một phép liên hợp, nhưng ma trận của phép liên hợp này không nhất thiết nằm trong $G$. Ta cần một trung bình ở lại bên trong nhóm.

::: theorem thm:ncss-maximal-compact (Các nhóm con compact) {lean="none: chứng minh cần phân tích Cartan của một nhóm, mà thư viện này chưa phát biểu"}
Cho $C$ là một nhóm con compact của $G$. Có một $g \in G$ với $g^{-1}Cg \subseteq K$. Nếu $Z(G)$ hữu hạn thì các nhóm con compact tối đại của $G$ đúng là các nhóm $gKg^{-1}$.
:::

*Kế hoạch:* các điểm của $P = \{AA^T : A \in \operatorname{Ad}(G)\}$ tương ứng với các liên hợp của $K$. Ta tìm một hàm trên $P$ mà $C$ bảo toàn và có đúng một điểm cực tiểu. Khi đó $C$ cố định điểm này.

::: proof
*Tập $P$.* Ta dùng các ma trận trong cơ sở của chứng minh trước. Cho $G_1 = \operatorname{Ad}(G)$. Ánh xạ $A \mapsto A^T = \theta A^{-1}\theta$ giữ thành phần đơn vị $G_1$. Mỗi $A \in G_1$ là $e^{\operatorname{ad} Y}k$ với $k \in K_1$ và $Y \in \mathfrak{p}$, vì $ke^{\operatorname{ad} X} = e^{\operatorname{ad} kX}k$. Vậy $AA^T = e^{2\operatorname{ad} Y}$, và $P = \{e^{\operatorname{ad} Y} : Y \in \mathfrak{p}\}$. Tập $P$ đóng trong không gian các ma trận xác định dương. Thật vậy, lôgarit liên tục trên đó, và $\operatorname{ad}\mathfrak{p}$ là một không gian con tuyến tính đóng. Nhóm $G_1$ tác động trên $P$ bởi $p \mapsto BpB^T$, và tác động này bắc cầu. Vì $\theta Y = -Y$ với $Y \in \mathfrak{p}$, ta có $\theta p\theta = p^{-1}$ với $p \in P$.

*Hàm.* Cho $C_1 = \operatorname{Ad}(C)$, một nhóm con compact của $G_1$, với độ đo Haar $\mu$ có tổng khối lượng $1$. Ma trận $S = \int_{C_1} cc^T \, d\mu(c)$ đối xứng và xác định dương, và $bSb^T = S$ với $b \in C_1$, do tính bất biến của $\mu$. Cho $f(p) = \operatorname{tr}(Sp^{-1})$ với $p \in P$. Với $c \in C_1$ ta được $f(cpc^T) = \operatorname{tr}(c^{-1}S(c^{-1})^Tp^{-1}) = f(p)$.

*Có một điểm cực tiểu.* Cho $s > 0$ là trị riêng nhỏ nhất của $S$. Khi đó $f(p) \ge s\operatorname{tr}(p^{-1})$. Nếu $f(p) \le r$ thì các trị riêng của $p^{-1}$ không lớn hơn $r/s$. Vì $\theta p\theta = p^{-1}$, ma trận $p$ có cùng các trị riêng. Vậy các trị riêng của $p$ nằm trong $[s/r, r/s]$. Tập $\{f \le r\}$ đóng và bị chặn, và nó cách xa các ma trận suy biến. Vậy nó compact, và $f$ có một điểm cực tiểu.

*Chỉ có một điểm như vậy.* Cho $p = AA^T$ và $q \ne p$ là các điểm của $P$. Điểm $A^{-1}q(A^{-1})^T$ của $P$ là $e^{\operatorname{ad} Y}$ với $Y \in \mathfrak{p}$ và $Y \ne 0$. Đường cong $p_t = Ae^{t\operatorname{ad} Y}A^T$ nằm trong $P$ và đi từ $p$ đến $q$. Cho $S' = A^{-1}S(A^{-1})^T$, ma trận này xác định dương. Lấy một cơ sở trực chuẩn gồm các vectơ riêng của ánh xạ đối xứng $\operatorname{ad} Y$, với các trị riêng $y_j$. Khi đó
$$ f(p_t) = \operatorname{tr}(S'e^{-t\operatorname{ad} Y}) = \sum_j S'_{jj}e^{-ty_j} , \qquad S'_{jj} > 0 . $$ {#eq:ncss-convex}
Đạo hàm cấp hai $\sum_j S'_{jj}y_j^2e^{-ty_j}$ dương, vì $\operatorname{ad} Y \ne 0$. Vậy $t \mapsto f(p_t)$ lồi chặt, và $f(p_{1/2}) < \max(f(p), f(q))$. Do đó $p$ và $q$ không thể cùng là các điểm cực tiểu.

*Điểm bất động.* Cho $p_0 = AA^T$ là điểm cực tiểu, với $A = \operatorname{Ad}(g)$. Với $c \in C_1$, điểm $cp_0c^T$ cũng là một điểm cực tiểu, nên nó là $p_0$. Điều này nói rằng $A^{-1}cA$ trực giao, nên nó nằm trong $G_1 \cap \widehat K = K_1$. Do đó $\operatorname{Ad}(g^{-1}Cg) \subseteq K_1$, và $g^{-1}Cg \subseteq \operatorname{Ad}^{-1}(K_1) = K$.

*Các nhóm con tối đại.* Cho $Z(G)$ hữu hạn, nên $K$ compact. Nếu $C \supseteq K$ compact thì $K \subseteq C \subseteq gKg^{-1}$ với một $g$ nào đó. Các nhóm liên thông $K$ và $gKg^{-1}$ có cùng số chiều, nên chúng bằng nhau, và $C = K$. Vậy $K$ và các liên hợp của nó là tối đại. Ngược lại, một nhóm con compact tối đại $C$ nằm trong một $gKg^{-1}$ nào đó, nhóm này compact, nên $C$ bằng nó.
:::

Với một nhóm hữu hạn, @fig:ncss-convex cho thấy hàm này (@exr:ncss-order-three). Trong $\widetilde{SL}(2, \mathbb{R})$, định lý nói rằng một nhóm con compact liên hợp với một nhóm con compact của $\mathbb{R}$. Vậy nó tầm thường.

::: figure fig:ncss-convex {fig=g12-ncss-convex width=0.66}
Hàm $p \mapsto \operatorname{tr}(Sp^{-1})$ trên các ma trận dương có định thức $1$ ứng với một nhóm cấp $3$ trong $SL(2, \mathbb{R})$, vẽ trên một đĩa. Các chấm là các ma trận $cc^T$. Các đường cong là các tập mức, và dấu chữ thập đánh dấu điểm cực tiểu.
:::

::: remark rem:ncss-stay-in-p (Vì sao hàm này được xét trên $P$)
Trên không gian mọi ma trận $m \times m$ xác định dương có định thức $1$, hàm $\operatorname{tr}(Sp^{-1})$ có điểm cực tiểu $S/(\det S)^{1/m}$. Ma trận này có thể nằm ngoài $P$, và khi đó nó không cho ta biết gì về $G$.
:::

::: check chk:ncss-cartan
1. Viết $\begin{pmatrix} 0 & -2 \\ \frac12 & 0 \end{pmatrix}$ thành $k\exp X$.
2. Những nhóm nửa đơn liên thông nào có $K = G$?
3. Vì sao một nhóm con hữu hạn của $SL(2, \mathbb{R})$ phải là cyclic?
:::
