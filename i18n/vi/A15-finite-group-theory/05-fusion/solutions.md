---
title: "Lời giải"
source: content/A15-finite-group-theory/05-fusion/solutions.md
source_hash: "0b45b680"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fusn-opening
1. Hàng ấy là "3, 2", "6", "2", như với $S_4$. Nhân tử $\mathbb{Z}/3$ giao hoán với mọi phần tử, nên nó không thêm phép liên hợp nào trong $P$.
2. Các cặp là $r^2$ với $rs$, và $r^2$ với $r^3s$. Các cặp hoán vị khác có cùng kiểu chu trình, tức là $rs$ với $r^3s$ và $s$ với $r^2s$, liên hợp trong $P$.
3. Lớp của $r^2$ trong $S_4$ có ba phần tử. Vậy tâm hóa tử của nó có cấp 8, và không có phần tử nào cấp 3.
:::

::: answer chk:fusn-fusion
1. $P$ là abel, nên $N_G(P)$ kiểm soát fusion. Nếu $P$ gồm các hoán vị giữ cố định điểm 5, thì $N_G(P)$ là nhóm con ổn định $A_4$ của điểm này.
2. Cả hai đều đóng yếu. Nhóm con $V$ chuẩn tắc trong $S_4$. Một liên hợp của $U$ được sinh bởi hai chuyển vị rời nhau, và $P$ chỉ chứa các chuyển vị $s$ và $r^2s$.
3. Có. Phần tử $h \in H$ trong @def:fusn-control cũng nằm trong $K$.
:::

::: answer chk:fusn-focal
1. Với $p = 2$, ta có $P = V_4 = G'$, nên $\operatorname{Foc}_G(P) = P$. Với $p = 3$, ta có $P \cap G' = 1$.
2. $\operatorname{Foc}_G(P) = P \cap G = P$.
3. Ở cuối: $|G : P|$ nguyên tố cùng nhau với $p$, nên $x^{|G : P|} \in F$ kéo theo $x \in F$.
:::

::: answer chk:fusn-alperin
1. Chỉ $Q_1 = P$. Một ánh xạ với $A = P$ đến từ $N_G(P)$. Với $A = 1$, ánh xạ là một thu hẹp của phép đồng nhất trên $P$.
2. Trước hết, $y \in P$ đưa $xz$ đến $x$, vì $[y, x] = z$. Sau đó $g_1$ đưa $x$ đến $z$, $g_2$ đưa $z$ đến $y$, và $x \in P$ đưa $y$ đến $yz$. Các nhóm con là $P$, $V_1$, $V_2$, $P$. Vì $y \in N_G(V_1)$ và $x \in N_G(V_2)$, ta cũng có thể dùng hai bước với $g_1y$ và $xg_2$.
3. Ở hai chỗ. Phần 2 của @lem:fusn-fully-normalized cần rằng $N_P(C)$ là một nhóm con Sylow của $N_G(C)$. Và trong bước $c_w$, nhóm con $Q_1 = C$ phải được chuẩn hóa đầy đủ.
:::

::: answer chk:fusn-essential
1. Trong cả bốn nhóm, cấp chia hết cho 3 nhưng không chia hết cho $3^2$. Vậy có một nhóm con 3-nhúng mạnh khi và chỉ khi 3-nhóm con Sylow không chuẩn tắc. Điều này đúng với $A_4$, $A_5$ và $S_4$, và sai với $S_3$.
2. Không có nhóm nào, vì $P$ là abel. Theo tính chất 2 của @def:fusn-essential, một nhóm con cốt yếu $Q$ sẽ chứa $C_P(Q) = P$.
3. Nhóm tự đẳng cấu của một 2-nhóm cyclic là một 2-nhóm. Vậy $N_G(Q)/QC_G(Q)$ là một 2-nhóm, và nó không có nhóm con 2-nhúng mạnh nào.
:::

