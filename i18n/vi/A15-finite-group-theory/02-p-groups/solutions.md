---
title: "Lời giải"
source: content/A15-finite-group-theory/02-p-groups/solutions.md
source_hash: "a73d31a8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pgrp-opening
1. Như trong @ex:pgrp-look-alike, $(r^is)^2 = r^i\,r^{-i}s^2 = s^2$. Vậy mọi phần tử nằm ngoài $\langle r, s^2 \rangle$ có cấp 4. Nhóm con $\langle r, s^2 \rangle$ là $\mathbb{Z}/4 \times \mathbb{Z}/2$, với ba phần tử cấp 2. Vậy $B$ có 1, 3 và 12 phần tử cấp 1, 2 và 4. Nhóm $\mathbb{Z}/4 \times \mathbb{Z}/4$ có cùng các số ấy.
2. Theo @lem:pgrp-basic, có một nhóm con chuẩn tắc với mỗi cấp $1, p, \dots, p^n$. Nếu có đúng $n + 1$ nhóm con, thì chỉ có một nhóm con tối đại $M$ (với $n \ge 1$). Một phần tử nằm ngoài $M$ sinh ra một nhóm con không nằm trong nhóm con tối đại nào, nên nó sinh ra $P$, và $P$ là cyclic. Ngược lại, một nhóm cyclic cấp $p^n$ có đúng $n + 1$ nhóm con.
3. Tâm khác 1 và khác $P$. Nếu nó có cấp $p^3$, thì thương sẽ cyclic và $P$ sẽ abel. Vậy cấp của nó là $p$ hoặc $p^2$. Với $p = 2$, cả hai đều xảy ra: $D_8$ có tâm cấp 2, và $D_4 \times \mathbb{Z}/2$ có tâm cấp 4.
:::

::: answer chk:pgrp-commutators
1. Ta có $[x^2, z] = x[x, z]x^{-1} \cdot [x, z]$. Nếu $x$ giao hoán với $[x, z]$, thì đó là $[x, z]^2$.
2. Vì $[H, G] \le Z(G)$, các nhóm $[G, [G, H]]$ và $[G, [H, G]]$ là tầm thường. Theo @lem:pgrp-three-subgroups với $A = B = G$, $C = H$ và $N = 1$, ta cũng có $[H, [G, G]] = 1$.
3. Theo @prop:pgrp-class-two, $(xy)^4 = x^4y^4[y, x]^6 = 1$, vì $[y, x]^2 = 1$. Vậy cấp nhiều nhất là 4, và nó là 4 chẳng hạn khi $y = 1$ và $x$ có cấp 4.
:::

::: answer chk:pgrp-frattini
1. Với một 2-nhóm abel, $\Phi(P)$ là nhóm các bình phương, ở đây là $\{0, 2\} \times \{0\}$. Vậy $|P/\Phi(P)| = 4$, $d(P) = 2$, và có $2^2 - 1 = 3$ nhóm con tối đại.
2. Ta có $P' \le \Phi(P)$, nên $P/\Phi(P)$ là cyclic và $d(P) \le 1$. Theo @thm:pgrp-burnside-basis, một phần tử sinh ra $P$.
3. Các nhóm con tối đại là $A_3$ và ba nhóm con cấp 2, nên $\Phi(S_3) = 1$. Một tập sinh cần ít nhất hai phần tử. Một tập sinh gồm ba phần tử luôn có một phần tử thừa. Nếu nó có một 3-chu trình, hãy lấy 3-chu trình này và một phần tử cấp 2. Nếu không, hãy lấy hai chuyển vị khác nhau. Vậy mọi tập sinh không có phần tử thừa đều có 2 phần tử, dù $S_3$ không phải là một $p$-nhóm.
:::

