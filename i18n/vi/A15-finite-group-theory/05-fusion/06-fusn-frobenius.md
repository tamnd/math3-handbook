---
title: "Định lý Frobenius"
source: content/A15-finite-group-theory/05-fusion/06-fusn-frobenius.md
source_hash: "4ec77fbe"
translator: agent
reviewed_by: ""
---

Nhóm $S_4$ không có 2-phần bù chuẩn tắc, và $\mathrm{SL}_2(3)$ cũng không có: trong cả hai nhóm, các phần tử cấp 3 cùng với 1 không tạo thành một nhóm con. Định lý Burnside chỉ cho một điều kiện đủ để có phần bù chuẩn tắc. Bây giờ ta có thể đặc trưng các nhóm có phần bù như thế. Ta dùng định lý Alperin cho một chiều và nhóm con tiêu điểm cho chiều kia.

## Định nghĩa và các tính chất đầu tiên

::: definition def:fusn-p-nilpotent (Nhóm p-lũy linh) {lean="none: không có trong Mathlib"}
Một **nhóm p-lũy linh** là một nhóm hữu hạn có [[normal-p-complement|p-phần bù chuẩn tắc]].
:::

Một $p$-phần bù chuẩn tắc $K$ là tập tất cả các phần tử có cấp nguyên tố cùng nhau với $p$. Vậy có nhiều nhất một $p$-phần bù chuẩn tắc. Nếu $P$ là một $p$-nhóm con Sylow, thì $G = K \rtimes P$. Mỗi $p$-nhóm là $p$-lũy linh với $K = 1$, và mỗi nhóm có cấp nguyên tố cùng nhau với $p$ là $p$-lũy linh với $K = G$. Nhóm $S_3$ là 2-lũy linh, nhưng nó không phải là 3-lũy linh. Tên gọi này phù hợp, vì một nhóm hữu hạn là lũy linh khi và chỉ khi nó là $p$-lũy linh với mọi $p$ (@exr:fusn-nilpotent).

::: lemma lem:fusn-inherit (Nhóm con và nhóm thương) {lean="none: không có trong Mathlib"}
Cho $K$ là một $p$-phần bù chuẩn tắc của $G$. Nếu $H \le G$, thì $H \cap K$ là một $p$-phần bù chuẩn tắc của $H$. Nếu $N \trianglelefteq G$, thì $KN/N$ là một $p$-phần bù chuẩn tắc của $G/N$.
:::

::: proof
Nhóm $H \cap K$ chuẩn tắc trong $H$, và cấp của nó là ước của $|K|$. Thương $H/(H \cap K)$ đẳng cấu với nhóm con $HK/K$ của $p$-nhóm $G/K$. Với khẳng định thứ hai, $KN/N \cong K/(K \cap N)$ có cấp nguyên tố cùng nhau với $p$. Chỉ số $|G : KN|$ của nó là ước của $|G : K|$.
:::

## Định lý

::: theorem thm:fusn-frobenius (Frobenius) {lean="none: không có trong Mathlib"}
Cho $P$ là một $p$-nhóm con Sylow của một nhóm hữu hạn $G$. Các mệnh đề sau tương đương.

1. $G$ là $p$-lũy linh.
2. $N_G(Q)$ là $p$-lũy linh với mỗi $p$-nhóm con $Q \ne 1$ của $G$.
3. $N_G(Q)/C_G(Q)$ là một $p$-nhóm với mỗi $p$-nhóm con $Q$ của $G$.
4. $P$ kiểm soát fusion trong $P$.
5. Hai phần tử của $P$ liên hợp trong $G$ thì liên hợp trong $P$.
:::

Kế hoạch là đi theo một vòng tròn, như trong @fig:fusn-frobenius. Các bước từ 1 đến 3 là ngắn. Từ 3 đến 4, ta dùng định lý Alperin. Bước từ 5 đến 1 xét nhóm con chuẩn tắc nhỏ nhất có thương là một $p$-nhóm, và so sánh nhóm con tiêu điểm của nó với nhóm con Sylow của nó.

