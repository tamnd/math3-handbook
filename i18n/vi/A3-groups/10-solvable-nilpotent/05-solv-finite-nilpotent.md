---
title: Nhóm lũy linh hữu hạn
source: content/A3-groups/10-solvable-nilpotent/05-solv-finite-nilpotent.md
source_hash: "dfce58a7"
translator: agent
reviewed_by: ""
---

Lấy $G = Q_8 \times (\mathbb{Z}/3)^2$, có cấp $72 = 8 \cdot 9$. Các phần tử có cấp là lũy thừa của 2 của nó là tám cặp $(q, 0)$, và các phần tử có cấp là lũy thừa của 3 là chín cặp $(1, v)$. Vậy mỗi nhóm con Sylow là duy nhất, do đó chuẩn tắc, và mọi phần tử là tích của một phần tử từ mỗi nhóm con đó, như lưới của @fig:solv-sylow-product cho thấy. Cả hai thừa số đều lũy linh, và $G$ cũng vậy. Mục này chứng minh rằng các nhóm lũy linh hữu hạn chính là các nhóm được xây theo cách này.

::: figure fig:solv-sylow-product {fig=a3-solv-sylow-product width=0.85}
72 phần tử của $Q_8 \times (\mathbb{Z}/3)^2$ trong một lưới 8 hàng và 9 cột. Cột được tô đậm là 2-nhóm con Sylow $P_2 = Q_8 \times \{0\}$, và hàng được tô đậm là 3-nhóm con Sylow $P_3$. Mỗi phần tử là tích của phần tử được tô đậm trong hàng của nó và phần tử được tô đậm trong cột của nó.
:::

## Chuẩn hóa tử lớn lên

Trong một nhóm abel mọi nhóm con đều chuẩn tắc, nên chuẩn hóa tử của nó là toàn bộ nhóm. Các nhóm lũy linh giữ lại một dạng yếu của điều này.

::: proposition prop:solv-normalizers-grow (Chuẩn hóa tử lớn lên)
Cho $G$ là một nhóm lũy linh, và cho $H$ là một nhóm con của $G$ với $H \neq G$. Khi đó $H \subsetneq N_G(H)$.
:::

::: proof
Cho $Z_0 \subseteq Z_1 \subseteq \dots \subseteq Z_c = G$ là dãy tâm trên. Vì $Z_0 = \{e\} \subseteq H$ và $Z_c = G \not\subseteq H$, có một $i < c$ lớn nhất với $Z_i \subseteq H$. Chọn $x \in Z_{i+1}$ với $x \notin H$. Với mọi $h \in H$ ta có $[x, h] \in Z_i \subseteq H$, và do đó $x h x^{-1} = [x, h] \, h \in H$. Vì vậy $x$ chuẩn hóa $H$ (@def:act-centralizer), và $x \in N_G(H)$ nhưng $x \notin H$.
:::

::: lean prop:solv-normalizers-grow
:::

## Các nhóm con Sylow của một nhóm lũy linh

::: theorem thm:solv-finite-nilpotent (Nhóm lũy linh hữu hạn)
Cho $G$ là một nhóm hữu hạn, và cho $p_1, \dots, p_k$ là các số nguyên tố phân biệt chia hết $|G|$. Các điều sau là tương đương.

1. $G$ lũy linh.
2. Mọi nhóm con $H \neq G$ đều thỏa $H \subsetneq N_G(H)$.
3. Mọi nhóm con Sylow của $G$ đều chuẩn tắc.
4. $G$ đẳng cấu với $P_1 \times \dots \times P_k$, trong đó $P_j$ là một $p_j$-nhóm con Sylow của $G$.
:::

::: proof
*1 kéo theo 2.* Đây là @prop:solv-normalizers-grow.

*2 kéo theo 3.* Cho $P$ là một nhóm con Sylow và $N = N_G(P)$. Theo @prop:syl-normalizer-self, $N_G(N) = N$. Theo điều kiện 2, $N$ không thể là một nhóm con thực sự, nên $N = G$ và $P$ chuẩn tắc trong $G$.