::: answer chk:pgrp-abelian
1. Các nhóm con $\langle i \rangle$, $\langle j \rangle$ và $\langle k \rangle$ cấp 4 là chuẩn tắc và abel, và $Q_8$ không abel. Vậy ba nhóm con này là tối đại. Cận đúng với $n = 3$ và $a = 2$, khi đó $a(a + 1)/2 = 3$.
2. Với $a = 3$, cận cho $n \le 6$. Vậy $a \ge 4$, và cấp ít nhất là $p^4$.
3. Cho $A \le P \times Q$ là abel, với các hình chiếu $A_1$ và $A_2$. Chúng abel và $A \le A_1 \times A_2$. Vậy các phần tử của $\mathcal{A}(P \times Q)$ là các tích $A_1 \times A_2$ với $A_1 \in \mathcal{A}(P)$ và $A_2 \in \mathcal{A}(Q)$. Chúng sinh ra $J(P) \times J(Q)$.
:::

::: answer chk:pgrp-cyclic
1. Phần tử $t$ không giao hoán với $r$, và nó tác động theo $r \mapsto r^5$. Ta có $(rt)^2 = r \cdot r^5 \cdot t^2 = r^8 = 1$. Vậy nhóm này là $M_{16}$ với $s = rt$.
2. Trong thương, $r^{2^{n-2}} = 1$. Cả ba nhóm trở thành nhóm có $r$ cấp $2^{n-2}$, $srs^{-1} = r^{-1}$ và $s^2 = 1$. Với $n \ge 4$, đó là $D_{2^{n-2}}$ cấp $2^{n-1}$.
3. Không với $n$ nào. Các nhóm con tối đại là $\langle r \rangle$, $\langle r^2, s \rangle$ và $\langle r^2, rs \rangle$. Trong hai nhóm con sau, một phần tử nằm ngoài $\langle r^2 \rangle$ gửi $r^2$ tới $r^{2u} = r^{-2} \ne r^2$, nên chúng không abel.
:::

::: answer chk:pgrp-extraspecial
1. Cho $A$ là abel. Khi đó $AZ(P)$ cũng abel, và ảnh $W$ của nó trong $V$ thỏa mãn $\beta(W, W) = 0$. Vậy $W$ nằm trong không gian trực giao của nó, và không gian này có số chiều $2n - \dim W$. Do đó $\dim W \le n$, và $|A| \le p^{1+n}$.
2. Có. Cả hai nhóm đều siêu đặc biệt cấp $3^5$ và có các phần tử cấp 9. Theo @thm:pgrp-extraspecial, chỉ có một nhóm như thế.
3. Phương trình $x^2 = 1$ có $2^6 - 2^3 = 56$ nghiệm, nên có 55 phần tử cấp 2.
:::

::: answer chk:pgrp-counting
1. Cận là $p^{(27 - 3)/6} = p^4$. Có ba nhóm abel và hai nhóm khác, nên có năm nhóm.
2. Với $r = 1$, ta có $m = 1$ và $G_1 = \mathbb{Z}/p^2$. Với $r = 2$, ta có $m = 3$, nên $G_2$ có cấp $2^5 = 32$.
3. Trong $G_r/U$, nhóm con Frattini là $W/U$, vì $U \le \Phi(G_r)$. Vậy $d(G_r/U) = r$, và số $r$ đọc được từ nhóm.
:::

::: answer chk:pgrp-maximal-class
1. Một nhóm cyclic có lớp 1, nên đối lớp của nó là $n - 1$ với $n \ge 2$. Nhóm siêu đặc biệt có lớp 2 và cấp $p^{1 + 2n}$, nên đối lớp của nó là $2n - 1$.
2. Theo @thm:pgrp-maximal-class, nó là nhị diện, nửa nhị diện hoặc quaternion suy rộng, hoặc nó abel. Một nhóm abel có thương này là $\mathbb{Z}/2 \times \mathbb{Z}/2$, với ba phần tử cấp 2. Với $D_{2^{n-1}}$, ta cần $2^{n-1} + 1 = 5$, nên $n = 3$. Với $SD_{2^n}$, ta cần $2^{n-2} + 1 = 5$, nên $n = 4$. Vậy $P$ là $D_4$ hoặc $SD_{16}$. Cấp của $P$ quyết định nó là nhóm nào trong hai nhóm.
3. Có đúng một nhóm con chuẩn tắc với mỗi cấp $1, 2, \dots, 2^{n-2}$, rồi ba nhóm con tối đại, và $P$. Tất cả là $(n - 1) + 3 + 1 = n + 3$.
:::