::: answer chk:fusn-frobenius
1. Chỉ $D_4$. Trong bốn nhóm còn lại, có hai phần tử của $P$ fusion với nhau mà không liên hợp trong $P$.
2. Nếu $K$ là một $p$-phần bù chuẩn tắc, thì $K \cap P = 1$ và $KP = G$ với cả hai nhân tử chuẩn tắc, nên $G = P \times K$. Ngược lại, cho $G = P \times K$. Khi đó $p$ không là ước của $|K|$, và $K$ là một $p$-phần bù chuẩn tắc.
3. Bước từ 3 đến 4. Định lý Alperin cho một số nhóm con $Q_i$, và ta không biết đó là những nhóm con nào.
:::

::: answer chk:fusn-thompson
1. Ở đây $J(P) = Z(P) = P$. Nhóm $P$ nằm trong tâm của $C_G(P)$, nên $C_G(P)$ là $p$-lũy linh theo @thm:tnsf-burnside. Điều kiện kia nói rằng $N_G(P) = P \times K$, và điều này có nghĩa là $P$ nằm trong tâm của $N_G(P)$. Vậy ta được @thm:tnsf-burnside với $p$ lẻ.
2. Ở đây $P = A_3$. Nhóm $N_G(J(P)) = S_3$ không phải là 3-lũy linh. Nhóm kia, $C_G(Z(P)) = A_3$, là 3-lũy linh.
3. Theo @eq:fusn-orbit-count với $A_1 = 1$ và $p^k = 5$, nó ít nhất là $5^4 = 625$.
:::

::: answer chk:fusn-systems
1. Một. Nhóm $\operatorname{Aut}(P)$ có cấp 2, và $\operatorname{Aut}_P(P) = 1$ phải là một 2-nhóm con Sylow của $\operatorname{Aut}_{\mathcal{F}}(P)$. Vậy $\operatorname{Aut}_{\mathcal{F}}(P) = 1$. Các nhóm con cấp 1 và 2 chỉ có phép đồng nhất là tự đẳng cấu.
2. Điều kiện 1 với $B = P$. Nhóm $\operatorname{Aut}_P(P)$ có cấp 1, còn $\operatorname{Aut}_{\mathcal{F}}(P)$ có cấp 6.
3. Chúng đẳng cấu qua $P \to PK/K$. Cho $g \in G$ biến $AK/K$ thành $BK/K$. Khi đó $gAg^{-1}$ và $B$ là các $p$-nhóm con Sylow của $BK$. Vậy $kgAg^{-1}k^{-1} = B$ với một $k \in K$ nào đó, và $c_{kg}$ và $c_g$ bằng nhau modulo $K$.
:::

::: answer chk:fusn-computing
1. Đó là $P \cap G'$ với $G' = A_6$.
2. Nếu $N_P(Q) = Q$, thì $Q = P$, vì chuẩn hóa tử lớn lên. Và $P$ không bao giờ cốt yếu.
3. Năm phép đối hợp của $P \cong D_4$ fusion với nhau, nhưng trong $P$ chúng tạo thành ba lớp. Vậy $P$ không kiểm soát fusion, và @thm:fusn-frobenius loại trừ một 2-phần bù chuẩn tắc.
:::

## Bài tập

::: solution exr:fusn-sylow-three
Cho $x$ là một 3-chu trình và $P = \{1, x, x^{-1}\}$. Trong $S_4$ và $A_5$, có phần tử đưa $x$ đến $x^{-1}$: với $x = (1\ 2\ 3)$, lấy $(1\ 2)$ trong $S_4$ và $(1\ 2)(4\ 5)$ trong $A_5$. Vậy các lớp fusion là $\{1\}$ và $\{x, x^{-1}\}$. Nhóm con tiêu điểm chứa $x^{-1}x^{-1} = x$, nên nó là $P$. Trong $A_4$, thương theo $V$ là abel cấp 3, và $x$ và $x^{-1}$ có ảnh khác nhau. Vậy có ba lớp fusion, và nhóm con tiêu điểm là 1.
:::

