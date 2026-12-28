---
title: "Nhóm con Fitting"
source: content/A15-finite-group-theory/07-fitting-subgroups/02-gfit-fitting.md
source_hash: "dec10c94"
translator: agent
reviewed_by: ""
---

Trong $S_4$, nhóm $V_4$ là nhóm con chuẩn tắc lũy linh lớn nhất. Có phải mọi nhóm hữu hạn đều có một nhóm con chuẩn tắc lũy linh lớn nhất? Câu hỏi này không hiển nhiên, vì hai nhóm con lũy linh có thể sinh ra một nhóm không lũy linh. Trong $S_3$, các nhóm con $\langle (1\ 2\ 3) \rangle$ và $\langle (1\ 2) \rangle$ đều cyclic, và chúng cùng nhau sinh ra $S_3$. Ở đây nhóm con thứ hai không chuẩn tắc. Nếu cả hai đều chuẩn tắc, tích của chúng vẫn lũy linh.

## p-nhóm con chuẩn tắc lớn nhất

Ta bắt đầu với một số nguyên tố. Cho $P$ và $Q$ là các $p$-nhóm con chuẩn tắc của một nhóm hữu hạn $G$. Khi đó $PQ$ chuẩn tắc và có cấp $|P| \cdot |Q| / |P \cap Q|$, lại là một lũy thừa của $p$. Vậy tích của mọi $p$-nhóm con chuẩn tắc là một $p$-nhóm con chuẩn tắc, và nó chứa mọi $p$-nhóm con chuẩn tắc khác.

::: definition def:gfit-core (p-lõi) {lean="none: Mathlib không có tên cho p-nhóm con chuẩn tắc lớn nhất"}
Cho $G$ là một nhóm hữu hạn và $p$ là một số nguyên tố. $p$-nhóm con chuẩn tắc lớn nhất của $G$ là **p-lõi** của $G$. Ta viết $O_p(G)$.
:::

