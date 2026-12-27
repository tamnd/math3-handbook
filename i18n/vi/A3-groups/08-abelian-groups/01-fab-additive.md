---
title: Nhóm abel viết theo lối cộng
source: content/A3-groups/08-abelian-groups/01-fab-additive.md
source_hash: "3acb305c"
translator: agent
reviewed_by: ""
---

Trong chương này mọi nhóm đều abel, và ta viết chúng theo lối cộng. Phép toán là $g + h$, phần tử đơn vị là $0$, và nghịch đảo của $g$ là $-g$. Với một số nguyên $n$, phần tử $ng$ là tổng của $n$ bản sao của $g$ khi $n > 0$, là $0$ khi $n = 0$, và là $(-n)(-g)$ khi $n < 0$. Đây là lũy thừa $g^n$ của Chương 1 trong ký hiệu mới. Các quy tắc quen thuộc vẫn đúng:
$$ (m + n) g = mg + ng, \qquad m(ng) = (mn) g, \qquad n(g + h) = ng + nh . $$
Quy tắc cuối dùng việc nhóm là abel.

## Tổ hợp nguyên

Nhóm $\mathbb{Z}^2$ là tập các cặp số nguyên $(x, y)$, cộng theo từng tọa độ. Mọi cặp là một tổ hợp nguyên của $e_1 = (1, 0)$ và $e_2 = (0, 1)$, vì $(x, y) = x e_1 + y e_2$. Nhóm $\mathbb{Z}/2 \times \mathbb{Z}/3$ cũng được sinh bởi hai phần tử, $(1, 0)$ và $(0, 1)$. Trong cả hai nhóm, mọi phần tử là một tổ hợp của một vài phần tử cố định với hệ số nguyên. Trong một nhóm abel, nhóm con sinh bởi $g_1, \dots, g_n$ (@def:cos-generated) là tập các tổ hợp này:
$$ \langle g_1, \dots, g_n \rangle = \{ a_1 g_1 + \dots + a_n g_n : a_1, \dots, a_n \in \mathbb{Z} \} . $$
Tập ở vế phải chứa mỗi $g_i$, và nó đóng với phép cộng và phép lấy đối, nên nó là một nhóm con. Mọi nhóm con chứa các $g_i$ đều chứa mọi tổ hợp của chúng. Vậy nó là nhóm con nhỏ nhất chứa các $g_i$.

::: definition def:fab-finitely-generated (Nhóm abel hữu hạn sinh)
Một nhóm abel $G$ là **hữu hạn sinh** khi có hữu hạn phần tử $g_1, \dots, g_n$ của $G$ với $G = \langle g_1, \dots, g_n \rangle$. Khi đó các phần tử $g_i$ là các *phần tử sinh* của $G$.
:::

::: lean def:fab-finitely-generated
:::

::: example ex:fab-fg (Nhóm hữu hạn sinh)
1. Nhóm $\mathbb{Z}^n$ được sinh bởi $n$ vectơ $e_1, \dots, e_n$, trong đó $e_i$ có $1$ ở vị trí $i$ và $0$ ở những chỗ khác.
2. Một nhóm cyclic được sinh bởi một phần tử. Vậy $\mathbb{Z}$ và mọi $\mathbb{Z}/n$ đều hữu hạn sinh.
3. Một nhóm abel hữu hạn được sinh bởi danh sách mọi phần tử của nó.
4. Nếu $G$ và $H$ được sinh bởi $g_1, \dots, g_m$ và $h_1, \dots, h_n$, thì $G \times H$ được sinh bởi $m + n$ phần tử $(g_i, 0)$ và $(0, h_j)$.
5. Nhóm $\mathbb{Q}$ các số hữu tỉ với phép cộng không hữu hạn sinh (@exr:fab-q-not-fg). $\mathbb{R}$ cũng vậy, vì một nhóm hữu hạn sinh là đếm được.
:::

## Mọi nhóm hữu hạn sinh là một nhóm thương của một dàn

Cho $G$ được sinh bởi $g_1, \dots, g_n$. Định nghĩa
$$ \varphi \colon \mathbb{Z}^n \to G, \qquad \varphi(a_1, \dots, a_n) = a_1 g_1 + \dots + a_n g_n . $$
Các quy tắc ở trên cho thấy $\varphi$ là một đồng cấu, và nó là toàn ánh, vì các $g_i$ sinh ra $G$. Hạt nhân $K$ của nó là tập các vectơ $(a_1, \dots, a_n)$ với $a_1 g_1 + \dots + a_n g_n = 0$. Ta gọi các vectơ này là các *quan hệ* giữa các phần tử sinh. Định lý đẳng cấu thứ nhất (@thm:hom-first-isomorphism) cho kết quả sau.

::: proposition prop:fab-quotient-of-zn (Nhóm thương của $\mathbb{Z}^n$)
Một nhóm abel $G$ được sinh bởi $n$ phần tử khi và chỉ khi $G \cong \mathbb{Z}^n / K$ với một nhóm con $K$ của $\mathbb{Z}^n$.
:::

::: proof
Nếu $G$ được sinh bởi $g_1, \dots, g_n$, ánh xạ $\varphi$ ở trên cho $\mathbb{Z}^n / K \cong G$. Ngược lại, $\mathbb{Z}^n / K$ được sinh bởi $n$ lớp kề $e_i + K$, và một đẳng cấu biến phần tử sinh thành phần tử sinh.
:::

::: lean prop:fab-quotient-of-zn
:::