::: solution exr:fusn-focal-symmetric
1. Nhóm con hoán tử của $S_5$ là $A_5$. Các hoán vị chẵn trong $P$ là $1, r^2, rs, r^3s$. Vậy $P \cap A_5 = V$, và đây là kết quả của @ex:fusn-focal-five.
2. Theo @thm:fusn-focal, $\operatorname{Foc}_{S_6}(P_1) = P_1 \cap A_6$. Ánh xạ đưa $u \in P$ đến $u$ nếu $u$ chẵn và đến $u(5\ 6)$ nếu $u$ lẻ là một đồng cấu đơn ánh $P \to P_1 \cap A_6$. Cả hai nhóm có cấp 8. Vậy nhóm con tiêu điểm đẳng cấu với $D_4$.
:::

::: solution exr:fusn-normal-sylow
Ta có $N_G(P) = G$, và $G$ kiểm soát fusion. Nếu $W \trianglelefteq G$, thì $W$ là liên hợp duy nhất của nó. Ngược lại, cho $W$ đóng yếu và $g \in G$. Khi đó $gWg^{-1} \le gPg^{-1} = P$, nên $gWg^{-1} = W$.
:::

::: solution exr:fusn-semidihedral
1. Từ $srs = r^3$, ta được $(r^is)^2 = r^{4i}$. Vậy $r^is$ có cấp 2 đúng khi $i$ chẵn. Các phần tử cấp 2 là $r^4$ và $s, r^2s, r^4s, r^6s$. Phần tử thứ nhất nằm trong tâm. Phép liên hợp bởi $r$ cho $rsr^{-1} = r^{-2}s$, nên bốn phần tử còn lại là một lớp.
2. Theo định lý Sylow, mỗi phần tử cấp 2 của $G$ liên hợp với một phần tử trong $P$. Vậy $G$ có một hoặc hai lớp. Cả hai số đều xảy ra: số thứ nhất với $M_{11}$ trong @ex:fusn-m11, số thứ hai với $G = P$.
3. Ma trận $-I$ nằm trong tâm, nên nó tạo thành một lớp riêng. Một phần tử $g \ne \pm I$ với $g^2 = I$ chéo hóa được với các trị riêng 1 và $-1$. Mọi phần tử như thế liên hợp với nhau. Vậy có hai lớp.
:::

::: solution exr:fusn-index-p
1. Một nhóm con chuẩn tắc chỉ số $p$ chứa $O^p(G)$ theo @exr:tnsf-kernel, nên $O^p(G) \ne G$. Nếu $O^p(G) \ne G$, thì $p$-nhóm $G/O^p(G) \ne 1$ có một nhóm con chuẩn tắc chỉ số $p$ (@lem:pgrp-basic), và nghịch ảnh của nó chuẩn tắc và có chỉ số $p$ trong $G$. Sự tương đương với nhóm con tiêu điểm là @cor:fusn-abelian-quotient.
2. Cho $M \trianglelefteq G$ là nhóm con sao cho $G/M$ là $p$-thương abel lớn nhất. Khi đó $O^p(G) \le M$, nên $R \le P \cap M$. Ta cũng có $\operatorname{Foc}_G(P) \le G' \cap P \le P \cap M$. Vì $G = PM$ và $|G : M| = |P : \operatorname{Foc}_G(P)|$, ta suy ra $P \cap M = \operatorname{Foc}_G(P)$. Vậy $P'R \le \operatorname{Foc}_G(P)$. Mặt khác, $G = P\,O^p(G)$, vì chỉ số của $PO^p(G)$ nguyên tố cùng nhau với $p$ và là một lũy thừa của $p$. Vậy $G/O^p(G) \cong P/R$. Thương abel lớn nhất của $P/R$ là $P/P'R$. Đây là một $p$-thương abel của $G$, nên $|P : P'R| \le |P : \operatorname{Foc}_G(P)|$. Do đó hai nhóm bằng nhau.
3. Với $D_4$, ta có $R = 1$ và $\operatorname{Foc}_G(P) = P' = \{1, r^2\}$. Với $S_4$, ta có $O^2(G) = A_4$, $R = V$, $P' = \{1, r^2\}$ và $\operatorname{Foc}_G(P) = V$. Với $\mathrm{GL}_3(2)$, ta có $\operatorname{Foc}_G(P) = P$, nên $O^2(G) = G$ và $R = P$, còn $P'$ có cấp 2.
:::

