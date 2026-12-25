---
title: "Nhóm Weyl"
source: content/G12-lie-groups/08-maximal-tori/03-mtor-weyl-group.md
source_hash: "0ece155e"
translator: agent
reviewed_by: ""
---

Phép liên hợp bởi một phần tử $g$ của $G$ đưa một xuyến $T$ đến xuyến $gTg^{-1}$. Với một số $g$, đây lại là $T$. Các $g$ này tạo thành [[normalizer|chuẩn hóa tử]] $N(T) = \{ g \in G : gTg^{-1} = T \}$. Các phần tử của $T$ nằm trong $N(T)$, và phép liên hợp bởi chúng không làm thay đổi gì trên $T$. Phần còn lại là một nhóm hữu hạn, và nó chứa các phép đối xứng của $T$ mà $G$ nhìn thấy được.

::: definition def:mtor-weyl-group (Nhóm Weyl)
Cho $T$ là một xuyến tối đại của một nhóm Lie compact $G$. **Nhóm Weyl của xuyến tối đại** $T$ là nhóm thương $W = N(T)/T$.
:::

::: lean def:mtor-weyl-group
:::

Cho $w = nT \in W$. Vì $T$ là abel, $ntn^{-1}$ chỉ phụ thuộc vào $w$ và không phụ thuộc vào cách chọn $n$. Vậy $W$ tác động trên $T$ bởi $wt = ntn^{-1}$, trên $\mathfrak{t}$ và $i\mathfrak{t}$ bởi $wH = \operatorname{Ad}(n)H$, và trên các trọng bởi $(w\lambda)(H) = \lambda(w^{-1}H)$. Các tác động này khớp với nhau:
$$ w\exp H = \exp(wH) , \qquad wX_*(T) = X_*(T) , \qquad wX^*(T) = X^*(T) , \qquad e^{w\lambda}(wt) = e^\lambda(t) . $$ {#eq:mtor-weyl-action}

::: proposition prop:mtor-weyl-finite (Nhóm Weyl hữu hạn) {lean="none: chứng minh cần định lý nhóm con đóng, mà thư viện này chưa phát biểu"}
Cho $T$ là một xuyến tối đại của một nhóm Lie compact $G$. Khi đó đại số Lie của $N(T)$ là $\mathfrak{t}$, và $W$ là một nhóm hữu hạn.
:::

::: proof
Theo @cor:gsub-centralizer, nhóm $N(T)$ đóng, và đại số Lie của nó gồm các $X \in \mathfrak{g}$ với $[X, \mathfrak{t}] \subseteq \mathfrak{t}$. Cho $X$ là một phần tử như vậy. Theo @thm:lhaa-averaging, có một tích vô hướng trên $\mathfrak{g}$ mà $\operatorname{Ad}(G)$ giữ nguyên, và nó thỏa mãn @eq:lhaa-invariant. Với $H, H' \in \mathfrak{t}$
$$ \langle [X, H], H' \rangle = -\langle [H, X], H' \rangle = \langle X, [H, H'] \rangle = 0 . $$
Ta có thể lấy $H' = [X, H]$, là phần tử của $\mathfrak{t}$. Vậy $[X, H] = 0$ với mọi $H \in \mathfrak{t}$, và $\mathfrak{t} + \mathbb{R}X$ là một đại số con abel. Theo @prop:mtor-maximal, $\mathfrak{t}$ là abel tối đại, nên $X \in \mathfrak{t}$.

Do đó $T$ là một nhóm con liên thông của $N(T)$ có cùng số chiều, nên $T$ mở trong $N(T)$. Các lớp kề của nó mở, rời nhau, và phủ nhóm compact $N(T)$. Vậy chỉ có hữu hạn lớp kề.
:::

Có một lý do thứ hai. Theo @eq:mtor-weyl-action, mỗi $w$ giữ bất biến dàn $X_*(T)$. Trong một cơ sở của dàn, nó là một ma trận với các phần tử nguyên, và một ma trận như vậy không thể thay đổi từng chút một. Vậy một nhóm liên thông không thể làm di chuyển các phần tử của một xuyến bằng các tự đẳng cấu.

::: example ex:mtor-weyl-unitary (Các hoán vị)
Cho $G = U(n)$ và cho $T$ là xuyến đường chéo. Lấy $t \in T$ có $n$ phần tử khác nhau trên đường chéo. Các đường thẳng $\mathbb{C}\mathbf{e}_j$ là các không gian riêng của $t$. Với $n_0 \in N(T)$, các không gian riêng của $n_0tn_0^{-1}$ là các đường thẳng $n_0\mathbb{C}\mathbf{e}_j$. Ma trận này là ma trận đường chéo với các phần tử khác nhau, nên các không gian riêng của nó là cùng $n$ đường thẳng ấy theo một thứ tự nào đó. Vậy $n_0$ hoán vị các đường thẳng $\mathbb{C}\mathbf{e}_j$. Đảo lại, mỗi ma trận unita như vậy nằm trong $N(T)$. Nó có một phần tử với giá trị tuyệt đối $1$ trong mỗi hàng và trong mỗi cột. Vậy $W$ đẳng cấu với nhóm đối xứng $S_n$. Nó hoán vị các phần tử đường chéo của các phần tử của $T$. Với $SU(n)$, kết quả cũng vậy: nếu một ma trận hoán vị có định thức $-1$, đổi dấu một cột.
:::

::: example ex:mtor-weyl-su2 (Đường tròn trong $SU(2)$ và trong $SO(3)$)
Cho $T$ là nhóm các $d(t) = \operatorname{diag}(e^{it}, e^{-it})$ trong $SU(2)$, và cho
$$ J = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix} , \qquad J\,d(t)\,J^{-1} = d(-t) , \qquad J^2 = -I . $$ {#eq:mtor-j}
Theo lập luận của ví dụ trước, $N(T) = T \cup TJ$. Vậy $W$ có hai phần tử, và phần tử không tầm thường là $t \mapsto t^{-1}$ trên $T$.

Trong $SO(3)$, cho $T$ là nhóm các phép xoay quanh trục $z$. Một phép quay trong $N(T)$ đưa trục của $T$ đến chính trục đó. Nếu nó giữ cố định vectơ $(0, 0, 1)$ thì nó nằm trong $T$. Nếu nó đổi dấu vectơ này thì nó tác động trên mặt phẳng $z = 0$ với định thức $-1$, nên ở đó nó là một phép phản xạ. Khi đó nó là phép xoay góc $180^\circ$ quanh một trục nằm ngang. Vậy $N(T)$ gồm $T$ và thêm một đường tròn (@fig:mtor-normalizer). Nó đẳng cấu với $O(2)$, qua tác động trên mặt phẳng $z = 0$.
:::

::: figure fig:mtor-normalizer {fig=g12-mtor-normalizer width=0.7}
Chuẩn hóa tử của xuyến $T$ gồm các phép xoay quanh trục $z$, trong quả cầu các vectơ quay của $SO(3)$. Một đường tròn là $T$, đường kính thẳng đứng với hai đầu được dán với nhau. Đường tròn kia là tập các phép xoay góc $180^\circ$ quanh các trục nằm ngang. Nó là đường xích đạo, nơi hai điểm đối nhau là cùng một phép quay. Hai đường tròn không gặp nhau. Các chấm là các phép xoay góc $180^\circ$ quanh ba trục tọa độ, và tâm của quả cầu là $e$.
:::

::: pitfall pit:mtor-weyl-subgroup (Nhóm Weyl là một nhóm thương)
Nói chung $W$ không phải là một nhóm con của $G$. Trong $SU(2)$, mỗi phần tử của $TJ$ có bình phương $d(t)Jd(t)J = d(t)d(-t)J^2 = -I$. Vậy không phần tử nào của $N(T)$ ở ngoài $T$ có cấp $2$, và $W$ không có bản sao nào trong $N(T)$. Trong $SO(3)$ và trong $U(n)$ có các bản sao như vậy: các phép xoay góc $180^\circ$ và các ma trận hoán vị. Vậy cụm từ “phần tử $w$ của $G$” là sai. Hãy chọn một $n \in N(T)$ với $w = nT$.
:::

::: check chk:mtor-weyl-group
1. $W$ là gì nếu $G$ là một xuyến?
2. Tìm một xuyến tối đại của $O(2)$ và nhóm Weyl của nó.
3. Hãy nêu một ma trận trong $N(T) \subset SU(3)$ đổi chỗ hai phần tử đường chéo đầu tiên của các phần tử của $T$.
:::
