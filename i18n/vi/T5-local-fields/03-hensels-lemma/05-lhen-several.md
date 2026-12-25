---
title: "Nhiều ẩn"
source: content/T5-local-fields/03-hensels-lemma/05-lhen-several.md
source_hash: "7f024ec4"
translator: agent
reviewed_by: ""
---

Phương pháp Newton cũng dùng được cho một hệ phương trình. Đạo hàm trở thành một ma trận, và định thức của ma trận này thay cho $f'(a)$. Một vectơ $z = (z_1, \dots, z_n) \in K^n$ có chuẩn $\lVert z \rVert = \max \lvert z_i \rvert$.

::: theorem thm:lhen-several (Bổ đề Hensel với nhiều ẩn) {lean="none: Mathlib chỉ có bổ đề Hensel cho một ẩn"}
Cho $K$ là trường đầy đủ, và cho $F = (f_1, \dots, f_n)$ là các đa thức trong $\mathcal{O}[x_1, \dots, x_n]$. Gọi $M(x)$ là ma trận của các đạo hàm $\partial f_i/\partial x_j$ và đặt $J(x) = \det M(x)$. Cho $a \in \mathcal{O}^n$ với
$$ \lVert F(a) \rVert < \lvert J(a) \rvert^2 . $$ {#eq:lhen-several}
Khi đó có đúng một $\xi \in \mathcal{O}^n$ với $F(\xi) = 0$ và $\lVert \xi - a \rVert < \lvert J(a) \rvert$. Nó thỏa mãn
$$ \lVert \xi - a \rVert \leq \frac{\lVert F(a) \rVert}{\lvert J(a) \rvert} , \qquad \lvert J(\xi) \rvert = \lvert J(a) \rvert . $$ {#eq:lhen-several-distance}
:::

::: proof
*Kế hoạch.* Ta làm bước Newton $h = -M(a)^{-1}F(a)$ và chứng tỏ rằng $\lVert F \rVert$ trở nên nhỏ hơn nhiều, còn $\lvert J \rvert$ không đổi. Sau đó ta lấy giới hạn.

*Hai ước lượng.* Đặt $\delta = \lvert J(a) \rvert$, nên $0 < \delta \leq 1$. Với $x, h \in \mathcal{O}^n$, ta khai triển theo các lũy thừa của $h$ và được
$$ F(x + h) = F(x) + M(x)h + R , \qquad \lVert R \rVert \leq \lVert h \rVert^2 , $$ {#eq:lhen-several-taylor}
vì $R$ có các hệ số trong $\mathcal{O}$ và mỗi hạng tử có bậc ít nhất là $2$ theo $h$. Tương tự, $\lvert J(x + h) - J(x) \rvert \leq \lVert h \rVert$. Gọi $M^*(x)$ là ma trận phụ hợp, nên $M^*(x)M(x) = J(x)I$. Các phần tử của nó nằm trong $\mathcal{O}$. Nếu $J(x) \neq 0$ thì với mọi $z \in K^n$
$$ \lVert M(x)^{-1}z \rVert = \lVert J(x)^{-1}M^*(x)z \rVert \leq \lvert J(x) \rvert^{-1}\lVert z \rVert . $$ {#eq:lhen-several-inverse}

*Một bước.* Đặt $t = \lVert F(a) \rVert/\delta^2 < 1$ và $h = -M(a)^{-1}F(a)$. Theo @eq:lhen-several-inverse, $\lVert h \rVert \leq t\delta < \delta$. Vậy $a' = a + h$ nằm trong $\mathcal{O}^n$ và $\lvert J(a') \rvert = \delta$. Theo @eq:lhen-several-taylor, $F(a') = R$, nên $\lVert F(a') \rVert \leq t^2\delta^2$. Vậy $a'$ thỏa mãn @eq:lhen-several với cùng $\delta$ và với một số không vượt quá $t^2$ thay cho $t$.

*Giới hạn.* Ta lặp lại bước này và được một dãy $a_0 = a, a_1, a_2, \dots$ với $\lVert a_{i + 1} - a_i \rVert \leq \delta t^{2^i}$ và $\lVert F(a_i) \rVert \leq \delta^2t^{2^i}$. Đây là một dãy Cauchy theo từng tọa độ. Giới hạn $\xi \in \mathcal{O}^n$ của nó thỏa mãn $F(\xi) = 0$ và $\lVert \xi - a \rVert \leq \delta t = \lVert F(a) \rVert/\delta$. Vì số này nhỏ hơn $\delta$, ta có $\lvert J(\xi) \rvert = \delta$.

*Chỉ có một nghiệm.* Giả sử $\xi$ và $\xi + h$ là các nghiệm cách $a$ một khoảng nhỏ hơn $\delta$. Khi đó $\lVert h \rVert < \delta$ và $\lvert J(\xi) \rvert = \delta$. Theo @eq:lhen-several-taylor tại $\xi$, ta có $M(\xi)h = -R$, và theo @eq:lhen-several-inverse
$$ \lVert h \rVert \leq \delta^{-1}\lVert R \rVert \leq \delta^{-1}\lVert h \rVert^2 . $$
Nếu $h \neq 0$ thì $\delta \leq \lVert h \rVert$. Đây là một mâu thuẫn.
:::

Với $n = 1$, đây là @prop:lhen-newton, chỉ khác là ở đó ta biết chính xác khoảng cách. Với nhiều ẩn, ta chỉ có một cận trên của khoảng cách. Nếu $J(a)$ khả nghịch thì giả thiết nói rằng $a$ là một nghiệm modulo $\mathfrak{m}$ với ma trận khả nghịch, và nghiệm này được nâng theo đúng một cách.

## Các nhân tử không nguyên tố cùng nhau modulo iđêan tối đại

Một phép phân tích $f = gh$ là một hệ phương trình với các ẩn là các hệ số của $g$ và $h$. Hệ này có định thức nào?

::: corollary cor:lhen-resultant (Nâng nhờ kết thức) {lean="none: chứng minh cần bổ đề Hensel cho nhiều ẩn, mà Mathlib không có"}
Cho $K$ là trường đầy đủ, và cho $f, g_0, h_0 \in \mathcal{O}[x]$, với $g_0$ có hệ số cao nhất 1 và $\deg(f - g_0h_0) < \deg f$. Giả sử
$$ \lVert f - g_0h_0 \rVert < \lvert \operatorname{Res}(g_0, h_0) \rvert^2 . $$ {#eq:lhen-resultant-condition}
Khi đó có $g, h \in \mathcal{O}[x]$ với $f = gh$, trong đó $g$ có hệ số cao nhất 1 và có cùng bậc với $g_0$, $\deg h = \deg h_0$, và
$$ \lVert g - g_0 \rVert , \ \lVert h - h_0 \rVert \ \leq \ \frac{\lVert f - g_0h_0 \rVert}{\lvert \operatorname{Res}(g_0, h_0) \rvert} . $$ {#eq:lhen-resultant-distance}
:::

::: proof
Đặt $d = \deg f$ và $m = \deg g_0$. Giả thiết về bậc nói rằng $\deg h_0 = d - m$ và $h_0$ có cùng hệ số cao nhất với $f$. Ta tìm $g = g_0 + u$ và $h = h_0 + w$ với $\deg u < m$ và $\deg w < d - m$. Khi đó $d$ hệ số của $u$ và $w$ là các ẩn. Hệ số của $x^d$ trong $f - gh$ luôn bằng $0$, và $d$ hệ số còn lại cho các phương trình.

Phần tuyến tính của $gh$ theo $u$ và $w$ tại điểm $u = w = 0$ là $(u, w) \mapsto g_0w + h_0u$. Ta tính định thức của nó trên không gian các đa thức có bậc nhỏ hơn $d$. Vì $g_0$ có hệ số cao nhất 1, các đa thức $g_0x^j$ với $j < d - m$ và $x^i$ với $i < m$ là một cơ sở trên $\mathcal{O}$. Phép đổi cơ sở từ cơ sở thông thường $1, x, \dots, x^{d - 1}$ có định thức $\pm1$. Trong cơ sở này, phần $w \mapsto g_0w$ là ánh xạ đồng nhất. Phần $u \mapsto h_0u$, modulo các bội của $g_0$, là phép nhân với $h_0$ trên $\mathcal{O}[x]/(g_0)$. Vậy theo @eq:lhen-resultant, định thức là $\pm\operatorname{Res}(g_0, h_0)$. Bây giờ @thm:lhen-several cho ta khẳng định cần chứng minh.
:::

Nếu $\operatorname{Res}(g_0, h_0)$ khả nghịch, ta trở lại trường hợp các rút gọn nguyên tố cùng nhau. Với $g_0 = x - a$, gọi $h_0$ là thương trong $f(x) = (x - a)h_0(x) + f(a)$. Khi đó $\operatorname{Res}(g_0, h_0) = h_0(a) = f'(a)$, và @eq:lhen-resultant-condition là điều kiện của Newton. Vậy với $m = 1$, hệ quả cho sự tồn tại của nghiệm trong @prop:lhen-newton.

::: example ex:lhen-cubic-second (Hai nghiệm bị che giấu)
Ta hoàn thành @ex:lhen-cubic-first. Nhân tử $Q(x)$ thỏa mãn $Q(x) \equiv x(x + 2) \pmod 8$. Lấy $g_0 = x$ và $h_0 = x + 2$. Khi đó $\operatorname{Res}(x, x + 2) = 2$, và
$$ \lVert Q(x) - x(x + 2) \rVert \leq \tfrac18 < \tfrac14 = \lvert 2 \rvert_2^2 . $$
Vậy $Q(x) = (x - \alpha)(x - \beta)$ với $\alpha, \beta \in \mathbb{Z}_2$. Khoảng cách từ các nhân tử tới $x$ và $x + 2$ không vượt quá $\frac18 : \frac12 = \frac14$, nên $\alpha \equiv 0$ và $\beta \equiv 2 \pmod 4$. Đó là các nghiệm $44$ và $42$ modulo $256$.

Ta cũng có thể bắt đầu trực tiếp từ @eq:lhen-cubic-split. Với $g_0 = x$ và $h_0 = (x - 1)(x + 2)$, kết thức là $h_0(0) = -2$ và sai số là $8$. Với $g_0 = x + 2$ và $h_0 = x(x - 1)$, kết thức là $h_0(-2) = 6$. Với $g_0 = x - 1$ và $h_0 = x(x + 2)$, kết thức là $h_0(1) = 3$. Trong cả ba trường hợp, sai số đủ nhỏ.
:::

::: example ex:lhen-double-factor (Điều kiện này loại trừ những gì)
Xét $f(x) = x^2 - 5$ trên $\mathbb{Z}_5$ và $g_0 = h_0 = x$. Sai số là $5$ và kết thức là $0$, nên hệ quả không cho kết luận. Điều này là tất nhiên, vì $f(x)$ bất khả quy. Với $f(x) = x^2 - 12$ trên $\mathbb{Z}_2$, lấy $g_0 = x - 2$ và $h_0 = x + 2$. Sai số là $8$ và kết thức là $4$, và $\frac18$ không nhỏ hơn $\frac1{16}$. Quả thật, $12 = 4 \cdot 3$ không phải là một bình phương trong $\mathbb{Q}_2$. Với $x^2 - 68$, sai số là $64$, và $\frac1{64} < \frac1{16}$. Vậy $68 = 4 \cdot 17$ là một bình phương.
:::

::: pitfall pit:lhen-more-unknowns (Nhiều ẩn hơn số phương trình)
@thm:lhen-several cần số phương trình bằng số ẩn. Nếu có ít phương trình hơn, trước hết hãy chọn các giá trị trong $\mathcal{O}$ cho các ẩn thừa ra. Sau đó, hãy dùng một ma trận con vuông có định thức đủ lớn của ma trận các đạo hàm. Nếu có nhiều phương trình hơn số ẩn thì không có cách chọn nào giúp được. Hai phương trình $x = 0$ và $x = p^m$ có một nghiệm chung modulo $p^m$ và không có nghiệm chung nào trong $\mathbb{Z}_p$.
:::

::: check chk:lhen-several
1. Chứng tỏ rằng $x^2 + y^2 = 5$, $xy = 7$ có đúng một nghiệm trong $\mathbb{Z}_5^2$ với $x \equiv 1$ và $y \equiv 2 \pmod 5$.
2. Tính $\operatorname{Res}(x^2 + 2, x^2 + 3)$. Kết quả nói gì về @ex:lhen-quartic?
3. Với những $c \in \mathbb{Z}_2$ nào, @cor:lhen-resultant với $g_0 = x - 1$ và $h_0 = x + 1$ chứng tỏ rằng $x^2 - 1 - c$ phân tích được trên $\mathbb{Q}_2$?
:::
