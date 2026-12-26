---
title: Nhóm lũy linh
source: content/A3-groups/10-solvable-nilpotent/04-solv-nilpotent.md
source_hash: "b372bcc4"
translator: agent
reviewed_by: ""
---

Trong nhóm quaternion $Q_8$, tâm là $Z = \{1, -1\}$, và mọi hoán tử đều nằm trong $Z$ (@sec:hom-abelianization). Vậy chuỗi
$$ Q_8 \supseteq \{1, -1\} \supseteq \{1\} $$
có các nhân tử abel, như với một nhóm giải được, nhưng nó còn có nhiều hơn thế. Mỗi lớp đều nằm ở tâm: một phần tử của một lớp giao hoán với mọi phần tử, sai khác một phần tử của lớp kế tiếp bên dưới. Nhân $x$ với $i$ từ bên trái hay từ bên phải cho cùng một kết quả, sai khác một dấu, và dấu đó nằm trong $Z$. Các nhóm có một chuỗi như vậy gần với nhóm abel, và @fig:solv-central-q8 cho thấy chuỗi đó với $Q_8$.

::: figure fig:solv-central-q8 {fig=a3-solv-central-q8 width=0.85}
Dãy tâm của $Q_8$. Đĩa trong là tâm $Z = \{1, -1\}$, cũng là nhóm con hoán tử. Vành ngoài chứa sáu phần tử $\pm i, \pm j, \pm k$. Nhóm thương $Q_8/Z$ là nhóm Klein, và cả hai lớp đều nằm ở tâm.
:::

## Dãy tâm

Với các nhóm con $H$ và $K$ của $G$, gọi $[H, K]$ là nhóm con sinh bởi các hoán tử $[h, k]$ với $h \in H$ và $k \in K$. Vì $[h, k]^{-1} = [k, h]$, ta có $[H, K] = [K, H]$, và $[G, G] = G'$.

::: definition def:solv-central-series (Dãy tâm)
Một dãy tâm của một nhóm $G$ là một chuỗi các nhóm con chuẩn tắc của $G$
$$ G = G_0 \supseteq G_1 \supseteq \dots \supseteq G_n = \{e\} $$
với $[G, G_i] \subseteq G_{i+1}$ với mỗi $i$.
:::

::: lean def:solv-central-series
:::

Điều kiện này nói rằng $G_i/G_{i+1}$ nằm trong tâm của $G/G_{i+1}$. Thật vậy, với $x \in G$ và $y \in G_i$, các lớp kề $xG_{i+1}$ và $yG_{i+1}$ giao hoán khi và chỉ khi $[x, y] \in G_{i+1}$. Nói riêng, mỗi nhân tử $G_i/G_{i+1}$ là abel.

::: definition def:solv-nilpotent (Nhóm lũy linh)
Một nhóm $G$ là **lũy linh** khi nó có một dãy tâm.
:::

::: lean def:solv-nilpotent
:::

Một nhóm abel $G$ là lũy linh, với dãy tâm $G \supseteq \{e\}$. Chuỗi ở trên chỉ ra rằng $Q_8$ là lũy linh. Điều tương tự đúng với $D_4$: tâm và nhóm con hoán tử của nó đều là $\{e, r^2\}$, và $D_4 \supseteq \{e, r^2\} \supseteq \{e\}$ là một dãy tâm.

::: proposition prop:solv-nilpotent-solvable (Nhóm lũy linh là giải được)
Mọi nhóm lũy linh đều giải được.
:::

::: proof
Một dãy tâm gồm các nhóm con chuẩn tắc của $G$, nên mỗi $G_{i+1}$ chuẩn tắc trong $G_i$, và nó là một dãy á chuẩn tắc. Các nhân tử của nó là abel, như ta đã thấy ở trên.
:::

::: lean prop:solv-nilpotent-solvable
:::

Chiều ngược lại sai. Tâm của $S_3$ là $\{e\}$, nên không lớp nào của một dãy tâm của $S_3$ có thể bắt đầu ở $\{e\}$: số hạng không tầm thường cuối cùng $G_{n-1}$ sẽ thỏa $[G, G_{n-1}] = \{e\}$, và do đó nó sẽ nằm trong tâm. Vì vậy $S_3$ giải được nhưng không lũy linh.

## Dãy tâm dưới và dãy tâm trên