::: answer chk:pgrp-symmetric
1. Trong cơ số 3, ta có $15 = 9 + 2 \cdot 3$. Vậy nhóm này là $P_2 \times P_1 \times P_1$ với $P_2 = \mathbb{Z}/3 \wr \mathbb{Z}/3$ cấp $3^4$. Cấp của nó là $3^6$.
2. Nhóm $P_2$ không abel, và nó xuất hiện trong tích ngay khi $n \ge p^2$, vì khi đó $P_2 \le P_i$ với một $i$ có $a_i > 0$. Với $n < p^2$, nhóm này là $(\mathbb{Z}/p)^{a_1}$. Vậy nó abel đúng khi $n < p^2$.
3. Các quy tắc là $g_1^2 = g_3$, $g_2^2 = g_3$, $g_3^2 = 1$, $g_2g_1 = g_1g_2g_3$, và $g_3$ giao hoán với các phần tử sinh khác. Vậy $g_2g_1$ được gom thành $g_1g_2g_3$. Điều này nói rằng $ij = -ji$.
:::

## Bài tập

::: solution exr:pgrp-frattini-cyclic
Các nhóm con tối đại của $\mathbb{Z}/m$ là các $q\mathbb{Z}/m$ với các số nguyên tố $q$ chia hết $m$. Giao của chúng là $k\mathbb{Z}/m$, trong đó $k$ là tích của các số nguyên tố này. Vậy $|\Phi(\mathbb{Z}/m)| = m/k$. Với $m = 72 = 2^3 \cdot 3^2$, ta được $k = 6$, và $\Phi(\mathbb{Z}/72)$ là nhóm con gồm các bội của 6, có cấp 12. Nó tầm thường khi và chỉ khi $m = k$, tức là khi không có bình phương của số nguyên tố nào chia hết $m$.
:::

::: solution exr:pgrp-center-semidihedral
Ở đây $srs^{-1} = r^3$. Vậy các phần tử liên hợp với $r^i$ là $r^i$ và $r^{3i}$. Điều này cho các lớp $\{1\}$, $\{r^4\}$, $\{r, r^3\}$, $\{r^2, r^6\}$ và $\{r^5, r^7\}$. Tiếp theo, $r(r^is)r^{-1} = r^{i+1}(sr^{-1}s^{-1})s = r^{i+1-3}s = r^{i-2}s$ và $s(r^is)s^{-1} = r^{3i}s$. Cả hai đều thay đổi $i$ đi một số chẵn. Vậy các phần tử còn lại tạo thành hai lớp, $\{s, r^2s, r^4s, r^6s\}$ và $\{rs, r^3s, r^5s, r^7s\}$. Có bảy lớp. Tâm gồm các lớp có một phần tử, nên nó là $\{1, r^4\}$.
:::

::: solution exr:pgrp-quaternion-involutions
Nhóm cyclic $\langle r \rangle$ cấp 8 có một phần tử cấp 1, một phần tử cấp 2, hai phần tử cấp 4 và bốn phần tử cấp 8. Cả tám phần tử $r^is$ đều có bình phương là $z = r^4$, nên chúng có cấp 4. Tất cả có 1, 1, 10 và 4 phần tử cấp 1, 2, 4 và 8.

Một nhóm con $H \ne 1$ có cấp chẵn, nên theo định lý Cauchy, nó chứa một phần tử cấp 2. Phần tử duy nhất như thế là $z$.
:::

::: solution exr:pgrp-sylow-hundred
Theo @eq:pgrp-legendre, số mũ là $50 + 25 + 12 + 6 + 3 + 1 = 97$. Trong cơ số 2, ta có $100 = 64 + 32 + 4$. Vậy theo @thm:pgrp-sylow-symmetric, một 2-nhóm con Sylow là $P_6 \times P_5 \times P_2$, trong đó $P_k$ là tích vòng hoa của $k$ bản sao của $\mathbb{Z}/2$. Ở đây $P_2 = D_4$. Các số mũ là $63 + 31 + 3 = 97$, đúng như trên.
:::

