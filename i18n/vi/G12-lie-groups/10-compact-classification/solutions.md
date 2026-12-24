---
title: "Lời giải"
source: content/G12-lie-groups/10-compact-classification/solutions.md
source_hash: "f85eeccd"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ccls-opening
1. Đó là $SU(2) \times SO(3)$. Theo phép đổi chỗ hai nhân tử, nó đẳng cấu với $SO(3) \times SU(2)$.
2. Đó là $(\tfrac{1}{2}, \tfrac{1}{2})$, hoặc mỗi điểm khác của $(\tfrac{1}{2}, \tfrac{1}{2}) + \mathbb{Z}^2$.
3. Đó là $(d(\pi), d(0)) = (-1, 1)$. Phần tử này trở thành $e$ trong $SO(3) \times SU(2)$.
:::

::: answer chk:ccls-structure
1. Ta có $A = \{I\}$, $\widetilde S = SU(2) \times SU(2)$ và $\Gamma = \{(1, 1), (-1, -1)\}$.
2. Tính compact cho hữu hạn lân cận mà các ảnh của chúng phủ $M$. Một ví dụ là mặt $M = \mathbb{C} \setminus \mathbb{Z}$. Một vòng bị chặn, nên nó có số vòng quấn $0$ quanh mọi số nguyên trừ hữu hạn số. Các số vòng quấn quanh các số nguyên cho một đồng cấu từ $\pi_1(M)$ lên tổng của vô hạn bản sao của $\mathbb{Z}$, và tổng này không hữu hạn sinh.
3. Đó là $p(\widetilde S) = SU(n)$, theo @thm:ccls-structure và @ex:ccls-unitary-structure.
:::

::: answer chk:ccls-pi1
1. Các nghiệm là $\pm1$ và các đối nghiệm là $\pm2$. Vậy $\mathbb{Z}\Phi^\vee = 2\mathbb{Z}$ và $\pi_1(SO(3)) \cong \mathbb{Z}/2$.
2. Trong $G$, vòng ấy là ảnh qua $\varphi_\alpha$ của một vòng trong $SU(2)$, và nhóm này đơn liên. Trong $T$, các lớp của các vòng tương ứng với các phần tử của $X_*(T)$, và $\alpha^\vee \ne 0$.
3. Ở đây $\Phi = \varnothing$. Vậy $Z(G) \cong \operatorname{Hom}(X^*(T), U(1)) \cong T$, và $P^\vee = i\mathfrak{t}$ cho $Z(G) \cong i\mathfrak{t}/X_*(T) \cong T$. Cả hai đều nói rằng nhóm này abel.
:::

::: answer chk:ccls-compact-form
1. Ta dùng giả thiết này hai lần. Một hệ nghiệm bất khả quy có đúng một nghiệm cao nhất, nên $\theta' = \varphi(\theta)$. Và với $L$ và $L'$ đơn, các iđêan duy nhất của $L \oplus L'$ là $0$, $L$, $L'$ và $L \oplus L'$.
2. Đó là $ih$, $e - f$ và $i(e + f)$. Chẳng hạn, $\sigma(e - f) = -f + e$ và $\sigma(i(e + f)) = -i(-f - e) = i(e + f)$.
3. Số này là $\dim_{\mathbb{C}}L = 2 + 12 = 14$.
:::

::: answer chk:ccls-root-datum
1. Nhóm $SU(2)$ có các nghiệm $\pm2$ và các đối nghiệm $\pm1$. Nhóm $SO(3)$ có các nghiệm $\pm1$ và các đối nghiệm $\pm2$. Vậy chúng đối ngẫu với nhau.
2. Đó là $(\mathbb{Z}^r, \varnothing, \mathbb{Z}^r, \varnothing)$.
3. Đó là điều kiện 3, vì $2$ là một bội hữu tỉ của $1$ và không phải là $\pm1$. Với các đối nghiệm $\pm2$ cho $\pm1$ và $\pm1$ cho $\pm2$, các điều kiện 1 và 2 đúng.
4. Đó là $SU(2) \times SU(2)$, theo câu 1 cho mỗi nhân tử.
:::

::: answer chk:ccls-theorem
1. Không. Một xuyến là abel, nên tự đẳng cấu trong duy nhất của nó là ánh xạ đồng nhất. Vì không có nghiệm nào, $\operatorname{Aut}(R)$ là nhóm $GL(2, \mathbb{Z})$ gồm mọi tự đẳng cấu của $X^\vee \cong \mathbb{Z}^2$.
2. Theo định nghĩa của một dữ liệu nghiệm, $\Phi^\vee$ là một tập con của nhóm $X^\vee$.
3. Đó là $X = X^\vee = \mathbb{Z}^2$ với các nghiệm $\pm\mathbf{e}_1, \pm\mathbf{e}_2$ và các đối nghiệm $\pm2\mathbf{e}_1, \pm2\mathbf{e}_2$. Một tự đẳng cấu bảo toàn cơ sở nghiệm $\{\mathbf{e}_1, \mathbf{e}_2\}$ là ánh xạ đồng nhất hoặc phép đổi chỗ. Vậy $\operatorname{Aut}(G)/\operatorname{Inn}(G)$ có cấp $2$.
4. Có. Các nhóm $U(2)$ và $SO(3) \times U(1)$ là một ví dụ, theo @pit:ccls-coroots-needed. Mọi dàn có cùng hạng đều đẳng cấu với nhau, nên vị trí của các nghiệm và của các đối nghiệm là quan trọng.
:::