Như với nhóm giải được, có hai dãy làm việc tìm kiếm thay cho bạn. Một dãy đi xuống từ $G$, và dãy kia đi lên từ $\{e\}$.

::: definition def:solv-lower-central (Dãy tâm dưới)
Cho $G$ là một nhóm. Đặt $\gamma_1(G) = G$ và $\gamma_{i+1}(G) = [G, \gamma_i(G)]$. Chuỗi $\gamma_1(G) \supseteq \gamma_2(G) \supseteq \dots$ là **dãy tâm dưới** của $G$.
:::

::: lean def:solv-lower-central
:::

Ta viết $\gamma_i$ thay cho $\gamma_i(G)$. Vậy $\gamma_2 = G'$. Mỗi $\gamma_i$ chuẩn tắc trong $G$, với chứng minh của @lem:solv-derived-normal: một tự đẳng cấu biến $[x, y]$ với $y \in \gamma_i$ thành $[\varphi(x), \varphi(y)]$ với $\varphi(y) \in \gamma_i$. Chuỗi đi xuống, vì với $x \in G$ và $y \in \gamma_i$ hoán tử $[x, y] = (xyx^{-1})y^{-1}$ nằm trong $\gamma_i$.

::: definition def:solv-upper-central (Dãy tâm trên)
Cho $G$ là một nhóm. Đặt $Z_0 = \{e\}$, và đặt
$$ Z_{i+1} = \{ x \in G : [x, y] \in Z_i \text{ for all } y \in G \}. $$
Chuỗi $Z_0 \subseteq Z_1 \subseteq Z_2 \subseteq \dots$ là **dãy tâm trên** của $G$.
:::

::: lean def:solv-upper-central
:::

Vậy $Z_1 = Z(G)$, tức là tâm. Tổng quát, $Z_{i+1}/Z_i$ là tâm của $G/Z_i$, vì $xZ_i$ giao hoán với mọi $yZ_i$ khi và chỉ khi $[x, y] \in Z_i$ với mọi $y$. Theo định lý tương ứng (@thm:hom-correspondence), $Z_{i+1}$ là một nhóm con chuẩn tắc của $G$. Dãy dưới là đường đi xuống nhanh nhất, và dãy trên là đường đi lên nhanh nhất.

::: proposition prop:solv-lower-upper (Hai dãy và một dãy tâm bất kỳ)
Cho $G = G_0 \supseteq G_1 \supseteq \dots \supseteq G_n = \{e\}$ là một dãy tâm. Khi đó $\gamma_{i+1} \subseteq G_i$ và $G_{n-i} \subseteq Z_i$ với $0 \leq i \leq n$. Hơn nữa, với mỗi $c \geq 0$ ta có $\gamma_{c+1} = \{e\}$ khi và chỉ khi $Z_c = G$.
:::

::: proof
Trước hết, $\gamma_1 = G = G_0$. Nếu $\gamma_{i+1} \subseteq G_i$, thì $\gamma_{i+2} = [G, \gamma_{i+1}] \subseteq [G, G_i] \subseteq G_{i+1}$. Điều này chứng minh bao hàm thức thứ nhất bằng quy nạp.

Tiếp theo, $G_n = \{e\} = Z_0$. Giả sử $G_{n-i} \subseteq Z_i$, và cho $x \in G_{n-i-1}$. Với mọi $y \in G$, $[x, y] \in [G_{n-i-1}, G] \subseteq G_{n-i} \subseteq Z_i$. Vậy $x \in Z_{i+1}$, và $G_{n-i-1} \subseteq Z_{i+1}$.

Cho $\gamma_{c+1} = \{e\}$. Chuỗi $\gamma_1 \supseteq \dots \supseteq \gamma_{c+1}$ là một dãy tâm với $n = c$, vì $[G, \gamma_i] = \gamma_{i+1}$. Bao hàm thức thứ hai với $i = c$ cho $G = \gamma_1 \subseteq Z_c$. Ngược lại, cho $Z_c = G$. Chuỗi $G = Z_c \supseteq Z_{c-1} \supseteq \dots \supseteq Z_0 = \{e\}$ là một dãy tâm, vì $[G, Z_{i+1}] \subseteq Z_i$ theo định nghĩa của $Z_{i+1}$. Bao hàm thức thứ nhất với $i = c$ cho $\gamma_{c+1} \subseteq Z_0 = \{e\}$.
:::