::: solution exr:pgrp-frattini-product
Nhóm $\Phi(N)$ đặc trưng trong $N$, nên nó chuẩn tắc trong $G$ theo @lem:prim-characteristic. Giả sử $\Phi(N) \not\le \Phi(G)$. Khi đó có một nhóm con tối đại $M$ của $G$ với $\Phi(N) \not\le M$, nên $G = \Phi(N)M$. Mỗi $x \in N$ có dạng $x = ym$ với $y \in \Phi(N)$ và $m \in M$. Khi đó $m = y^{-1}x \in N \cap M$. Vậy $N = \Phi(N)(N \cap M)$. Theo @thm:pgrp-nongenerators, $N = N \cap M$, nên $\Phi(N) \le N \le M$. Đây là một mâu thuẫn.

Với tích, ta được $\Phi(G) \times \Phi(H) \le \Phi(G \times H)$, vì cả hai nhân tử đều chuẩn tắc. Với chiều kia, cho $M$ tối đại trong $G$. Khi đó $M \times H$ tối đại trong $G \times H$. Vậy $\Phi(G \times H)$ nằm trong mọi $M \times H$, do đó nằm trong $\Phi(G) \times H$. Cũng như vậy, nó nằm trong $G \times \Phi(H)$. Giao của hai nhóm này là $\Phi(G) \times \Phi(H)$. Nếu $G$ hoặc $H$ tầm thường, thì khẳng định này hiển nhiên đúng.
:::

::: solution exr:pgrp-frattini-derived
Cho $G$ lũy linh, và cho $M$ là một nhóm con tối đại. Theo @prop:solv-normalizers-grow, $M$ chuẩn tắc. Nhóm $G/M$ không có nhóm con nào ngoài hai nhóm con tầm thường, nên nó cyclic và có cấp nguyên tố. Vậy $G' \le M$. Điều này đúng với mỗi $M$, nên $G' \le \Phi(G)$. Ngược lại, nếu $G' \le \Phi(G)$, thì $G/\Phi(G)$ abel, nên nó lũy linh. Theo @thm:pgrp-frattini-nilpotent với $N = G$, nhóm $G$ lũy linh.
:::

::: solution exr:pgrp-automorphism-order
Cho $K$ là hạt nhân của đồng cấu $\operatorname{Aut}(P) \to \mathrm{GL}_d(p)$. Cấp của $\operatorname{Aut}(P)$ là $|K|$ nhân với cấp của ảnh, và cấp của ảnh chia hết $|\mathrm{GL}_d(p)|$. Như trong chứng minh của @thm:pgrp-coprime-automorphism, cho $K$ tác động lên tập $X = x_1\Phi(P) \times \dots \times x_d\Phi(P)$, trong đó các $x_i$ sinh ra $P$. Mỗi bộ trong $X$ sinh ra $P$, nên chỉ phép đồng nhất giữ cố định một bộ. Do đó mọi quỹ đạo có $|K|$ phần tử, và $|K|$ chia hết $|X| = |\Phi(P)|^d = p^{(n-d)d}$.

Với $D_4$ và $Q_8$, ta có $n = 3$ và $d = 2$. Cận là $2^2 \cdot 6 = 24$. Với $Q_8$, cận này đạt được, theo @exr:pgrp-outer-quaternion. Với $D_4$, một tự đẳng cấu biến $\langle \rho \rangle$ thành chính nó, gửi $\rho$ tới $\rho^{\pm1}$ và gửi $\sigma$ tới một trong bốn phép phản xạ. Cả tám cách chọn đều được, nên $|\operatorname{Aut}(D_4)| = 8$, một ước của 24.
:::

::: solution exr:pgrp-abelian-index-p
Cho $t \in P$ nằm ngoài $A$, nên $P = A\langle t \rangle$. Vì $A$ chuẩn tắc và abel, $f(a) = [t, a] = (tat^{-1})a^{-1}$ là một đồng cấu $A \to A$. Hạt nhân của nó là $C_A(t)$, và ảnh $B$ của nó thỏa mãn $tBt^{-1} = B$. Vậy $B$ chuẩn tắc trong $P$. Trong $P/B$, lớp của $t$ giao hoán với ảnh của $A$, nên $P/B$ abel. Do đó $P' \le B$. Ta cũng có $B \le P'$, vì $B$ gồm các hoán tử.