::: answer chk:ccls-table
1. Có sáu nhóm, một nhóm với mỗi ước $1, 2, 3, 4, 6, 12$ của $12$.
2. Đó là $B_6$ và $C_6$, vì $6 \cdot 13 = 78$, và $E_6$. Với $A_n$ và $D_n$, các số chiều nhảy qua $78$: $63$ và $80$, hoặc $66$ và $91$. Mỗi kiểu trong ba kiểu này có hai nhóm.
3. Nhóm $SO(4)$ không là nhóm đơn, vì đại số Lie của nó là $\mathfrak{su}(2) \oplus \mathfrak{su}(2)$. Nhóm $SO(3)$ là nhóm đơn, thuộc kiểu $A_1$.
4. Kiểu $B_1$ là kiểu $A_1$. Và $D_2$ có các nghiệm $\pm\mathbf{e}_1 \pm \mathbf{e}_2$, chúng tách thành hai cặp trực giao. Vậy nó là $A_1 \times A_1$ và không bất khả quy.
:::

::: answer chk:ccls-g2
1. Ta có $(e_2e_5)e_3 = e_7e_3 = e_4$, theo các đường thẳng $(2, 5, 7)$ và $(3, 4, 7)$. Và $e_2(e_5e_3) = e_2e_6 = -e_4$, theo $(3, 6, 5)$ và $(2, 4, 6)$.
2. Một tự đẳng cấu của $\mathbb{H}$ được xác định bởi các ảnh $u, v$ của $i, j$, và $(u, v)$ có thể là mỗi cặp quaternion ảo trực chuẩn. Ma trận với các cột $u, v, uv$ là một phép quay, và mỗi phép quay đều xuất hiện. Vậy nhóm này là $SO(3)$, và nó liên thông.
3. Nhóm con này giữ cố định $e_1$, nên nó là một nhóm con của $SU(3)$ tác động trên $\mathbb{C}^3$. Nó là nhóm con giữ cố định một vectơ đơn vị, nên nó là $SU(2)$.
4. Hai phần tử. Các vectơ được $T$ giữ cố định trong $\mathbb{R}^7$ là các bội của $u$, nên các điểm bất động trên $S^6$ là $\pm u$.
:::

::: answer chk:ccls-computing
1. Ma trận $(2\ 0)$ có phần tử đường chéo $2$, nên $\pi_1 \cong \mathbb{Z}/2 \times \mathbb{Z}$. Ma trận $(1\ 1)$ có phần tử đường chéo $1$, nên $Z(G) \cong U(1)$. Nghiệm không phải là $m$ lần một phần tử của dàn của nó với $m \ge 2$ nào, và đối nghiệm là hai lần $(1, 0)$. Vậy đây là $SO(3) \times U(1)$.
2. Không có hàng nào. Vậy thuật toán trả về $\pi_1 \cong \mathbb{Z}^r$ và $Z(G) \cong U(1)^r$.
3. Nhóm con giữ cố định $e_1$ và $e_2$ là $SU(2)$, nên số chiều là $3$.
:::

## Bài tập

::: solution exr:ccls-su6
Tâm của $SU(6)$ là nhóm cyclic cấp $6$. Nó có một nhóm con $\Gamma_d$ với mỗi ước $d$ của $6$, và một tự đẳng cấu của $SU(6)$ bảo toàn mỗi nhóm con ấy. Vậy có bốn nhóm $SU(6)/\Gamma_d$. Theo @cor:ccls-semisimple, mọi nhóm này đều compact.

| $d$ | Nhóm | $\pi_1$ | Tâm |
| --- | --- | --- | --- |
| $1$ | $SU(6)$ | $0$ | $\mathbb{Z}/6$ |
| $2$ | $SU(6)/\{\pm I\}$ | $\mathbb{Z}/2$ | $\mathbb{Z}/3$ |
| $3$ | $SU(6)/\Gamma_3$ | $\mathbb{Z}/3$ | $\mathbb{Z}/2$ |
| $6$ | $PSU(6)$ | $\mathbb{Z}/6$ | $0$ |

Các tâm được suy ra từ $|Z(G)| \cdot |\pi_1(G)| = 6$ trong @thm:ccls-center.
:::

::: solution exr:ccls-so3-u1
Trong các tọa độ của hai nhân tử, $X_*(T) = \mathbb{Z}^2$. Các đối nghiệm là $(\pm2, 0)$. Vậy hình vẽ cho thấy mọi điểm của $\mathbb{Z}^2$, và hai mũi tên từ gốc tọa độ dọc theo trục thứ nhất, mỗi mũi tên dài hai bước. Theo @thm:ccls-fundamental-group, $\pi_1 \cong \mathbb{Z}^2/\mathbb{Z}(2, 0) \cong \mathbb{Z}/2 \times \mathbb{Z}$.
:::

::: solution exr:ccls-spin-centers
Nhóm $\mathrm{Spin}(5)$ thuộc kiểu $B_2$ và $\mathrm{Spin}(7)$ thuộc kiểu $B_3$. Vậy cả hai tâm đều có cấp $2$. Nhóm $\mathrm{Spin}(6) \cong SU(4)$ thuộc kiểu $A_3$, và tâm của nó là nhóm cyclic cấp $4$. Các thương theo các tâm là $SO(5)$, $SO(7)$ và $PSU(4)$. Nhóm $SO(6)$ nằm giữa $\mathrm{Spin}(6)$ và $PSU(4)$.
:::

::: solution exr:ccls-octonion-product
Ta có $1 \cdot e_2 = e_2$, $1 \cdot e_4 = e_4$, $e_1e_2 = e_3$ và $e_1e_4 = e_5$. Vậy tích là $e_2 + e_3 + e_4 + e_5$. Các chuẩn là $N(1 + e_1) = 2$ và $N(e_2 + e_4) = 2$, và chuẩn của tích là $4 = 2 \cdot 2$.
:::

