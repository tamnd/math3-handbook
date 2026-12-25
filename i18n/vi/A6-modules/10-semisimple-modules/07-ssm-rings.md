---
title: Vành nửa đơn
source: content/A6-modules/10-semisimple-modules/07-ssm-rings.md
source_hash: "12772ac2"
translator: agent
reviewed_by: ""
---

## Các vành mà mọi môđun đều chẻ ra

Với một số vành, mọi môđun đều nửa đơn. Trên một trường, đây là khẳng định rằng mỗi không gian con đều có một phần bù. Vành $\mathbb{Q}[C_6]$ ở phần mở đầu chương cũng có tính chất này. Chỉ cần xét vành như một môđun trên chính nó.

::: definition def:ssm-semisimple-ring (Vành nửa đơn)
Một vành $R$ là một **vành nửa đơn** khi $R$-môđun trái ${}_R R$ là nửa đơn.
:::

::: lean def:ssm-semisimple-ring
:::

::: theorem thm:ssm-ring-modules (Các môđun trên một vành nửa đơn)
Với một vành $R$, các điều sau là tương đương.

1. $R$ nửa đơn.
2. Mọi $R$-môđun trái đều nửa đơn.
3. Mọi $R$-môđun trái đều xạ ảnh.
:::

::: proof
1 suy ra 2. Mỗi môđun $M$ là thương của một môđun tự do $R^{(I)}$, một tổng trực tiếp của các bản sao của $R$ (@prop:modh-quotient-of-free). Môđun tự do này nửa đơn, và thương $M$ của nó cũng vậy, theo @prop:ssm-sub-quotient.

2 suy ra 3. Cho $p : F \to M$ là toàn ánh, với $F$ tự do và hạt nhân $K$. Theo 2, $F$ nửa đơn, nên $F = K \oplus P$ với một môđun con $P$ (@thm:ssm-equivalent). Khi đó thu hẹp của $p$ là một đẳng cấu $P \cong M$. Vậy $M$ là một hạng tử trực tiếp của một môđun tự do, và nó xạ ảnh (@thm:proj-equivalent).

3 suy ra 1. Cho $L$ là một iđêan trái. Môđun $R/L$ xạ ảnh, nên dãy khớp $0 \to L \to R \to R/L \to 0$ chẻ ra (@thm:proj-equivalent). Vậy $L$ có một phần bù trong $R$, và $R$ nửa đơn theo @thm:ssm-equivalent.
:::

::: lean thm:ssm-ring-modules
:::

::: corollary cor:ssm-ring-finite (Một vành nửa đơn là một tổng hữu hạn) {lean="none: thư viện này chưa phát biểu tổng trực tiếp hữu hạn và số hữu hạn các môđun đơn"}
Cho $R$ là một vành nửa đơn. Khi đó $R = L_1 \oplus \dots \oplus L_N$ với hữu hạn iđêan trái đơn $L_a$. Mỗi $R$-môđun trái đơn đẳng cấu với một $L_a$ nào đó, nên sai khác một đẳng cấu, $R$ chỉ có hữu hạn môđun đơn.
:::

::: proof
Theo @thm:ssm-equivalent, $R = \bigoplus_{a \in I} L_a$ với các iđêan trái đơn $L_a$. Phần tử $1$ chỉ có hữu hạn thành phần khác không, nên $1$ nằm trong một tổng hữu hạn $\bigoplus_{a \in F} L_a$. Tổng này là một iđêan trái chứa $1$, nên nó bằng $R$, và $I = F$. Cho $S$ là môđun đơn và $s \neq 0$ trong $S$. Ánh xạ $R \to S$, $r \mapsto rs$, là toàn ánh, nên nó khác không trên một $L_a$ nào đó. Theo @thm:ssm-schur, nó là một đẳng cấu $L_a \cong S$.
:::

Vậy $R$ có độ dài hữu hạn như một môđun trái, và các môđun đơn là các hạng tử của $R$. Nhóm chúng theo loại thành $R \cong S_1^{n_1} \oplus \dots \oplus S_r^{n_r}$. Khi đó @thm:lmod-end-of-r và @thm:ssm-end-isotypic cho
$$ R^{\mathrm{op}} \cong \operatorname{End}_R({}_R R) \cong M_{n_1}(D_1) \times \dots \times M_{n_r}(D_r) , $$
với $D_i = \operatorname{End}_R(S_i)$. Chương 11 biến điều này thành định lý Artin-Wedderburn.

## Ví dụ

::: proposition prop:ssm-matrix-ring (Vành ma trận và tích)
1. Với một vành chia $D$ và $n \geq 1$, $M_n(D)$ là một vành nửa đơn.
2. Một tích hữu hạn $R_1 \times \dots \times R_r$ của các vành nửa đơn là một vành nửa đơn.
:::

::: proof
1. Trong chứng minh của @prop:ssm-matrix-simple, $M_n(D) = C_1 \oplus \dots \oplus C_n$ với mỗi $C_j \cong D^n$ là đơn.

