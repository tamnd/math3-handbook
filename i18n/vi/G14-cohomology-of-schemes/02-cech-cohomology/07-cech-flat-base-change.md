---
title: "Phép đổi cơ sở phẳng"
source: content/G14-cohomology-of-schemes/02-cech-cohomology/07-cech-flat-base-change.md
source_hash: "2ca80a33"
translator: agent
reviewed_by: ""
---

## Ánh xạ đổi cơ sở

Giả sử $X$ được định nghĩa bởi các phương trình trên một vành $A$, và cho $A \to B$ là một đồng cấu vành. Cũng các phương trình đó, xét trên $B$, định nghĩa $X_B = X \times_{\operatorname{Spec} A} \operatorname{Spec} B$. Đối đồng điều của $X_B$ có phải là đối đồng điều của $X$ lấy tích tensor với $B$ hay không? Với đường thẳng thì đúng như vậy: các đơn thức của @ex:cech-line là một cơ sở trên mọi vành.

Trước hết ta cần phép kéo lùi các lớp. Cho $h : X' \to X$ là một cấu xạ lược đồ và $\mathcal{F}$ là một $\mathcal{O}_X$-môđun. A10 cho ta một ánh xạ $H^i(X, \mathcal{F}) \to H^i(X', h^{-1}\mathcal{F})$ (@prop:drvf-pullback). Cùng với $h^{-1}\mathcal{F} \to h^\ast\mathcal{F}$, ta được
$$ h^\ast : H^i(X, \mathcal{F}) \to H^i(X', h^\ast\mathcal{F}) . $$ {#eq:cech-pullback}
Trên giải thức Godement, ánh xạ này gửi một họ mầm $(s_x)_{x \in X}$ đến họ $(h^\ast s_{h(x')})_{x' \in X'}$. Theo tính duy nhất trong @prop:drvf-pullback, đây là mô tả của cùng một ánh xạ. Mô tả này cho thấy $h^\ast$ giao hoán với các phép thu hẹp lên các tập mở, với dãy Mayer-Vietoris, và với ánh xạ so sánh $\kappa$ đối với một phủ $\mathfrak{U}$ của $X$ và phủ $h^{-1}(\mathfrak{U})$ của $X'$.

Bây giờ xét hình vuông của @fig:cech-base-change với $X' = X \times_Y Y'$ và $\mathcal{F}' = g'^\ast\mathcal{F}$. Với các tập mở $V \subseteq Y$ và $V' \subseteq g^{-1}(V)$, ta kéo lùi một lớp trên $f^{-1}(V)$ rồi thu hẹp nó:
$$ H^i(f^{-1}(V), \mathcal{F}) \to H^i(g'^{-1}(f^{-1}(V)), \mathcal{F}') \to H^i(f'^{-1}(V'), \mathcal{F}') . $$ {#eq:cech-base-change-local}
Các ánh xạ này tuyến tính trên $\mathcal{O}_Y(V)$. Chúng cho ta một cấu xạ $R^if_\ast\mathcal{F} \to g_\ast R^if'_\ast\mathcal{F}'$, và do đó, vì $g^\ast$ là liên hợp trái của $g_\ast$, cho ta *ánh xạ đổi cơ sở*
$$ g^\ast R^if_\ast\mathcal{F} \to R^if'_\ast\mathcal{F}' . $$ {#eq:cech-base-change}

::: figure fig:cech-base-change {fig=g14-cech-base-change width=0.95}
Hình vuông của một phép đổi cơ sở. Ánh xạ đổi cơ sở so sánh hai con đường từ $X$ đến $Y'$: lấy đối đồng điều dọc theo $f$ rồi kéo lùi theo $g$, hoặc kéo lùi theo $g'$ rồi lấy đối đồng điều dọc theo $f'$.
:::

## Định lý

::: theorem thm:cech-flat-base-change (Phép đổi cơ sở phẳng) {lean="none: phát biểu dùng các ảnh trực tiếp bậc cao của các bó tựa mạch lạc, mà thư viện này chưa phát biểu"}
Cho $f : X \to Y$ là một cấu xạ tựa compact và tựa tách, $g : Y' \to Y$ là một cấu xạ phẳng và $\mathcal{F}$ là một bó tựa mạch lạc trên $X$. Khi đó ánh xạ đổi cơ sở @eq:cech-base-change là một đẳng cấu với mọi $i \geq 0$. Nói riêng, với $Y = \operatorname{Spec} A$ và $Y' = \operatorname{Spec} B$, trong đó $B$ phẳng trên $A$, ánh xạ
$$ B \otimes_A H^i(X, \mathcal{F}) \to H^i(X_B, \mathcal{F}_B) $$ {#eq:cech-flat-affine}
là một đẳng cấu, trong đó $\mathcal{F}_B$ là kéo lùi của $\mathcal{F}$ lên $X_B$.
:::

Định lý này có tên là **phép đổi cơ sở phẳng**. Nếu $X$ là tách và $Y = \operatorname{Spec} A$ thì có một lý do ngắn gọn. Phức Čech trên $B$ là phức Čech trên $A$ lấy tích tensor với $B$, và một tích tensor phẳng giao hoán với đối đồng điều của một phức. Với $X$ tựa tách, mỗi lần ta thêm một mảnh afin. Ta dùng dãy Mayer-Vietoris, dãy này vẫn khớp sau một tích tensor phẳng.

::: proof
*Trường hợp afin.* Cho $Y = \operatorname{Spec} A$ và $Y' = \operatorname{Spec} B$. Với $U \subseteq X$ mở và tựa compact, gọi $U_B$ là nghịch ảnh của nó trong $X_B$, và gọi $P(U)$ là phát biểu rằng $B \otimes_A H^i(U, \mathcal{F}) \to H^i(U_B, \mathcal{F}_B)$ là một đẳng cấu với mọi $i \geq 0$. Cho $U = \operatorname{Spec} C$ là afin và $\mathcal{F}|_U = \widetilde{M}$. Khi đó $U_B = \operatorname{Spec}(B \otimes_A C)$, và $\mathcal{F}_B|_{U_B}$ ứng với môđun $(B \otimes_A C) \otimes_C M = B \otimes_A M$ (@prop:qcoh-tilde-rules). Vậy $P(U)$ đúng với $i = 0$, và với $i > 0$, cả hai vế bằng $0$ theo @thm:cech-affine.

Bây giờ giả sử có $P(U)$, $P(V)$ và $P(U \cap V)$. Dãy Mayer-Vietoris của $U$ và $V$ vẫn khớp sau khi lấy tích tensor với $A$-môđun phẳng $B$. Dãy này được ánh xạ vào dãy của $U_B$ và $V_B$, vì $U_B \cap V_B = (U \cap V)_B$. Theo bổ đề năm (@thm:chcx-five), $P(U \cup V)$ đúng. Vậy $P(X)$ suy ra từ @lem:cech-induction.

*Trường hợp tổng quát.* Khẳng định này là địa phương trên $Y'$. Cho $V' = \operatorname{Spec} B$ là một tập mở afin của $Y'$ sao cho $g(V') \subseteq V$, trong đó $V = \operatorname{Spec} A$ là một tập mở afin của $Y$. Khi đó $B$ phẳng trên $A$ (@prop:flm-affine). Cấu xạ $f'$ cũng là tựa compact và tựa tách (@prop:mph-permanence). Theo @thm:cech-direct-image, cả hai vế của @eq:cech-base-change là tựa mạch lạc trên $V'$, và chúng ứng với các $B$-môđun $B \otimes_A H^i(f^{-1}(V), \mathcal{F})$ và $H^i(f'^{-1}(V'), \mathcal{F}')$. Ánh xạ giữa hai môđun này là ánh xạ của trường hợp afin.
:::

Phép địa phương hóa $A \to A_a$ là phẳng, và trường hợp này là @prop:cech-localize đối với một hàm đến từ cơ sở. Trường hợp thứ hai được dùng hằng ngày là một mở rộng trường $k \subseteq K$. Khi đó $H^i(X_K, \mathcal{F}_K) = K \otimes_k H^i(X, \mathcal{F})$, nên các số chiều $h^i$ không thay đổi.

::: example ex:cech-conic (Một đường conic không có điểm thực)
Giả sử $C \subseteq \mathbb{P}^2_{\mathbb{R}}$ được cho bởi $x^2 + y^2 + z^2 = 0$, và gọi $\mathcal{O}_C(n)$ là thu hẹp của $\mathcal{O}(n)$. Đường conic này không có điểm nào với các tọa độ thực, nên nó không đẳng cấu với $\mathbb{P}^1_{\mathbb{R}}$. Trên $\mathbb{C}$, phương trình là $(x + iy)(x - iy) = (iz)^2$. Vậy $C_{\mathbb{C}} \cong \mathbb{P}^1_{\mathbb{C}}$ theo $x + iy = u^2$, $x - iy = v^2$, $iz = uv$, và $\mathcal{O}_C(n)$ trở thành $\mathcal{O}(2n)$. Theo phép đổi cơ sở phẳng, $h^0(C, \mathcal{O}_C(n)) = 2n + 1$ với $n \geq 0$ và $h^1(C, \mathcal{O}_C(n)) = -2n - 1$ với $n \leq -1$. Với $n = 0$, ta được $h^1(C, \mathcal{O}_C) = 0$, như trong @ex:cech-plane-curve với $d = 2$.
:::

## Sự hạ xuống của tính afin

Một đồng cấu vành $A \to B$ là phẳng trung thành nếu $B$ là phẳng và $N \otimes_A B \neq 0$ với mỗi $A$-môđun $N \neq 0$ (@def:flt-faithfully-flat). Mỗi mở rộng trường là một ví dụ.

::: corollary cor:cech-descent-affine (Tính afin sau một mở rộng phẳng trung thành) {lean="none: chứng minh dùng tiêu chuẩn đối đồng điều cho lược đồ afin, mà Mathlib không có"}
Cho $A \to B$ là một đồng cấu vành phẳng trung thành và $X$ là một lược đồ trên $A$. Nếu $X_B$ là afin thì $X$ là afin. Nói riêng, một lược đồ $X$ trên một trường $k$ là afin nếu $X_K$ là afin với một trường mở rộng $K$ nào đó của $k$.
:::

::: proof
Cấu xạ $h : X_B \to X$ là toàn ánh. Thật vậy, lấy $x \in X$ nằm trên $\mathfrak{p} \in \operatorname{Spec} A$. Vành $\kappa(\mathfrak{p}) \otimes_A B$ khác $0$, nên $\kappa(x) \otimes_{\kappa(\mathfrak{p})} (\kappa(\mathfrak{p}) \otimes_A B)$ khác $0$, và phổ của nó là thớ của $h$ trên $x$. Vậy $X = h(X_B)$ là tựa compact. Cho $U$ và $V$ là các tập mở afin của $X$. Khi đó $U_B$ và $V_B$ là các tập mở afin của lược đồ afin $X_B$, và $U_B \cap V_B$ là afin. Ảnh của nó qua $h$ là $U \cap V$, nên $U \cap V$ là tựa compact. Do đó $X$ là tựa tách (@lem:schm-qs-test).

Bây giờ cho $\mathcal{I}$ là một bó iđêan tựa mạch lạc trên $X$. Theo @thm:cech-flat-base-change, $B \otimes_A H^1(X, \mathcal{I}) \cong H^1(X_B, \mathcal{I}_B)$, và môđun này bằng $0$ vì $X_B$ là afin. Vì $B$ là phẳng trung thành, $H^1(X, \mathcal{I}) = 0$. Vậy $X$ là afin theo @thm:cech-serre-criterion.
:::

## Một phép đổi cơ sở không phẳng

::: example ex:cech-not-flat (Thớ của mặt phẳng bỏ đi gốc tọa độ)
Cho $X = \mathbb{A}^2_k \setminus \{0\}$ với các tọa độ $x, y$, cho $A = k[x]$, và cho $B = k = k[x]/(x)$, vành này không phẳng trên $A$. Thớ là $X_0 = \{x = 0\} = \operatorname{Spec} k[y, y^{-1}]$. Ở bậc $0$, ánh xạ @eq:cech-flat-affine là $k \otimes_{k[x]} k[x, y] = k[y] \to k[y, y^{-1}]$, và ánh xạ này không là toàn ánh. Phép nhân với $x$ cho ta dãy khớp $0 \to \mathcal{O}_X \to \mathcal{O}_X \to \mathcal{O}_{X_0} \to 0$. Dãy khớp dài của nó cho thấy các hàm còn thiếu đi đến đâu:
$$ 0 \to H^0(X, \mathcal{O}_X)/x \to H^0(X_0, \mathcal{O}_{X_0}) \xrightarrow{\ \delta\ } \{\alpha \in H^1(X, \mathcal{O}_X) : x\alpha = 0\} \to 0 . $$ {#eq:cech-not-flat-delta}
Với $b \geq 1$, hàm $y^{-b}$ trên thớ được gửi đến lớp của $x^{-1}y^{-b}$, sai khác dấu. Hàm này không phải là thu hẹp của một hàm trên $X$.
:::

Vậy một phép đổi cơ sở về một thớ có thể tạo ra các lát cắt mới, và các lát cắt mới đó được đo bằng các lớp bị một hàm của cơ sở triệt tiêu.

::: check chk:cech-flat-base-change

1. Cho $X$ là một lược đồ tựa compact và tựa tách trên $\mathbb{Z}$ và $\mathcal{F}$ là tựa mạch lạc. Biểu diễn $H^i(X_{\mathbb{Q}}, \mathcal{F}_{\mathbb{Q}})$ theo $H^i(X, \mathcal{F})$. Điều gì xảy ra với một lớp $\alpha$ có $6\alpha = 0$?
2. Đồng cấu $\mathbb{Z} \to \mathbb{Q}$ có phẳng trung thành không? Đồng cấu $\mathbb{Z} \to \mathbb{Z}[\frac{1}{2}] \times \mathbb{Z}[\frac{1}{3}]$ thì sao?
3. Trong @ex:cech-not-flat, tính cả hai vế của @eq:cech-flat-affine với $i = 1$.
:::
