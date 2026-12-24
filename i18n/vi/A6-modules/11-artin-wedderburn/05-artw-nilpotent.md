---
title: Vành Artin không có iđêan lũy linh
source: content/A6-modules/11-artin-wedderburn/05-artw-nilpotent.md
source_hash: "625cdffd"
translator: agent
reviewed_by: ""
---

## Bổ đề Brauer

Wedderburn không phát biểu định lý của ông cho các vành nửa đơn theo nghĩa của Chương 10. Điều kiện của ông là đại số không có iđêan lũy linh nào khác $0$. Mục này chỉ ra rằng hai điều kiện trùng nhau đối với các vành Artin trái.

Một iđêan trái $I$ là *lũy linh* khi $I^m = 0$ với một $m$ nào đó, trong đó $I^m$ là tập các tổng của các tích $x_1 \cdots x_m$ với mọi $x_i \in I$. Trong vành $T_2(k)$ các ma trận tam giác trên, $I = k E_{12}$ là một iđêan trái lũy linh, vì $E_{12}^2 = 0$. Một vành nửa đơn không có iđêan trái lũy linh nào khác $0$. Mỗi iđêan trái $I$ có một phần bù $J$, và $1 = e + f$ với $e \in I$, $f \in J$. Với $x \in I$, phần tử $x - xe = xf$ nằm trong $I \cap J = 0$, nên $x = xe$. Với $x = e$ điều này cho $e^2 = e$, và $I = Re$. Vậy $e = e^m \in I^m$ với mọi $m$, và $I^m \neq 0$ khi $I \neq 0$.

Điều ngược lại cần một lũy đẳng nằm trong mỗi iđêan trái tối tiểu.

::: lemma lem:artw-brauer (Bổ đề Brauer) {lean="none: bổ đề Brauer cần một linh hóa tử và một lập luận cực tiểu qua nhiều bước, một lập luận dài mà Lean chưa có"}
Cho $L$ là một iđêan trái tối tiểu của một vành $R$ với $L^2 \neq 0$. Khi đó $L = Re$ với một lũy đẳng $e \in L$.
:::

::: proof
Vì $L^2 \neq 0$, có $a \in L$ với $La \neq 0$. Tập $La$ là một iđêan trái nằm trong $L$, nên $La = L$ theo tính tối tiểu. Nói riêng $ea = a$ với một $e \in L$ nào đó. Đặt $N = \{ x \in L : xa = 0 \}$. Nó là một iđêan trái nằm trong $L$, và $N \neq L$ vì $La \neq 0$. Vậy $N = 0$. Bây giờ $e^2 - e \in L$ và $(e^2 - e)a = e(ea) - ea = 0$, nên $e^2 - e \in N$ và $e^2 = e$. Vì $ea = a \neq 0$, nên $e \neq 0$. Vậy $Re$ là một iđêan trái khác không nằm trong $L$, và $Re = L$.
:::

@fig:artw-brauer minh họa chứng minh trong $R = M_2(\mathbb{Q})$. Cho $L$ là iđêan trái gồm các ma trận có cột thứ hai bằng $0$, được vẽ thành mặt phẳng các cột thứ nhất $(u, v)$. Với $a$ có cột thứ nhất $(2, 1)$, một phép tính ngắn cho $xa = 2x$ với mọi $x \in L$. Vậy $La = L$, $N = 0$, và $e = \tfrac{1}{2} a$, với cột thứ nhất $(1, \tfrac{1}{2})$. Khi đó $e^2 = e$, và $xe = x$ với $x \in L$, nên $Re = L$.

::: figure fig:artw-brauer {fig=a6-artw-brauer width=0.6}
Bổ đề Brauer trong $M_2(\mathbb{Q})$. Một ma trận của $L$ được vẽ bằng cột thứ nhất $(u, v)$ của nó. Phép nhân bên phải với $a$, có cột thứ nhất $(2, 1)$, nhân đôi mỗi điểm: nó gửi $e = (1, \tfrac{1}{2})$ thành $a$ và $x = (\tfrac{3}{2}, -1)$ thành $(3, -2)$. Phần tử $e$ với $ea = a$ chính là lũy đẳng của bổ đề.
:::

Điều kiện $L^2 \neq 0$ là cần thiết. Trong $T_2(k)$ iđêan trái $L = kE_{12}$ là tối tiểu, và $L^2 = 0$. Nếu $L = Re$ với $e^2 = e$, thì $e \in L^2 = 0$, nên $L = 0$, điều này sai.

