---
title: "Nhóm con tiêu điểm"
source: content/A15-finite-group-theory/05-fusion/03-fusn-focal.md
source_hash: "0f905bf4"
translator: agent
reviewed_by: ""
---

Mục 4.6 đã tính nhóm $P \cap G'$ cho một nhóm con Sylow abel $P$. Với $G = S_4$, phương pháp ấy hỏng: $P \cap G' = V$ có cấp 4, còn chuẩn hóa tử $N_G(P) = P$ chỉ cho $P'$, có cấp 2. Chỗ chênh lệch là phần fusion đến từ bên ngoài $P$. Trong mục này, ta tính $P \cap G'$ từ fusion, với mỗi $P$.

## Các phần tử sinh

Nếu $y = gxg^{-1}$, thì $x^{-1}y = x^{-1}gxg^{-1} = [x^{-1}, g]$. Vậy với hai phần tử $x, y$ của $P$ fusion với nhau, thương $x^{-1}y$ là một hoán tử của $G$, và nó nằm trong $P \cap G'$.

::: definition def:fusn-focal (Nhóm con tiêu điểm) {lean="none: Mathlib có nó là Subgroup.focalSubgroup, và liên kết chưa được tạo"}
**Nhóm con tiêu điểm** của $P$ trong $G$ là
$$
\operatorname{Foc}_G(P) = \langle x^{-1}y : x, y \in P \text{ fusion với nhau trong } G \rangle .
$$ {#eq:fusn-focal}
:::

Ở trên ta đã thấy $\operatorname{Foc}_G(P) \le P \cap G'$. Nhóm con tiêu điểm chứa $P'$. Thật vậy, với $u, v \in P$, các phần tử $x = u^{-1}$ và $y = vu^{-1}v^{-1}$ fusion với nhau, và $x^{-1}y = uvu^{-1}v^{-1} = [u, v]$.

::: example ex:fusn-focal-five (Năm nhóm của phần mở đầu)
Lấy $P = D_4$ với các ký hiệu của Mục 5.1, nên $P' = \{1, r^2\}$. Các phần tử $r$ và $r^{-1}$ fusion với nhau, với thương $r^{-2} = r^2$. Các phần tử sinh khác đến từ các phần tử cấp 2.

1. Trong $D_4$, ta được các thương $s^{-1}r^2s = r^2$ và $(rs)^{-1}r^3s = r^2$. Nhóm con tiêu điểm là $\{1, r^2\}$, có cấp 2.
2. Trong $S_4$ và $S_5$, phần tử $r^2$ còn fusion với $rs$, với thương $r^{-2}rs = r^3s$. Nhóm con tiêu điểm là $V$, có cấp 4.
3. Trong $\mathrm{GL}_3(2)$ và $A_6$, cả năm phần tử fusion với nhau. Các thương $r^3s$ và $r^{-2}s = r^2s$ sinh ra $P$. Nhóm con tiêu điểm là $P$, có cấp 8.

@fig:fusn-focal cho thấy ba trường hợp này.
:::

::: figure fig:fusn-focal {fig=a15-fusn-focal width=0.95}
Nhóm con tiêu điểm của $P = D_4$ (các hình tròn tô đặc) trong năm nhóm của Mục 5.1. Số bên dưới mỗi hình là cấp của nhóm con tiêu điểm đó. Thương $P/\operatorname{Foc}_G(P)$ có cấp 4, 2 hoặc 1.
:::

## Định lý

::: theorem thm:fusn-focal (Định lý nhóm con tiêu điểm) {lean="none: Mathlib có định lý này là Subgroup.commutator_inf_eq_focalSubgroup, và liên kết chưa được tạo"}
Cho $P$ là một $p$-nhóm con Sylow của một nhóm hữu hạn $G$. Khi đó $P \cap G' = \operatorname{Foc}_G(P)$.
:::

::: proof
Đặt $F = \operatorname{Foc}_G(P)$. Ta biết $F \le P \cap G'$ và $P' \le F$. Vậy $F$ chuẩn tắc trong $P$, và $P/F$ là abel. Ta cần một đồng cấu trên $G$ dùng được như phép đồng nhất trên $P/F$. [[transfer-homomorphism|Phép chuyển]] làm được điều này.

Cho $W : G \to P/F$ là phép chuyển $G \to P/P'$ của @def:tnsf-transfer, tiếp theo là phép chiếu $P/P' \to P/F$. Cho $x \in P$. Theo @lem:tnsf-evaluation,
$$
W(x) = \prod_j s_j^{-1}x^{r_j}s_j\,F, \qquad \sum_j r_j = |G : P| .
$$
Cả $x^{r_j}$ và $s_j^{-1}x^{r_j}s_j$ nằm trong $P$, và chúng fusion với nhau. Vậy chúng có cùng lớp kề modulo $F$. Do đó
$$
W(x) = \prod_j x^{r_j}F = x^{|G : P|}F \qquad (x \in P) .
$$ {#eq:fusn-transfer-power}
Bây giờ cho $x \in P \cap G'$. Nhóm $P/F$ là abel, nên $W(x) = F$. Theo @eq:fusn-transfer-power, $x^{|G : P|} \in F$. Cấp của $xF$ trong $P/F$ là ước của $|G : P|$, và nó là một lũy thừa của $p$. Nhưng $|G : P|$ nguyên tố cùng nhau với $p$. Vậy $x \in F$.
:::

## p-thương abel lớn nhất

::: corollary cor:fusn-abelian-quotient (Các thương abel từ fusion) {lean="none: không có trong Mathlib dưới dạng này"}
Thương lớn nhất của $G$ trong các thương là $p$-nhóm abel đẳng cấu với $P/\operatorname{Foc}_G(P)$. Nói riêng, $G$ có một nhóm con chuẩn tắc chỉ số $p$ khi và chỉ khi $\operatorname{Foc}_G(P) \ne P$.
:::

::: proof
Cho $W$ là ánh xạ của chứng minh trước. Theo @eq:fusn-transfer-power và vì $|G : P|$ nguyên tố cùng nhau với $p$, $W$ biến $P$ lên toàn bộ $P/F$. Vậy $P/F$ là một thương của $G$.

Cho $N$ là một nhóm con chuẩn tắc của $G$ sao cho $G/N$ là một $p$-nhóm abel. Chỉ số của $PN/N$ trong $G/N$ là ước của $|G : P|$ và là một lũy thừa của $p$, nên $PN = G$. Vì $G/N$ là abel, $F \le G' \le N$. Vậy $|G/N| = |P : P \cap N| \le |P/F|$.

Cho $M$ là hạt nhân của $W$. Nhóm $G/(M \cap N)$ đẳng cấu với một nhóm con của $G/M \times G/N$, nên nó cũng là một $p$-nhóm abel. Theo cận trên, cấp của nó không quá $|P/F| = |G/M|$. Do đó $M \cap N = M$, và $M \le N$. Vậy $G/M \cong P/F$ là thương lớn nhất.

Nếu $P \ne F$, thì $p$-nhóm abel $G/M$ có một nhóm con chỉ số $p$, và nghịch ảnh của nhóm con này trong $G$ chuẩn tắc và có chỉ số $p$. Nếu $P = F$, thì không có thương nào cấp $p$.
:::

Với năm nhóm ấy, các 2-thương abel lớn nhất có cấp 4, 2, 2, 1 và 1. Với $S_4$ và $S_5$, thương cấp 2 được cho bởi dấu.

Nếu một nhóm con kiểm soát fusion, thì nó có cùng các phần tử sinh trong @eq:fusn-focal. Điều này cho một định lý thứ hai của Grün.

::: corollary cor:fusn-controlled-focal (Sự kiểm soát fusion và nhóm con hoán tử) {lean="none: không có trong Mathlib"}
Nếu $H$ kiểm soát fusion trong $P$, thì $P \cap G' = P \cap H'$. Nói riêng:

1. nếu $P$ là abel, thì $P \cap G' = P \cap N_G(P)'$;
2. nếu $Z(P)$ đóng yếu trong $P$, thì $P \cap G' = P \cap N_G(Z(P))'$.
:::

::: proof
Nhóm $P$ là một $p$-nhóm con Sylow của $H$. Hai phần tử của $P$ fusion với nhau trong $G$ khi và chỉ khi chúng fusion với nhau trong $H$. Vậy $\operatorname{Foc}_G(P) = \operatorname{Foc}_H(P)$, và @thm:fusn-focal cho $G$ và cho $H$ cho ta khẳng định. Hai trường hợp là @thm:fusn-abelian và @thm:fusn-grun.
:::

Phát biểu 1 là một phần của @thm:tnsf-abelian-sylow. Phần còn lại của định lý ấy, tức là phân tích $P = (P \cap G') \times (P \cap Z(N))$, không đúng với mọi $P$. Trong $S_4$, ta có $N = P$, và $P \cap Z(N) = \{1, r^2\}$ nằm bên trong $P \cap G' = V$.

::: example ex:fusn-focal-quaternion (Nhóm con tiêu điểm tính từ một nhóm con nhỏ)
Cho $G = \mathbb{F}_5^2 \rtimes \mathrm{SL}_2(3)$ và $p = 2$, như trong @ex:fusn-quaternion. Nhóm con $H = \mathrm{SL}_2(3)$ kiểm soát fusion trong $P = Q_8$. Một phần tử cấp 3 hoán vị ba nhóm con cấp 4 của $P$ theo một chu trình. Vậy $H'$ chứa các phần tử của hai nhóm con khác nhau cấp 4, và $H' \ge Q_8$. Thương $H/Q_8$ có cấp 3, nên $H' = Q_8$, và $P \cap G' = P \cap H' = P$. Do đó $G$ không có nhóm con chuẩn tắc nào chỉ số 2.
:::

::: check chk:fusn-focal
1. Tính $\operatorname{Foc}_G(P)$ với $G = A_4$ và $p = 2$, và với $G = A_4$ và $p = 3$.
2. Cho $G$ là một nhóm hữu hạn với $G = G'$. $\operatorname{Foc}_G(P)$ là gì?
3. Chứng minh của @thm:fusn-focal dùng ở đâu giả thiết rằng $P$ là một nhóm con Sylow?
:::
