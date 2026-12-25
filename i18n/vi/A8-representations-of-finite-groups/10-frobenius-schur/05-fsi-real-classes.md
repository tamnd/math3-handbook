---
title: "Lớp thực và đặc trưng thực"
source: content/A8-representations-of-finite-groups/10-frobenius-schur/05-fsi-real-classes.md
source_hash: "8647a3a2"
translator: agent
reviewed_by: ""
---

## Lớp thực

Theo @prop:chor-basic, $\chi(g^{-1}) = \overline{\chi(g)}$, nên một đặc trưng là thực tại $g$ khi $g$ liên hợp với $g^{-1}$.

::: definition def:fsi-real-class (Lớp thực)
Một phần tử $g \in G$ là một **phần tử thực** nếu $g$ liên hợp với $g^{-1}$. Một lớp liên hợp là một **lớp thực** nếu nó chứa nghịch đảo của các phần tử của nó.
:::

::: lean def:fsi-real-class
:::

Theo @sec:ctab-columns, cột của $g^{-1}$ là liên hợp của cột của $g$, nên một lớp là thực đúng khi cột của nó là thực. Trong $S_n$, mọi lớp đều thực, vì $\sigma$ và $\sigma^{-1}$ có cùng kiểu chu trình. Trong $A_4$, các lớp của $1$ và $(1\ 2)(3\ 4)$ là thực, còn các lớp của $(1\ 2\ 3)$ và $(1\ 3\ 2)$ là nghịch đảo của nhau. Trong $C_7$, chỉ lớp của $1$ là thực (@fig:fsi-real-classes).

::: figure fig:fsi-real-classes {fig=a8-fsi-real-classes width=0.95}
Ánh xạ $C \mapsto C^{-1}$ trên các lớp. Trái: $A_4$, nơi nó giữ cố định các lớp của $1$ và $(1\ 2)(3\ 4)$ và hoán đổi hai lớp các $3$-chu trình. Phải: $C_7$, nơi nó chỉ giữ cố định $1$ và hoán đổi $g^k$ với $g^{7 - k}$.
:::

Trong $A_4$ có hai lớp thực và hai đặc trưng nhận giá trị thực, $1$ và $\psi$. Trong $C_7$ có một lớp thực và một đặc trưng nhận giá trị thực. Đây không phải là ngẫu nhiên.

::: proposition prop:fsi-real-count (Đặc trưng thực và lớp thực) {lean="none: chứng minh cần bổ đề hoán vị của Brauer về bảng đặc trưng, bổ đề này được để lại cho một lượt sau"}
Số đặc trưng bất khả quy nhận giá trị thực của $G$ bằng số lớp thực của $G$.
:::

::: proof
Cho $\chi_1, \dots, \chi_r$ là các đặc trưng bất khả quy và $g_1, \dots, g_r$ là các đại diện của các lớp, và cho $X$ là bảng, với $X_{st} = \chi_s(g_t)$. Phép liên hợp phức hoán vị các hàng: $\overline{\chi_s}$ là một đặc trưng bất khả quy, nên $\overline{\chi_s} = \chi_{\alpha(s)}$ với một hoán vị $\alpha$. Nó cũng hoán vị các cột: $\overline{\chi(g_t)} = \chi(g_t^{-1}) = \chi(g_{\beta(t)})$, trong đó $g_{\beta(t)}$ là đại diện của lớp của $g_t^{-1}$. Cho $P$ và $Q$ là các ma trận hoán vị của $\alpha$ và $\beta$, sao cho hàng $s$ của $PX$ là hàng $\alpha(s)$ của $X$, và cột $t$ của $XQ$ là cột $\beta(t)$ của $X$. Khi đó
$$ \overline{X} = PX = XQ . $$
Các hàng của $X$ độc lập tuyến tính theo @thm:chor-orthogonality, nên $X$ khả nghịch, và $P = XQX^{-1}$. Các ma trận đồng dạng có cùng vết. Vết của $P$ là số các $s$ với $\alpha(s) = s$, tức số các $\chi_s$ nhận giá trị thực. Vết của $Q$ là số lớp thực.
:::

Lập luận này là *bổ đề hoán vị Brauer*. Nếu hoán vị các hàng của một ma trận khả nghịch theo $\alpha$ cho cùng ma trận với hoán vị các cột của nó theo $\beta$, thì $\alpha$ và $\beta$ giữ cố định cùng một số điểm. @fig:fsi-conjugation cho thấy hai hoán vị này với $A_4$. Mệnh đề không cho một phép ghép cặp các đặc trưng với các lớp.

::: figure fig:fsi-conjugation {fig=a8-fsi-conjugation width=0.85}
Phép liên hợp phức trên bảng của $A_4$ hoán đổi các hàng $\chi_2$, $\chi_3$ và các cột của $(1\ 2\ 3)$, $(1\ 3\ 2)$. Mỗi hoán vị giữ cố định hai hàng hoặc hai cột.
:::

## Nhóm cấp lẻ

::: corollary cor:fsi-odd-order (Nhóm cấp lẻ) {lean="none: chứng minh dựa vào việc đếm các đặc trưng bất khả quy nhận giá trị thực bằng các lớp thực, điều này được để lại cho một lượt sau"}
Cho $|G|$ lẻ. Khi đó đặc trưng tầm thường là đặc trưng bất khả quy nhận giá trị thực duy nhất của $G$. Mọi đặc trưng bất khả quy khác có kiểu phức.
:::

::: proof
Cho $g$ thực, với $hgh^{-1} = g^{-1}$. Khi đó $h^2 g h^{-2} = g$, nên $h^2$ giao hoán với $g$. Cấp $m$ của $h$ lẻ, nên $h = (h^2)^{(m + 1)/2}$ cũng giao hoán với $g$. Vậy $g = hgh^{-1} = g^{-1}$, và $g^2 = 1$. Vì $|G|$ lẻ, $g = 1$. Vậy lớp của $1$ là lớp thực duy nhất, và theo @prop:fsi-real-count, đặc trưng tầm thường là đặc trưng bất khả quy nhận giá trị thực duy nhất.
:::

Vậy các đặc trưng bất khả quy khác đi theo cặp $\chi \ne \overline{\chi}$, và số lớp là lẻ. @exr:fsi-odd-squares cho một chứng minh thứ hai bằng chỉ số.

::: check chk:fsi-real-classes
1. Chứng minh rằng mọi lớp của $D_4$ và của $Q_8$ đều thực.
2. Tìm các lớp thực và các đặc trưng nhận giá trị thực của $C_6$.
3. Một nhóm cấp $15$ có bao nhiêu đặc trưng bất khả quy nhận giá trị thực?
:::