::: figure fig:fusn-frobenius {fig=a15-fusn-frobenius width=0.95}
Năm mệnh đề của @thm:fusn-frobenius và các bước của chứng minh. Mũi tên từ 5 trở lại 1 là bước dài: ở đó, một điều kiện trên các phần tử cho một nhóm con chuẩn tắc.
:::

::: proof
*1 kéo theo 2.* Đây là @lem:fusn-inherit cho nhóm con $N_G(Q)$.

*2 kéo theo 3.* Với $Q = 1$, thương là 1. Cho $Q \ne 1$, và cho $K$ là $p$-phần bù chuẩn tắc của $N_G(Q)$. Cả $K$ và $Q$ chuẩn tắc trong $N_G(Q)$. Vậy $[K, Q] \le K \cap Q = 1$, và $K \le C_G(Q)$. Do đó $N_G(Q)/C_G(Q)$ là một thương của $p$-nhóm $N_G(Q)/K$.

*3 kéo theo 4.* Cho $c_g : A \to P$ là một ánh xạ với $A \le P$ và $gAg^{-1} \le P$. Theo @thm:fusn-alperin, nó là một tích của các ánh xạ $c_{g_i}$ với $g_i \in N_G(Q_i)$ và $Q_i$ được chuẩn hóa đầy đủ. Khi đó $N_P(Q_i)$ là một $p$-nhóm con Sylow của $N_G(Q_i)$. Ảnh của nó trong $p$-nhóm $N_G(Q_i)/C_G(Q_i)$ là một $p$-nhóm con Sylow, nên ảnh ấy là toàn bộ thương. Do đó $N_G(Q_i) = N_P(Q_i)C_G(Q_i)$. Viết $g_i = u_ic_i$ với $u_i \in P$ và $c_i \in C_G(Q_i)$. Trên $Q_i$, các ánh xạ của $g_i$ và $u_i$ bằng nhau. Vậy trên $A$, $c_g$ là phép liên hợp bởi $u_m \cdots u_1 \in P$.

*4 kéo theo 5.* Lấy $A = \langle x \rangle$ trong @def:fusn-control.

*5 kéo theo 1.* Cho $K = O^p(G)$ là nhóm con chuẩn tắc nhỏ nhất của $G$ sao cho $G/K$ là một $p$-nhóm (@exr:tnsf-kernel). Khi đó $R = P \cap K$ là một $p$-nhóm con Sylow của $K$. Ta chứng minh $R = 1$. Khi đó $p$ không là ước của $|K|$, và $K$ là một $p$-phần bù chuẩn tắc.

Trước hết, $K$ không có nhóm con chuẩn tắc nào chỉ số $p$. Nếu có, thì $O^p(K) < K$. Nhóm $O^p(K)$ là nhóm con đặc trưng của $K$, nên nó chuẩn tắc trong $G$ (@lem:prim-characteristic). Chỉ số $|G : O^p(K)|$ là một lũy thừa của $p$, và điều này mâu thuẫn với cách chọn $K$. Áp dụng @cor:fusn-abelian-quotient cho nhóm $K$ và nhóm con Sylow $R$ của nó, ta được $\operatorname{Foc}_K(R) = R$.

Bây giờ cho $x$ và $y = kxk^{-1}$ là các phần tử của $R$ với $k \in K$. Theo mệnh đề 5, có một $u \in P$ với $y = uxu^{-1}$. Vậy $x^{-1}y = [x^{-1}, u] \in [R, P]$. Các phần tử này sinh ra $\operatorname{Foc}_K(R)$. Do đó $R \le [R, P]$.

Nhóm $R$ chuẩn tắc trong $P$. Nếu $R \ne 1$, thì theo @lem:pgrp-basic, có một nhóm con chuẩn tắc $R_1 < R$ của $P$ sao cho $P$ tác động trên $R/R_1$ như phép đồng nhất. Vậy $[R, P] \le R_1 < R$, mâu thuẫn. Do đó $R = 1$.
:::