Nếu có một phần tử $x$ của tâm nằm ngoài $A$, thì $P = A\langle x \rangle$ sẽ abel. Vậy $Z(P) \le A$, và $Z(P) = C_A(t)$. Bây giờ $|P| = p|A| = p\,|B|\,|C_A(t)| = p\,|P'|\,|Z(P)|$.

Với $M_{p^n}$, ta có $|P'| = p$ và $|Z(P)| = p^{n-2}$. Với $D_{2^{n-1}}$, ta có $|P'| = 2^{n-2}$ và $|Z(P)| = 2$. Cả hai tích đều là $p^n$.
:::

::: solution exr:pgrp-unitriangular
Cho $M_k$ là tập mọi ma trận có số 0 ở tất cả các vị trí với $j - i < k$. Khi đó $M_kM_l \subseteq M_{k+l}$, và $N_k = 1 + M_k$. Nếu cho $a \in M_k$, thì $(1 + a)^{-1} = 1 - a + a^2 - \dots$ nằm trong $N_k$, và $N_k$ đóng với phép nhân. Vậy $N_k$ là một nhóm con. Với $x = 1 + a$, $a \in M_1$, và $y = 1 + b$, $b \in M_k$,
$$
[x, y] = 1 + (xy - yx)x^{-1}y^{-1} = 1 + (ab - ba)x^{-1}y^{-1} \in N_{k+1} .
$$
Vậy $[U, N_k] \le N_{k+1}$, và $\gamma_k(U) \le N_k$ suy ra bằng quy nạp từ $\gamma_1(U) = N_1 = U$.

Với bao hàm thức kia, cho $E_{ij}(a)$ là ma trận có các số 1 trên đường chéo, $a$ ở vị trí $(i, j)$ và số 0 ở mọi chỗ khác. Với $i < j < l$, một phép tính trực tiếp cho $[E_{ij}(a), E_{jl}(b)] = E_{il}(ab)$. Nhóm $N_{k+1}$ được sinh bởi các $E_{il}(a)$ với $l - i \ge k + 1$, vì ta có thể khử các phần tử của một ma trận theo từng đường chéo. Với một cặp như thế, $E_{il}(a) = [E_{i,i+1}(a), E_{i+1,l}(1)]$, và ma trận thứ hai nằm trong $N_k$. Nếu $\gamma_k(U) = N_k$, thì $E_{il}(a) \in \gamma_{k+1}(U)$, nên $N_{k+1} \le \gamma_{k+1}(U)$.

Ta được $\gamma_n(U) = N_n = 1$ và $\gamma_{n-1}(U) = N_{n-1} \ne 1$, nên lớp là $n - 1$.
:::

::: solution exr:pgrp-omega-class-two
Cho $x^p = y^p = 1$. Theo @prop:pgrp-class-two, $[y, x]^p = [y^p, x] = 1$. Vì $p$ lẻ, $p(p-1)/2$ là một bội của $p$. Vậy $(xy)^p = x^py^p[y, x]^{p(p-1)/2} = 1$. Nghịch đảo của $x$ cũng có $(x^{-1})^p = 1$. Vậy các phần tử này tạo thành một nhóm con.

Trong $D_4$, các phép phản xạ có $x^2 = 1$, nhưng chúng sinh ra cả nhóm, và phép quay 90 độ có cấp 4.
:::