Vậy việc nghiên cứu các nhóm abel hữu hạn sinh là việc nghiên cứu các nhóm con $K$ của $\mathbb{Z}^n$. Chẳng hạn, $\mathbb{Z}/2 \times \mathbb{Z}/3$ với các phần tử sinh $(1, 0)$ và $(0, 1)$ có các quan hệ $(2, 0)$ và $(0, 3)$ cùng mọi tổ hợp của chúng, nên $K = 2\mathbb{Z} \times 3\mathbb{Z}$.

Ta vẽ $\mathbb{Z}^n$ như tập các điểm có tọa độ nguyên trong $\mathbb{R}^n$. Một nhóm con của $\mathbb{Z}^2$ được căng bởi hai vectơ không song song là một lưới điểm nằm trong lưới $\mathbb{Z}^2$; ta gọi nó là một *dàn con*. Trong @fig:fab-opening của phần mở đầu, dàn con $L$ được căng bởi $(3, 1)$ và $(1, 2)$. Ánh xạ $(x, y) \mapsto x + 2y \bmod 5$ là một đồng cấu từ $\mathbb{Z}^2$ lên $\mathbb{Z}/5$ biến cả hai vectơ thành $0$, và hạt nhân của nó là $L$, như @sec:fab-structure chứng tỏ. Vậy $\mathbb{Z}^2 / L \cong \mathbb{Z}/5$. Các nhãn trong hình là các lớp kề của $L$.

## Xoắn

Trong $\mathbb{Z} \times \mathbb{Z}/4$, phần tử $(0, 1)$ có cấp 4, còn $(1, 0)$ có cấp vô hạn. Các phần tử có cấp hữu hạn lập thành bản sao $\{0\} \times \mathbb{Z}/4$ của $\mathbb{Z}/4$. Trong một nhóm abel, các phần tử có cấp hữu hạn luôn lập thành một nhóm con.

::: definition def:fab-torsion (Nhóm con xoắn)
Một phần tử của nhóm abel $G$ là một *phần tử xoắn* khi nó có cấp hữu hạn. **Nhóm con xoắn** của $G$ là tập
$$ T(G) = \{ g \in G : ng = 0 \text{ for some integer } n \geq 1 \} $$
các phần tử xoắn. Nhóm $G$ là *không xoắn* khi $T(G) = \{0\}$.
:::

::: lean def:fab-torsion
:::

Tập $T(G)$ là một nhóm con. Nó chứa $0$. Nếu $mg = 0$ và $nh = 0$ với $m, n \geq 1$, thì
$$ mn(g - h) = n(mg) - m(nh) = 0 , $$
nên $g - h \in T(G)$. Bước này dùng quy tắc $n(g + h) = ng + nh$, nên nó cần $G$ abel. Trong một nhóm không abel, hai phần tử có cấp hữu hạn có thể có tích cấp vô hạn. Các ánh xạ $s(x) = -x$ và $t(x) = 1 - x$ từ $\mathbb{R}$ vào chính nó có cấp 2, nhưng $t s (x) = 1 + x$ là một phép tịnh tiến có cấp vô hạn.

::: example ex:fab-torsion (Nhóm con xoắn)
1. $T(\mathbb{Z}^n) = \{0\}$, nên $\mathbb{Z}^n$ không xoắn. $\mathbb{Q}$ và $\mathbb{R}$ cũng vậy.
2. Một nhóm hữu hạn hoàn toàn là xoắn: $T(G) = G$, theo @prop:grp-order-divides.
3. Trong nhóm $\mathbb{R}/\mathbb{Z}$ các số thực modulo 1, lớp kề $x + \mathbb{Z}$ có cấp hữu hạn khi và chỉ khi $nx$ là một số nguyên với một $n \geq 1$ nào đó, tức là khi $x$ hữu tỉ. Vậy $T(\mathbb{R}/\mathbb{Z}) = \mathbb{Q}/\mathbb{Z}$, một nhóm xoắn vô hạn.
4. Trong nhóm $\mathbb{C}^\times$ các số phức khác không với phép nhân, các phần tử xoắn là các căn của đơn vị.
:::

::: proposition prop:fab-torsion-quotient (Nhóm thương theo phần xoắn là không xoắn)
Với mọi nhóm abel $G$, nhóm thương $G / T(G)$ là không xoắn.
:::

::: proof
Cho $g + T(G)$ có cấp hữu hạn $n$ trong $G / T(G)$. Khi đó $ng \in T(G)$, nên $m(ng) = 0$ với một $m \geq 1$ nào đó. Vậy $(mn) g = 0$, và $g \in T(G)$. Do đó $g + T(G)$ là phần tử đơn vị của nhóm thương.
:::

::: lean prop:fab-torsion-quotient
:::

Định lý cấu trúc ở @sec:fab-structure chứng tỏ rằng một nhóm abel hữu hạn sinh là tích của nhóm con xoắn của nó, một nhóm hữu hạn, và một nhóm $\mathbb{Z}^s$. Nhóm con xoắn là phần ta có thể đếm, và $\mathbb{Z}^s$ là phần ta có thể vẽ.

::: check chk:fab-additive
1. Viết $\mathbb{Z}/4 \times \mathbb{Z}/6$ thành một nhóm thương của $\mathbb{Z}^2$, và đưa ra hai quan hệ sinh ra hạt nhân.
2. Tìm nhóm con xoắn của $\mathbb{Z}^2 \times \mathbb{Z}/6$ và của $\mathbb{R}^\times$, tập các số thực khác không với phép nhân.
3. Chứng tỏ rằng phần tử $(1, 1)$ của $\mathbb{Z} \times \mathbb{Z}/2$ có cấp vô hạn, và $2 (1, 1)$ cũng không phải là phần tử xoắn.
:::