## Tiêu chuẩn

::: theorem thm:artw-no-nilpotent (Vành nửa đơn qua các iđêan lũy linh)
Một vành Artin trái không có iđêan trái lũy linh nào khác $0$ là nửa đơn. Vậy một vành Artin trái là nửa đơn đúng khi nó không có iđêan trái lũy linh khác không.
:::

::: proof
Cho $R$ là vành Artin trái không có iđêan trái lũy linh khác không. Mỗi iđêan trái tối tiểu $L$ có $L^2 \neq 0$, vì nếu không thì $L$ lũy linh. Gọi $\mathcal{J}$ là tập các iđêan trái $J$ sao cho
$$ R = L_1 \oplus \dots \oplus L_m \oplus J $$
với một số iđêan trái tối tiểu $L_1, \dots, L_m$, với $m \geq 0$. Nó chứa $R$, nên nó có một phần tử tối tiểu $J$ (@def:flen-artinian-module).

Giả sử $J \neq 0$. Khi đó $J$ chứa một iđêan trái tối tiểu $L$, một phần tử tối tiểu của tập các iđêan trái khác không nằm trong $J$. Theo @lem:artw-brauer, $L = Re$ với $e^2 = e$. Đặt $J' = J \cap R(1 - e)$. Mỗi $x \in J$ viết được thành $x = xe + x(1 - e)$. Ở đây $xe \in L \subseteq J$, nên $x(1 - e) \in J'$. Nếu $y = re = s(1 - e)$ nằm trong $L \cap J'$, thì $y = ye = s(1 - e)e = 0$. Vậy $J = L \oplus J'$ và
$$ R = L_1 \oplus \dots \oplus L_m \oplus L \oplus J' . $$
Do đó $J' \in \mathcal{J}$, và $J' \subsetneq J$ vì $L \neq 0$. Điều này mâu thuẫn với cách chọn $J$. Vậy $J = 0$, và $R$ là tổng trực tiếp của các iđêan trái tối tiểu, chúng là các môđun trái đơn. Vậy $R$ là nửa đơn. Khẳng định thứ hai bổ sung điều ngược lại đã chứng minh ở trên.
:::

::: lean thm:artw-no-nilpotent
:::

Trong mọi vành, phiên bản trái và phiên bản hai phía trùng nhau. Nếu $L$ là một iđêan trái lũy linh với $L^m = 0$, thì $LR$ là một iđêan hai phía, và $(LR)^m \subseteq L^m R = 0$, vì $RL \subseteq L$. Vậy đối với một đại số hữu hạn chiều, @thm:artw-no-nilpotent chính là điều kiện của Wedderburn. Không có điều kiện Artin thì định lý sai: $\mathbb{Z}$ không có iđêan lũy linh nào khác $0$, nhưng nó không nửa đơn. Chương 12 nghiên cứu iđêan lũy linh lớn nhất của một vành Artin, tức căn Jacobson.

Định lý cũng cho điều ngược lại của định lý Maschke. Cho $G$ là một nhóm hữu hạn, $k$ là một trường với $\operatorname{char} k$ chia hết $|G|$, và $s = \sum_{g \in G} g \in k[G]$. Khi đó $hs = sh = s$ với mọi $h \in G$, nên $ks$ là một iđêan hai phía. Ngoài ra $s^2 = \sum_{h} hs = |G| \, s = 0$. Vậy $ks$ là một iđêan lũy linh khác không, và $k[G]$ không nửa đơn. Chẳng hạn $\mathbb{F}_2[S_3]$ và $\mathbb{F}_3[S_3]$ không nửa đơn, còn $\mathbb{F}_5[S_3]$ là nửa đơn theo định lý Maschke. Với $G = C_2$ và $k = \mathbb{F}_2$, $ks$ là đường thẳng $L = \{0, 1 + g\}$ của @prop:ssm-f2-c2.

::: check chk:artw-nilpotent
1. Hãy tìm một iđêan lũy linh khác không của $\mathbb{Z}/12$. $\mathbb{Z}/30$ có nửa đơn không?
2. Trong $M_2(\mathbb{Q})$, cho $L$ là các ma trận có cột thứ nhất bằng $0$, và $a = E_{12} + 3E_{22}$. Có $La = L$ không? Hãy tìm $e \in L$ với $ea = a$.
3. $\mathbb{Q}[x]$ có nửa đơn không? Nó có iđêan lũy linh khác không nào không?
:::
