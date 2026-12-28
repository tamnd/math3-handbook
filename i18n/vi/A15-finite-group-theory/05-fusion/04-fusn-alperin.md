---
title: "Định lý Alperin"
source: content/A15-finite-group-theory/05-fusion/04-fusn-alperin.md
source_hash: "cb21b8e3"
translator: agent
reviewed_by: ""
---

Trong Mục 5.2 và Mục 5.3, một nhóm con kiểm soát fusion được cho trước. Với một $P$ không abel, có thể không có nhóm con nào như thế mà hữu ích. **Định lý fusion Alperin** năm 1967 không cần giả thiết nào về $P$: nó dùng nhiều [[normalizer|chuẩn hóa tử]] thay cho một.

## Hai bước trong $\mathrm{GL}_3(2)$

Lấy các ma trận $x, y, z$ của @eq:fusn-matrices và nhóm con Sylow $P$ do chúng sinh ra. Nó có hai nhóm con đẳng cấu với $V_4$:
$$
V_1 = \langle x, z \rangle = \left\{ \begin{pmatrix} 1 & a & b \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix} \right\}, \qquad V_2 = \langle y, z \rangle = \left\{ \begin{pmatrix} 1 & 0 & b \\ 0 & 1 & a \\ 0 & 0 & 1 \end{pmatrix} \right\} .
$$ {#eq:fusn-v1-v2}

::: example ex:fusn-two-steps (Một tích của hai ánh xạ)
Cho $g_1$ là ma trận hoán vị đổi chỗ các vectơ cơ sở $e_2$ và $e_3$, và cho $g_2$ đổi chỗ $e_1$ và $e_2$. Phép liên hợp bởi $g_1$ đổi chỗ các chỉ số dưới 2 và 3 của các ma trận $E_{ij}$. Vậy nó đổi chỗ $x = I + E_{12}$ và $z = I + E_{13}$, và $g_1 \in N_G(V_1)$. Tương tự, $g_2$ đổi chỗ $z = I + E_{13}$ và $y = I + E_{23}$, và $g_2 \in N_G(V_2)$. Ghép lại, ta được
$$
x \xmapsto{\ c_{g_1}\ } z \xmapsto{\ c_{g_2}\ } y .
$$
Ánh xạ thứ nhất làm cho phần tử $z$ nằm trong tâm của $P$ fusion với một phần tử không nằm trong tâm. Tích $g = g_2g_1$ đưa $x$ đến $y$.

Một bước có thể đủ không? Một nhóm con $Q \le P$ có chuẩn hóa tử chứa một $g$ như thế và có $x \in Q$ thì cũng chứa $y$. Nhưng $x$ và $y$ sinh ra $P$, nên $Q = P$. Chuẩn hóa tử của $P$ là chính $P$, và $x$ và $y$ không liên hợp trong $P$. Vậy ta cần ít nhất hai bước.
:::

Phần tử $g_2g_1$ không chuẩn hóa $V_1$ và cũng không chuẩn hóa $V_2$. Tuy vậy, tác dụng của nó trên $\langle x \rangle$ là tích của hai ánh xạ, và mỗi ánh xạ trong đó nhìn thấy được trong chuẩn hóa tử của một nhóm con của $P$.

## Các nhóm con địa phương

::: definition def:fusn-local (Nhóm con địa phương) {lean="none: không có trong Mathlib"}
Một **nhóm con p-địa phương** của $G$ là chuẩn hóa tử $N_G(Q)$ của một $p$-nhóm con $Q \ne 1$ của $G$.
:::

Với $Q \le P$, ta so sánh $N_G(Q)$ với $N_P(Q) = P \cap N_G(Q)$. Đây là một $p$-nhóm con của $N_G(Q)$, nhưng nó có thể quá nhỏ. Trong $S_4$, cho $Q = \langle rs \rangle$ với $rs = (1\ 4)(2\ 3)$. Khi đó $N_G(Q) = C_G(rs)$ có cấp 8 và là một 2-nhóm con Sylow khác, còn $N_P(Q) = V$ có cấp 4. Liên hợp $\langle r^2 \rangle$ của $Q$ thì tốt hơn, vì chuẩn hóa tử của nó trong $S_4$ là $P$.

::: definition def:fusn-fully-normalized (Nhóm con được chuẩn hóa đầy đủ) {lean="none: không có trong Mathlib"}
Một nhóm con $Q \le P$ *được chuẩn hóa đầy đủ* trong $P$ (đối với $G$) nếu $N_P(Q)$ là một $p$-nhóm con Sylow của $N_G(Q)$.
:::

Nhóm $P$ được chuẩn hóa đầy đủ, và mỗi nhóm con chuẩn tắc $Q$ của $P$ cũng vậy, vì khi đó $N_P(Q) = P$.

::: lemma lem:fusn-fully-normalized (Các liên hợp được chuẩn hóa đầy đủ) {lean="none: không có trong Mathlib"}
Cho $A \le P$.

1. Có một nhóm con được chuẩn hóa đầy đủ $C \le P$ liên hợp với $A$ trong $G$.
2. Nếu $C$ như trong phần 1 và $A_1 \le P$ là một liên hợp bất kỳ của $A$, thì có một $u \in G$ với $uA_1u^{-1} = C$ và $uN_P(A_1)u^{-1} \le N_P(C)$.
:::

::: proof
1. Cho $S$ là một $p$-nhóm con Sylow của $N_G(A)$. Vì $A$ là một $p$-nhóm con chuẩn tắc của $N_G(A)$, tích $AS$ là một $p$-nhóm, và do đó $A \le S$. Chọn $k \in G$ với $S \le kPk^{-1}$, và đặt $C = k^{-1}Ak$. Khi đó $C \le k^{-1}Sk \le P$. Nhóm $k^{-1}Sk$ là một $p$-nhóm con Sylow của $N_G(C)$, và nó nằm trong $N_P(C)$. Vậy nó bằng $N_P(C)$.

2. Chọn $t \in G$ với $tA_1t^{-1} = C$. Nhóm $tN_P(A_1)t^{-1}$ là một $p$-nhóm và chuẩn hóa $C$. Vì $N_P(C)$ là một nhóm con Sylow của $N_G(C)$, có một $n \in N_G(C)$ với $n\,tN_P(A_1)t^{-1}n^{-1} \le N_P(C)$. Đặt $u = nt$.
:::

## Định lý

::: theorem thm:fusn-alperin (Định lý fusion Alperin) {lean="none: không có trong Mathlib"}
Cho $P$ là một $p$-nhóm con Sylow của một nhóm hữu hạn $G$. Cho $A \le P$ và $g \in G$ với $gAg^{-1} \le P$. Khi đó có các nhóm con được chuẩn hóa đầy đủ $Q_1, \dots, Q_m$ của $P$ và các phần tử $g_i \in N_G(Q_i)$ với các tính chất sau. Đặt $A_0 = A$ và $A_i = g_iA_{i-1}g_i^{-1}$. Khi đó:

1. $A_{i-1} \le Q_i$ với $i = 1, \dots, m$;
2. $gag^{-1} = (g_m \cdots g_1)\,a\,(g_m \cdots g_1)^{-1}$ với mọi $a \in A$.
:::

Theo phần 1 và $g_iQ_ig_i^{-1} = Q_i$, mọi nhóm $A_i$ nằm trong $P$, và phần 2 cho $A_m = gAg^{-1}$. Định lý nói về các ánh xạ trên $A$, không phải về $g$. Nói theo các phần tử, phần 2 có nghĩa là $g = g_m \cdots g_1c$ với một $c \in C_G(A)$ nào đó. @fig:fusn-chain cho thấy một chuỗi.

::: figure fig:fusn-chain {fig=a15-fusn-chain width=0.95}
Một chuỗi có ba bước. Các nhóm $A_0, A_1, A_2, A_3$ nằm trong $P$. Bước từ $A_{i-1}$ đến $A_i$ diễn ra bên trong $Q_i$, và nó là phép liên hợp bởi một phần tử $g_i$ chuẩn hóa $Q_i$.
:::

Kế hoạch của chứng minh là quy nạp theo chỉ số $|P : A|$. Với $A = P$, một bước là đủ. Nếu $A$ nhỏ hơn, ta đưa $A$ và ảnh $B = gAg^{-1}$ của nó đến cùng một liên hợp được chuẩn hóa đầy đủ $C$. Hai phép đưa này mở rộng được lên $N_P(A)$ và $N_P(B)$. Các chuẩn hóa tử này lớn hơn $A$ và $B$, nên ta áp dụng được giả thiết quy nạp cho hai phép đưa. Phần còn lại là một ánh xạ từ $C$ đến chính nó, và đó là một bước duy nhất.

::: proof
Ta gọi một ánh xạ $c_g : A \to P$ là *tốt* nếu định lý đúng với $A$ và $g$. Ta dùng ba sự kiện.

1. Nếu $c_g : A \to P$ là tốt, thì thu hẹp của nó trên mỗi nhóm con của $A$ là tốt. Vẫn dùng được các $Q_i$ và $g_i$ ấy.
2. Nếu $c_g : A \to P$ và $c_h : gAg^{-1} \to P$ là tốt, thì $c_{hg} : A \to P$ là tốt. Ta đặt chuỗi thứ hai sau chuỗi thứ nhất.
3. Nếu $c_g : A \to P$ là tốt, thì ánh xạ ngược $c_{g^{-1}} : gAg^{-1} \to P$ là tốt. Ta đi ngược chuỗi với các phần tử $g_i^{-1}$. Điều này làm được vì $A_i = g_iA_{i-1}g_i^{-1} \le Q_i$.

Ta chứng minh bằng quy nạp theo $|P : A|$ rằng mọi ánh xạ $c_g : A \to P$ đều tốt. Nếu $A = P$, thì $g \in N_G(P)$, và $m = 1$, $Q_1 = P$, $g_1 = g$ là một chuỗi.

Cho $A < P$, và giả sử khẳng định đúng với mọi nhóm con của $P$ có cấp lớn hơn. Đặt $B = gAg^{-1}$. Theo @lem:fusn-fully-normalized, có một nhóm con được chuẩn hóa đầy đủ $C \le P$ và các phần tử $u, v \in G$ với
$$
uAu^{-1} = C, \quad uN_P(A)u^{-1} \le P, \qquad vBv^{-1} = C, \quad vN_P(B)v^{-1} \le P .
$$ {#eq:fusn-two-moves}
Vì $A < P$, chuẩn hóa tử lớn lên (@prop:solv-normalizers-grow), nên $N_P(A)$ lớn hơn $A$. Theo giả thiết quy nạp, ánh xạ $c_u : N_P(A) \to P$ là tốt, và theo sự kiện 1, thu hẹp của nó trên $A$ là tốt. Nhóm $B$ có cùng cấp với $A$. Vậy $c_v$ là tốt trên $N_P(B)$ và trên $B$.

Đặt $w = vgu^{-1}$. Khi đó
$$
wCw^{-1} = vgAg^{-1}v^{-1} = vBv^{-1} = C ,
$$
nên $w \in N_G(C)$. Vì $C$ được chuẩn hóa đầy đủ, $c_w : C \to P$ là tốt với một bước, $Q_1 = C$ và $g_1 = w$. Bây giờ $g = v^{-1}wu$, và $c_g : A \to P$ là hợp thành của $c_u : A \to C$, $c_w : C \to C$ và ánh xạ ngược của $c_v : B \to C$. Theo các sự kiện 2 và 3, nó là tốt.
:::

## Định lý nói gì

Nếu $A \ne 1$, thì mọi $Q_i$ chứa một liên hợp của $A$, nên chúng khác 1. Các nhóm $N_G(Q_i)$ là các nhóm con $p$-địa phương. Vậy các nhóm con $p$-địa phương xác định fusion của mọi nhóm con khác 1. Đây là lý do của từ *địa phương*: để biết những phần tử nào của $P$ liên hợp trong một nhóm lớn, ta chỉ cần chuẩn hóa tử của các $p$-nhóm con.

::: example ex:fusn-s4-alperin (Fusion của $S_4$)
Cho $G = S_4$ và $P = D_4$. Những nhóm con được chuẩn hóa đầy đủ $Q$ nào cho các ánh xạ mà $P$ không cho? Với $Q = P$ và $Q = U$, chuẩn hóa tử trong $S_4$ là $P$. Nhóm con $\langle r \rangle$ có chuẩn hóa tử là $P$, và $\langle r^2 \rangle$ cũng vậy. Với $Q = \langle s \rangle$, trong đó $s = (1\ 3)$, chuẩn hóa tử là $U$. Điều đó cũng đúng với $\langle r^2s \rangle$, một liên hợp của $\langle s \rangle$ trong $P$. Các liên hợp $\langle rs \rangle$ và $\langle r^3s \rangle$ của $\langle r^2 \rangle$ không được chuẩn hóa đầy đủ. Với $Q = 1$, ánh xạ duy nhất là phép đồng nhất. Chỉ còn lại $Q = V$ với $N_G(V) = S_4$. Vậy mỗi ánh xạ $c_g : A \to P$ của $S_4$ là một tích của các ánh xạ đến từ $P$ và các ánh xạ trên $V$.

Điều này giải thích các phần 3 và 2 trong Mục 5.1. Phần 3 đến từ sáu hoán vị của $r^2, rs, r^3s$ trong $N_G(V)/C_G(V)$, còn phần 2 đến từ phép liên hợp trong $P$.
:::

Định lý không cho cận nào của độ dài $m$, và nó không nói cần những $Q_i$ nào. Chứng minh cho thấy nhiều hơn phát biểu: ta có thể thu hẹp danh sách còn một nhóm con $C$ từ mỗi lớp liên hợp, cùng với $P$. Mục sau làm cho danh sách ngắn hơn.

::: check chk:fusn-alperin
1. Cần những nhóm con $Q_i$ nào nếu $P$ có cấp $p$?
2. Trong @ex:fusn-two-steps, tìm một chuỗi đưa $xz$ đến $yz$.
3. Chứng minh của @thm:fusn-alperin dùng ở đâu giả thiết rằng $C$ được chuẩn hóa đầy đủ?
:::