::: solution exr:fusn-dihedral
Cho $P = \langle r, s \rangle$ với $r$ có cấp $2^{n-1} \ge 4$ và $srs = r^{-1}$. Khi đó $P' = \langle r^2 \rangle$. Các phần tử cấp 2 là $z = r^{2^{n-2}}$, các phần tử $r^{2i}s$, và các phần tử $r^{2i+1}s$. Hai tập cuối là các lớp của $P$. Vì $n \ge 3$, $z \in P'$.

Theo @cor:fusn-abelian-quotient, ta có $\operatorname{Foc}_G(P) = P$. Ta xét các phần tử sinh $x^{-1}y$ modulo $P'$. Nếu $x$ và $y$ có cấp lớn hơn 2, thì chúng là các lũy thừa của $r$ và sinh ra cùng một nhóm con. Vậy các số mũ của chúng cùng chẵn hoặc cùng lẻ, và $x^{-1}y \in P'$. Giả sử $s$ không fusion với $z$. Khi đó chỉ $z$ có thể fusion với $rs$, hoặc chỉ $s$ có thể fusion với $rs$. Vậy các phần tử sinh đến từ các phần tử cấp 2, xét modulo $P'$, nằm trong $\{1, rs\}$ hoặc trong $\{1, r\}$. Do đó nhóm con tiêu điểm nằm trong một nhóm con chỉ số 2, mâu thuẫn. Tương tự, $rs$ fusion với $z$. Vậy mọi phần tử cấp 2 của $P$ fusion với nhau, và mỗi phần tử cấp 2 của $G$ liên hợp với một trong số chúng.
:::

::: solution exr:fusn-trivial-intersection
Cho $A \le P$ và $gAg^{-1} \le P$. Nếu $A = 1$, ta lấy $h = 1$. Nếu $A \ne 1$, thì $gAg^{-1} \ne 1$ nằm trong $P \cap gPg^{-1}$. Vậy $gPg^{-1} = P$ và $g \in N_G(P)$. Một ví dụ là $G = A_5$ và $p = 2$. Năm 2-nhóm con Sylow đẳng cấu với $V_4$, và mỗi nhóm giữ cố định một trong năm điểm và không điểm nào khác. Hai nhóm bất kỳ trong số đó chỉ giao nhau ở 1.
:::

::: solution exr:fusn-extensions
1. Nếu $K$ và $L$ là các $p$-phần bù chuẩn tắc của $G$ và $H$, thì $K \times L$ là một $p$-phần bù chuẩn tắc của $G \times H$.
2. Lấy $G = S_3$ và $N = A_3$. Nhóm $N$ là một 3-nhóm, và $G/N$ có cấp 2. Cả hai là 3-lũy linh. Nhưng $G$ không có nhóm con chuẩn tắc nào cấp 2.
3. Đặt $Z = Z(G)$, và cho $K/Z$ là $p$-phần bù chuẩn tắc của $G/Z$. Khi đó $p$-nhóm con Sylow $Z_p$ của $Z$ là một $p$-nhóm con Sylow của $K$, và nó nằm trong tâm. Theo @thm:schz-abelian, $K = Z_p \times L$. Ở đây $L$ là tập các phần tử có cấp nguyên tố cùng nhau với $p$ trong $K$, nên $L \trianglelefteq G$. Chỉ số $|G : L| = |G : K|\,|Z_p|$ là một lũy thừa của $p$.
:::

::: solution exr:fusn-residual
Cho $K$ là một $p$-phần bù chuẩn tắc. Khi đó $K$ là tập tất cả các phần tử có cấp nguyên tố cùng nhau với $p$, và các phần tử này sinh ra $O^p(G)$. Vậy $O^p(G) = K$. Ngược lại, cho $|O^p(G)|$ nguyên tố cùng nhau với $p$. Thương $G/O^p(G)$ là một $p$-nhóm, nên $O^p(G)$ là một $p$-phần bù chuẩn tắc.
:::