::: solution exr:ccls-u3-dual
Dữ liệu nghiệm là $X = X^\vee = \mathbb{Z}^3$ với phép ghép cặp thông thường. Các nghiệm là sáu vectơ $\mathbf{e}_j - \mathbf{e}_k$ với $j \ne k$, và mỗi vectơ là đối nghiệm của chính nó. Dữ liệu nghiệm đối ngẫu có cùng các dàn và cùng các tập. Vậy ánh xạ đồng nhất của $\mathbb{Z}^3$ là một đẳng cấu.

Theo @prop:ccls-dual-invariants, $Z(U(3)) \cong \operatorname{Hom}(\pi_1(U(3)), U(1))$. Thật vậy, $\pi_1(U(3)) \cong \mathbb{Z}$ và $\operatorname{Hom}(\mathbb{Z}, U(1)) \cong U(1)$, và tâm gồm các ma trận vô hướng.
:::

::: solution exr:ccls-psu3-dual
Cho $\Phi$ là hệ nghiệm $A_2$ trong một mặt phẳng $E$ với tích vô hướng sao cho $(\alpha, \alpha) = 2$ với mọi nghiệm. Ta đồng nhất $E$ với đối ngẫu của nó bằng tích vô hướng này. Khi đó $\alpha^\vee = 2\alpha/(\alpha, \alpha) = \alpha$. Vậy $\mathbb{Z}\Phi^\vee = \mathbb{Z}\Phi$ và $P^\vee = P$.

Nhóm $SU(3)$ đơn liên. Vậy dữ liệu nghiệm của nó là $(P, \Phi, \mathbb{Z}\Phi^\vee, \Phi^\vee) = (P, \Phi, \mathbb{Z}\Phi, \Phi)$. Nhóm $PSU(3)$ có tâm tầm thường, nên dữ liệu nghiệm của nó là $(\mathbb{Z}\Phi, \Phi, P^\vee, \Phi^\vee) = (\mathbb{Z}\Phi, \Phi, P, \Phi)$. Hai dữ liệu nghiệm này đối ngẫu với nhau.
:::

::: solution exr:ccls-small
Số chiều $\ell + |\Phi|$ của một nhóm nửa đơn là một tổng của các số từ @prop:ccls-table. Các số nhỏ nhất là $3$ với $A_1$, $8$ với $A_2$ và $10$ với $B_2$. Vậy đến số chiều $6$, đại số $\mathfrak{s}$ là $0$, $\mathfrak{su}(2)$ hoặc $\mathfrak{su}(2) \oplus \mathfrak{su}(2)$. Với $\mathfrak{s} = \mathfrak{su}(2)$, ta dùng @prop:ccls-one-root với $k = \dim G - 3$, và với trường hợp thứ ba, ta dùng @prop:ccls-four-groups.

| $\dim G$ | Các nhóm | Số nhóm |
| --- | --- | --- |
| $0$ | $\{e\}$ | $1$ |
| $1$ | $U(1)$ | $1$ |
| $2$ | $U(1)^2$ | $1$ |
| $3$ | $U(1)^3$, $SU(2)$, $SO(3)$ | $3$ |
| $4$ | $U(1)^4$, $SU(2) \times U(1)$, $SO(3) \times U(1)$, $U(2)$ | $4$ |
| $5$ | $U(1)^5$, $SU(2) \times U(1)^2$, $SO(3) \times U(1)^2$, $U(2) \times U(1)$ | $4$ |
| $6$ | $U(1)^6$, ba nhóm với $\mathfrak{s} = \mathfrak{su}(2)$ và $k = 3$, và bốn nhóm của @prop:ccls-four-groups | $8$ |

Các nhóm đơn có số chiều nhiều nhất là $8$ thuộc các kiểu $A_1$ và $A_2$. Chúng là $SU(2)$, $SO(3)$, $SU(3)$ và $PSU(3)$, vì $2$ và $3$ đều có hai ước.
:::

::: solution exr:ccls-su2-cubed
Một phần tử nằm trong tâm là $z = (\pm1, \pm1, \pm1)$, và nó sinh ra $\{e, z\}$. Một tự đẳng cấu của $SU(2)^3$ hoán vị ba nhân tử, vì nó hoán vị ba iđêan đơn. Nó giữ cố định phần tử $-1$ của một nhân tử, sai khác hoán vị này. Mọi hoán vị đều xuất hiện. Vậy thương chỉ phụ thuộc vào số $m$ các dấu $-1$ trong $z$, và các $m$ khác nhau cho các nhóm không đẳng cấu với nhau (@cor:lcor-equivalence).

- Với $m = 0$: $SU(2)^3$.
- Với $m = 1$: $SO(3) \times SU(2)^2$.
- Với $m = 2$: $SO(4) \times SU(2)$, vì $(SU(2) \times SU(2))/\{\pm(1, 1)\} \cong SO(4)$.
- Với $m = 3$: $SU(2)^3/\{\pm(1, 1, 1)\}$, và nhóm này không phải là một tích của các nhóm nhỏ hơn. Trong một tích của hai nhóm liên thông không tầm thường với đại số này, một nhân tử có đại số $\mathfrak{su}(2)$. Khi đó hạt nhân là tích của một nhóm con của tâm của nhân tử $SU(2)$ này và một nhóm con của tâm của hai nhân tử kia. Nhưng $\{e, (-1, -1, -1)\}$ không phải là một tích như vậy.
:::

