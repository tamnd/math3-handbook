---
title: "Các iđêan nil"
source: content/A18-noncommutative-rings/08-polynomial-identities/07-plyi-nil.md
source_hash: "25f85d2c"
translator: agent
reviewed_by: ""
---

Trong một PI-đại số, một iđêan một phía nil khác không cho một iđêan lũy linh khác không. Vậy một PI-đại số nửa nguyên tố không có iđêan một phía nil khác không nào.

## Các đại số không có phần tử đơn vị

Trong mục này và mục tiếp theo, một đại số không nhất thiết có đơn vị. Khi đó, như trong @sec:plyi-identities, một $k$-đại số là một không gian vectơ trên $k$ với một phép nhân song tuyến tính và kết hợp. Một iđêan trái của $A$ là một không gian con $L$ với $AL \subseteq L$, và một iđêan là một không gian con $I$ với $AI \subseteq I$ và $IA \subseteq I$. Với các không gian con $M$ và $M'$, tích $MM'$ là không gian sinh bởi các tích $uv$ với $u \in M$ và $v \in M'$, và $M^e$ là tích của $e$ bản sao của $M$. Một không gian con $M$ là nil nếu mỗi phần tử của nó là lũy linh, và là lũy linh nếu $M^e = 0$ với một $e \geq 1$ nào đó. Với các vành có đơn vị, đây là các khái niệm của A6, @def:jrad-nil-ideal.

Nếu $L$ là một iđêan trái và $x \in L$, thì $Ax = \{ ax : a \in A \}$ là một iđêan trái của $A$ nằm trong $L$. Nếu $A$ không có đơn vị, thì $x$ không nhất thiết nằm trong $Ax$.

::: lemma lem:plyi-nil (Các iđêan trái nil) {lean="none: Mathlib has IsNilpotent but no polynomial identities"}
Cho $A$ là một $k$-đại số, có hoặc không có đơn vị, thỏa một đồng nhất thức đa thức. Giả sử $A$ có một iđêan trái nil khác không $L$.

1. Khi đó $A$ có một iđêan trái lũy linh khác không.
2. Khi đó $A$ có một iđêan lũy linh khác không.
:::

::: proof
1. Ta dùng quy nạp theo bậc $d$ của đồng nhất thức. Ta có $A \neq 0$, nên theo @prop:plyi-linearization, $A$ thỏa một đồng nhất thức
$$ h = x_1 x_2 \cdots x_m + \sum_{\sigma \neq \mathrm{id}} \alpha_\sigma \, x_{\sigma(1)} \cdots x_{\sigma(m)} $$
với $1 \leq m \leq d$. Nếu $m = 1$, thì $h = x_1$ và $A = 0$, điều này sai. Vậy $m \geq 2$, và nói riêng $d \geq 2$. Gom các đơn thức của $h$ bắt đầu bằng $x_1$:
$$ h = x_1 \, g(x_2, \dots, x_m) + h' , $$
trong đó $g$ đa tuyến tính theo $x_2, \dots, x_m$ với hệ số $1$ tại $x_2 \cdots x_m$, và không đơn thức nào của $h'$ bắt đầu bằng $x_1$.

*Một phần tử có bình phương bằng không.* Cho $a \in L$ với $a \neq 0$, và cho $s$ là số nhỏ nhất sao cho $a^s = 0$. Khi đó $s \geq 2$. Đặt $x = a^{s-1}$. Khi đó $x \neq 0$, $x \in L$, và $x^2 = a^{2s-2} = 0$, vì $2s - 2 \geq s$. Đặt $\lambda = Ax$, một iđêan trái của $A$ nằm trong $L$. Nếu $\lambda = 0$, thì $kx$ là một iđêan trái, vì $A(kx) = 0$, và $(kx)^2 = kx^2 = 0$. Vậy $kx$ là một iđêan trái lũy linh khác không. Từ đây trở đi, giả sử $\lambda \neq 0$.

*Đồng nhất thức trên $\lambda$.* Cho $b_2, \dots, b_m \in A$, và đặt $x_1 = x$ và $x_i = b_i x$ với $i \geq 2$ trong $h$. Trong một đơn thức của $h'$, biến $x_1$ đứng ngay sau một $x_i$ nào đó với $i \geq 2$. Vậy đơn thức đó chứa nhân tử $b_i x \cdot x = 0$. Do đó
$$ 0 = h(x, b_2 x, \dots, b_m x) = x \, g(b_2 x, \dots, b_m x) . $$
Nhân bên trái với $b \in A$. Vậy $u \, g(u_2, \dots, u_m) = 0$ với mọi $u, u_2, \dots, u_m \in \lambda$.

