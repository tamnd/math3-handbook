---
title: Không gian con như tích ngoài và tọa độ Plücker
source: content/A2-advanced-linear-algebra/12-exterior-algebra/05-wedge-plucker.md
source_hash: "d6854838"
translator: agent
reviewed_by: ""
---

Một mặt phẳng qua 0 trong $\mathbb{R}^3$ có nhiều cơ sở, và mỗi cơ sở $u, v$ cho một tích ngoài $u \wedge v$. Các tích ngoài này chỉ khác nhau một thừa số. Vậy mặt phẳng cho một đường thẳng trong $\Lambda^2 \mathbb{R}^3$, và bạn có thể tính toán với đường thẳng đó thay cho mặt phẳng. Mục này làm như vậy cho các không gian con có số chiều bất kỳ.

::: proposition prop:wedge-subspace (Một không gian con cho một tích ngoài sai khác một thừa số) {lean="none: chứng minh cần tích ngoài của k vectơ dưới một phép đổi cơ sở bằng ma trận C, và nó dài"}
Cho $U$ là một không gian con của $V$ với một cơ sở $u_1, \dots, u_k$.

1. Nếu $u_1', \dots, u_k'$ là một cơ sở khác của $U$, với $u_j' = \sum_i c_{ij} u_i$, thì $u_1' \wedge \dots \wedge u_k' = \det C \; u_1 \wedge \dots \wedge u_k$, và $\det C \ne 0$.
2. Nếu $v_1, \dots, v_k$ là các vectơ của $V$ với $v_1 \wedge \dots \wedge v_k = c \; u_1 \wedge \dots \wedge u_k$ cho một số $c \ne 0$ nào đó, thì $v_1, \dots, v_k$ là một cơ sở của $U$.
:::

::: proof
Với phần 1, khai triển $u_1' \wedge \dots \wedge u_k'$ theo tính tuyến tính ở từng vị trí, như trong chứng minh của @prop:wedge-top-forms. Ta được $\det C \; u_1 \wedge \dots \wedge u_k$, và $C$ khả nghịch. Với phần 2, các $v_j$ độc lập theo @thm:wedge-independence, và theo @cor:wedge-span, một vectơ $v$ nằm trong bao tuyến tính của chúng khi và chỉ khi $v \wedge u_1 \wedge \dots \wedge u_k = 0$, tức là khi và chỉ khi $v \in U$.
:::

Khi $\det C = 1$, hai tích ngoài bằng nhau, như với hai cơ sở trong @fig:wedge-same-plane. Các hình bình hành có hình dạng khác nhau, nhưng có cùng mặt phẳng, cùng diện tích và cùng chiều quay.

::: figure fig:wedge-same-plane {fig=a2-wedge-same-plane width=0.55}
Mặt phẳng sinh bởi $u = (1.2, 0, 0.3)$ và $v = (0, 1, 0.5)$ trong $\mathbb{R}^3$. Cơ sở thứ hai là $u' = c\,(u + 0.8 v)$ và $v' = c\,(-0.5 u + 0.7 v)$ với $c = 1/\sqrt{1.1}$, nên ma trận đổi cơ sở có định thức 1. Hình bình hành dựng trên $u$ và $v$, được tô màu, và hình bình hành dựng trên $u'$ và $v'$, vẽ nét đứt, có cùng tích ngoài.
:::

::: definition def:wedge-decomposable (Các $k$-vectơ khả phân và tọa độ Plücker)
Một $k$-vectơ $\omega \in \Lambda^k V$ là một **k-vectơ khả phân** nếu $\omega = v_1 \wedge \dots \wedge v_k$ với các vectơ $v_1, \dots, v_k \in V$ nào đó. Cho $U$ là một không gian con của $F^n$ có số chiều $k$, và cho $A$ là ma trận $n \times k$ có các cột là một cơ sở của $U$. Các số $p_S = \det(A_S)$, ứng với các tập con $k$ phần tử $S$ của $\{1, \dots, n\}$, là các **tọa độ Plücker** của $U$.
:::

::: lean def:wedge-decomposable
:::

Theo @eq:wedge-coords, các tọa độ Plücker là các hệ số của tích ngoài của cơ sở, và theo @prop:wedge-subspace, một cơ sở khác nhân tất cả chúng với cùng một số khác không. Vậy các tọa độ Plücker của $U$ được xác định sai khác một thừa số chung, và chúng không đồng thời bằng 0. Với $k = 1$, chúng là các tọa độ của một vectơ sinh ra đường thẳng $U$.