::: solution exr:ccls-outer-sun
Theo @cor:ccls-automorphisms, ta tìm các $f \in \operatorname{Aut}(R)$ bảo toàn cơ sở nghiệm. Một $f$ như vậy cho một phép đối xứng của sơ đồ Dynkin $A_{n-1}$. Các nghiệm đơn sinh ra $X \otimes \mathbb{R}$, nên phép đối xứng xác định $f$. Ngược lại, một phép đối xứng cho một ánh xạ tuyến tính hoán vị các nghiệm và bảo toàn các số nguyên $\beta(\alpha^\vee)$. Vậy nó bảo toàn $P$, và $X^*(T) = P$ với $SU(n)$. Do đó nhóm cần tìm là nhóm các phép đối xứng của sơ đồ. Với $n \ge 3$, sơ đồ là một đường với $n - 1 \ge 2$ đỉnh, và phép đối xứng duy nhất của nó ngoài phép đồng nhất là phép phản xạ. Vậy cấp là $2$.

Ánh xạ $x \mapsto \bar x$ đưa phần tử $\zeta I$ của tâm, với $\zeta = e^{2\pi i/n}$, đến $\bar\zeta I$. Với $n \ge 3$, ta có $\bar\zeta \ne \zeta$. Một tự đẳng cấu trong giữ cố định mỗi phần tử của tâm, nên phép liên hợp phức không phải là một tự đẳng cấu trong.

Với $n = 2$, sơ đồ có một đỉnh, và mọi tự đẳng cấu đều là tự đẳng cấu trong. Ở đây $\bar x = JxJ^{-1}$ với ma trận $J$ của @eq:mtor-j.
:::

::: solution exr:ccls-not-a-group
Nếu $N(x) = N(y) = 1$, thì $N(xy) = 1$ theo @lem:ccls-octonion-rules. Với $N(x) = 1$, ta có $\bar xx = x\bar x = 1$, và $\bar x(xy) = y$, $(yx)\bar x = y$. Vậy $\bar x$ là một nghịch đảo ở cả hai phía. Theo @pit:ccls-not-associative, $(e_1e_2)e_4 = e_7$ và $e_1(e_2e_4) = -e_7$. Vậy luật kết hợp không đúng với các số octonion đơn vị, và chúng không phải là một nhóm.

Giả sử có một nhóm Lie $G$ đồng phôi với $S^7$. Khi đó nó compact, liên thông và đơn liên, và số chiều của nó là $7$. Vậy nó nửa đơn theo @cor:ccls-semisimple. Số chiều của một nhóm nửa đơn là một tổng của các số chiều từ @prop:ccls-table. Đó là $3$, $8$ và các số từ $10$ trở lên. Không có tổng nào của chúng bằng $7$. Đây là một mâu thuẫn.
:::

::: solution exr:ccls-spin7-s7
*Phần 1.* Cho $u, w \in S^6$ trực giao với nhau. Theo @lem:ccls-octonion-rules, $L_u$ là trực giao, $L_u^2 = -1$ và $L_uL_w = -L_wL_u$. Vậy $L_uL_wL_u^{-1} = -L_w$, và $L_uL_uL_u^{-1} = L_u$. Vì $r_uw = w$ và $r_uu = -u$, đây là công thức cần chứng minh cho hai trường hợp này. Cả hai vế đều tuyến tính theo $w \in \mathbb{R}^7$, nên công thức đúng với mọi $w$.