::: solution exr:pgrp-order-p-cubed
Cho $P$ không abel và có cấp $p^3$. Theo @lem:pgrp-basic, tâm khác 1, và $P/Z(P)$ không cyclic. Vậy $|P/Z(P)| \ge p^2$ và $|Z(P)| = p$. Thương có cấp $p^2$ và không cyclic. Nó abel, như mọi nhóm cấp $p^2$, nên nó là $\mathbb{Z}/p \times \mathbb{Z}/p$. Do đó $P$ siêu đặc biệt. Với mỗi $p$ có hai nhóm như thế, theo @thm:pgrp-extraspecial với $n = 1$. Với $p = 2$, phương trình $x^2 = 1$ có $4 + 2 = 6$ nghiệm trong nhóm $2_+^{1+2}$, nên nhóm này là $D_4$. Trong nhóm kia, $2_-^{1+2} = Q_8$, phương trình có $4 - 2 = 2$ nghiệm.
:::

::: solution exr:pgrp-outer-quaternion
Một tự đẳng cấu tác động lên $V = Q_8/\{1, -1\} = \mathbb{F}_2^2$. Điều này cho một đồng cấu $f : \operatorname{Aut}(Q_8) \to \mathrm{GL}_2(2)$, và $\mathrm{GL}_2(2) \cong S_3$ hoán vị ba vectơ khác 0, tức là các lớp của $i$, $j$ và $k$.

*Hạt nhân.* Một tự đẳng cấu trong hạt nhân gửi $i$ tới $\pm i$ và $j$ tới $\pm j$. Vậy có nhiều nhất bốn tự đẳng cấu như thế. Các tự đẳng cấu trong tác động như phép đồng nhất trên nhóm abel $V$, và có $|Q_8/Z(Q_8)| = 4$ tự đẳng cấu trong. Vậy hạt nhân là nhóm các tự đẳng cấu trong.

*Ảnh.* Theo các hệ thức của $Q_8$, $i \mapsto j$, $j \mapsto k$ xác định một tự đẳng cấu, vì $j^2 = k^2 = -1$ và $kj k^{-1} = j^{-1}$. Nó hoán vị vòng quanh ba lớp. Tương tự, $i \mapsto j$, $j \mapsto i$ xác định một tự đẳng cấu, vì $iji^{-1} = j^{-1}$. Nó đổi chỗ hai lớp. Vậy $f$ là toàn ánh.

Do đó $|\operatorname{Aut}(Q_8)| = 4 \cdot 6 = 24$, và thương theo các tự đẳng cấu trong là $S_3$.
:::

::: solution exr:pgrp-extraspecial-characters
Cho $\chi$ là đặc trưng của một biểu diễn bất khả quy. Theo bổ đề Schur, @thm:ssm-schur, phần tử sinh $z$ của $Z = Z(P)$ tác động như phép nhân với một số $\zeta$ thỏa mãn $\zeta^p = 1$.

Nếu $\zeta = 1$, thì $\chi$ là một đặc trưng của nhóm abel $P/Z$, nên bậc của nó là 1. Có $p^{2n}$ đặc trưng như thế.

Cho $\zeta \ne 1$, và cho $x \in P$ nằm ngoài $Z$. Theo @lem:pgrp-commutator-form, có một $y$ với $[y, x] = z$, nên $yxy^{-1} = zx$. Các phần tử liên hợp có cùng giá trị, nên $\chi(x) = \chi(zx) = \zeta\chi(x)$ và $\chi(x) = 0$. Trên $Z$, ta có $|\chi(c)| = \chi(1)$. Các hệ thức trực giao, @thm:chor-orthogonality, cho
$$
1 = \langle \chi, \chi \rangle = \frac{1}{|P|}\sum_{c \in Z} |\chi(c)|^2 = \frac{p\,\chi(1)^2}{p^{1+2n}} .
$$
Vậy $\chi(1) = p^n$. Tổng các bình phương của tất cả các bậc là $|P|$ theo @cor:chor-sum-squares. Vậy số $N$ các đặc trưng này thỏa mãn $p^{2n} + Np^{2n} = p^{1+2n}$, và $N = p - 1$.
:::

::: solution exr:pgrp-abelian-maximal
Cho $A \ne B$ là hai nhóm con abel chỉ số $p$. Khi đó $P = AB$, và $D = A \cap B$ có chỉ số $p^2$. Các phần tử của $D$ giao hoán với $A$ và với $B$, nên $D \le Z(P)$. Vì $P/Z(P)$ không cyclic, $|P : Z(P)| \ge p^2$. Vậy $Z(P) = D$, và $P/Z(P)$ là một nhóm cấp $p^2$ không cyclic, do đó là $\mathbb{Z}/p \times \mathbb{Z}/p$.

