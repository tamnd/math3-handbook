---
title: "Các thành phần"
source: content/A15-finite-group-theory/07-fitting-subgroups/04-gfit-components.md
source_hash: "07c58ed2"
translator: agent
reviewed_by: ""
---

Nhóm $S_5$ cần nhóm đơn $A_5$, và nhóm $\mathrm{SL}_2(5) \cdot \langle 2I \rangle$ cấp 240 cần $\mathrm{SL}_2(5)$. Nhóm $\mathrm{SL}_2(5)$ không đơn, nhưng nó gần với $A_5$. Bây giờ ta định nghĩa lớp nhóm này, tìm các nhóm thuộc lớp này trong số các nhóm con á chuẩn tắc của $G$, và chứng minh rằng chúng không thể gây nhiễu cho nhau.

## Các nhóm tựa đơn

::: definition def:gfit-quasisimple (Nhóm tựa đơn) {lean="none: không có trong Mathlib"}
Một nhóm hữu hạn $K$ là một **nhóm tựa đơn** (quasisimple group) nếu $K = [K, K]$ và $K/Z(K)$ là một nhóm đơn.
:::

Một nhóm với $K = [K, K]$ được gọi là hoàn hảo (@def:tnsf-perfect). Khi đó thương $K/Z(K)$ cũng hoàn hảo, nên nhóm đơn này không abel. Mỗi nhóm đơn không abel là tựa đơn, với tâm là $1$. Theo @prop:tnsf-a5-cover, nhóm $\mathrm{SL}_2(5)$ hoàn hảo và $\mathrm{SL}_2(5)/\{\pm I\} \cong A_5$. Một phần tử nằm trong tâm của $\mathrm{SL}_2(5)$ có ảnh nằm trong tâm của $A_5$, nên tâm của $\mathrm{SL}_2(5)$ là $\{\pm I\}$, và $\mathrm{SL}_2(5)$ là tựa đơn. Theo cách nói của Mục 4.8, một nhóm tựa đơn là một mở rộng tâm hoàn hảo của một nhóm đơn không abel.

Cả hai điều kiện đều cần. Nhóm cấp 240 trong Mục 7.1 có thương theo tâm của nó là nhóm đơn $A_5$, nhưng nó không hoàn hảo. Nhóm con hoán tử của nó là $\mathrm{SL}_2(5)$. Một nhóm hoàn hảo có thể có một phần giải được lớn, như nhóm gồm mọi ánh xạ $v \mapsto Av + b$ của $\mathbb{F}_5^2$ với $A \in \mathrm{SL}_2(5)$ cho thấy. Tâm của nhóm này là $1$, và nó không đơn.

::: lemma lem:gfit-quasisimple (Các nhóm con và các thương) {lean="none: Mathlib không có các nhóm tựa đơn"}
Cho $K$ là một nhóm tựa đơn.

1. Nếu $U$ là một nhóm con á chuẩn tắc của $K$ và $U \ne K$, thì $U \le Z(K)$.
2. Nếu $N$ là một nhóm con chuẩn tắc của $K$ và $N \ne K$, thì $K/N$ là tựa đơn.
:::

::: proof
*Phần 1.* Nhóm $U$ nằm trong một nhóm con chuẩn tắc thực sự $N$ của $K$, nên chỉ cần chứng minh $N \le Z(K)$. Cho $Z = Z(K)$. Ảnh $NZ/Z$ chuẩn tắc trong nhóm đơn $K/Z$. Nếu nó là $K/Z$, thì $K = NZ$ và $K = [K, K] = [NZ, NZ] = [N, N] \le N$, điều này sai. Vậy $NZ = Z$.

*Phần 2.* Theo phần 1, ta có $N \le Z$. Thương $K/N$ hoàn hảo và khác $1$, nên nó không abel. Nghịch ảnh của $Z(K/N)$ là một nhóm con chuẩn tắc thực sự của $K$, nên nó nằm trong $Z$ theo phần 1. Nó cũng chứa $Z$. Vậy $Z(K/N) = Z/N$, và thương của $K/N$ theo tâm này là $K/Z$, một nhóm đơn.
:::

## Các thành phần và tầng

::: definition def:gfit-component (Thành phần) {lean="none: không có trong Mathlib"}
Cho $G$ là một nhóm hữu hạn. Một nhóm con tựa đơn á chuẩn tắc của $G$ là một **thành phần của nhóm** $G$, nói ngắn gọn là một *thành phần* của $G$.
:::

Hai nhân tử của $A_5 \times A_5$ là các thành phần. Trong $A_5 \wr \mathbb{Z}/2$, chúng vẫn là các thành phần, nhưng chúng không chuẩn tắc, vì phần tử cấp 2 đổi chỗ chúng. Nói chung, một tự đẳng cấu của $G$ biến các thành phần thành các thành phần. Vậy $G$ hoán vị các thành phần của nó bằng phép liên hợp. Một nhóm giải được không có thành phần nào, vì một nhóm hoàn hảo khác $1$ không giải được.

