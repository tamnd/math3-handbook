---
title: "Định lý Thompson"
source: content/A15-finite-group-theory/05-fusion/07-fusn-thompson.md
source_hash: "1d8a58eb"
translator: agent
reviewed_by: ""
---

Để dùng định lý Frobenius, ta phải biết chuẩn hóa tử của nhiều nhóm con. Thompson tìm ra rằng với $p$ lẻ, hai nhóm con là đủ: chuẩn hóa tử của $J(P)$ và tâm hóa tử của $Z(P)$. Ở đây $J(P)$ là nhóm con được sinh bởi các nhóm con abel có cấp lớn nhất của $P$ (@def:pgrp-thompson-subgroup). Với $p = 2$, điều này sai.

::: example ex:fusn-s4-fails (Nhóm $S_4$ tại số nguyên tố 2)
Cho $G = S_4$ và $P = D_4$. Các nhóm con abel lớn nhất của $P$ có cấp 4, và có ba nhóm con như thế: $V$, $U$ và $\langle r \rangle$. Chúng sinh ra $J(P) = P$, và $N_G(P) = P$. Tâm của $P$ là $\langle r^2 \rangle$, và $C_G(r^2) = P$. Vậy cả hai nhóm con đều là 2-nhóm, và chúng là 2-lũy linh. Nhưng $S_4$ không phải là 2-lũy linh.
:::

Số nguyên tố 2 có gì đặc biệt? Chứng minh dưới đây quy về một nhóm giống như $S_4$. Ở đó, một nhóm nhỏ tác động lên $V$ và giữ cố định nhiều vectơ. Với $p$ lẻ, một tác động không bao giờ giữ cố định nhiều như thế. Ta bắt đầu với phép đếm này.

## Đếm các vectơ bất động