::: solution exr:fusn-nilpotent
Nếu $G$ là lũy linh, thì nó là tích trực tiếp của các nhóm con Sylow của nó (@thm:solv-finite-nilpotent). Tích của các $q$-nhóm con Sylow với $q \ne p$ là một $p$-phần bù chuẩn tắc. Ngược lại, cho $K_p$ là một $p$-phần bù chuẩn tắc với mỗi ước nguyên tố $p$ của $|G|$. Cấp của $\bigcap_p K_p$ nguyên tố cùng nhau với mọi ước nguyên tố của $|G|$, nên giao này là 1. Vậy $G$ đẳng cấu với một nhóm con của tích các $p$-nhóm $G/K_p$. Tích này là lũy linh, và các nhóm con của nó cũng vậy.
:::

::: solution exr:fusn-cyclic-two
Cho $Q$ là một 2-nhóm con. Nó là cyclic, cấp $2^k$. Nhóm $N_G(Q)/C_G(Q)$ đẳng cấu với một nhóm con của $\operatorname{Aut}(Q)$. Nhóm này có cấp $2^{k-1}$ nếu $k \ge 1$, và cấp 1 nếu $k = 0$ (@prop:hom-aut-cyclic). Vậy mệnh đề 3 của @thm:fusn-frobenius đúng. Với $p = 3$, nhóm $\operatorname{Aut}(\mathbb{Z}/3^k)$ có cấp $2 \cdot 3^{k-1}$, và số này không phải là một lũy thừa của 3. Nhóm $S_3$ là một ví dụ.
:::

::: solution exr:fusn-embedded-normalizers
1. Cho $n \in N_H(Q)$. Khi đó $Q = nQn^{-1}$ nằm trong $M \cap nMn^{-1}$, nên $p$ là ước của cấp của nhóm này. Do đó $n \in M$.
2. Cho $x \in M$ có cấp $p$. Khi đó $C_H(x) \le N_H(\langle x \rangle) \le M$ theo phần 1.
3. Đặt $O = O_p(H)$, và cho $T$ là một $p$-nhóm con Sylow của $M$, nên $T \ne 1$. Theo phần 1 và chứng minh của @lem:fusn-embedded, $T$ là một $p$-nhóm con Sylow của $H$. Vậy $O \le T \le M$. Nếu $O \ne 1$, thì $H = N_H(O) \le M$ theo phần 1, mâu thuẫn.
:::

::: solution exr:fusn-minimal
Theo mệnh đề 3 của @thm:fusn-frobenius, có một $p$-nhóm con $R$ sao cho $N_G(R)/C_G(R)$ không phải là một $p$-nhóm. Nếu $N_G(R) < G$, thì $N_G(R)$ là $p$-lũy linh. Theo định lý ấy cho nhóm này và nhóm con chuẩn tắc $R$ của nó, thương là một $p$-nhóm, mâu thuẫn. Vậy $R \trianglelefteq G$.

Cấp của $G/C_G(R)$ chia hết cho một số nguyên tố $q \ne p$. Vậy có một phần tử $y \in G$ có cấp là một lũy thừa của $q$ và không nằm trong $C_G(R)$. Nếu $R\langle y \rangle < G$, thì nhóm này là $p$-lũy linh. $p$-phần bù chuẩn tắc của nó có cấp bằng cấp của $\langle y \rangle$ và chứa $y$, nên nó là $\langle y \rangle$. Cả $R$ và $\langle y \rangle$ chuẩn tắc và chỉ giao nhau ở 1, nên $y$ giao hoán với mọi phần tử của $R$, mâu thuẫn. Vậy $G = R\langle y \rangle$, và ta lấy $P = R$ và $Q = \langle y \rangle$.

Các ví dụ là $A_4$ và $\mathrm{SL}_2(3)$ với $p = 2$, và $S_3$ với $p = 3$.
:::