Một nhóm con chuẩn tắc tối tiểu không abel $N$ của $G$ cũng cho các thành phần. Theo @thm:prim-minimal-normal, nó là một tích $T_1 \times \dots \times T_k$ các nhóm đơn. Mỗi $T_i$ chuẩn tắc trong $N$, nên nó á chuẩn tắc trong $G$ và là một thành phần. Bổ đề tiếp theo tìm các thành phần khi các nhóm đơn chỉ xuất hiện sau khi lấy thương theo một nhóm con nằm trong tâm. Ta cần nó hai lần trong Mục 7.5.

::: lemma lem:gfit-lift (Các thành phần nằm trên một nhóm con của tâm) {lean="none: Mathlib không có các nhóm tựa đơn"}
Cho $D$ là một nhóm con á chuẩn tắc của một nhóm hữu hạn $G$, và cho $Z \le Z(D)$. Cho $L/Z$ là một nhóm con chuẩn tắc của $D/Z$ và là một nhóm đơn không abel. Khi đó $[L, L]$ là một thành phần của $G$, và $L = [L, L]Z$.
:::

::: proof
Cho $K = [L, L]$. Ảnh của $K$ trong $L/Z$ là nhóm con hoán tử của $L/Z$, và đó là cả $L/Z$. Vậy $L = KZ$. Vì $Z$ nằm trong tâm của $L$, ta được $K = [KZ, KZ] = [K, K]$, và $K$ hoàn hảo.

Nhóm $K/(K \cap Z)$ đẳng cấu với $L/Z$, nên nó đơn và không abel. Tâm của nó là $1$. Ảnh của $Z(K)$ nằm trong tâm này, nên $Z(K) \le K \cap Z$. Theo chiều ngược lại, $K \cap Z$ nằm trong tâm của $K$. Vậy $K/Z(K)$ là đơn, và $K$ là tựa đơn.

Nhóm $K$ đặc trưng trong $L$, và $L$ chuẩn tắc trong $D$. Vậy $K$ chuẩn tắc trong $D$, và $K$ á chuẩn tắc trong $G$.
:::

Sự kiện chính về các thành phần nói rằng một thành phần hoặc nằm trong một nhóm con á chuẩn tắc, hoặc giao hoán với nhóm con ấy. Không có khả năng nào ở giữa.

::: theorem thm:gfit-layer (Các thành phần và tầng) {lean="none: Mathlib không có các thành phần của nhóm"}
Cho $G$ là một nhóm hữu hạn.

1. Cho $K$ là một thành phần và $U$ là một nhóm con á chuẩn tắc của $G$. Khi đó $K \le U$ hoặc $[K, U] = 1$.
2. Hai thành phần khác nhau của $G$ giao hoán với nhau.
3. Cho $K_1, \dots, K_n$ là tất cả các thành phần của $G$ và $E = \langle K_1, \dots, K_n \rangle$. Khi đó $E = K_1K_2 \cdots K_n$ là một nhóm con chuẩn tắc hoàn hảo của $G$, và $Z(E) = Z(K_1) \cdots Z(K_n)$. Thương $E/Z(E)$ là tích trực tiếp của các nhóm đơn không abel $K_iZ(E)/Z(E) \cong K_i/Z(K_i)$.
:::

Phần 1 là một phép quy nạp theo $|G|$, với các nhóm con chuẩn tắc thực sự $N$ và $M$ lần lượt chứa $K$ và $U$. Trong trường hợp cuối, bổ đề ba nhóm con giúp ta, vì $K$ hoàn hảo.

::: proof
*Phần 1.* Ta quy nạp theo $|G|$ và giả sử $K \not\le U$. Khi đó $U \ne G$.

Nếu $K = G$, thì $U$ là một nhóm con á chuẩn tắc thực sự của nhóm tựa đơn $K$. Vậy $U \le Z(K)$ theo @lem:gfit-quasisimple, và $[K, U] = 1$.

Cho $K \ne G$. Khi đó $K$ nằm trong một nhóm con chuẩn tắc thực sự $N$ của $G$, và $U$ nằm trong một nhóm con chuẩn tắc thực sự $M$ của $G$. Nhóm $K$ là một thành phần của $N$, và $U$ á chuẩn tắc trong $M$. Nếu $K \le M$, thì $K$ là một thành phần của $M$. Giả thiết quy nạp cho $M$ cho ta $[K, U] = 1$.

