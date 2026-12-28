---
title: "Fusion"
source: content/A15-finite-group-theory/05-fusion/02-fusn-fusion.md
source_hash: "ec3a73a2"
translator: agent
reviewed_by: ""
---

Trong chương này, mọi nhóm đều hữu hạn, $p$ là một số nguyên tố, và $P$ là một $p$-nhóm con Sylow của $G$. Với $g \in G$, gọi $c_g$ là phép liên hợp $x \mapsto gxg^{-1}$. Nếu $A$ là một nhóm con của $P$, ta thường thu hẹp $c_g$ trên $A$. Khi đó hai phần tử khác nhau $g$ và $h$ có thể cho cùng một ánh xạ trên $A$. Điều này xảy ra đúng khi $h^{-1}g \in C_G(A)$.

## Định nghĩa

::: definition def:fusn-fusion (Fusion) {lean="none: Mathlib có nhóm con tiêu điểm nhưng không có tên cho các phần tử fusion với nhau"}
Hai phần tử $x, y$ của $P$ *fusion với nhau* trong $G$ nếu $y = gxg^{-1}$ với một $g \in G$ nào đó. Hai nhóm con $A, B$ của $P$ fusion với nhau trong $G$ nếu $B = gAg^{-1}$ với một $g \in G$ nào đó. **Fusion** của $G$ trong $P$ là tập hợp tất cả các ánh xạ
$$
c_g : A \to P, \quad a \mapsto gag^{-1}, \qquad A \le P, \ g \in G, \ gAg^{-1} \le P .
$$ {#eq:fusn-maps}
Các lớp gồm những phần tử của $P$ fusion với nhau là các *lớp fusion*.
:::

Theo định lý Sylow thứ hai (@thm:syl-second), một $p$-nhóm con Sylow khác $hPh^{-1}$ có cùng fusion, sai khác đẳng cấu $c_h$. Vậy fusion chỉ phụ thuộc vào $G$ và $p$.

Định nghĩa dùng các ánh xạ chứ không chỉ các cặp phần tử, và một ánh xạ chứa nhiều thông tin hơn. Lấy $p = 3$ và $P = \langle (1\ 2\ 3), (4\ 5\ 6) \rangle$ trong $A_7$ và trong $S_7$. Cả hai nhóm có cùng các lớp fusion. Trong $S_7$, chuyển vị $(4\ 5)$ cho một ánh xạ $P \to P$ giữ cố định $(1\ 2\ 3)$ và biến $(4\ 5\ 6)$ thành nghịch đảo của nó. Trong $A_7$, không phần tử nào cho ánh xạ này: các phần tử của $S_7$ làm được điều đó là $u(4\ 5)$ với $u \in P$, và chúng là hoán vị lẻ.

::: definition def:fusn-control (Sự kiểm soát fusion) {lean="none: không có trong Mathlib"}
Cho $P \le H \le G$. Nhóm con $H$ có **sự kiểm soát fusion** trong $P$, hay *kiểm soát fusion* trong $P$, nếu với mỗi ánh xạ $c_g : A \to P$ trong @eq:fusn-maps có một $h \in H$ sao cho $hah^{-1} = gag^{-1}$ với mọi $a \in A$.
:::

Nếu $H$ kiểm soát fusion, thì hai phần tử của $P$ fusion với nhau trong $G$ cũng liên hợp trong $H$: lấy $A = \langle x \rangle$. Nhóm $G$ luôn kiểm soát fusion. Câu hỏi là $H$ có thể nhỏ đến mức nào. Trong Mục 5.1, $S_4$ kiểm soát fusion trong nhóm $S_5$ chứa nó.

## Nhóm con Sylow abel

Bổ đề Burnside (@lem:tnsf-burnside-fusion) xét các phần tử của tâm $Z(P)$. Nếu $P$ là abel, đó là toàn bộ $P$. Cũng chứng minh ấy dùng được cho các nhóm con.

::: theorem thm:fusn-abelian (Burnside) {lean="none: một bước trong chứng minh định lý chuyển của Mathlib, không được phát biểu dưới dạng này"}
Nếu $P$ là abel, thì $N_G(P)$ kiểm soát fusion trong $P$.
:::

::: proof
Cho $A \le P$ và $B = gAg^{-1} \le P$. Vì $P$ là abel, $P$ nằm trong $C_G(B)$. Nhóm $gPg^{-1}$ là abel và chứa $B$, nên nó cũng nằm trong $C_G(B)$. Cả hai đều là $p$-nhóm con Sylow của $C_G(B)$. Theo @thm:syl-second, có một $c \in C_G(B)$ với $c\,gPg^{-1}c^{-1} = P$. Đặt $n = cg$. Khi đó $n \in N_G(P)$. Với $a \in A$, ta có $nan^{-1} = c(gag^{-1})c^{-1} = gag^{-1}$, vì $gag^{-1} \in B$.
:::

@fig:fusn-control cho thấy các nhóm của chứng minh trong một ví dụ.

::: figure fig:fusn-control {fig=a15-fusn-control width=0.85}
Chứng minh với $G = A_7$ và $p = 3$, trong đó $A = \langle x \rangle$, $x = (1\ 2\ 3)$ và $y = (4\ 5\ 6)$. Phần tử $g$ đưa $x$ đến $y$, nhưng nó di chuyển $P$. Cả $P$ và $gPg^{-1}$ nằm trong $C_G(y)$, và $c$ đưa $gPg^{-1}$ trở lại $P$.
:::

::: example ex:fusn-a7 (Nhóm $A_7$ tại số nguyên tố 3)
Nhóm $P = \langle (1\ 2\ 3), (4\ 5\ 6) \rangle$ cấp 9 là một 3-nhóm con Sylow của $A_7$, vì $|A_7| = 2520 = 9 \cdot 280$. Phần tử $g = (1\ 4\ 7\ 3\ 6\ 2\ 5)$ là một 7-chu trình và đưa $x = (1\ 2\ 3)$ đến $y = (4\ 5\ 6)$. Nó không chuẩn hóa $P$, vì $gyg^{-1} = (7\ 1\ 2)$. Bây giờ $c = (1\ 3\ 7)$ giao hoán với $y$, và $c(7\ 1\ 2)c^{-1} = (1\ 3\ 2)$ nằm trong $P$. Vậy $n = cg = (1\ 4)(2\ 5\ 3\ 6)$ chuẩn hóa $P$ và đưa $x$ đến $y$, xem @fig:fusn-control.

Nhóm $N_G(P)$ có cấp 36. Nó gộp tám phần tử cấp 3 của $P$ thành hai lớp fusion: bốn 3-chu trình và bốn tích của hai 3-chu trình. Theo @thm:fusn-abelian, cả 2520 phần tử của $A_7$ cũng không gộp được nhiều hơn.
:::

::: example ex:fusn-s3s3 (Nhóm $S_3 \times S_3$ tại số nguyên tố 3)
Ở đây $P = A_3 \times A_3$ chuẩn tắc và abel, có cấp 9. Phép liên hợp bởi một chuyển vị trong một nhân tử nghịch đảo nhân tử đó, và phép liên hợp bởi một cặp chuyển vị nghịch đảo cả hai. Vậy $(x, y)$ fusion với $(x^{\pm 1}, y^{\pm 1})$. Các lớp của các phần tử khác 1 có cỡ 2, 2 và 4. Trong $A_7$, cũng nhóm $P$ cấp 9 này có các lớp cỡ 4 và 4. Ở đó, một phần tử cấp 4 đổi chỗ hai nhân tử.
:::

Giả thiết về $P$ là cần thiết. Trong $S_4$, 2-nhóm con Sylow $P$ là chuẩn hóa tử của chính nó, và $S_4$ có nhiều fusion hơn $P$.

## Nhóm con đóng yếu

Ta làm được gì nếu $P$ không abel? Trong chứng minh trên, $P$ giao hoán với mọi phần tử của $B$, và điều này làm cho $P$ và $gPg^{-1}$ là các nhóm con Sylow của $C_G(B)$. Nói chung, chỉ có tâm của $P$ giao hoán với mọi phần tử của $B$. Chứng minh có thể dùng $Z(P)$ thay cho $P$, nếu các liên hợp của $Z(P)$ trong $P$ không gây trở ngại.

::: definition def:fusn-weakly-closed (Nhóm con đóng yếu) {lean="none: không có trong Mathlib"}
Một **nhóm con đóng yếu** (weakly closed subgroup) của $P$ (đối với $G$) là một nhóm con $W \le P$ sao cho không có liên hợp nào khác của $W$ trong $G$ nằm trong $P$. Ta cũng nói rằng $W$ đóng yếu trong $P$. Viết bằng công thức: nếu $g \in G$ và $gWg^{-1} \le P$, thì $gWg^{-1} = W$.
:::

Một nhóm con đóng yếu là chuẩn tắc trong $P$, và thậm chí trong $N_G(P)$: lấy $g \in N_G(P)$. Điều ngược lại là sai. Trong $S_4$, tâm $\langle r^2 \rangle$ của $P$ chuẩn tắc trong $P$ nhưng không đóng yếu, vì $rs$ liên hợp với $r^2$. Tính đóng yếu là một khẳng định về $G$, không phải về $P$. Có những nhóm con đóng yếu trong mọi $G$.

::: example ex:fusn-thompson-closed (Nhóm con Thompson)
[[thompson-subgroup|Nhóm con Thompson]] $J(P)$ đóng yếu trong $P$ với mọi nhóm $G$. Cho $gJ(P)g^{-1} \le P$. Nhóm này được sinh bởi các nhóm con $gAg^{-1}$ với $A \in \mathcal{A}(P)$. Chúng là các nhóm con abel của $P$ có cấp lớn nhất, nên chúng nằm trong $J(P)$. Do đó $gJ(P)g^{-1} \le J(P)$, và cả hai có cùng cấp.
:::

::: theorem thm:fusn-grun (Grün) {lean="none: không có trong Mathlib"}
Cho $W \le Z(P)$ đóng yếu trong $P$ đối với $G$. Khi đó $N_G(W)$ kiểm soát fusion trong $P$. Nói riêng, nếu tâm $Z(P)$ đóng yếu trong $P$, thì $N_G(Z(P))$ kiểm soát fusion.
:::

::: proof
Nhóm $P$ giao hoán với mọi phần tử của $W$, nên $P \le N_G(W)$. Cho $A \le P$ và $B = gAg^{-1} \le P$, và đặt $C = C_G(B)$. Vì $W$ nằm trong tâm của $P$, nó giao hoán với mọi phần tử của $B$. Nó cũng giao hoán với mọi phần tử của $A$, nên $gWg^{-1}$ giao hoán với mọi phần tử của $B$. Vậy $W$ và $gWg^{-1}$ là các $p$-nhóm con của $C$.

Cho $S$ là một $p$-nhóm con Sylow của $C$ chứa $W$. Theo @thm:syl-second, có một $c \in C$ với $cgWg^{-1}c^{-1} \le S$. Đặt $n = cg$. Như trước, $nan^{-1} = gag^{-1}$ với mọi $a \in A$. Còn phải chứng minh $n \in N_G(W)$.

Vì $S$ là một $p$-nhóm, nó nằm trong $hPh^{-1}$ với một $h \in G$ nào đó. Vậy $h^{-1}Wh$ và $h^{-1}nWn^{-1}h$ là các liên hợp của $W$ nằm trong $P$. Vì $W$ đóng yếu, cả hai đều bằng $W$. Do đó $nWn^{-1} = hWh^{-1} = W$.
:::

Với $P$ abel và $W = P$, đây là @thm:fusn-abelian. Với $W = 1$, định lý không nói gì.

::: example ex:fusn-quaternion (Một nhóm con Sylow quaternion)
Cho $P$ là một nhóm quaternion suy rộng. Nó có đúng một phần tử $z$ cấp 2 (@prop:pgrp-two-groups). Vậy $\langle z \rangle = Z(P)$ đóng yếu trong $P$ trong mọi nhóm $G$, và $N_G(\langle z \rangle) = C_G(z)$ kiểm soát fusion trong $P$.

Chẳng hạn, cho $G = \mathbb{F}_5^2 \rtimes \mathrm{SL}_2(3)$, trong đó một bản sao của $\mathrm{SL}_2(3)$ trong $\mathrm{SL}_2(5)$ tác động lên mặt phẳng. Một bản sao như thế được sinh bởi
$$
i = \begin{pmatrix} 0 & 1 \\ 4 & 0 \end{pmatrix}, \qquad j = \begin{pmatrix} 2 & 0 \\ 0 & 3 \end{pmatrix}, \qquad w = \begin{pmatrix} 1 & 3 \\ 4 & 3 \end{pmatrix} .
$$
Ở đây $i$ và $j$ sinh ra một nhóm con Sylow $P \cong Q_8$, và $w$ có cấp 3. Phần tử $z = i^2$ là $-I$. Nó chỉ giữ cố định vectơ 0, nên $C_G(z)$ là bản sao ấy của $\mathrm{SL}_2(3)$, với 24 trong số 600 phần tử của $G$. Toàn bộ fusion trong $P$ đến từ các phần tử này. Nói riêng, ba nhóm con cấp 4 của $P$ liên hợp với nhau, vì $w$ hoán vị chúng theo một chu trình.
:::

Nếu $Z(P)$ không đóng yếu, chỉ một chuẩn hóa tử thường là không đủ. Với $\mathrm{GL}_3(2)$ và $P = D_4$, một nhóm con kiểm soát fusion chứa các phần tử cấp 3 cho $U$ và cho $V$. Trong Mục 5.5, ta sẽ thấy rằng khi đó nó là cả nhóm.

::: check chk:fusn-fusion
1. Cho $P$ là một 2-nhóm con Sylow của $A_5$. Nhóm con cấp 12 nào kiểm soát fusion trong $P$?
2. Nhóm con $V$ trong @eq:fusn-two-four-groups có đóng yếu trong $P$ đối với $S_4$ không? Còn $U$?
3. Cho $P \le H \le K \le G$. Nếu $H$ kiểm soát fusion của $G$ trong $P$, thì $K$ có kiểm soát nó không?
:::