Cho $C$ là một nhóm con abel bất kỳ có chỉ số $p$. Nếu $Z(P) \not\le C$, thì $P = CZ(P)$ abel, điều này sai. Vậy $C$ là nghịch ảnh của một nhóm con cấp $p$ của $P/Z(P)$. Ngược lại, một nghịch ảnh như thế là $Z(P)\langle x \rangle$ với một $x$ nào đó, nên nó abel. Nhóm $\mathbb{Z}/p \times \mathbb{Z}/p$ có $p + 1$ nhóm con cấp $p$. Vậy nếu có hai nhóm con abel chỉ số $p$, thì có đúng $p + 1$ nhóm con như thế.

Với $p = 2$, nhóm $D_4 \circ D_4$ không có nhóm con nào như thế, vì một nhóm con abel có nhiều nhất $2^3$ phần tử. Nhóm $D_8$ có một, và $D_4$ có ba.
:::

::: solution exr:pgrp-baer
1. Viết $\{x, y\} = \frac12b(x, y)$. Khi đó $\{y, x\} = -\{x, y\}$, vì $b(x + y, x + y) = 0$. Mọi biểu thức $\{\{x, y\}, w\}$ đều bằng 0. Vậy
$$
(xy)w = x + y + \{x, y\} + w + \{x, w\} + \{y, w\} = x(yw) .
$$
Phần tử 0 là phần tử đơn vị, và $-x$ là nghịch đảo của $x$, vì $b(x, -x) = 0$. Bằng quy nạp, $x^k = kx$, nên $x^p = 0$, tức là phần tử đơn vị. Ta có $xy = b(x, y) \cdot (yx)$: vế phải là $b(x, y) + y + x + \{y, x\}$, do $b(b(x, y), \cdot) = 0$, và $b(x, y) - \{x, y\} = \{x, y\}$. Vậy hoán tử của $x$ và $y$ trong nhóm này là $b(x, y)$. Nó giao hoán với mọi phần tử, nên lớp nhiều nhất là 2.