*Một đại số thương của $\lambda$.* Iđêan trái $\lambda$ đóng với phép nhân, nên $\lambda$ là một đại số không có đơn vị. Cho $T = \{ u \in \lambda : \lambda u = 0 \}$. Đây là một iđêan của đại số $\lambda$: nếu $u \in T$ và $v \in \lambda$, thì $\lambda (vu) \subseteq \lambda u = 0$ và $\lambda (uv) = (\lambda u) v = 0$. Đa thức $g$ có hạng tử tự do bằng $0$, nên $g(u_2, \dots, u_m) \in \lambda$, và đoạn trên chỉ ra rằng phần tử này nằm trong $T$. Vậy đại số $\lambda / T$ thỏa đồng nhất thức $g$ bậc $m - 1 \leq d - 1$.

*Trường hợp $\lambda = T$.* Khi đó $\lambda \lambda = 0$, và $\lambda$ là một iđêan trái lũy linh khác không của $A$.

*Trường hợp $\lambda \neq T$.* Đại số $\lambda / T$ khác $0$, và nó là nil, vì $\lambda \subseteq L$. Vậy $\lambda / T$ là một iđêan trái nil khác không của chính nó, và nó thỏa một đồng nhất thức có bậc nhỏ hơn $d$. Theo quy nạp, $\lambda / T$ có một iđêan trái lũy linh khác không. Cho $U$ là nghịch ảnh của iđêan này trong $\lambda$. Khi đó $U$ là một không gian con với $\lambda U \subseteq U$, $U \not\subseteq T$, và $U^e \subseteq T$ với một $e \geq 1$ nào đó.

Ta khẳng định rằng $\lambda U$ là một iđêan trái lũy linh khác không của $A$. Đây là một iđêan trái, vì $A \lambda U \subseteq \lambda U$. Iđêan này khác $0$: nếu $\lambda U = 0$, thì mọi phần tử của $U$ nằm trong $T$. Vì $\lambda U \subseteq U$, ta được $(\lambda U)^e \subseteq U^e \subseteq T$. Vậy
$$ (\lambda U)^{e+1} \subseteq (\lambda U) \, T \subseteq \lambda \, (\lambda T) = 0 , $$
vì $U \subseteq \lambda$ và $\lambda T = 0$ (@fig:plyi-nil). Điều này chứng minh phần 1.

2. Cho $N$ là một iđêan trái lũy linh khác không, với $N^e = 0$, và cho $I = N + NA$. Khi đó $AI \subseteq N + NA$ và $IA \subseteq NA$, nên $I$ là một iđêan, và $I \neq 0$. Vì $AN \subseteq N$, ta có $NAN \subseteq NN$. Vậy $I^2 \subseteq N^2 + N^2 A$, và theo quy nạp $I^j \subseteq N^j + N^j A$. Do đó $I^e = 0$.
:::

::: figure fig:plyi-nil {fig=a18-plyi-nil width=0.8}
Các tập trong chứng minh phần 1 của @lem:plyi-nil. Phần tử $x$ của iđêan trái nil $L$ có $x^2 = 0$. Phần tử này không nhất thiết nằm trong $\lambda = Ax$. Iđêan $T$ của $\lambda$ bị $\lambda$ triệt tiêu từ bên trái. Nghịch ảnh $U$ của một iđêan trái lũy linh của $\lambda / T$ có $U^e \subseteq T$, và khi đó $(\lambda U)^{e+1} = 0$.
:::

Bổ đề không nói rằng $L$ lũy linh. Điều này có thể sai, ngay cả trong một đại số giao hoán.