2. Cho $R = R_1 \times \dots \times R_r$, và cho $e_i$ là phần tử có $1$ ở vị trí $i$ và $0$ ở các vị trí khác. Khi đó $R = Re_1 \oplus \dots \oplus Re_r$ như một môđun trái, và $Re_i = 0 \times \dots \times R_i \times \dots \times 0$. Vành $R$ tác động lên $Re_i$ qua nhân tử $R_i$ của nó, nên các $R$-môđun con của $Re_i$ là các iđêan trái của $R_i$. Vậy $Re_i$ là một tổng các $R$-môđun đơn, vì $R_i$ nửa đơn, và $R$ cũng vậy.
:::

::: lean prop:ssm-matrix-ring
:::

Vậy mỗi tích hữu hạn $\prod M_{n_i}(D_i)$ đều nửa đơn. Các trường là nửa đơn, và $\mathbb{Q}[C_n]$ với mọi $n$, cùng với $\mathbb{Z}/n$ khi $n$ không có ước chính phương, cũng vậy, vì chúng là tích của các trường. Theo @thm:ssm-ring-modules, mọi môđun trên các vành này đều nửa đơn. Vành $\mathbb{Z}/4$ không nửa đơn (@fig:ssm-simple), và $\mathbb{F}_2[C_2]$ cũng không (@prop:ssm-f2-c2).

Vành $\mathbb{Z}$ không nửa đơn: các iđêan khác không $n\mathbb{Z}$ của nó đều đẳng cấu với $\mathbb{Z}$, nên nó không có môđun con đơn nào. Theo dạng thứ ba của định lý, môđun $\mathbb{Z}/2$ không xạ ảnh trên $\mathbb{Z}$, vì nó không tự do (@thm:proj-pid-free). Vì cùng các lý do đó, $k[x]$ không nửa đơn. Một vành nửa đơn có độ dài hữu hạn (@cor:ssm-ring-finite), còn các vành này có những dây chuyền iđêan vô hạn.

Vành $T_2(k)$ các ma trận tam giác trên có độ dài hữu hạn, nhưng vẫn không nửa đơn. Môđun cột $k^2$ của nó có môđun con $ke_1$ (@pit:ssm-schur-converse). Một vectơ có tọa độ thứ hai $c \neq 0$ sinh ra $k^2$, vì $E_{22}$ và $E_{12}$ đưa nó thành $ce_2$ và $ce_1$. Vậy các môđun con là $0$, $ke_1$ và $k^2$, và $ke_1$ không có phần bù. Vậy $k^2$ không nửa đơn, và @thm:ssm-ring-modules áp dụng được. Chương 12 đo khiếm khuyết này bằng căn Jacobson.

::: example ex:ssm-f2-c3 (Vành $\mathbb{F}_2[C_3]$ và môđun hoán vị)
Cho $R = \mathbb{F}_2[C_3]$ với $C_3 = \langle g \rangle$. Theo @thm:ssm-cyclic-group, vành này nửa đơn, với $x^3 - 1 = (x + 1)(x^2 + x + 1)$ trên $\mathbb{F}_2$. Phần tử $e = 1 + g + g^2$ thỏa mãn $ge = e$, nên $e^2 = 3e = e$. Khi đó $f = 1 + e = g + g^2$ cũng thỏa mãn $f^2 = f$, và $ef = 0$. Vậy
$$ R = Re \oplus Rf , \qquad Re = \{0, e\} \cong \mathbb{F}_2 , \qquad Rf = \{0, f, 1 + g, 1 + g^2\} \cong \mathbb{F}_4 . $$
Trên $Re$, phần tử $g$ tác động như $1$. Trên $Rf$, nó tác động như một phần tử cấp $3$ trong trường $\mathbb{F}_4$, với phần tử đơn vị $f$. Đây là hai $R$-môđun đơn, theo @cor:ssm-ring-finite.

Bây giờ cho $C_3$ hoán vị vòng quanh các tọa độ của $V = \mathbb{F}_2^3$. Theo @thm:ssm-ring-modules, $V$ nửa đơn. Thật vậy, $V = eV \oplus fV$, trong đó $eV$ là đường thẳng sinh bởi $(1, 1, 1)$ và $fV$ là mặt phẳng các vectơ có tổng tọa độ bằng $0$. Chúng giao nhau tại $0$, vì $1 + 1 + 1 = 1$ trong $\mathbb{F}_2$. Trên $\mathbb{F}_3$, cùng môđun này không nửa đơn: ở đó $1 + 1 + 1 = 0$, nên đường thẳng sinh bởi $(1, 1, 1)$ nằm trong mặt phẳng có tổng bằng $0$. Ở đây $V \cong \mathbb{F}_3[x]/((x - 1)^3)$, vì $x^3 - 1 = (x - 1)^3$ trên $\mathbb{F}_3$. Các môđun con của nó tạo thành một dây chuyền, như trong chứng minh của @thm:ssm-operator, nên đường thẳng đó không có phần bù.
:::

::: check chk:ssm-rings
1. $\mathbb{Z}/30$ có phải là một vành nửa đơn không? Còn $\mathbb{Z}/12$ thì sao?
2. Sai khác một đẳng cấu, $M_2(\mathbb{C}) \times \mathbb{C}$ có bao nhiêu môđun đơn?
3. Những iđêan trái nào của $M_2(k)$ là đơn? Hãy cho hai cách phân tích khác nhau của $M_2(k)$ thành tổng của hai iđêan trái đơn.
:::