*3 kéo theo 4.* Mỗi $P_j$ chuẩn tắc, nên nó là $p_j$-nhóm con Sylow duy nhất (@cor:syl-normal-iff-unique). Đặt $M_j = P_1 P_2 \cdots P_j$. Ta chứng minh bằng quy nạp theo $j$ rằng $M_j$ là một nhóm con chuẩn tắc cấp $|P_1| \cdots |P_j|$ và rằng $M_j \cong P_1 \times \dots \times P_j$. Với $j = 1$ điều này là rõ ràng. Cho $j > 1$. Cấp của $M_{j-1}$ nguyên tố cùng nhau với $p_j$, nên theo định lý Lagrange $M_{j-1} \cap P_j = \{e\}$. Cả hai đều chuẩn tắc, nên $M_j = M_{j-1} P_j$ là tích trực tiếp trong của $M_{j-1}$ và $P_j$ (@def:sdp-internal-direct), và @thm:sdp-internal-direct cho $M_j \cong M_{j-1} \times P_j$. Nó chuẩn tắc vì là tích của các nhóm con chuẩn tắc. Với $j = k$, cấp của $M_k$ là $|G|$, nên $M_k = G$.

*4 kéo theo 1.* Mỗi $P_j$ lũy linh theo @prop:solv-p-group-nilpotent. Còn phải chỉ ra rằng một tích trực tiếp $H \times K$ của các nhóm lũy linh là lũy linh. Các hoán tử trong $H \times K$ được tính theo từng tọa độ: $[(h, k), (h', k')] = ([h, h'], [k, k'])$. Bằng quy nạp theo $i$ điều này cho $\gamma_i(H \times K) \subseteq \gamma_i(H) \times \gamma_i(K)$. Nếu $\gamma_{c+1}(H)$ và $\gamma_{c+1}(K)$ tầm thường, thì $\gamma_{c+1}(H \times K)$ cũng vậy.
:::

::: lean thm:solv-finite-nilpotent
:::

::: corollary cor:solv-coprime-commute (Các phần tử có cấp nguyên tố cùng nhau)
Trong một nhóm lũy linh hữu hạn, hai phần tử có cấp nguyên tố cùng nhau thì giao hoán.
:::

::: proof
Viết $G = P_1 \times \dots \times P_k$ như trong @thm:solv-finite-nilpotent. Cho $x$ có cấp $m$. Tọa độ của $x$ trong $P_j$ có cấp chia hết $m$ và là một lũy thừa của $p_j$, nên nó là $e$ trừ khi $p_j$ chia hết $m$. Nếu $y$ có cấp nguyên tố cùng nhau với $m$, thì các tọa độ mà tại đó $x$ và $y$ khác $e$ nằm trong các thừa số khác nhau. Các phần tử của các thừa số khác nhau giao hoán, nên $xy = yx$.
:::

::: lean cor:solv-coprime-commute
:::

Định lý cho một phép thử nhanh. Trong $S_3$ có ba 2-nhóm con Sylow, nên $S_3$ không lũy linh. Trong $D_6$, có cấp 12, các nhóm con $\{e, r^3, r^j s, r^{j+3} s\}$ với $j = 0, 1, 2$ là ba 2-nhóm con Sylow khác nhau, nên $D_6$ không lũy linh, như ta đã thấy trong @ex:solv-dihedral. Trong $A_4$, phần tử $(1\ 2)(3\ 4)$ cấp 2 và phần tử $(1\ 2\ 3)$ cấp 3 không giao hoán, nên $A_4$ cũng không lũy linh. Bốn lớp nhóm gặp trong chương này lồng vào nhau, như @fig:solv-nested-classes cho thấy.

::: figure fig:solv-nested-classes {fig=a3-solv-nested-classes width=0.85}
Bốn lớp nhóm hữu hạn, mỗi lớp nằm trong lớp kế tiếp: abel, lũy linh, giải được, mọi nhóm hữu hạn. Nhóm $\mathbb{Z}/6$ là abel, $Q_8$ lũy linh nhưng không abel, $S_3$ giải được nhưng không lũy linh, và $A_5$ không giải được.
:::

::: check chk:solv-finite-nilpotent
1. $\mathbb{Z}/4 \times S_3$ có lũy linh không? Hãy dùng các nhóm con Sylow.
2. Một nhóm lũy linh hữu hạn có cấp 45. Hãy chỉ ra rằng nó là abel.
3. Hãy tìm hai phần tử có cấp nguyên tố cùng nhau trong $S_4$ mà không giao hoán.
:::