::: lemma lem:fusn-fixed-vectors (Các vectơ bất động) {lean="none: không có trong Mathlib"}
Cho $p \ne q$ là các số nguyên tố. Cho $E$ là một $q$-nhóm abel sơ cấp, và cho $A \ne 1$ là một $p$-nhóm abel tác động trung thành lên $E$ bằng các tự đẳng cấu. Cho tích nửa trực tiếp $E \rtimes A$ tác động bằng các tự đẳng cấu lên một $p$-nhóm abel $V$ sao cho $E$ tác động trung thành lên $V$. Khi đó
$$
|V : C_V(A)| \ge |A| ,
$$ {#eq:fusn-count}
và với $p$ lẻ, bất đẳng thức là ngặt.
:::

Kế hoạch là: ta chọn một phần $E_1$ của $E$ mà $A$ tác động bất khả quy lên đó. Khi đó thương $A/A_1$ theo các phần tử giao hoán với mọi phần tử của $E_1$ là cyclic, có cấp $p^k$. Ta so sánh các vectơ được $A_1$ giữ cố định với các vectơ được $A$ giữ cố định. Nhóm $E_1$ tách chúng thành các không gian riêng, và $A/A_1$ hoán vị các không gian này theo các quỹ đạo có độ dài $p^k$. Một vectơ bất động được xác định bởi một trong $p^k$ thành phần của nó, nên có ít vectơ bất động. Một phép quy nạp xử lý $A_1$.

::: proof
*Bước 1. Cho $B \le A$ và $x \in C_E(B)$. Nếu $x$ giữ cố định mỗi phần tử của $C_V(B)$, thì $x = 1$.* Nhóm $\langle x \rangle$ có cấp 1 hoặc $q$, nên tác động của nó lên $V$ là tác động nguyên tố cùng nhau. Theo @cor:schz-abelian-split, $V = [V, x] \times C_V(x)$. Ở đây $[V, x]$ là nhóm con được sinh bởi các phần tử $v^{-1}\,{}^xv$. Vì $x$ giao hoán với mọi phần tử của $B$, nhóm $B$ biến $[V, x]$ vào chính nó. Các điểm bất động của $B$ ở đó nằm trong $C_V(B) \le C_V(x)$, và $[V, x] \cap C_V(x) = 1$. Vậy $p$-nhóm $B$ chỉ có một điểm bất động trên $p$-nhóm $[V, x]$. Theo @prop:act-fixed-points-mod-p, cấp của $[V, x]$ nguyên tố cùng nhau với $p$, nên $[V, x] = 1$. Do đó $x$ giữ cố định mọi phần tử của $V$. Vì $E$ tác động trung thành, $x = 1$.

*Bước 2. Cách chọn $E_1$.* Ta xem $E$ như một biểu diễn của $A$ trên $\mathbb{F}_q$. Vì $q$ không là ước của $|A|$, @thm:msk-maschke cho một phân tích $E = E_1 \oplus \dots \oplus E_m$ thành các biểu diễn con bất khả quy. Tác động của $A$ là trung thành và $A \ne 1$, nên $A$ tác động không tầm thường lên một trong các biểu diễn con ấy, chẳng hạn lên $E_1$. Đặt $A_1 = C_A(E_1)$, nên $A_1 < A$.

Các tự đồng cấu của $E_1$ đến từ $A$ sinh ra một vành giao hoán hữu hạn $R$. Nếu $f \in R$ và $f \ne 0$, thì $\ker f$ là một biểu diễn con khác $E_1$, nên $\ker f = 0$. Vậy $f$ là một song ánh, và một lũy thừa nào đó của $f$ là 1. Do đó $R$ là một trường. Nhóm $A/A_1$ đẳng cấu với một nhóm con của $R^\times$, và nó là cyclic theo @prop:fab-field-cyclic. Gọi $p^k$ là cấp của nó, $k \ge 1$.

*Bước 3. Một không gian mà $E_1$ tác động trung thành lên đó.* Nhóm $A_1$ được $A$ chuẩn hóa, và mọi phần tử của $E_1$ giao hoán với mọi phần tử của $A_1$. Vậy $A$ và $E_1$ biến $C_V(A_1)$ vào chính nó, và điều này cũng đúng với
$$
W = \{ v \in C_V(A_1) : v^p = 1 \} .
$$
Đây là một không gian vectơ trên $\mathbb{F}_p$. Ta khẳng định rằng $E_1$ tác động trung thành lên nó. Cho $x \in E_1$ giữ cố định mọi phần tử của $W$, và đặt $Y = C_V(A_1)$. Ta lại có $Y = [Y, x] \times C_Y(x)$. Nếu $[Y, x] \ne 1$, thì nó chứa một phần tử cấp $p$. Phần tử này nằm trong $W$, nhưng $x$ không giữ cố định nó, mâu thuẫn. Vậy $x$ giữ cố định mọi phần tử của $Y = C_V(A_1)$, và Bước 1 với $B = A_1$ cho $x = 1$.

*Bước 4. Các không gian riêng.* Cho $F$ là một trường chứa $\mathbb{F}_p$ và một nghiệm $\zeta$ của $1 + T + \cdots + T^{q-1}$ (@cor:rquo-root-exists). Vì $q \ne 0$ trong $F$, ta có $\zeta \ne 1$, nên $\zeta$ có cấp $q$. Đặt $W_F = F \otimes W$. Các vectơ được $A$ giữ cố định là các nghiệm của một hệ phương trình tuyến tính có hệ số trong $\mathbb{F}_p$. Vậy số chiều của không gian này là như nhau với $W$ trên $\mathbb{F}_p$ và với $W_F$ trên $F$. Các phần tử của $E_1$ giao hoán với nhau, và chúng thỏa mãn $x^q = 1$. Đa thức $T^q - 1$ có $q$ nghiệm khác nhau trong $F$, nên mỗi $x \in E_1$ chéo hóa được trên $W_F$. Như trong @thm:inv-simultaneous-diagonal, $W_F$ là tổng trực tiếp của các không gian riêng chung
$$
W_\chi = \{ w \in W_F : xw = \chi(x)w \text{ với mọi } x \in E_1 \}, \qquad \chi : E_1 \to F^\times \text{ là một đồng cấu} .
$$
Vì $E_1 \ne 1$ tác động trung thành, có một $\chi \ne 1$ với $W_\chi \ne 0$. Một phần tử $a \in A$ biến $W_\chi$ lên toàn bộ $W_{\chi'}$ với $\chi'(x) = \chi(a^{-1}xa)$.

Giả sử $a$ giữ cố định $\chi$. Khi đó $\chi$ tầm thường trên tập $\{x^{-1} \cdot axa^{-1} : x \in E_1\}$. Tập này là một biểu diễn con của $E_1$, vì $A$ là abel. Vì $\chi \ne 1$, nó không phải là $E_1$, nên nó là 1. Điều này có nghĩa là $a \in A_1$. Do đó quỹ đạo của $\chi$ dưới $A/A_1$ gồm $p^k$ đồng cấu.

Cho $X$ là tổng của $p^k$ không gian $W_{\chi'}$ trong quỹ đạo này, và $d = \dim W_\chi \ge 1$. Nhóm $A/A_1$ hoán vị bắc cầu các hạng tử của $X$. Một vectơ của $X$ được $A$ giữ cố định được xác định bởi thành phần của nó trong $W_\chi$. Vậy các vectơ bất động trong $X$ tạo thành một không gian có số chiều không quá $d$, và $\dim X = p^kd$. Các không gian riêng khác tạo thành một phần bù của $X$ mà $A$ biến vào chính nó. Do đó
$$
\dim W - \dim C_W(A) \ge p^kd - d \ge p^k - 1 .
$$

*Bước 5. Phép đếm.* Nhóm $W/C_W(A)$ đẳng cấu với một nhóm con của $C_V(A_1)/C_V(A)$. Vậy
$$
|C_V(A_1) : C_V(A)| \ge p^{\,p^k - 1} \ge p^k .
$$ {#eq:fusn-orbit-count}
Ở đây $p^k - 1 \ge k$, và dấu bằng chỉ xảy ra khi $p^k = 2$. Với $p$ lẻ, bất đẳng thức là ngặt.

Ta kết thúc bằng quy nạp theo $|A|$. Nếu $A_1 = 1$, thì $|A| = p^k$ và $C_V(A_1) = V$, nên @eq:fusn-orbit-count là khẳng định cần chứng minh. Nếu $A_1 \ne 1$, thì $E \rtimes A_1$ thỏa mãn các giả thiết, và $|V : C_V(A_1)| \ge |A_1|$ theo giả thiết quy nạp. Ta nhân với @eq:fusn-orbit-count và được $|V : C_V(A)| \ge |A_1|\,p^k = |A|$, với bất đẳng thức ngặt khi $p$ lẻ.
:::

::: example ex:fusn-count (Dấu bằng với $p = 2$)
Cho $S_3 = \mathrm{GL}_2(2)$ tác động lên $V = \mathbb{F}_2^2$. Ở đây $E = A_3$, $q = 3$, và $A$ có cấp 2. Một phần tử cấp 2 giữ cố định hai trong bốn vectơ. Vậy $|V : C_V(A)| = 2 = |A|$, và dấu bằng xảy ra trong @eq:fusn-count.

Với $p = 3$, cho $E$ là nhóm các ma trận đường chéo cỡ 3 với các phần tử $\pm 1$ và định thức 1. Nhóm $A$ cấp 3 hoán vị các tọa độ của $V = \mathbb{F}_3^3$ theo một chu trình. Các vectơ bất động là $(t, t, t)$. Vậy $|V : C_V(A)| = 9 > 3$. Đây là giá trị nhỏ nhất mà @eq:fusn-orbit-count cho phép, $3^{3 - 1}$.
:::

## Định lý

::: theorem thm:fusn-thompson (Định lý Thompson về p-phần bù chuẩn tắc) {lean="none: không có trong Mathlib"}
Cho $p$ là một số nguyên tố lẻ và $P$ là một $p$-nhóm con Sylow của một nhóm hữu hạn $G$. Nếu $N_G(J(P))$ và $C_G(Z(P))$ là $p$-lũy linh, thì $G$ là $p$-lũy linh.
:::

Kế hoạch là: ta lấy một phản ví dụ $G$ có cấp nhỏ nhất. Khi đó mọi nhóm con thực sự chứa $P$ là $p$-lũy linh, và thương theo $p$-nhóm con chuẩn tắc lớn nhất $Q$ cũng vậy. Từ đó, ta tìm ra cấu trúc của $G$. Nó là một tích của $P$ và một nhóm con chuẩn tắc $K$ nữa, và $K/Q$ là một $q$-nhóm abel sơ cấp. Một nhóm con abel $A$ của $P$ có cấp lớn nhất mà không nằm trong $Q$ tác động lên $Z(Q)$. Vì $A$ có cấp lớn nhất, nó giữ cố định nhiều phần tử của $Z(Q)$, còn @lem:fusn-fixed-vectors nói rằng nó giữ cố định ít phần tử. @fig:fusn-thompson cho thấy các bước.

::: figure fig:fusn-thompson {fig=a15-fusn-thompson width=1.0}
Sự quy về trong chứng minh. Bên trái: một dãy chuẩn tắc của phản ví dụ có cấp nhỏ nhất, với $Q = O_p(G)$ và $V = Z(Q)$. Bên phải: hai ước lượng cho chỉ số của $C_V(A)$ trong $V$. Chúng mâu thuẫn với nhau khi $p$ lẻ, và chúng phù hợp với nhau khi $G = S_4$ và $p = 2$.
:::

::: proof
Với $P = 1$, nhóm $G$ là $p$-phần bù chuẩn tắc của chính nó. Cho $G$ là một phản ví dụ có cấp nhỏ nhất. Khi đó $P \ne 1$, nên $J(P) \ne 1$ và $Z(P) \ne 1$. Ta dùng @lem:fusn-inherit mà không nhắc lại.

*Bước 1. Nếu $P \le H < G$, thì $H$ là $p$-lũy linh.* Các nhóm $N_H(J(P))$ và $C_H(Z(P))$ là các nhóm con của các nhóm $p$-lũy linh. Vậy $H$ thỏa mãn các giả thiết, và nó nhỏ hơn $G$.

*Bước 2. $O_p(G) \ne 1$.* Theo @thm:fusn-frobenius, có một $p$-nhóm con $Q_1 \ne 1$ sao cho $N = N_G(Q_1)$ không phải là $p$-lũy linh. Trong tất cả các nhóm con như thế, ta chọn $Q_1$ sao cho lũy thừa của $p$ trong $|N|$ là lớn nhất có thể. Theo @lem:fusn-fully-normalized, ta có thể thay $Q_1$ bằng một liên hợp nằm trong $P$ và được chuẩn hóa đầy đủ. Vậy $S = N_P(Q_1)$ là một $p$-nhóm con Sylow của $N$, và $S \ge Q_1$ khác 1.

Nếu $S = P$, thì $P \le N$. Theo Bước 1, $N = G$, nên $Q_1$ chuẩn tắc trong $G$, và bước này xong.

Giả sử $S < P$. Khi đó $N \ne G$. Chuẩn hóa tử lớn lên, nên $N_P(S) > S$. Các nhóm $J(S)$ và $Z(S)$ là các nhóm con đặc trưng của $S$ và khác 1. Vậy $N_P(S)$ nằm trong $N_G(J(S))$ và trong $N_G(Z(S))$. Cấp của hai chuẩn hóa tử này chia hết cho một lũy thừa của $p$ lớn hơn lũy thừa cao nhất của $p$ là ước của $|N|$. Theo cách chọn $Q_1$, chúng là $p$-lũy linh. Vậy $N_N(J(S))$ và $C_N(Z(S))$ là $p$-lũy linh. Nhóm $N$ nhỏ hơn $G$ và thỏa mãn các giả thiết của định lý với nhóm con Sylow $S$ của nó. Vậy $N$ là $p$-lũy linh, mâu thuẫn.

*Bước 3. $O_{p'}(G) = 1$.* Đặt $M = O_{p'}(G)$, và viết $\bar G = G/M$. Ánh xạ $P \to \bar P$ là một đẳng cấu. Vậy nó đưa $J(P)$ đến $J(\bar P)$ và $Z(P)$ đến $Z(\bar P)$.

Cho $Y$ là nghịch ảnh của $N_{\bar G}(J(\bar P))$. Ảnh $J(\bar P)$ là $J(P)M/M$. Vậy $J(P)M$ chuẩn tắc trong $Y$, và $J(P)$ là một $p$-nhóm con Sylow của nó. Lập luận Frattini cho $Y = M\,N_Y(J(P))$. Vậy $N_{\bar G}(J(\bar P))$ là ảnh của một nhóm con của $N_G(J(P))$, và nó là $p$-lũy linh.

Cho $Y$ là nghịch ảnh của $C_{\bar G}(Z(\bar P))$. Nhóm $Z(P)M$ chuẩn tắc trong $Y$, và tương tự $Y = M\,N_Y(Z(P))$. Với $g \in N_Y(Z(P))$ và $z \in Z(P)$, hoán tử $[g, z]$ nằm trong $M \cap Z(P) = 1$. Vậy $N_Y(Z(P)) \le C_G(Z(P))$, và $C_{\bar G}(Z(\bar P))$ là $p$-lũy linh.

Nếu $M \ne 1$, thì $\bar G$ nhỏ hơn $G$, nên nó có một $p$-phần bù chuẩn tắc $L/M$. Cấp của $L$ nguyên tố cùng nhau với $p$, và $L$ là một $p$-phần bù chuẩn tắc của $G$. Đây là một mâu thuẫn.

*Bước 4. Thương theo $Q = O_p(G)$ là $p$-lũy linh, và $Q < P$.* Nếu $Q = P$, thì $J(P)$ là nhóm con đặc trưng của nhóm con chuẩn tắc $P$. Vậy $G = N_G(J(P))$ là $p$-lũy linh, mâu thuẫn. Do đó $Q < P$.

Đặt $\bar G = G/Q$ và $\bar P = P/Q \ne 1$. Cho $J_1$ và $Z_1$ là các nghịch ảnh của $J(\bar P)$ và $Z(\bar P)$ trong $P$. Chúng chuẩn tắc trong $P$ và lớn hơn $Q = O_p(G)$. Vậy chúng không chuẩn tắc trong $G$, và theo Bước 1, chuẩn hóa tử của chúng trong $G$ là $p$-lũy linh. Bây giờ $N_{\bar G}(J(\bar P)) = N_G(J_1)/Q$, và $C_{\bar G}(Z(\bar P))$ là một nhóm con của $N_G(Z_1)/Q$. Vậy $\bar G$ thỏa mãn các giả thiết. Theo Bước 2, nó nhỏ hơn $G$, và do đó nó là $p$-lũy linh.

Cho $K/Q$ là $p$-phần bù chuẩn tắc của $G/Q$. Khi đó $G = KP$ và $K \cap P = Q$. Ngoài ra $K \ne Q$, vì $G$ không phải là một $p$-nhóm.

*Bước 5. $C_G(Q) \le Q$.* Đặt $C = C_G(Q)$. Nhóm $Q$ là một $p$-nhóm con Sylow của $K$, và $C \cap K$ chuẩn tắc trong $K$. Vậy $Q \cap C = Z(Q)$ là một $p$-nhóm con Sylow của $C \cap K$. Nó nằm trong tâm của $C \cap K$. Theo @thm:schz-abelian, nó có một phần bù $L$, và $C \cap K = Z(Q) \times L$. Ở đây $L$ là tập các phần tử có cấp nguyên tố cùng nhau với $p$ trong $C \cap K$. Vậy $L$ là nhóm con đặc trưng của $C \cap K$ và chuẩn tắc trong $G$. Theo Bước 3, $L = 1$. Do đó $C \cap K = Z(Q)$ là một $p$-nhóm. Thương $C/(C \cap K)$ đẳng cấu với một nhóm con của $p$-nhóm $G/K$. Vậy $C$ là một $p$-nhóm con chuẩn tắc của $G$, và $C \le Q$.

*Bước 6. Nếu $P$ chuẩn hóa một nhóm con $X$ với $Q < X \le K$, thì $X = K$.* Tích $PX$ là một nhóm con. Giả sử $PX < G$. Theo Bước 1, nó có một $p$-phần bù chuẩn tắc $L$. Cả $L$ và $Q$ chuẩn tắc trong $PX$, và $L \cap Q = 1$. Vậy $L \le C_G(Q) \le Q$, và $L = 1$. Khi đó $PX$ là một $p$-nhóm. Nhưng $|X : Q|$ nguyên tố cùng nhau với $p$ và lớn hơn 1, mâu thuẫn. Vậy $PX = G$. Theo quy tắc Dedekind (@lem:schz-dedekind), $K = X(P \cap K) = XQ = X$.

*Bước 7. $K/Q$ là một $q$-nhóm abel sơ cấp với một số nguyên tố $q \ne p$.* $p$-nhóm $P$ tác động lên $K/Q$ bằng phép liên hợp. Đây là tác động nguyên tố cùng nhau, và một $p$-nhóm là giải được. Cho $q$ là một ước nguyên tố của $|K/Q|$. Theo @thm:schz-coprime-action, có một $q$-nhóm con Sylow $X/Q$ của $K/Q$ mà $P$ chuẩn hóa. Theo Bước 6, $X = K$, nên $K/Q$ là một $q$-nhóm. Các phần tử $x$ với $x^q = 1$ trong tâm của nó tạo thành một nhóm con đặc trưng khác 1. Lại theo Bước 6, nhóm con này là $K/Q$.

*Bước 8. Đặt $V = Z(Q)$. Khi đó $C_K(V) = Q$.* Nhóm $C_K(V)$ chuẩn tắc trong $G$ và chứa $Q$. Theo Bước 6, nó là $Q$ hoặc $K$. Giả sử nó là $K$. Theo Bước 5, $Z(P) \le C_G(Q) \le Q$, nên $Z(P) \le V$. Khi đó $K$ giao hoán với mọi phần tử của $Z(P)$, và $P$ cũng vậy. Vậy $G = KP = C_G(Z(P))$ là $p$-lũy linh, mâu thuẫn.

*Bước 9. Nhóm con $A$.* Giả sử mọi phần tử của $\mathcal{A}(P)$ nằm trong $Q$. Khi đó $J(P) \le Q$, và $J(P) = J(Q)$ theo @prop:pgrp-thompson. Vậy $J(P)$ là nhóm con đặc trưng của $Q$ và chuẩn tắc trong $G$, và $G = N_G(J(P))$ là $p$-lũy linh. Đây là một mâu thuẫn. Vậy ta chọn được $A \in \mathcal{A}(P)$ với $A \not\le Q$.

Nhóm $V$ giao hoán với mọi phần tử của $Q$. Vậy $(A \cap Q)V$ là một nhóm con abel của $P$, và cấp của nó không quá $|A|$. Ta có $A \cap V = C_V(A)$: nhóm $A$ là abel, và một phần tử của $P$ giao hoán với mọi phần tử của $A$ thì nằm trong $A$ (@prop:pgrp-thompson). Do đó
$$
\frac{|A \cap Q|\,|V|}{|C_V(A)|} = |(A \cap Q)V| \le |A|, \qquad \text{nên} \qquad |V : C_V(A)| \le |A : A \cap Q| .
$$ {#eq:fusn-many-fixed}

*Bước 10. Mâu thuẫn.* Đặt $E = K/Q$ và $\bar A = AQ/Q \cong A/(A \cap Q)$. Đây là một $p$-nhóm abel khác 1. Nó tác động trung thành lên $E$. Để thấy điều này, cho $D/Q$ là nhóm tất cả các phần tử của $P/Q$ giao hoán với mọi phần tử của $K/Q$. Khi đó $K$ và $P$ chuẩn hóa $D$. Vậy $D$ là một $p$-nhóm con chuẩn tắc của $G = KP$, và $D = Q$.

Nhóm $E\bar A = KA/Q$ là một tích nửa trực tiếp. Nó tác động lên $V$ bằng phép liên hợp, vì $Q$ giao hoán với mọi phần tử của $V$, và $E$ tác động trung thành theo Bước 8. Mọi giả thiết của @lem:fusn-fixed-vectors đều đúng. Vì $p$ lẻ, $|V : C_V(A)| > |\bar A| = |A : A \cap Q|$. Điều này mâu thuẫn với @eq:fusn-many-fixed.
:::

Việc phản ví dụ có cấp nhỏ nhất được dùng trong các Bước 1 đến 4, và các bước sau dùng bốn bước này. Việc $p$ lẻ chỉ được dùng trong những dòng cuối. Với $G = S_4$ và $p = 2$, cả mười bước đều đúng cho đến chỗ đó.

::: corollary cor:fusn-characteristic (Các nhóm con đặc trưng) {lean="none: không có trong Mathlib"}
Cho $p$ lẻ, và cho $P \ne 1$ là một $p$-nhóm con Sylow của $G$. Nếu $N_G(T)$ là $p$-lũy linh với mỗi nhóm con đặc trưng $T \ne 1$ của $P$, thì $G$ là $p$-lũy linh.
:::

::: proof
Các nhóm con $J(P)$ và $Z(P)$ là nhóm con đặc trưng và khác 1, và $C_G(Z(P)) \le N_G(Z(P))$.
:::

Thompson chứng minh một tiêu chuẩn thuộc loại này năm 1959 [@thompson1959]. Chứng minh ngắn với hai nhóm con là của năm 1964 [@thompson1964], và cách định nghĩa $J(P)$ ở đó hơi khác với của ta. Trong Chương 6, định lý này cho thấy rằng một nhóm có một tự đẳng cấu thuộc một loại nhất định là lũy linh.

::: check chk:fusn-thompson
1. Cho $P$ là abel. Hai điều kiện của @thm:fusn-thompson nói gì, và bạn được định lý nào của Chương 4?
2. Nhóm $S_3$ không phải là 3-lũy linh. Điều kiện nào của định lý sai?
3. Trong @ex:fusn-count, cho $A$ có cấp 5 và tác động bất khả quy lên $E$. $|V : C_V(A)|$ ít nhất là bao nhiêu?
:::
