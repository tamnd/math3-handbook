---
title: "Các phủ afin tính được đối đồng điều"
source: content/G14-cohomology-of-schemes/02-cech-cohomology/04-cech-covers.md
source_hash: "3412b724"
translator: agent
reviewed_by: ""
---

## Định lý so sánh

::: theorem thm:cech-compare (Đối đồng điều Čech của một phủ afin) {lean="none: Mathlib không có sự so sánh đối đồng điều Čech với đối đồng điều của bó"}
Cho $X$ là một lược đồ và $\mathfrak{U} = (U_i)_{i \in I}$ là một phủ mở mà mọi phần giao $U_{i_0 \dots i_p}$ đều là afin. Cho $\mathcal{F}$ là một bó tựa mạch lạc trên $X$. Khi đó ánh xạ so sánh
$$ \kappa^i : \check{H}^i(\mathfrak{U}, \mathcal{F}) \to H^i(X, \mathcal{F}) $$ {#eq:cech-compare}
là một đẳng cấu với mọi $i \geq 0$. Nếu $X$ là tách thì giả thiết này đúng với mọi phủ gồm các tập mở afin.
:::

::: proof
Với $i = 0$, đây là phần 1 của @prop:cech-map. Cho $i \geq 1$. Theo @thm:cech-affine, $H^q(U_{i_0 \dots i_p}, \mathcal{F}) = 0$ với mọi $q > 0$. Vậy giả thiết của @lem:cech-low đúng, và số hạng cuối cùng của @eq:cech-low bằng $0$. Do đó $\kappa^i$ là một đẳng cấu. Trong một lược đồ tách, giao của hai tập mở afin là afin (@prop:vlc-affine-intersection), nên mọi giao hữu hạn cũng là afin.
:::

Với một phủ như vậy, $\check{C}^\bullet(\mathfrak{U}, \mathcal{F})$ là **phức Čech của một phủ afin**. Các số hạng của nó là các môđun lát cắt trên các lược đồ afin, nên ta có thể tính toán với nó. Theo @prop:cech-map, đẳng cấu này là tự nhiên và tuyến tính, và nó tương thích với các phép làm mịn và các phép thu hẹp. Đẳng cấu này cũng tương thích với các cấu xạ nối của mọi dãy khớp các bó tựa mạch lạc, vì phép lấy lát cắt trên các lược đồ afin là khớp (@cor:qcoh-sections-exact).

::: corollary cor:cech-bound (Một cận theo số mảnh) {lean="none: phát biểu dùng sự so sánh đối đồng điều Čech với đối đồng điều của bó, mà Mathlib không có"}
Cho một lược đồ $X$ có một phủ gồm $r \geq 1$ tập mở sao cho mọi phần giao của các tập này đều là afin. Khi đó $H^i(X, \mathcal{F}) = 0$ với mọi $i \geq r$ và mọi bó tựa mạch lạc $\mathcal{F}$ trên $X$.
:::

::: proof
Phức có thứ tự không có dãy tăng $i_0 < \dots < i_p$ nào với $p \geq r$.
:::

Theo @thm:shfc-vanishing, ta có một cận theo số chiều, với mọi bó trên một không gian Noether. Ở đây cận là cho các bó tựa mạch lạc, và cận này có thể tốt hơn nhiều. Không gian $\mathbb{A}^3_k \setminus \{0\}$ có số chiều $3$, và ba tập afin phủ được nó. Vậy $H^i = 0$ với $i \geq 3$.

## Bốn phép tính

::: example ex:cech-line (Đường thẳng $\mathbb{P}^1$)
Cho $A$ là một vành. Giao của hai tập afin chuẩn của $\mathbb{P}^1_A$ là một tập afin. Vậy phép đếm của @sec:cech-opening bây giờ là một định lý trên mọi vành: môđun $H^0(\mathbb{P}^1_A, \mathcal{O}(m))$ là tự do hạng $m + 1$ với $m \geq 0$, và bằng $0$ với $m < 0$. Môđun $H^1(\mathbb{P}^1_A, \mathcal{O}(m))$ là tự do hạng $-m - 1$ với $m \leq -2$, và bằng $0$ với $m \geq -1$. Mọi nhóm $H^i$ với $i \geq 2$ bằng $0$.
:::

::: example ex:cech-punctured (Các không gian afin bỏ đi gốc tọa độ)
Với $X = \mathbb{A}^2_k \setminus \{0\}$, nhóm $H^1(X, \mathcal{O}_X)$ có cơ sở $x^{-a}y^{-b}$ với $a, b \geq 1$. Với $X = \mathbb{A}^3_k \setminus \{0\}$, ta đã tính trong @ex:cech-three-pieces rằng $H^1(X, \mathcal{O}_X) = 0$ và $H^2(X, \mathcal{O}_X) \neq 0$. Vậy không có hai tập afin nào có giao cũng là afin mà phủ được $\mathbb{A}^3_k \setminus \{0\}$.
:::

::: example ex:cech-plane-curve (Các đường cong phẳng)
Cho $F \in k[x, y, z]$ là thuần nhất bậc $d \geq 1$ sao cho $x^d$ có hệ số $1$ trong $F$. Đặt $C = V_+(F) \subseteq \mathbb{P}^2_k$. Điểm $[1 : 0 : 0]$ không nằm trên $C$, nên $C = U_1 \cup U_2$ với $U_1 = C \cap \{z \neq 0\}$ và $U_2 = C \cap \{y \neq 0\}$. Ta dùng các tọa độ ứng với $z = 1$. Các hàm trên $U_1$ là $k[x, y]/(F(x, y, 1))$. Vì $F$ là monic theo $x$, phép chia có dư cho ta cơ sở $x^jy^m$ với $0 \leq j < d$ và $m \geq 0$. Các hàm trên $U_2$ có cơ sở $(x/y)^j(1/y)^n$ với $0 \leq j < d$ và $n \geq 0$. Trên $U_1 \cap U_2$, cơ sở là $x^jy^m$ với $0 \leq j < d$ và $m \in \mathbb{Z}$. Vậy

| các hàm trên | cơ sở $x^jy^m$, $0 \leq j < d$, với |
| --- | --- |
| $U_1$ | $m \geq 0$ |
| $U_2$ | $m \leq -j$ |
| cả hai tập | $m = j = 0$ |
| không tập nào | $-j < m < 0$ |

Do đó $H^0(C, \mathcal{O}_C) = k$, và $H^1(C, \mathcal{O}_C)$ có số chiều $\sum_{j=1}^{d-1} (j - 1) = (d-1)(d-2)/2$. Trường $k$ là một trường bất kỳ, và $C$ có thể có các điểm kỳ dị hoặc các thành phần bội. Với $d = 1, 2, 3, 4, 5$, các số chiều là $0, 0, 1, 3, 6$.

Với đường cong bậc ba $y^2z = x^3 + xz^2$, cơ sở có một phần tử, là $x^2y^{-1}$. Trên $U_1 \cap U_2$, ta có
$$ \frac{y}{x} = \frac{y^2}{xy} = \frac{x^2 + 1}{y} = \frac{x^2}{y} + \frac{1}{y} , $$ {#eq:cech-cubic}
và $1/y$ là một hàm trên $U_2$. Vậy lớp của $y/x$ cũng sinh ra $H^1(C, \mathcal{O}_C)$.
:::

## Một phép quy nạp trên các tập mở

Với một lược đồ không tách, một phủ afin hữu hạn có thể có các phần giao không afin. Ta vẫn đi được từ các tập mở afin đến mọi tập mở tựa compact, nếu mỗi lần ta thêm một mảnh afin.

::: lemma lem:cech-induction (Quy nạp trên các tập mở tựa compact) {lean="none: Mathlib có nguyên lý này dưới tên AlgebraicGeometry.compact_open_induction_on ở một dạng khác, còn phát biểu được để lại cho một lượt sau"}
Cho $X$ là một lược đồ tựa tách, và cho $P(U)$ là một phát biểu về các tập mở tựa compact $U \subseteq X$. Giả sử

1. phát biểu $P(U)$ đúng với mọi tập mở afin $U$, và
2. nếu $P(U)$, $P(V)$ và $P(U \cap V)$ đúng thì $P(U \cup V)$ đúng.

Khi đó $P(U)$ đúng với mọi tập mở tựa compact $U$ của $X$.
:::

::: proof
Vì $X$ là tựa tách, $U \cap V$ là tựa compact nếu $U$ và $V$ là tựa compact. Trước hết, cho $W$ là tập con của một tập mở afin $\operatorname{Spec} A$. Khi đó $W = D(f_1) \cup \dots \cup D(f_n)$, và ta dùng quy nạp theo $n$. Với $n \leq 1$, tập $W$ là afin. Với $n > 1$, lấy $U = D(f_1) \cup \dots \cup D(f_{n-1})$ và $V = D(f_n)$. Tập $U \cap V$ là hợp của $n - 1$ tập $D(f_if_n)$, nên $P(U)$ và $P(U \cap V)$ đúng theo quy nạp.

Bây giờ cho $W = W_1 \cup \dots \cup W_n$ với các $W_i$ afin, và lại dùng quy nạp theo $n$. Lấy $U = W_1 \cup \dots \cup W_{n-1}$ và $V = W_n$. Khi đó $P(U)$ đúng theo quy nạp, và $P(U \cap V)$ đúng theo trường hợp thứ nhất, vì $U \cap V$ là tập con của tập afin $W_n$.
:::

::: proposition prop:cech-localize (Địa phương hóa và đối giới hạn lọc) {lean="none: phát biểu dùng đối đồng điều của các bó tựa mạch lạc dưới dạng các môđun, mà thư viện này chưa phát biểu"}
Cho $X$ là một lược đồ tựa compact và tựa tách, và cho $i \geq 0$.

1. Cho $\mathcal{F}$ là tựa mạch lạc, $f \in \Gamma(X, \mathcal{O}_X)$, và gọi $X_f$ là tập mở mà trên đó $f$ khả nghịch. Phép thu hẹp $H^i(X, \mathcal{F}) \to H^i(X_f, \mathcal{F})$ cảm sinh một đẳng cấu $H^i(X, \mathcal{F})_f \cong H^i(X_f, \mathcal{F})$.
2. Với một hệ lọc $(\mathcal{F}_j)$ các bó tựa mạch lạc, ánh xạ $\operatorname{colim} H^i(X, \mathcal{F}_j) \to H^i(X, \operatorname{colim} \mathcal{F}_j)$ là một đẳng cấu.
:::

::: proof
*Phần 1.* Gọi $P(U)$ là phát biểu rằng $H^i(U, \mathcal{F})_f \to H^i(U \cap X_f, \mathcal{F})$ là một đẳng cấu với mọi $i \geq 0$. Nếu $U$ là afin thì $U \cap X_f$ cũng là afin. Với $i = 0$, phát biểu là phần 3 của @thm:qcoh-affine, và với $i > 0$, cả hai vế bằng $0$. Bây giờ giả sử có $P(U)$, $P(V)$ và $P(U \cap V)$. Dãy Mayer-Vietoris của $U$ và $V$ (@thm:drvf-mayer-vietoris) tuyến tính trên $\Gamma(X, \mathcal{O}_X)$, vì giải thức Godement tuyến tính trên vành này. Dãy vẫn khớp sau khi địa phương hóa tại $f$. Ta ánh xạ dãy đó vào dãy Mayer-Vietoris của $U \cap X_f$ và $V \cap X_f$. Cứ ba ánh xạ kề nhau thì có hai ánh xạ là đẳng cấu, nên $P(U \cup V)$ đúng theo bổ đề năm (@thm:chcx-five). Khi đó @lem:cech-induction cho ta $P(X)$.

*Phần 2.* Lập luận cũng như vậy. Trên một tập mở afin, hàm tử $M \mapsto \widetilde{M}$ giao hoán với các đối giới hạn, vì nó là một liên hợp trái (@prop:qcoh-tilde-functor). Hơn nữa, các đối giới hạn lọc là khớp, và các nhóm bậc cao bằng $0$.
:::

Với mặt phẳng bỏ đi gốc tọa độ $X$ và $f = x$, phần 1 nói rằng $H^1(X, \mathcal{O}_X)_x = H^1(D(x), \mathcal{O}) = 0$. Ta thấy điều này trên cơ sở: mỗi $x^{-a}y^{-b}$ bị một lũy thừa của $x$ triệt tiêu.

## Các lược đồ có hai gốc

::: example ex:cech-doubled (Hai lược đồ không tách)
Hai lược đồ của @ex:schm-two-origins được vẽ trong @fig:cech-doubled.

1. *Đường thẳng.* Giao của hai đường thẳng afin là một tập afin, nên @thm:cech-compare đúng cho phủ này, mặc dù $X$ không tách. Theo @eq:shfc-two-origins, $H^0(X, \mathcal{O}_X) = k[t]$, và $H^1(X, \mathcal{O}_X) = k[t, t^{-1}]/k[t]$ có cơ sở $t^{-1}, t^{-2}, \dots$. Theo @cor:cech-bound, mọi nhóm khác bằng $0$.
2. *Mặt phẳng.* Gọi $U_1$ và $U_2$ là hai mặt phẳng, và $W = U_1 \cap U_2 = \mathbb{A}^2_k \setminus \{0\}$. Đối đồng điều bậc cao của $U_1$ và của $U_2$ bằng $0$. Ánh xạ $k[x, y] \times k[x, y] \to \Gamma(W, \mathcal{O}) = k[x, y]$ là toàn ánh. Vậy dãy Mayer-Vietoris cho ta
$$ H^1(X, \mathcal{O}_X) = 0 , \qquad H^2(X, \mathcal{O}_X) \cong H^1(W, \mathcal{O}_W) \neq 0 . $$ {#eq:cech-doubled-plane}
Phức Čech của phủ gồm hai tập afin $U_1, U_2$ không có số hạng nào ở bậc $2$. Vậy ở đây $\kappa^2$ không là toàn ánh, và $H^2 \neq 0$ mặc dù hai tập afin phủ được $X$. Cả @thm:cech-compare lẫn @cor:cech-bound đều cần giả thiết về các phần giao.
:::

::: figure fig:cech-doubled {fig=g14-cech-doubled width=0.95}
Hai bản sao của đường thẳng, và hai bản sao của mặt phẳng, được dán ở ngoài gốc. Phần giao của hai đường thẳng là tập afin $t \neq 0$. Phần giao của hai mặt phẳng là mặt phẳng bỏ đi gốc tọa độ, và nó không phải là afin.
:::

::: check chk:cech-covers

1. Một lược đồ tách $X$ được phủ bởi bốn tập mở afin, và $H^3(X, \mathcal{F}) \neq 0$ với một bó tựa mạch lạc $\mathcal{F}$. Ba tập mở afin có thể phủ được $X$ không?
2. Cho $C$ là một đường cong phẳng bậc $4$ như trong @ex:cech-plane-curve. Viết ba đơn thức $x^jy^m$ cho ta một cơ sở của $H^1(C, \mathcal{O}_C)$.
3. Bước nào trong chứng minh của @thm:cech-compare không đúng với mặt phẳng có hai gốc, và ở bậc nào?
:::