Giả sử $K \not\le M$. Nhóm $N \cap M$ chuẩn tắc trong $N$ và không chứa $K$. Giả thiết quy nạp cho $N$ cho ta $[K, N \cap M] = 1$. Cả $N$ và $M$ chuẩn tắc trong $G$, nên $[M, K] \le M \cap N$. Vậy
$$
[[M, K], K] = 1 \quad \text{và} \quad [[K, M], K] = 1 ,
$$ {#eq:gfit-three}
vì $[K, M] = [M, K]$. Theo @lem:pgrp-three-subgroups, ta cũng có $[[K, K], M] = 1$. Vì $K$ hoàn hảo, $[K, M] = 1$. Vì $U \le M$, ta được $[K, U] = 1$.

*Phần 2.* Cho $K \ne L$ là các thành phần. Nếu $K \le L$, thì $K$ là một nhóm con á chuẩn tắc thực sự của $L$. Theo @lem:gfit-quasisimple, nó nằm trong $Z(L)$ và là abel. Điều này sai với một nhóm tựa đơn. Vậy $K \not\le L$, và $[K, L] = 1$ theo phần 1.

*Phần 3.* Các nhân tử $K_i$ giao hoán với nhau, nên tích của chúng theo thứ tự nào cũng là nhóm $E$. Nó hoàn hảo, vì $[E, E]$ chứa mỗi $[K_i, K_i] = K_i$. Nó chuẩn tắc, vì $G$ hoán vị các thành phần. Nếu không có thành phần nào, thì $E = 1$, và phần 3 là hiển nhiên.

Cho $Z = Z(K_1) \cdots Z(K_n)$. Một phần tử của $Z(K_i)$ giao hoán với $K_i$ và với mọi $K_j$ khác, nên $Z \le Z(E)$. Một phần tử của $K_i \cap Z$ nằm trong tâm của $K_i$, nên $K_i \cap Z = Z(K_i)$. Vậy ảnh $\bar{K}_i$ của $K_i$ trong $E/Z$ đẳng cấu với $K_i/Z(K_i)$, một nhóm đơn không abel. Nhóm $\bar{K}_i$ giao hoán với tích của các ảnh còn lại. Do đó giao của $\bar{K}_i$ với tích này nằm trong tâm của $\bar{K}_i$, và nó là $1$. Theo @thm:sdp-internal-direct, $E/Z$ là tích trực tiếp của các $\bar{K}_i$. Tâm của $E/Z$ là tích của các tâm của các $\bar{K}_i$, và đó là $1$. Vậy $Z(E) \le Z$, và $Z(E) = Z$.
:::

Phần 1 sai với các nhóm con á chuẩn tắc không hoàn hảo. Trong $D_4$, nhóm con $\langle s \rangle$ không nằm trong $\langle r \rangle$, và nó cũng không giao hoán với $\langle r \rangle$.

Nhóm con $E$ của phần 3 được gọi là **tầng của nhóm** $G$, và ta viết $E(G)$.

::: example ex:gfit-two-sl25 (Hai thành phần có chung một tâm)
Cho $G$ là nhóm gồm mọi ánh xạ $X \mapsto AXB^{-1}$ từ tập $\mathrm{SL}_2(5)$ đến chính nó, với $A, B \in \mathrm{SL}_2(5)$. Cặp $(A, B)$ chỉ cho phép đồng nhất nếu $AB^{-1} = I$ (lấy $X = I$) và $A$ giao hoán với mọi $X$. Vậy hạt nhân của $\mathrm{SL}_2(5) \times \mathrm{SL}_2(5) \to G$ gồm $(I, I)$ và $(-I, -I)$. Do đó $|G| = 120^2/2 = 7200$.

Các phép nhân trái tạo thành một nhóm con chuẩn tắc $K_1 \cong \mathrm{SL}_2(5)$, và các phép nhân phải tạo thành một nhóm con chuẩn tắc $K_2 \cong \mathrm{SL}_2(5)$. Chúng là các thành phần, và $G = K_1K_2 = E(G)$. Ánh xạ $X \mapsto -X$ nằm trong cả hai, nên $K_1 \cap K_2$ có cấp 2. Đó là tâm của $G$, và $G/Z(G) \cong A_5 \times A_5$. Vậy tầng không phải lúc nào cũng là tích trực tiếp của các thành phần, xem @fig:gfit-components.
:::

::: figure fig:gfit-components {fig=a15-gfit-components width=0.8}
Nhóm cấp 7200 với hai thành phần $K_1$ và $K_2$, cả hai đẳng cấu với $\mathrm{SL}_2(5)$. Chúng có chung tâm $Z$ cấp 2. Modulo $Z$, chúng trở thành hai nhân tử trực tiếp của $A_5 \times A_5$.
:::

Nhóm con $F(G)$ chuẩn tắc, và một thành phần thì không lũy linh. Vậy phần 1 của định lý với $U = F(G)$ cho
$$
[E(G), F(G)] = 1 .
$$ {#eq:gfit-ef}

::: check chk:gfit-components
1. $S_5 \times S_5$ có bao nhiêu thành phần, và tầng của nó có cấp bao nhiêu?
2. $\mathrm{SL}_2(3)$ có phải là tựa đơn không? Nêu điều kiện quyết định câu trả lời.
3. Cho $K$ là một thành phần của $G$ và cho $N$ là một nhóm con chuẩn tắc giải được. Vì sao $K$ giao hoán với $N$?
:::
