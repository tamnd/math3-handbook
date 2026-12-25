---
title: "Tích tensor"
source: content/G12-lie-groups/06-representations-su2/05-sutw-clebsch-gordan.md
source_hash: "bb77fb73"
translator: agent
reviewed_by: ""
---

$V_m \otimes V_n$ tách như thế nào? Ta trả lời bằng các ánh xạ tường minh. Tensor $p \otimes q$ là đa thức $p(z)q(w)$ theo bốn biến $z_1, z_2, w_1, w_2$. Vậy $V_m \otimes V_n$ là không gian các đa thức $P(z, w)$ thuần nhất bậc $m$ theo $z$ và bậc $n$ theo $w$, với $(gP)(z, w) = P(g^{-1}z, g^{-1}w)$. Cho
$$ \Omega = \frac{\partial}{\partial z_1}\frac{\partial}{\partial w_2} - \frac{\partial}{\partial z_2}\frac{\partial}{\partial w_1} . $$ {#eq:sutw-omega}

::: lemma lem:sutw-omega (Toán tử giao hoán với nhóm) {lean="none: phát biểu dùng toán tử Omega trên các đa thức theo z và w, mà thư viện này chưa định nghĩa"}
$\Omega(gP) = g(\Omega P)$ với mọi $g \in SL(2, \mathbb{C})$ và mọi đa thức $P(z, w)$.
:::

::: proof
Cho $h = g^{-1}$. Quy tắc dây chuyền cho $\frac{\partial}{\partial z_i}P(hz, hw) = \sum_k h_{ki}\frac{\partial P}{\partial z_k}(hz, hw)$, và tương tự với $w$. Vậy
$$ \Omega(gP)(z, w) = \sum_{k,l} (h_{k1}h_{l2} - h_{k2}h_{l1}) \frac{\partial^2 P}{\partial z_k\,\partial w_l}(hz, hw) . $$
Biểu thức trong ngoặc bằng $0$ khi $k = l$, bằng $\det h$ khi $(k, l) = (1, 2)$ và bằng $-\det h$ khi cặp này là $(2, 1)$. Vì $\det h = 1$, tổng là $(\Omega P)(hz, hw)$.
:::

Với $0 \le r \le \min(m, n)$, ta áp dụng $\Omega$ lên $P$ đúng $r$ lần rồi đặt $w = z$:
$$ T_r \colon V_m \otimes V_n \to V_{m+n-2r} , \qquad (T_rP)(z) = (\Omega^rP)(z, z) . $$ {#eq:sutw-transvectant}
Theo bổ đề, $T_r$ là một ánh xạ giữa các biểu diễn của $SU(2)$. $T_0(p \otimes q) = pq$ là tích, và $T_1(p \otimes q)$ là định thức Jacobi của $p$ và $q$.

::: theorem thm:sutw-clebsch-gordan (Tích tensor) {lean="none: phát biểu dùng các biểu diễn V_m của SU(2), mà thư viện này chưa định nghĩa"}
Ánh xạ $P \mapsto (T_0P, T_1P, \dots, T_kP)$ với $k = \min(m, n)$ là một đẳng cấu giữa các biểu diễn của $SU(2)$
$$ V_m \otimes V_n \cong V_{m+n} \oplus V_{m+n-2} \oplus \dots \oplus V_{|m-n|} . $$ {#eq:sutw-clebsch-gordan}
:::

::: proof
*Không $T_r$ nào bằng $0$.* Với $P = z_1^mw_2^n$, chỉ tích thứ nhất trong @eq:sutw-omega đóng góp. Vậy $T_rP = \frac{m!}{(m-r)!}\frac{n!}{(n-r)!}z_1^{m-r}z_2^{n-r} \ne 0$.

*Ánh xạ là toàn ánh.* Cho $U$ là vế phải của @eq:sutw-clebsch-gordan và $J \subseteq U$ là ảnh. Giả sử $J \ne U$. Với một tích vô hướng bất biến trên $U$, phần bù $J^\perp$ khác $0$, nên nó chứa một không gian con bất khả quy $W$. Các hạng tử của $U$ có các số chiều khác nhau, nên theo @prop:sutw-schur, $W$ là một trong số chúng, chẳng hạn $V_{m+n-2r}$. Theo @lem:sutw-orthogonal, các hạng tử khác trực giao với $W$. Vậy $J$ nằm trong tổng của các hạng tử khác, và $T_r = 0$, điều này sai.

*Các số chiều bằng nhau.* Tổng của $m + n - 2r + 1$ với $r = 0, \dots, k$ là $(k + 1)(m + n + 1 - k) = (m + 1)(n + 1)$. Vậy ánh xạ là song ánh.
:::

A9 có phép tách này cho các môđun của $\mathfrak{sl}_2$ (@thm:sltw-clebsch-gordan), tìm được bằng cách đếm các trọng. Với các đặc trưng, định lý nói rằng $\chi_m\chi_n = \chi_{m+n} + \chi_{m+n-2} + \dots + \chi_{|m-n|}$.

::: example ex:sutw-three-two ($V_3 \otimes V_2$)
$V_3 \otimes V_2 \cong V_5 \oplus V_3 \oplus V_1$, và $4 \cdot 3 = 12 = 6 + 4 + 2$. Các tích $p_i \otimes p_j$ có các trọng $(3 - 2i) + (2 - 2j)$. $12$ chấm của @fig:sutw-product tạo thành ba dây, mỗi phần một dây.
:::

::: figure fig:sutw-product {fig=g12-sutw-product width=0.75}
Các trọng của $V_3 \otimes V_2$. Chấm ở cột $3 - 2i$ và hàng $2 - 2j$ thay cho $p_i \otimes p_j$, và số của nó là tổng. Ba dây có các trọng của $V_5$, $V_3$ và $V_1$. Chúng chỉ cho thấy phép đếm: một vectơ trọng của $V_3$ là một tổ hợp của nhiều tích.
:::

::: example ex:sutw-one-one ($V_1 \otimes V_1$)
Theo $p_0 = z_2$ và $p_1 = -z_1$, các phần của $V_1 \otimes V_1$ có các cơ sở trực chuẩn
$$ V_2 : \; p_0 \otimes p_0 , \;\; \tfrac{1}{\sqrt2}(p_0 \otimes p_1 + p_1 \otimes p_0) , \;\; p_1 \otimes p_1 ; \qquad V_0 : \; \tfrac{1}{\sqrt2}(p_0 \otimes p_1 - p_1 \otimes p_0) . $$
Vậy $V_2 = \operatorname{Sym}^2 V_1$ và $V_0 = \Lambda^2 V_1$. Nói chung, việc đổi chỗ $z$ và $w$ đổi dấu $\Omega$. Vậy trên $V_m \otimes V_m$, phần $V_{2m-2r}$ đối xứng khi $r$ chẵn và thay phiên khi $r$ lẻ (@exr:sutw-squares).
:::

Với $n = m$, phần cuối là $V_0$. Vậy có một dạng song tuyến tính khác không trên $V_m$ mà nhóm bảo toàn, và sai khác một hằng số nhân, nó là $\Omega^m(p(z)q(w))$. Mục 6.8 dùng nó.

::: pitfall pit:sutw-tensor (Không phải tích tensor của các nhóm)
$V_m \otimes V_n$ khả quy dưới $SU(2)$ nếu $m, n \ge 1$. Nhóm $SU(2) \times SU(2)$ cũng tác động lên nó, bởi $(g, h)(v \otimes w) = gv \otimes hw$. Biểu diễn này bất khả quy (@exr:sutw-so4). Định lý nói về các cặp $(g, g)$.
:::

::: check chk:sutw-clebsch-gordan
1. Tách $V_4 \otimes V_2$, và kiểm tra các số chiều.
2. Tính $T_1$ và $T_2$ với $P = z_1^2w_2^2$ trong $V_2 \otimes V_2$.
3. Với các $m$ và $n$ nào thì $V_m \otimes V_n$ chứa $V_0$?
:::