Mọi tự đẳng cấu của $G$ hoán vị các $p$-nhóm con chuẩn tắc, nên $O_p(G)$ là một [[characteristic-subgroup|nhóm con đặc trưng]]. Các định lý Sylow cho một cách mô tả thứ hai. Theo @thm:syl-second, $p$-nhóm con chuẩn tắc $O_p(G)$ nằm trong một $p$-nhóm con Sylow nào đó, nên nó nằm trong mọi liên hợp của nhóm con này. Giao của mọi $p$-nhóm con Sylow là một $p$-nhóm con chuẩn tắc. Vậy
$$
O_p(G) = \bigcap_{P \in \operatorname{Syl}_p(G)} P .
$$ {#eq:gfit-core}
Nếu $p$ không là ước của $|G|$, cả hai vế đều là $1$. Trong $S_4$, ba 2-nhóm con Sylow là các bản sao của $D_4$, và giao của chúng là $V_4$. Giao của bốn 3-nhóm con Sylow là $1$. Vậy $O_2(S_4) = V_4$ và $O_3(S_4) = 1$.

## Mọi số nguyên tố cùng một lúc

::: theorem thm:gfit-fitting (Fitting) {lean="none: trong Mathlib không có phát biểu nào về tích của hai nhóm con chuẩn tắc lũy linh"}
Cho $M$ và $N$ là các nhóm con chuẩn tắc lũy linh của một nhóm hữu hạn $G$. Khi đó $MN$ là một nhóm con chuẩn tắc lũy linh của $G$.
:::

::: proof
Một nhóm hữu hạn là lũy linh khi và chỉ khi mọi nhóm con Sylow của nó đều chuẩn tắc (@thm:solv-finite-nilpotent). Vậy với mỗi số nguyên tố $p$, ta tìm một $p$-nhóm con Sylow chuẩn tắc của $MN$.

Cho $P$ là $p$-nhóm con Sylow của $M$ và $Q$ là $p$-nhóm con Sylow của $N$. Mỗi nhóm con này là $p$-nhóm con Sylow duy nhất trong nhóm của nó, nên $P$ đặc trưng trong $M$ và $Q$ đặc trưng trong $N$. Theo @lem:prim-characteristic, cả hai chuẩn tắc trong $G$. Vậy $PQ$ là một $p$-nhóm con chuẩn tắc của $G$.

Còn phải thấy rằng $PQ$ là một $p$-nhóm con Sylow của $MN$. Ta có
$$
|MN : PQ| = \frac{|M| \, |N|}{|P| \, |Q|} \cdot \frac{|P \cap Q|}{|M \cap N|} .
$$ {#eq:gfit-index}
Nhóm $P \cap (M \cap N)$ gồm các phần tử có cấp là lũy thừa của $p$ trong $M \cap N$, và $Q \cap (M \cap N)$ cũng thế. Vậy cả hai là $P \cap Q$, tức là $p$-nhóm con Sylow của $M \cap N$. Do đó nhân tử thứ hai trong @eq:gfit-index là nghịch đảo của một số nguyên tố cùng nhau với $p$. Nhân tử thứ nhất cũng nguyên tố cùng nhau với $p$. Chỉ số này là một số nguyên, nên $p$ không là ước của nó.
:::

::: definition def:gfit-fitting (Nhóm con Fitting) {lean="none: Mathlib không có nhóm con Fitting"}
**Nhóm con Fitting** $F(G)$ của một nhóm hữu hạn $G$ là tích của mọi nhóm con chuẩn tắc lũy linh của $G$.
:::

Theo @thm:gfit-fitting, nó lũy linh, nên nó là nhóm con chuẩn tắc lũy linh lớn nhất của $G$. Nó đặc trưng trong $G$. $p$-nhóm con Sylow của $F(G)$ đặc trưng trong $F(G)$, nên nó chuẩn tắc trong $G$ và nằm trong $O_p(G)$. Theo chiều ngược lại, $O_p(G)$ lũy linh và chuẩn tắc, nên nó nằm trong $F(G)$. Vậy $F(G)$ là tích trực tiếp của các nhóm con Sylow $O_p(G)$ của nó:
$$
F(G) = \prod_{p \,\mid\, |G|} O_p(G) .
$$ {#eq:gfit-product}

::: example ex:gfit-fitting (Bốn nhóm con Fitting)
*Nhóm $S_3$.* Ở đây $O_3(S_3) = \langle (1\ 2\ 3) \rangle$ và $O_2(S_3) = 1$, nên $F(S_3)$ có cấp 3.

*Nhóm $S_4$.* Ta đã tìm được $F(S_4) = V_4 \times 1 = V_4$.

*Nhóm $\mathrm{GL}_2(3)$ cấp 48.* Nó tác động lên bốn đường thẳng của $\mathbb{F}_3^2$. Chỉ $\pm I$ giữ cố định mọi đường thẳng, nên $\mathrm{GL}_2(3)/\{\pm I\}$ có cấp 24 và là $S_4$. Nghịch ảnh $Q$ của $V_4$ chuẩn tắc và có cấp 8. Nó được sinh bởi
$$
i = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}, \qquad j = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}, \qquad i^2 = j^2 = -I, \quad ji = -ij ,
$$ {#eq:gfit-q8}
nên $Q \cong Q_8$. Ảnh của $F(\mathrm{GL}_2(3))$ trong $S_4$ lũy linh và chuẩn tắc, nên nó nằm trong $V_4$. Vậy $F(\mathrm{GL}_2(3)) = Q$.

*Một nhóm Frobenius cấp 21.* Các ánh xạ $x \mapsto ax + b$ của $\mathbb{F}_7$ với $a \in \{1, 2, 4\}$ tạo thành một nhóm $G$. Các phép tịnh tiến là một nhóm con chuẩn tắc cấp 7. Các nhóm con ổn định của hai điểm khác nhau là hai 3-nhóm con Sylow có giao là $1$. Vậy $F(G) = O_7(G)$ là nhóm các phép tịnh tiến.
:::

Trong cả bốn ví dụ, $F(G)$ khác $1$. Điều này đúng với mọi nhóm giải được $G \ne 1$: một nhóm con chuẩn tắc tối tiểu của $G$ là một $p$-nhóm abel sơ cấp (@thm:prim-minimal-normal), và nó nằm trong $F(G)$. Với một nhóm bất kỳ, $F(G) = 1$ khi và chỉ khi $G$ không có nhóm con chuẩn tắc abel nào ngoài $1$. Thật vậy, nếu $F(G) \ne 1$, thì $Z(F(G)) \ne 1$ là một nhóm con chuẩn tắc abel của $G$.

## Tác động lên các nhân tử chính

Một [[chief-series|dãy chính]] $1 = G_0 < G_1 < \dots < G_n = G$ chia $G$ thành các nhân tử chính $G_i/G_{i-1}$ (@def:schz-chief). Nhóm $G$ tác động lên mỗi nhân tử này bằng phép liên hợp. Một phần tử $g$ tác động như phép đồng nhất lên nhân tử $H/K$ nếu $gxg^{-1}x^{-1} \in K$ với mọi $x \in H$.

Xét $S_4$ với $1 < V_4 < A_4 < S_4$. Các phần tử tác động như phép đồng nhất lên nhân tử thứ nhất $V_4$ tạo thành $V_4$. Nhân tử $A_4/V_4$ có cấp 3, và tâm hóa tử của nó là $A_4$. Nhân tử trên cùng có cấp 2, và cả $S_4$ tác động như phép đồng nhất lên nó. Giao $V_4 \cap A_4 \cap S_4$ là $V_4 = F(S_4)$.

::: theorem thm:gfit-chief (Các nhân tử chính) {lean="none: Mathlib không có dãy chính và không có nhóm con Fitting"}
Cho $1 = G_0 < G_1 < \dots < G_n = G$ là một dãy chính của một nhóm hữu hạn $G$, và cho $C_i$ là nhóm các phần tử tác động như phép đồng nhất lên $G_i/G_{i-1}$. Khi đó
$$
F(G) = \bigcap_{i=1}^{n} C_i .
$$ {#eq:gfit-chief}
Nói riêng, $F(G)$ tác động như phép đồng nhất lên mỗi nhân tử chính của $G$.
:::

::: proof
Với $G = 1$ thì không có nhân tử nào, và cả hai vế đều là $1$. Cho $G \ne 1$ và $F = F(G)$.

*$F$ tác động như phép đồng nhất lên mỗi nhân tử chính $H/K$.* Nhóm con $[H, F]K$ chuẩn tắc trong $G$ và nằm giữa $K$ và $H$. Vậy nó là $K$ hoặc $H$. Trong trường hợp thứ nhất, $F$ tác động như phép đồng nhất lên $H/K$, như ta muốn. Giả sử $H = [H, F]K$. Ta chứng minh bằng quy nạp rằng $H \le \gamma_m(F)K$ với mọi $m \ge 1$, trong đó $\gamma_m(F)$ là các số hạng của dãy tâm dưới của $F$. Với $m = 1$, điều này đúng, vì $[H, F] \le F = \gamma_1(F)$. Nếu nó đúng với $m$, thì modulo $K$ ta có $[H, F] \le [\gamma_m(F), F] = \gamma_{m+1}(F)$. Vậy $H = [H, F]K \le \gamma_{m+1}(F)K$. Vì $F$ lũy linh, có $m$ với $\gamma_m(F) = 1$, và ta được $H \le K$. Đây là một mâu thuẫn.

*Giao nằm trong $F$.* Cho $C = \bigcap C_i$. Mỗi $C_i$ là hạt nhân của tác động của $G$ lên $G_i/G_{i-1}$, nên $C$ chuẩn tắc trong $G$. Đặt $D_i = C \cap G_i$. Các nhóm $1 = D_0 \le D_1 \le \dots \le D_n = C$ chuẩn tắc trong $C$. Vì $C \le C_i$, ta có $[C, D_i] \le C \cap G_{i-1} = D_{i-1}$. Vậy đây là một dãy tâm của $C$, và $C$ lũy linh. Do đó $C \le F$.
:::

## Các nhóm giải được

::: theorem thm:gfit-solvable (Nhóm con Fitting của một nhóm giải được) {lean="none: Mathlib không có nhóm con Fitting"}
Cho $G$ là một nhóm giải được hữu hạn. Khi đó $C_G(F(G)) \le F(G)$.
:::

::: proof
Cho $F = F(G)$, $C = C_G(F)$ và $Z = C \cap F$. Chúng là các nhóm con chuẩn tắc của $G$, và $Z$ là tâm của $F$. Giả sử $C \ne Z$. Khi đó $C/Z$ chứa một nhóm con chuẩn tắc tối tiểu $M/Z$ của $G/Z$. Vì $G/Z$ giải được, $M/Z$ là abel theo @thm:prim-minimal-normal. Vậy $[M, M] \le Z$. Ta cũng có $[Z, M] = 1$, vì $Z \le F$ và $M \le C$. Do đó $1 \le Z \le M$ là một dãy tâm, và $M$ lũy linh. Khi đó $M \le F$, và $M \le C \cap F = Z$. Điều này mâu thuẫn với cách chọn $M$.
:::

Chứng minh dùng tính giải được ở một chỗ: $M/Z$ là abel. Với $G = S_5$, ta có $F = Z = 1$ và $C = S_5$, còn nhóm con chuẩn tắc tối tiểu $M = A_5$ không abel. Mục 7.5 sẽ sửa chứng minh ở chỗ này.

Theo @eq:gfit-bound, một nhóm giải được có nhóm con Fitting $F$ có nhiều nhất $|Z(F)| \cdot |\operatorname{Aut}(F)|$ phần tử. Chẳng hạn, cho $F(G)$ có cấp 7. Khi đó $G/F(G)$ nhúng vào $\operatorname{Aut}(\mathbb{Z}/7) \cong \mathbb{Z}/6$. Vậy $G$ có cấp 7, 14, 21 hoặc 42.

Nếu $G$ giải được và $F(G) \ne G$, ta có thể lặp lại bước này trong $G/F(G)$. Đặt $F_0 = 1$, và cho $F_{i+1}/F_i$ là nhóm con Fitting của $G/F_i$. Đây là *dãy Fitting* của $G$. Một nhóm giải được khác $1$ có nhóm con Fitting khác $1$, nên dãy này đi tới $G$. Với $S_4$, đó là dãy $1 < V_4 < A_4 < S_4$, như @fig:gfit-series cho thấy. Với $\mathrm{GL}_2(3)$, các cấp là 1, 8, 24 và 48.

::: figure fig:gfit-series {fig=a15-gfit-series width=0.75}
Dãy Fitting của $S_4$. Trong mỗi thương, phần tô màu là nhóm con chuẩn tắc lũy linh lớn nhất, và con số là cấp của nó.
:::

## Thương theo nhóm con Frattini

Điều gì xảy ra với $F(G)$ trong một nhóm thương? Ảnh của $F(G)$ trong $G/N$ lũy linh và chuẩn tắc, nên $F(G)N/N \le F(G/N)$. Nói chung $F(G/N)$ lớn hơn: với $G = S_4$ và $N = V_4$, vế trái là $1$ còn vế phải có cấp 3. Với [[frattini-subgroup|nhóm con Frattini]] $\Phi(G)$ của Mục 2.3, hai vế bằng nhau.

::: proposition prop:gfit-frattini (Nhóm con Fitting và nhóm con Frattini) {lean="none: Mathlib không có nhóm con Fitting"}
Cho $G$ là một nhóm hữu hạn. Khi đó $\Phi(G) \le F(G)$ và $F(G/\Phi(G)) = F(G)/\Phi(G)$.
:::

::: proof
Nhóm $\Phi(G)$ chuẩn tắc, và nó lũy linh theo @thm:pgrp-frattini-nilpotent. Vậy nó nằm trong $F(G)$, và $F(G)/\Phi(G)$ là một nhóm con chuẩn tắc lũy linh của $G/\Phi(G)$. Từ đó ta được $F(G)/\Phi(G) \le F(G/\Phi(G))$. Với bao hàm thức còn lại, viết $F(G/\Phi(G)) = N/\Phi(G)$ với một nhóm con chuẩn tắc $N$ của $G$. Cũng theo định lý đó, $N$ lũy linh, vì $N/\Phi(G)$ lũy linh. Vậy $N \le F(G)$.
:::

::: check chk:gfit-fitting
1. Tìm $O_2(A_4 \times S_3)$ và $O_3(A_4 \times S_3)$, rồi tìm cấp của $F(A_4 \times S_3)$.
2. Cho $G$ là một nhóm hữu hạn với $F(G) = G$. Dãy Fitting của $G$ là gì, và đó là những nhóm nào?
3. Một nhóm giải được hữu hạn $G$ có $F(G) \cong \mathbb{Z}/5$. $G$ có thể có những cấp nào?
:::