::: solution exr:fusn-essential-s6
Đặt $r = (1\ 2\ 3\ 4)$, $s = (1\ 3)$ và $t = (5\ 6)$. Khi đó $|P| = 16$ và $Z(P) = \{1, r^2, t, r^2t\}$. Một nhóm con cốt yếu $Q$ chứa $C_P(Q) \ge Z(P)$. Thương $P/Z(P)$ đẳng cấu với $V_4$. Vậy $Q$ là $Z(P)$, một trong ba nhóm con cấp 8, hoặc $P$. Ta biết $Q \ne P$. Với $Q = Z(P)$, ta có $C_P(Q) = P \not\le Q$. Các nhóm con cấp 8 chuẩn tắc trong $P$, nên chúng được chuẩn hóa đầy đủ. Chúng là
$$
Q_1 = V \times \langle t \rangle, \qquad Q_2 = U \times \langle t \rangle, \qquad Q_3 = \langle r \rangle \times \langle t \rangle .
$$
Cả ba là abel và bằng tâm hóa tử của chúng trong $P$.

*$Q_3$ không cốt yếu.* Nhóm $\mathbb{Z}/4 \times \mathbb{Z}/2$ có bốn phần tử cấp 4. Nó được sinh bởi một phần tử trong số đó và một phần tử cấp 2 không phải là bình phương của phần tử ấy. Có $4 \cdot 2 = 8$ cặp như thế, nên nhóm tự đẳng cấu có cấp 8. Vậy $N_G(Q_3)/C_G(Q_3)$ là một 2-nhóm.

*$Q_1$ là cốt yếu.* Chuyển vị duy nhất trong $Q_1$ là $t$. Vậy $N_G(Q_1) \le C_G(t) = S_4 \times \langle t \rangle$, và trong nhóm này $Q_1$ chuẩn tắc. Vậy chuẩn hóa tử có cấp 48. Tâm hóa tử của $Q_1$ là $Q_1$, và thương là $S_4/V \cong S_3$. Nhóm này có một nhóm con 2-nhúng mạnh.

*$Q_2$ là cốt yếu.* Nhóm $Q_2$ được sinh bởi các chuyển vị $(1\ 3)$, $(2\ 4)$ và $(5\ 6)$ của nó. Chuẩn hóa tử của nó gồm các phần tử của $S_6$ hoán vị ba tập $\{1, 3\}$, $\{2, 4\}$, $\{5, 6\}$ với nhau. Đây là $S_2 \wr S_3$, có cấp 48. Tâm hóa tử là $Q_2$, và thương lại là $S_3$.
:::

::: solution exr:fusn-psl
Cấp của $\mathrm{PSL}_2(p)$ là $p(p^2 - 1)/2$ với $p$ lẻ và là 6 với $p = 2$. Vậy $|P| = p$, và $P$ là abel. Theo @def:fusn-essential, không có nhóm con cốt yếu nào.