::: example ex:plyi-nil-not-nilpotent (Một iđêan nil không lũy linh)
Cho $A = k[x_1, x_2, \dots] / (x_1^2, x_2^2, \dots)$. Các tích $x_{i_1} \cdots x_{i_r}$ với $i_1 < \dots < i_r$ tạo thành một cơ sở của $A$. Cho $I$ là iđêan sinh bởi tất cả các $x_i$. Một phần tử của $I$ là một tổ hợp của các tích các $x_i$ với $i \leq n$, với một $n$ nào đó. Lũy thừa bậc $n+1$ của phần tử đó là một tổ hợp của các tích gồm $n + 1$ chữ cái như vậy, nên mỗi tích lặp lại một chữ cái và bằng $0$. Vậy $I$ là nil. Nhưng $x_1 x_2 \cdots x_r \in I^r$ khác $0$, nên $I^r \neq 0$ với mọi $r$. Đại số $A$ giao hoán, nên nó thỏa $s_2$. Như bổ đề nói, $A$ có các iđêan lũy linh khác không, chẳng hạn $x_1 A$, với $(x_1 A)^2 = x_1^2 A = 0$.
:::

## Các PI-đại số nửa nguyên tố

Với một đa thức $f = \sum_w \alpha_w w$, cho $f^{\mathrm{op}} = \sum_w \alpha_w \bar w$, trong đó $\bar w$ là từ $w$ đọc ngược. Trong đại số đối $A^{\mathrm{op}}$, với tích $a * b = ba$, giá trị của một từ $\bar w$ là giá trị của $w$ trong $A$. Vậy $A^{\mathrm{op}}$ thỏa $f^{\mathrm{op}}$ nếu $A$ thỏa $f$, và $f^{\mathrm{op}} \neq 0$ nếu $f \neq 0$.

::: proposition prop:plyi-semiprime (Các PI-đại số nửa nguyên tố) {lean="none: Mathlib has no semiprime rings that do not commute"}
Cho $A$ là một $k$-đại số có đơn vị thỏa một đồng nhất thức đa thức.

1. Nếu $A$ nửa nguyên tố, thì mọi iđêan trái nil và mọi iđêan phải nil của $A$ đều bằng $0$.
2. Mọi iđêan trái nil và mọi iđêan phải nil của $A$ đều nằm trong căn nguyên tố $\operatorname{Nil}_*(A)$.
:::

::: proof
1. Cho $L$ là một iđêan trái nil khác không. Theo @lem:plyi-nil, $A$ có một iđêan trái lũy linh khác không. Điều này không thể xảy ra, theo phần 4 của @prop:prsr-semiprime. Một iđêan phải của $A$ là một iđêan trái của $A^{\mathrm{op}}$, với cùng các tích. Theo phần 5 của cùng mệnh đề đó, $A$ không có iđêan phải lũy linh khác không nào. Vậy $A^{\mathrm{op}}$ không có iđêan trái lũy linh khác không nào, và $A^{\mathrm{op}}$ nửa nguyên tố theo phần 4. Đại số này thỏa $f^{\mathrm{op}}$, trong đó $f$ là một đồng nhất thức của $A$. Vậy trường hợp thứ nhất áp dụng được cho $A^{\mathrm{op}}$.

2. Cho $N = \operatorname{Nil}_*(A)$. Theo phần 3 của @thm:prsr-prime-radical, vành $A / N$ nửa nguyên tố. Vành này thỏa đồng nhất thức của $A$, theo phần 4 của @prop:plyi-standard. Ảnh của một iđêan trái nil của $A$ là một iđêan trái nil của $A / N$. Theo phần 1, ảnh đó bằng $0$, nên iđêan trái nằm trong $N$. Các iđêan phải được xử lý theo cùng cách đó.
:::

Phần 2 của @thm:prsr-prime-radical chỉ ra rằng $\operatorname{Nil}_*(A)$ là một iđêan nil. Vậy với một PI-đại số $A$ có đơn vị, căn nguyên tố là iđêan trái nil lớn nhất, và cũng là iđêan phải nil lớn nhất.

::: check chk:plyi-nil

1. Trong @ex:plyi-nil-not-nilpotent, tính $(x_1 + x_2)^2$ và $(x_1 + x_2)^3$. Với những trường $k$ nào thì bình phương đó bằng $0$?
2. Trong chứng minh của @lem:plyi-nil, vì sao $x$ không phải lúc nào cũng nằm trong $\lambda = Ax$, và vì sao chứng minh không cần điều đó?
3. Cho $A = M_2(k)$. Những iđêan trái nào của $A$ là nil? Kiểm tra @prop:plyi-semiprime cho $A$.
:::