Tập các đường thẳng qua 0 trong một không gian $W$ là không gian xạ ảnh $\mathbb{P}(W)$. Một vectơ khác không của $W$ cho đường thẳng mà nó sinh ra, và hai vectơ cho cùng một đường thẳng đúng khi chúng tỉ lệ với nhau. Viết $\mathrm{Gr}(k, V)$ cho tập các không gian con $k$ chiều của $V$, tức là Grassmannian. @prop:wedge-subspace nói rằng ánh xạ
$$ \mathrm{Gr}(k, V) \to \mathbb{P}(\Lambda^k V), \qquad U \mapsto \text{đường thẳng qua } u_1 \wedge \dots \wedge u_k , $$
được định nghĩa tốt và là đơn ánh. Ảnh của nó là tập các đường thẳng của các $k$-vectơ khả phân khác không. Với $k = 2$, có một phép thử tính khả phân bằng các phương trình bậc hai.

::: theorem thm:wedge-decomposable (Các hệ thức Plücker) {lean="none: Mathlib không có các hệ thức Plücker"}
Cho $V$ có cơ sở $e_1, \dots, e_n$, và cho $\omega = \sum_{i < j} p_{ij}\, e_i \wedge e_j$ là một 2-vectơ. Khi đó $\omega$ khả phân khi và chỉ khi
$$ p_{ab}\, p_{cd} - p_{ac}\, p_{bd} + p_{ad}\, p_{bc} = 0 \quad \text{với mọi } a < b < c < d . $$
Nếu $1 + 1 \ne 0$ trong $F$, điều này đúng khi và chỉ khi $\omega \wedge \omega = 0$.
:::

::: proof
Nếu $\omega = u \wedge v$ thì $p_{ij} = u_i v_j - u_j v_i$. Khai triển ba tích: mười hai số hạng $\pm u_x v_y u_z v_w$ triệt tiêu theo từng cặp. Ngược lại, giả sử các hệ thức đúng và $\omega \ne 0$. Chọn $a < b$ với $p_{ab} \ne 0$, và nhân $\omega$ với một hằng số để $p_{ab} = 1$. Khi đó các hệ thức cho $\omega = u \wedge v$ với
$$ u = \sum_{j} p_{aj}\, e_j , \qquad v = \sum_{j} p_{bj}\, e_j , $$
trong đó $p_{ji} = -p_{ij}$ và $p_{ii} = 0$. Cuối cùng, hệ số của $e_a \wedge e_b \wedge e_c \wedge e_d$ trong $\omega \wedge \omega$ bằng hai lần vế trái của hệ thức. @exr:wedge-plucker-proof yêu cầu bạn viết các chi tiết.
:::

Vậy các mặt phẳng qua 0 của $F^n$ là các điểm của $\mathbb{P}(\Lambda^2 F^n)$ thỏa mãn một tập các phương trình bậc hai. Với $k > 2$, có các hệ thức bậc hai với nhiều số hạng hơn [@harris1992, Lecture 6].

::: example ex:wedge-klein (Các mặt phẳng trong $F^4$)
Với $n = 4$, chỉ có một tập $\{1, 2, 3, 4\}$ gồm bốn chỉ số, nên chỉ có một hệ thức:
$$ p_{12}\, p_{34} - p_{13}\, p_{24} + p_{14}\, p_{23} = 0 . $$
Các mặt phẳng qua 0 trong $F^4$ là các điểm của không gian xạ ảnh 5 chiều $\mathbb{P}(\Lambda^2 F^4)$ nằm trên mặt bậc hai này, mặt bậc hai Klein. Lấy $u = (1, 0, 1, 2)$ và $v = (0, 1, 3, 1)$. Các định thức con $2 \times 2$ của $[u \; v]$ cho
$$ (p_{12}, p_{13}, p_{14}, p_{23}, p_{24}, p_{34}) = (1, 3, 1, -1, -2, -5) , $$
và $1 \cdot (-5) - 3 \cdot (-2) + 1 \cdot (-1) = 0$. Với $\omega = e_1 \wedge e_2 + e_3 \wedge e_4$, vế trái bằng 1, nên $\omega$ không khả phân, như @pit:wedge-not-every và @pit:wedge-square đã nói.
:::

Số chiều khớp nhau: một mặt phẳng ở vị trí tổng quát trong $F^4$ có một cơ sở $(1, 0, a, b)$, $(0, 1, c, d)$, nên nó phụ thuộc vào bốn số, và một phương trình trên năm tỉ số để lại bốn.

Trong `examples/A2/exterior`, hàm `Plucker` tính các định thức con $k \times k$ của ma trận có các cột đã cho, và `PluckerRelation` tính giá trị của hệ thức với $n = 4$.

::: check chk:wedge-plucker
1. Tìm các tọa độ Plücker của mặt phẳng trong $F^4$ sinh bởi $(1, 1, 0, 0)$ và $(0, 0, 1, 1)$, và kiểm tra hệ thức.
2. Trong $e_1 \wedge e_2 + e_1 \wedge e_3 + e_1 \wedge e_4$ và $e_1 \wedge e_3 + e_2 \wedge e_4$, phần tử nào khả phân? Hãy phân tích nó.
3. Một cơ sở của $U$ được đổi bằng một ma trận có định thức 3. Các tọa độ Plücker của $U$ thay đổi thế nào?
:::