Cho $p$ lẻ, và cho $P$ gồm các ma trận $u_t$ có các số 1 trên đường chéo và $t$ ở góc trên bên phải, modulo $\pm I$. Chuẩn hóa tử của nó gồm các ma trận tam giác trên. Một ma trận với đường chéo $a, a^{-1}$ biến $u_t$ thành $u_{a^2t}$. Theo @thm:fusn-abelian, $N_G(P)$ kiểm soát fusion. Vậy $u_t$ và $u_{t'}$ với $t, t' \ne 0$ fusion với nhau khi và chỉ khi $t'/t$ là một bình phương. Có ba lớp fusion, với các cỡ 1, $(p - 1)/2$ và $(p - 1)/2$.
:::

::: solution exr:fusn-burnside
1. Theo @thm:fusn-abelian, nhóm con $N_G(P)$ kiểm soát fusion trong $P$. Các phần tử của $N_G(P) = C_G(P)$ tác động trên $P$ như phép đồng nhất. Vậy mỗi ánh xạ trong fusion là một phép bao hàm, và $P$ kiểm soát fusion. Theo @thm:fusn-frobenius, $G$ là $p$-lũy linh.
2. Nhóm $N_G(P)/C_G(P)$ đẳng cấu với một nhóm con của $\mathrm{GL}_2(p)$, và $\mathrm{GL}_2(p)$ có cấp $p(p-1)^2(p+1)$ (@prop:syl-gl-order). Cấp của $N_G(P)/C_G(P)$ nguyên tố cùng nhau với $p$, vì $P \le C_G(P)$. Cho $\ell$ là một ước nguyên tố của cấp này. Khi đó $\ell > p$, nên $\ell$ là ước của $p + 1$ và $\ell = p + 1$. Với $p$ lẻ, số này là chẵn và lớn hơn 2, mâu thuẫn. Vậy $N_G(P) = C_G(P)$, và ta dùng phần 1. Với $p = 2$, nhóm $A_4$ là một phản ví dụ.
:::

::: solution exr:fusn-patterns
Với $P = D_4$, các nhóm con có $C_P(Q) \le Q$ là $V$, $U$, $\langle r \rangle$ và $P$. Các nhóm $\operatorname{Aut}(\langle r \rangle)$ và $\operatorname{Aut}(P)$ là 2-nhóm, nên chỉ có một cách chọn cho mỗi nhóm con trong hai nhóm con này. Các nhóm $\operatorname{Aut}(V)$ và $\operatorname{Aut}(U)$ đẳng cấu với $S_3$, và $\operatorname{Aut}_P(Q)$ có cấp 2. Vậy có hai cách chọn cho $V$ và hai cho $U$.

Với $P = Q_8$, các nhóm con là ba nhóm con cyclic cấp 4 và $P$. Mỗi nhóm con cyclic cho một cách chọn. Nhóm $\operatorname{Aut}(P)$ có cấp 24 và đẳng cấu với $S_4$, và $\operatorname{Aut}_P(P) \cong V_4$. Vậy $B_P$ là $V_4$ hoặc $A_4$.

Chương trình `Patterns` trong `examples/A15/fusion` liệt kê các cách chọn và tính các lớp. Bảng cho thấy cỡ của các lớp phần tử khác 1.

| $P$ | Các nhóm $B_Q$ lớn hơn | Các lớp cấp 2 | Các lớp cấp 4 | Một nhóm |
| --- | --- | --- | --- | --- |
| $D_4$ | không có | 1, 2, 2 | 2 | $D_4$ |
| $D_4$ | $V$ | 2, 3 | 2 | $S_4$ |
| $D_4$ | $U$ | 2, 3 | 2 | $S_4$ |
| $D_4$ | $V$ và $U$ | 5 | 2 | $\mathrm{GL}_3(2)$ |
| $Q_8$ | không có | 1 | 2, 2, 2 | $Q_8$ |
| $Q_8$ | $P$ | 1 | 6 | $\mathrm{SL}_2(3)$ |

Kiểu thứ hai và kiểu thứ ba khác nhau bởi một tự đẳng cấu của $D_4$ đổi chỗ $V$ và $U$. Vậy sai khác các tự đẳng cấu, có ba kiểu với $D_4$ và hai kiểu với $Q_8$.
:::

::: solution exr:fusn-lean
1. Cho $y = gxg^{-1}$. Theo @thm:schz-existence, nhóm con chuẩn tắc $P$ có một phần bù $K$, nên $g = hu$ với $h \in K$ và $u \in P$. Vì $P$ là abel, $y = huxu^{-1}h^{-1} = hxh^{-1}$. Cấp của $h$ là ước của $|K|$, và $|K|$ nguyên tố cùng nhau với $p$.
2. Giả thiết rằng $g$ và $h$ nằm trong một lớp kề là mệnh đề $g^{-1}h \in P$, và ta dùng việc phần tử này giao hoán với $x$.

```lean
import Mathlib

theorem conj_eq_of_same_coset {G : Type*} [Group G] (P : Subgroup G)
    (hP : ∀ a ∈ P, ∀ b ∈ P, a * b = b * a) {g h x : G}
    (hgh : g⁻¹ * h ∈ P) (hx : x ∈ P) : g * x * g⁻¹ = h * x * h⁻¹ := by
  have hc := hP _ hgh _ hx
  calc g * x * g⁻¹ = g * (x * (g⁻¹ * h)) * h⁻¹ := by group
    _ = g * ((g⁻¹ * h) * x) * h⁻¹ := by rw [hc]
    _ = h * x * h⁻¹ := by group
```
:::