::: example ex:fusn-not-nilpotent (Điều kiện sai ở đâu)
Trong $S_4$, nhóm con $V$ chuẩn tắc, và $N_G(V)/C_G(V) \cong S_3$ không phải là một 2-nhóm. Trong $\mathrm{SL}_2(3)$, nhóm con Sylow $Q_8$ chuẩn tắc. Tâm hóa tử của $Q_8$ là $\{I, -I\}$, và thương có cấp 12. Vậy cả hai nhóm đều không phải là 2-lũy linh. Trong cả hai trường hợp, một nhóm con vi phạm điều kiện 3, và mọi nhóm con khác đều thỏa mãn nó. Trong $S_4$, mỗi 2-nhóm con khác $Q \ne 1$ có chuẩn hóa tử là một 2-nhóm, tức là một liên hợp của $P$ hoặc của $U$. Với $\mathrm{SL}_2(3)$, một nhóm con cyclic cấp 4 có chuẩn hóa tử là $Q_8$. Vậy chỉ kiểm tra điều kiện 3 cho các nhóm con nhỏ $Q$ thì không đủ.

Nhóm $\mathrm{SL}_2(3)$ còn cho thấy một điều nữa. 2-nhóm con Sylow của nó chỉ có một phần tử cấp 2 là $-I$, và phần tử này không fusion với phần tử nào khác. Fusion diễn ra giữa các phần tử cấp 4: cả sáu phần tử ấy liên hợp với nhau.
:::

## Một danh sách điều kiện ngắn hơn

Điều kiện 3 nói về mọi $p$-nhóm con. Với @thm:fusn-essential, ta cần ít hơn.

::: corollary cor:fusn-few-conditions (Định lý Frobenius với các nhóm con cốt yếu) {lean="none: không có trong Mathlib"}
Nhóm $G$ là $p$-lũy linh khi và chỉ khi $N_G(P) = PC_G(P)$ và không có nhóm con nào của $P$ là cốt yếu.
:::

::: proof
Cho $G$ là $p$-lũy linh. Theo mệnh đề 3 của định lý, $N_G(P)/PC_G(P)$ là một $p$-nhóm. Cấp của nó nguyên tố cùng nhau với $p$, nên nó là 1. Với mỗi $Q \le P$, thương $N_G(Q)/QC_G(Q)$ là một $p$-nhóm. Nếu nó là 1, thì theo định nghĩa nó không có nhóm con $p$-nhúng mạnh nào. Nếu không, thì theo @lem:fusn-embedded nó cũng không có, vì một $p$-nhóm chỉ có một $p$-nhóm con Sylow. Vậy $Q$ không cốt yếu.

Ngược lại, cho hai điều kiện đúng. Theo @thm:fusn-essential, mỗi ánh xạ $c_g : A \to P$ là một tích của các ánh xạ đến từ $N_G(P) = PC_G(P)$, và đó là các ánh xạ đến từ $P$. Vậy $P$ kiểm soát fusion, và $G$ là $p$-lũy linh.
:::

::: example ex:fusn-order-prime-to-three (Cấp không chia hết cho 3)
Cho 2-nhóm con Sylow của $G$ đẳng cấu với $D_4$, và cho 3 không là ước của $|G|$. Theo @cor:fusn-dihedral, các số $|N_G(V)/C_G(V)|$ và $|N_G(U)/C_G(U)|$ là 2 hoặc 6, nên cả hai đều là 2. Khi đó không có nhóm con nào của $P$ là cốt yếu, và $N_G(P) = PC_G(P)$ như trong chứng minh ở đó. Vậy $G$ có một 2-phần bù chuẩn tắc. Các nhóm $S_4$, $\mathrm{GL}_3(2)$ và $A_6$ đều có cấp chia hết cho 3, và bây giờ ta biết rằng điều này là cần thiết.
:::

::: check chk:fusn-frobenius
1. Những nhóm nào trong năm nhóm của Mục 5.1 là 2-lũy linh?
2. Cho $P$ là một $p$-nhóm con Sylow chuẩn tắc của $G$. Chứng minh rằng $G$ là $p$-lũy linh khi và chỉ khi $G = P \times K$ với một nhóm con $K$ nào đó.
3. Bước nào trong chứng minh của @thm:fusn-frobenius dùng việc mệnh đề 3 cho phép lấy mọi nhóm con $Q$?
:::