Cho $h \in O(8)$ giao hoán với mọi $L_w$, và đặt $a = h(1)$. Khi đó $h(w) = hL_w1 = L_wh(1) = wa$ với $w$ ảo. Điều này cũng đúng với $w = 1$, nên $h(x) = xa$ với mọi $x$. Từ $h(ww') = w\,h(w')$, ta được $(ww')a = w(w'a)$ với mọi $w, w'$ ảo. Viết $a = r + sb$ với $r, s$ thực và một số octonion ảo đơn vị $b$. Nếu $s \ne 0$, thì $(ww')b = w(w'b)$ với mọi $w, w'$ ảo. Theo @lem:ccls-basic-triples, có một tự đẳng cấu đưa $b$ đến $e_4$, nên ta cũng có $(ww')e_4 = w(w'e_4)$ với mọi $w, w'$. Điều này sai với $w = e_1$ và $w' = e_2$. Vậy $s = 0$ và $h = r$, và $r = \pm1$ vì $h$ là trực giao.

*Phần 2.* Đặt $D = \{L_uL_v : u, v \in S^6\}$. Tập này compact và liên thông, nó chứa $L_uL_{-u} = 1$ và $L_uL_u = -1$, và ta có $D^{-1} = D$ và $-D = D$. Theo phần 1, ta có
$$ (L_uL_v)L_w(L_uL_v)^{-1} = L_{r_ur_vw} . $$
Vậy với mỗi $h \in H$ có một phép quay $\rho(h) \in SO(7)$ với $hL_wh^{-1} = L_{\rho(h)w}$, và $\rho \colon H \to SO(7)$ là một đồng cấu. Mỗi phép quay của $\mathbb{R}^7$ là một tích của nhiều nhất ba cặp phép phản xạ. Vậy $\rho(D \cdot D \cdot D) = SO(7)$. Hạt nhân của $\rho$ là $\{\pm1\}$ theo phần 1. Vậy $H = \pm D \cdot D \cdot D = D \cdot D \cdot D$, và $H$ compact và liên thông. Theo @thm:gsub-closed-subgroup, $H$ là một nhóm Lie, và $\rho$ là một ánh xạ phủ hai lá. Vì $\pi_1(SO(7))$ có cấp $2$, một phép phủ liên thông hai lá là phép phủ phổ dụng. Vậy $H \cong \mathrm{Spin}(7)$.

Cho $h \in H$ với $h(1) = 1$. Khi đó $h(w) = hL_w1 = L_{\rho(h)w}h(1) = \rho(h)w$ với $w$ ảo. Vậy $h(wx) = hL_wx = L_{\rho(h)w}h(x) = h(w)h(x)$ với mọi $x$, và $h$ là một tự đẳng cấu của $\mathbb{O}$. Bây giờ cho $g \in \operatorname{Aut}(\mathbb{O})$. Nhóm này liên thông, nên $g$ tác động trên $\mathbb{R}^7$ với định thức $1$. Có một $h \in H$ sao cho $\rho(h)w = g(w)$ với mọi $w$ ảo. Vì $gL_wg^{-1} = L_{g(w)}$, ánh xạ $h^{-1}g$ giao hoán với mọi $L_w$. Vậy $g = \pm h \in H$. Do đó nhóm con giữ cố định $1$ là $\operatorname{Aut}(\mathbb{O}) = G_2$.

Quỹ đạo của $1$ vi phôi với $H/G_2$ (@prop:gsub-orbit). Số chiều của nó là $21 - 14 = 7$. Vậy nó mở trong $S^7$, và nó compact. Vì $S^7$ liên thông, quỹ đạo này là $S^7$.
:::

::: solution exr:ccls-trivial-center
Cho $Z(G) = \{e\}$. Khi đó $G$ nửa đơn theo @cor:ccls-semisimple, và $X^*(T) = \mathbb{Z}\Phi$ theo @thm:ccls-classification. Cho $\Phi_1, \dots, \Phi_m$ là các thành phần bất khả quy của $\Phi$. Đặt $G_j = S_j/Z(S_j)$, trong đó $S_j$ là nhóm đơn liên của $\Phi_j$. Khi đó $G_j$ là một nhóm Lie compact đơn, và dàn đặc trưng của nó là $\mathbb{Z}\Phi_j$. Tích $G_1 \times \dots \times G_m$ có hệ nghiệm $\Phi$ và dàn đặc trưng $\bigoplus_j\mathbb{Z}\Phi_j = \mathbb{Z}\Phi$. Các đối nghiệm được xác định bởi các nghiệm, vì nhóm này nửa đơn. Vậy các dữ liệu nghiệm đẳng cấu với nhau, và $G \cong G_1 \times \dots \times G_m$ theo @cor:ccls-isomorphic.
:::

::: solution exr:ccls-weights
Cho $G$ đơn liên, và cho $\lambda \in P$ là một trọng trội. Có một môđun bất khả quy hữu hạn chiều của $\mathfrak{g}_{\mathbb{C}}$ với trọng cao nhất $\lambda$ (@cor:hwm-finite-classification). Theo @thm:lcor-integrate, nó là đạo hàm của một biểu diễn của $G$. Biểu diễn này bất khả quy, vì $G$ liên thông và do đó các không gian con bất biến là như nhau.

Bây giờ giả sử mỗi trọng trội của $P$ đều xuất hiện. Khi đó mỗi trọng cơ bản $\omega_i$ là một trọng của một biểu diễn của $G$. Vậy $e^{\omega_i}$ là một đồng cấu $T \to U(1)$, và $\omega_i \in X^*(T)$. Các $\omega_i$ là một cơ sở của $P$, nên $P \subseteq X^*(T)$. Cùng với @lem:ccls-center-bound, ta được $X^*(T) = P$. Vì $G$ nửa đơn, nó đơn liên theo @cor:ccls-simply-connected.
:::

::: solution exr:ccls-aut-group
Một tự đẳng cấu $\phi$ của nhóm liên thông $G$ được xác định bởi đạo hàm của nó. Vậy $\operatorname{Aut}(G)$ là một nhóm con của $\operatorname{Aut}(\mathfrak{g})$.

*Nhóm $\operatorname{Aut}(\mathfrak{g})$.* Đây là một nhóm con đóng của $GL(\mathfrak{g})$. Nó bảo toàn dạng Killing, và dạng này xác định âm. Vậy nó compact. Đại số Lie của nó gồm các phép suy dẫn của $\mathfrak{g}$, và đó là các ánh xạ $\operatorname{ad}X$ (@thm:kill-derivations-inner). Vậy thành phần đơn vị của nó là nhóm liên thông với đại số Lie $\operatorname{ad}\mathfrak{g}$. Nhóm ấy là $\operatorname{Ad}(G) \cong G/Z(G)$. Vì nhóm các tự đẳng cấu này compact, nó có hữu hạn thành phần liên thông.

*Nhóm $\operatorname{Aut}(G)$.* Cho $q \colon \widetilde G \to G$ là phép phủ phổ dụng. Mỗi $\psi \in \operatorname{Aut}(\mathfrak{g})$ là đạo hàm của một tự đẳng cấu $\Psi$ của $\widetilde G$, và $\psi$ thuộc $\operatorname{Aut}(G)$ khi và chỉ khi $\Psi(\ker q) = \ker q$. Nhóm $\operatorname{Aut}(\mathfrak{g})$ hoán vị các phần tử của nhóm hữu hạn $Z(\widetilde G)$ theo cách này. Các phần tử của $\operatorname{Ad}(G)$ cho các tự đẳng cấu trong, và chúng giữ cố định mỗi phần tử của tâm. Vậy $\operatorname{Aut}(G)$ chứa thành phần đơn vị $\operatorname{Ad}(G)$, và nó là hợp của hữu hạn lớp kề của thành phần ấy. Vậy nó đóng, compact, và có thành phần đơn vị $\operatorname{Ad}(G) \cong G/Z(G)$.

Với xuyến $U(1)^r$, nhóm này là $GL(r, \mathbb{Z})$, và nó rời rạc. Với $r \ge 2$, nó vô hạn. Vậy nó có vô hạn thành phần liên thông, và khẳng định là sai. Với $r = 1$, nhóm này là $\{\pm1\}$, và khẳng định là đúng.
:::

::: solution exr:ccls-commuting
Kế hoạch như sau. Ta viết $x = \exp(2\pi iH)$ và chuyển các phần tử của $Z_G(x) \cap N(T)$ thành các ánh xạ afin giữ cố định $H$. Ta chứng tỏ rằng các ánh xạ như vậy là tích của các phép phản xạ, và mỗi phép phản xạ đến từ thành phần đơn vị của $Z_G(x)$. Nếu $G$ tầm thường thì không có gì để chứng minh.

*Nhóm afin.* Cho $T$ là một xuyến tối đại chứa $x$, đặt $V = i\mathfrak{t}$ với một tích vô hướng mà $W$ bảo toàn, và viết $x = \exp(2\pi iH)$ với $H \in V$. Với $\alpha \in \Phi$ và $k \in \mathbb{Z}$, đặt $s_{\alpha,k}v = v - (\alpha(v) - k)\alpha^\vee$. Đây là phép phản xạ trực giao qua siêu phẳng $M_{\alpha,k} = \{v : \alpha(v) = k\}$, mà ta gọi là một gương. Cho $\mathcal{A}$ là nhóm các ánh xạ $v \mapsto wv + c$ với $w \in W$ và $c \in \mathbb{Z}\Phi^\vee$. Vì $s_{\alpha,k}s_{\alpha,0}$ là phép tịnh tiến theo $k\alpha^\vee$, nhóm $\mathcal{A}$ được sinh bởi các $s_{\alpha,k}$. Nó hoán vị các gương, vì $\alpha(\beta^\vee) \in \mathbb{Z}$ với mọi nghiệm. Mỗi tập bị chặn chỉ cắt hữu hạn gương. Các thành phần liên thông của phần bù của hợp mọi gương được gọi là các hốc. Nhóm $\mathcal{A}$ hoán vị chúng.

*Một gương giữa hai điểm.* Giả sử đoạn thẳng từ $p$ đến $q$ cắt gương của một phép phản xạ $s$, và không điểm nào trong hai điểm nằm trên gương ấy. Khi đó $|sq - p| < |q - p|$, vì $sq$ nằm cùng phía với $p$. Cho $C$ là một hốc, và cho $\mathcal{A}'$ là nhóm mà các phép phản xạ qua các gương của $C$ sinh ra. Cho $C'$ là một hốc khác, $p \in C$ và $q \in C'$. Quỹ đạo $\mathcal{A}'q$ rời rạc, nên nó có một điểm $aq$ với khoảng cách nhỏ nhất đến $p$. Nếu $aq \notin C$, thì có một gương của $C$ tách $p$ và $aq$, và phép phản xạ qua gương ấy cho một khoảng cách nhỏ hơn. Vậy $aC' = C$, và $\mathcal{A}'$ tác động bắc cầu trên các hốc. Mỗi gương là một gương của một hốc $aC$ nào đó với $a \in \mathcal{A}'$, nên phép phản xạ qua nó là $as a^{-1}$ với một phép phản xạ $s$ qua một gương của $C$. Vậy $\mathcal{A}' = \mathcal{A}$.

*Một phần tử của $\mathcal{A}$ bảo toàn một hốc là $1$.* Giả sử có $b \ne 1$ với $bC = C$. Viết $b = s_1 \cdots s_m$ với các phép phản xạ $s_i$ qua các gương $M_i$ của $C$ và với $m$ nhỏ nhất có thể. Trong danh sách $C, s_1C, s_1s_2C, \dots, bC = C$, các hốc thứ $i$ và thứ $i + 1$ được tách bởi một gương, $s_1 \cdots s_{i-1}M_i$. Gương đầu tiên là $M_1$. Vì danh sách trở về $C$, nó đi qua $M_1$ một lần nữa. Vậy $s_1 \cdots s_{i-1}M_i = M_1$ với một $i \ge 2$ nào đó. Đối với các phép phản xạ, điều này có nghĩa là $(s_1 \cdots s_{i-1})s_i(s_1 \cdots s_{i-1})^{-1} = s_1$. Vậy $s_1 \cdots s_i = s_1(s_1 \cdots s_{i-1}) = s_2 \cdots s_{i-1}$, và $b$ là một tích của $m - 2$ phép phản xạ. Đây là một mâu thuẫn.

*Các ánh xạ giữ cố định $H$.* Cho $a \in \mathcal{A}$ với $aH = H$. Ta khẳng định rằng $a$ là một tích của các phép phản xạ $s_{\alpha,k}$ với $\alpha(H) = k$. Cho $B$ là một hình cầu nhỏ quanh $H$ chỉ cắt các gương đi qua $H$, và cho $C$ là một hốc mà bao đóng của nó chứa $H$. Khi đó bao đóng của $aC$ cũng chứa $H$. Lấy $p \in C \cap B$ và $q \in aC \cap B$. Nhóm được sinh bởi các phép phản xạ qua các gương đi qua $H$ bảo toàn $B$. Như trên, ta tìm được một phần tử $a'$ của nhóm này sao cho không gương nào đi qua $H$ tách $p$ và $a'q$. Khi đó không có gương nào tách chúng, nên $a'aC = C$ và $a'a = 1$. Điều này chứng minh khẳng định.

*Nhóm $Z_G(x)$ liên thông.* Cho $K$ là thành phần đơn vị của nó, và cho $g \in Z_G(x)$. Các xuyến $T$ và $gTg^{-1}$ là các xuyến tối đại của $K$, nên $cgTg^{-1}c^{-1} = T$ với một $c \in K$ nào đó. Vậy ta có thể giả sử $g \in N(T)$. Cho $w \in W$ là lớp của $g$. Từ $gxg^{-1} = x$, ta được $H - wH \in X_*(T)$, và $X_*(T) = \mathbb{Z}\Phi^\vee$ vì $G$ đơn liên. Vậy $v \mapsto wv + (H - wH)$ là một phần tử của $\mathcal{A}$ giữ cố định $H$. Theo khẳng định trên, $w$ là một tích của các phép phản xạ $s_\alpha$ với $\alpha(H) \in \mathbb{Z}$. Với một $\alpha$ như vậy, ta có $e^\alpha(x) = 1$, nên $x$ giao hoán với $\mathfrak{g}_{\pm\alpha}$, và $\varphi_\alpha(SU(2)) \subseteq K$. Vậy $n_\alpha \in K$ là một đại diện của $s_\alpha$. Do đó $w$ có một đại diện trong $K$, và $g \in KT = K$.

*Xuyến.* Phần tử $y$ nằm trong nhóm compact liên thông $K = Z_G(x)$. Vậy $y$ nằm trong một xuyến tối đại $S$ của $K$. Phần tử $x$ nằm trong tâm của $K$, nên $x \in S$ theo @cor:mtor-center. Và $S$ nằm trong một xuyến tối đại của $G$.

*Nhóm $SO(3)$.* Ở đó khẳng định là sai. Các ma trận $\operatorname{diag}(1, -1, -1)$ và $\operatorname{diag}(-1, -1, 1)$ giao hoán với nhau. Một xuyến tối đại là một đường tròn và chỉ có một phần tử cấp $2$, nên nó không thể chứa cả hai.
:::

::: solution exr:ccls-triality
*Tự đẳng cấu.* Đặt $G = \mathrm{Spin}(8)$ và $L = \mathfrak{g}_{\mathbb{C}}$, với phép liên hợp phức $\sigma$. Cho $\alpha_1, \alpha_2, \alpha_3, \alpha_4$ là một cơ sở nghiệm, trong đó $\alpha_2$ là đỉnh ở giữa của sơ đồ Dynkin $D_4$. Như trong chứng minh của @thm:ccls-uniqueness, chọn $e_i \in \mathfrak{g}_{\alpha_i}$ và $f_i = -\sigma e_i$ với $[e_i, f_i] = \alpha_i^\vee$. Hoán vị $\pi$ với $1 \mapsto 3 \mapsto 4 \mapsto 1$ và $2 \mapsto 2$ là một phép đối xứng của sơ đồ. Theo @thm:ccls-isomorphism, có một tự đẳng cấu $\tau$ của $L$ với $\tau e_i = e_{\pi(i)}$ và $\tau f_i = f_{\pi(i)}$. Các ánh xạ $\tau^3$ và $\sigma\tau\sigma^{-1}\tau^{-1}$ giữ cố định mọi $e_i$ và $f_i$. Vậy $\tau^3 = 1$, và $\tau$ giao hoán với $\sigma$ và biến $\mathfrak{g}$ thành chính nó. Vì $G$ đơn liên, $\tau$ là đạo hàm của một tự đẳng cấu cấp $3$ của $G$, mà ta cũng ký hiệu là $\tau$.

*Đại số các điểm bất động.* Đặt $\mathfrak{k} = \{X \in \mathfrak{g} : \tau X = X\}$. Có $12$ nghiệm dương: $\alpha_2$, ba nghiệm $\alpha_i$, ba nghiệm $\alpha_2 + \alpha_i$, ba nghiệm $\alpha_2 + \alpha_i + \alpha_j$, $\beta = \alpha_1 + \alpha_2 + \alpha_3 + \alpha_4$ và $\beta + \alpha_2$, với $i, j \in \{1, 3, 4\}$ khác nhau. Vậy $\tau$ giữ cố định ba nghiệm dương và có ba quỹ đạo độ dài $3$. Với một quỹ đạo độ dài $3$, các vectơ được giữ cố định trong tổng của ba không gian nghiệm tạo thành một không gian có số chiều $1$.

Với các nghiệm được giữ cố định, $\tau$ là ánh xạ đồng nhất trên không gian nghiệm. Với $\alpha_2$, điều này đúng vì $\tau e_2 = e_2$. Đặt $y = [e_1, [e_3, [e_4, e_2]]]$. Phần tử này khác $0$, vì $\alpha_2 + \alpha_4$, $\alpha_2 + \alpha_4 + \alpha_3$ và $\beta$ là các nghiệm. Các ánh xạ $\operatorname{ad}e_1$, $\operatorname{ad}e_3$ và $\operatorname{ad}e_4$ giao hoán với nhau, nên $\tau y = y$. Và $[e_2, y] \ne 0$ cũng được giữ cố định. Với các nghiệm âm, ta áp dụng $\sigma$.

Trên $i\mathfrak{t}$, các vectơ được giữ cố định là các tổ hợp của $\alpha_2^\vee$ và $\alpha_1^\vee + \alpha_3^\vee + \alpha_4^\vee$. Vậy $\dim\mathfrak{k} = 2 + 2 \cdot (3 + 3) = 14$.

*Kiểu.* Cho $K_0$ là thành phần đơn vị của nhóm $K$ các điểm bất động. Đại số Lie của nó là $\mathfrak{k}$. Cho $R \in i\mathfrak{t}$ là phần tử với $\alpha_i(R) = 1$ với mọi $i$. Nó được $\tau$ giữ cố định, và không nghiệm nào bằng $0$ tại $R$. Vậy tâm hóa tử của $R$ trong $\mathfrak{g}$ là $\mathfrak{t}$, và trong $\mathfrak{k}$ nó là không gian $\mathfrak{t}^\tau$ gồm các phần tử của $\mathfrak{t}$ được giữ cố định. Vậy $\mathfrak{t}^\tau$ là một đại số con abel tối đại của $\mathfrak{k}$, và $K_0$ có hạng $2$ và $14 - 2 = 12$ nghiệm. Nếu các nghiệm chỉ sinh ra một đường thẳng, thì có nhiều nhất hai nghiệm. Vậy chúng tạo thành một hệ nghiệm hạng $2$ với $12$ nghiệm, và kiểu của nó là $G_2$ (@thm:rsys-rank-two). Một nhóm compact liên thông thuộc kiểu này là duy nhất, vì $\mathbb{Z}\Phi = P$. Vậy $K_0 \cong G_2$.

*Nhóm $K$ liên thông.* Cho $S$ là xuyến tối đại của $K_0$ với đại số Lie $\mathfrak{t}^\tau$, và cho $g \in K$. Sau khi nhân với một phần tử của $K_0$, ta có $gSg^{-1} = S$. Phép liên hợp bởi $g$ hoán vị các nghiệm của $K_0$ và là tuyến tính. Nó bảo toàn hệ nghiệm $G_2$, nên nó bảo toàn các góc, và nó hoán vị sáu nghiệm ngắn, mà các nghiệm này tạo thành một lục giác đều. Vậy nó là một trong nhiều nhất $12$ phép đối xứng của lục giác này. Nhóm Weyl của $G_2$ có cấp $12$, nên nó chứa mọi phép đối xứng ấy. Vậy sau khi nhân lần thứ hai với một phần tử của $K_0$, phần tử $g$ giao hoán với $S$. Vì $R \in i\mathfrak{t}^\tau$, tâm hóa tử $Z_G(S)$ có đại số Lie $\mathfrak{t}$. Nó liên thông (@thm:mtor-centralizer), nên nó là $T$, và $g$ là một phần tử bất động của $T$.

Theo @lem:ccls-simply-connected-lattice, các đối nghiệm $\alpha_1^\vee, \dots, \alpha_4^\vee$ là một cơ sở của $X_*(T)$. Vậy $T \cong U(1)^4$, và $\tau$ hoán vị các tọa độ bởi $\pi$. Các phần tử được giữ cố định là các $(t_1, t_2, t_1, t_1)$. Chúng tạo thành một nhóm liên thông với đại số Lie $\mathfrak{t}^\tau$, nên nhóm ấy là $S$. Vậy $g \in S \subseteq K_0$, và $K = K_0 \cong G_2$.
:::

::: solution exr:ccls-lattices
Phép kiểm thử `TestBetween` của `examples/G12/rootdata` làm việc này bằng hàm `Between`. Nó làm việc trong cơ sở gồm các đối nghiệm đơn, và tìm mọi dàn nằm giữa dàn sinh bởi các hàng của ma trận Cartan và $\mathbb{Z}^\ell$.

| Kiểu | $\pi_1$ | Tâm | Số dàn |
| --- | --- | --- | --- |
| $A_5$ | $0$ | $\mathbb{Z}/6$ | $1$ |
| $A_5$ | $\mathbb{Z}/2$ | $\mathbb{Z}/3$ | $1$ |
| $A_5$ | $\mathbb{Z}/3$ | $\mathbb{Z}/2$ | $1$ |
| $A_5$ | $\mathbb{Z}/6$ | $0$ | $1$ |
| $D_4$ | $0$ | $(\mathbb{Z}/2)^2$ | $1$ |
| $D_4$ | $\mathbb{Z}/2$ | $\mathbb{Z}/2$ | $3$ |
| $D_4$ | $(\mathbb{Z}/2)^2$ | $0$ | $1$ |
| $D_5$ | $0$ | $\mathbb{Z}/4$ | $1$ |
| $D_5$ | $\mathbb{Z}/2$ | $\mathbb{Z}/2$ | $1$ |
| $D_5$ | $\mathbb{Z}/4$ | $0$ | $1$ |

Với $D_4$, cả ba dàn ở giữa đều thuộc về $SO(8)$, theo @ex:ccls-so8. Trong mỗi dòng, $|\pi_1| \cdot |Z|$ là định thức của ma trận Cartan, tức là $6$, $4$ và $4$.
:::

::: solution exr:ccls-lean
Với các quaternion $a$ và $b$, ta có $\overline{ab} = \bar b\bar a$. Vậy $|ab|^2 = ab\,\bar b\bar a = a|b|^2\bar a = |a|^2|b|^2$, vì số thực $|b|^2$ giao hoán với $a$. Với $a = a_1 + a_2i + a_3j + a_4k$ có các $a_n$ nguyên, số $|a|^2$ là $a_1^2 + a_2^2 + a_3^2 + a_4^2$. Nếu $b$ cũng có các tọa độ nguyên, thì $ab$ cũng vậy. Vậy tích của hai tổng là tổng các bình phương của bốn tọa độ của $ab$.

Trong Lean, ta viết chuẩn thành một tổng của bốn bình phương, và `ring` kiểm tra đồng nhất thức của các đa thức.

```lean
import Mathlib.Algebra.Quaternion
import Mathlib.Basic.Real.Basic

open Quaternion

example (a b : ℍ[ℝ]) : normSq (a * b) = normSq a * normSq b := by
  simp only [normSq_def', re_mul, imI_mul, imJ_mul, imK_mul]
  ring
```

Mathlib định nghĩa `normSq` là một ánh xạ có tính nhân, nên `map_mul normSq a b` cũng là một chứng minh.
:::