2. Viết $c(x, y) = [x, y]^{1/2}$. Các hoán tử nằm trong tâm và song tuyến tính, và $[x, y]^p = [x^p, y] = 1$. Vậy $c$ cũng song tuyến tính, và $c(y, x) = c(x, y)^{-1}$. Khi đó $x + y = xy\,c(x, y)^{-1}$, và
$$
y + x = yx\,c(y, x)^{-1} = xy\,[x, y]^{-1}c(x, y) = xy\,c(x, y)^{-1} = x + y .
$$
Cả $(x + y) + w$ và $x + (y + w)$ đều là $xyw\,c(x, y)^{-1}c(x, w)^{-1}c(y, w)^{-1}$. Vậy $+$ là phép toán của một nhóm abel với phần tử đơn vị 1. Tổng của $k$ số hạng $x$ là $x^k$, vì $c(x, x) = 1$. Vậy $px = x^p = 1$, và $P$ là một không gian vectơ trên $\mathbb{F}_p$. Ánh xạ $b(x, y) = [x, y]$ là cộng tính: $[x + x', y] = [xx', y] = [x, y][x', y]$, và với các phần tử nằm trong tâm, tích chính là tổng. Nó có $b(x, x) = 1$ và $b(b(x, y), w) = 1$, trong đó 1 là vectơ không.

3. Bắt đầu từ một nhóm $P$. Với cặp của phần 2, tích của phần 1 là $x + y + \frac12b(x, y) = (xy\,c(x, y)^{-1}) + c(x, y) = xy$, vì $c(x, y)$ nằm trong tâm. Bắt đầu từ một cặp Baer. Nhóm của nó có $[x, y] = b(x, y)$ và $[x, y]^{1/2} = \{x, y\}$. Vậy tổng của phần 2 là $xy \cdot (-\{x, y\}) = x + y + \{x, y\} - \{x, y\} = x + y$.
:::

::: solution exr:pgrp-sylow-p-squared
Viết $B = (\mathbb{Z}/p)^p$ cho nhóm cơ sở và cho $t$ sinh ra $\mathbb{Z}/p$ ở trên. Phần tử $t$ hoán vị vòng quanh các tọa độ. Vậy $B$ là nhóm cộng của $R = \mathbb{F}_p[t]/(t^p - 1)$, và $t$ tác động bằng phép nhân với $t$. Trong đặc số $p$, ta có $t^p - 1 = (t - 1)^p$. Vậy các iđêan $(t - 1)^iR$ với $0 \le i \le p$ tạo thành một chuỗi trong đó mỗi bước có chỉ số $p$.

Với $b \in B$, viết theo lối cộng, $[t, b] = tb - b = (t - 1)b$. Nhóm $(t - 1)R$ chuẩn tắc trong $P$, và $P/(t - 1)R$ abel, vì $t$ tác động như phép đồng nhất trên $R/(t-1)R$. Vậy $\gamma_2(P) = (t - 1)R$. Giả sử $\gamma_i(P) = (t - 1)^{i-1}R$ với một $i \ge 2$ nào đó. Một phần tử của $P$ có dạng $at^k$ với $a \in B$, và $[at^k, b] = (t^k - 1)b$ là một bội của $(t - 1)b$. Vậy $\gamma_{i+1}(P) = (t - 1)^iR$. Nhóm này bằng 0 với $i = p$ và khác 0 với $i = p - 1$. Vậy lớp là $p$. Vì $|P| = p^{p+1}$, nhóm này có lớp cực đại.
:::

::: solution exr:pgrp-higman-numbers
Số không gian con có đối chiều $s$ trong một không gian $m$ chiều trên $\mathbb{F}_2$ là $\prod_{i=0}^{s-1} (2^{m-i} - 1)/(2^{i+1} - 1)$. Hàm `Higman` trong `examples/A15/pgroup` cộng các số nguyên $\lceil N/|\mathrm{GL}_r(2)| \rceil$.

| $n$ | $r$ tốt nhất | tổng với mọi $r$ | số nhóm cấp $2^n$ |
| --- | --- | --- | --- |
| 1 | 1 | 1 | 1 |
| 2 | 1 và 2 | 2 | 2 |
| 3 | 2 | 3 | 5 |
| 4 | 2 | 4 | 14 |
| 5 | 3 | 7 | 51 |
| 6 | 4 | 20 | 267 |
| 7 | 4 | 339 | 2328 |
| 8 | 5 | 23646 | 56092 |
| 9 | 5 | 8445532 | 10494213 |
| 10 | 6 | 48675385828 | 49487367289 |
| 11 | 7 | 1773495872887972 | chưa biết |
| 12 | 7 | 1057757010876089922270 | chưa biết |

Theo chứng minh của @thm:pgrp-higman, mỗi tổng là một cận dưới cho số nhóm. Với cấp 1024, nó hơn 98 phần trăm con số thật. Với cấp $2^{11}$, phương pháp này cho ít nhất 1773495872887972 nhóm. Số này thấp hơn cận 1774274800863737 của @sec:pgrp-opening chưa đến một phần nghìn.
:::

::: solution exr:pgrp-lean-frattini
Nhóm này hữu hạn, nên $H$ nằm trong một nhóm con tối đại $M$. Nhóm con Frattini cũng nằm trong $M$. Vậy cả hai nằm trong $M$, và chúng không sinh ra $G$.

```lean
import Mathlib

theorem sup_frattini_ne_top {G : Type*} [Group G] [Finite G]
    (H : Subgroup G) (hH : H ≠ ⊤) : H ⊔ frattini G ≠ ⊤ := by
  -- a maximal subgroup M that contains H
  obtain ⟨M, hM, hHM⟩ := (eq_top_or_exists_le_coatom H).resolve_left hH
  intro h
  have hle : H ⊔ frattini G ≤ M := sup_le hHM (frattini_le_coatom hM)
  exact hM.1 (top_le_iff.mp (h ▸ hle))
```
:::