::: lean prop:solv-lower-upper
:::

Vậy một nhóm là lũy linh khi và chỉ khi dãy tâm dưới của nó đạt tới $\{e\}$, và cũng khi và chỉ khi dãy tâm trên của nó đạt tới $G$. Cả hai cần cùng một số bước.

::: definition def:solv-class (Lớp lũy linh)
**Lớp lũy linh** của một nhóm lũy linh $G$ là số $c \geq 0$ nhỏ nhất với $\gamma_{c+1} = \{e\}$, hay tương đương, với $Z_c = G$.
:::

::: lean def:solv-class
:::

Nhóm tầm thường có lớp 0, và một nhóm abel không tầm thường có lớp 1. Các nhóm $Q_8$ và $D_4$ có lớp 2. Hai dãy có thể có cùng độ dài mà vẫn khác nhau ở từng số hạng. @fig:solv-upper-lower so sánh chúng cho hai nhóm cấp 16. Trong $D_8$, nhóm các phép đối xứng của bát giác đều, chúng dùng cùng các nhóm con. Trong $\mathbb{Z}/2 \times D_4$, tâm $Z_1 = \mathbb{Z}/2 \times \{e, r^2\}$ có cấp 4, còn $\gamma_2 = \{0\} \times \{e, r^2\}$ có cấp 2.

::: figure fig:solv-upper-lower {fig=a3-solv-upper-lower width=0.9}
Cấp của các số hạng của dãy tâm dưới $\gamma_i$ và của dãy tâm trên $Z_i$, cho hai nhóm cấp 16. Bên trái, $D_8$: cả hai dãy đi qua các cấp 16, 4, 2, 1 tại cùng các nhóm con. Bên phải, $\mathbb{Z}/2 \times D_4$: cả hai có độ dài 2, nhưng $\gamma_2$ có cấp 2 còn $Z_1$ có cấp 4.
:::

## Nhóm Heisenberg

Cho $p$ là một số nguyên tố. Nhóm Heisenberg modulo $p$ là nhóm $H_p$ gồm các ma trận
$$ \begin{pmatrix} 1 & a & b \\ 0 & 1 & c \\ 0 & 0 & 1 \end{pmatrix}, \qquad a, b, c \in \mathbb{Z}/p, $$
với phép nhân ma trận. Viết $(a, b, c)$ cho ma trận này. Nhân hai ma trận như vậy cho
$$ (a, b, c)(a', b', c') = (a + a', \; b + b' + ac', \; c + c'). $$ {#eq:solv-heisenberg}
Vậy $H_p$ có $p^3$ phần tử. Hai tích $xy$ và $yx$ của $x = (a, b, c)$ và $y = (a', b', c')$ chỉ khác nhau ở phần tử giữa, một lượng $ac' - a'c$. Các phần tử $(0, b, 0)$ giao hoán với mọi phần tử, và nhân với chúng là cộng thêm vào phần tử giữa. Do đó
$$ [x, y] = (0, \; ac' - a'c, \; 0). $$
Tâm là $Z = \{(0, b, 0)\}$: một phần tử $(a, b, c)$ với $a \neq 0$ không giao hoán với $(0, 0, 1)$, và một phần tử với $c \neq 0$ không giao hoán với $(1, 0, 0)$. Mọi hoán tử đều nằm trong $Z$, và $[(1, 0, 0), (0, 0, 1)] = (0, 1, 0)$ sinh ra $Z$. Vậy $\gamma_2 = Z$, và $\gamma_3 = [H_p, Z] = \{e\}$. Nhóm Heisenberg có lớp 2 với mọi số nguyên tố $p$. @fig:solv-heisenberg vẽ $H_3$ theo từng lớp trên tâm của nó.

::: figure fig:solv-heisenberg {fig=a3-solv-heisenberg width=0.85}
Nhóm Heisenberg $H_3$ cấp 27. Ô $(a, c)$ của lưới $3 \times 3$ chứa ba phần tử $(a, b, c)$ với $b = 0, 1, 2$, chúng tạo thành một lớp kề của tâm. Ô được tô đậm là tâm $Z = H_3'$, và chính lưới là nhóm thương $H_3/Z \cong (\mathbb{Z}/3)^2$.
:::

## Nhóm nhị diện và p-nhóm

Trong $D_n$, với $srs^{-1} = r^{-1}$, hai phép tính cho các hoán tử với một phép quay:
$$ [r^j, s] = r^j \, s r^{-j} s^{-1} = r^{2j}, \qquad [r^j s, r^t] = r^j s r^t s^{-1} r^{-j} r^{-t} = r^{-2t}, $$
và các phép quay giao hoán với nhau. Hai phép phản xạ cho $[r^j s, r^t s] = (r^{j-t})^2 = r^{2(j-t)}$, vì $r^j s \, r^t s = r^{j-t}$ và mỗi phép phản xạ là nghịch đảo của chính nó. Vậy $\gamma_2 = \langle r^2 \rangle$, và bằng quy nạp $\gamma_{i+1} = \langle r^{2^i} \rangle$ với $i \geq 1$: các hoán tử của các phần tử của $G$ với các lũy thừa của $r^{2^{i-1}}$ là các lũy thừa của $r^{2^i}$.

::: example ex:solv-dihedral (Các nhóm nhị diện lũy linh)
Cho $n = 2^k$. Khi đó $\gamma_{k+1} = \langle r^{2^k} \rangle = \{e\}$ và $\gamma_k = \langle r^{2^{k-1}} \rangle \neq \{e\}$, nên $D_{2^k}$ lũy linh với lớp $k$. Với $D_8$ điều này cho các cấp $16, 4, 2, 1$ của @fig:solv-upper-lower.

Bây giờ cho $n = 2^a m$ với $m > 1$ lẻ. Trong nhóm cyclic $\langle r \rangle$ cấp $n$, nhóm con $\langle r^{2^i} \rangle$ có cấp $n / \gcd(n, 2^i)$, ít nhất là $m$. Vậy $\gamma_i \neq \{e\}$ với mọi $i$, và $D_n$ không lũy linh. Dãy tâm dưới của $D_6$ là $D_6 \supseteq \langle r^2 \rangle$ với các cấp $12, 3$, rồi nó giữ nguyên ở cấp 3. Vậy $D_n$ lũy linh khi và chỉ khi $n$ là một lũy thừa của 2.
:::

Các nhóm $D_{2^k}$ là 2-nhóm. Mọi nhóm có cấp là lũy thừa của số nguyên tố đều lũy linh, nhờ một lập luận ngắn với tâm.

::: proposition prop:solv-p-group-nilpotent (p-nhóm là lũy linh)
Mọi $p$-nhóm hữu hạn đều lũy linh.
:::

::: proof
Cho $G$ là một nhóm cấp $p^n$. Giả sử $Z_i \neq G$. Khi đó $G/Z_i$ là một $p$-nhóm có nhiều hơn một phần tử, nên tâm $Z_{i+1}/Z_i$ của nó không tầm thường (@prop:act-p-group-center), và $Z_{i+1} \supsetneq Z_i$. Dãy tâm trên tăng ngặt cho đến khi nó đạt tới $G$, và $G$ hữu hạn, nên $Z_c = G$ với một $c$ nào đó.
:::

::: lean prop:solv-p-group-nilpotent
:::

Chứng minh cũng cho một cận của lớp. Cho $|G| = p^n$ với $n \geq 2$, và cho $G$ có lớp $c \geq 2$. Nhóm thương $G/Z_{c-1}$ là nhóm thương của $G/Z_{c-2}$ theo tâm của nó. Nếu nó cyclic, thì $G/Z_{c-2}$ sẽ là abel (@exr:hom-center-cyclic-quotient), và $Z_{c-1}$ sẽ là toàn bộ $G$. Vậy $G/Z_{c-1}$ có cấp ít nhất $p^2$, và mỗi bước trong $c - 1$ bước bên dưới nó có chỉ số ít nhất $p$. Do đó $c \leq n - 1$.

::: check chk:solv-nilpotent
1. Hãy tìm dãy tâm dưới và dãy tâm trên của $D_4$.
2. Hãy tìm $\gamma_2$ và $\gamma_3$ của $S_4$. $S_4$ có lũy linh không?
3. Lớp của $D_{16}$, nhóm đối xứng của đa giác đều 16 cạnh, là bao nhiêu?
:::
