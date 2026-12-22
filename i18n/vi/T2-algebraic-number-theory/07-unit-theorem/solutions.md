---
title: "Lời giải"
source: content/T2-algebraic-number-theory/07-unit-theorem/solutions.md
source_hash: "9ca91fe5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:unth-opening
1. Các lũy thừa chẵn, vì $\operatorname{N}(1 + \sqrt2) = -1$. Ta có $(1 + \sqrt2)^3 = 7 + 5\sqrt2$, và nghịch đảo của nó là $5\sqrt2 - 7$.
2. $2 + \sqrt3$, với chuẩn $4 - 3 = 1$.
3. $\sqrt[3]3 - 1$ là một nghiệm của $(x + 1)^3 - 3$, nên chuẩn của nó là $2$ và nó không khả nghịch. $\sqrt[3]9 - 2$ là một nghiệm của $(x + 2)^3 - 9$, nên chuẩn của nó là $1$ và nó là một phần tử khả nghịch.
:::

::: answer chk:unth-log
1. $\operatorname{Log}_K(\eta) = (0.881\ldots, -0.881\ldots)$. $H$ là đường thẳng $x_1 + x_2 = 0$, và $\Lambda_K$ gồm các bội nguyên của vectơ này.
2. Có một cặp phép nhúng phức, nên $\operatorname{Log}_K(1 + i) = 2\log\sqrt2 = \log2$. Tổng các tọa độ là $\log\lvert\operatorname{N}(\alpha)\rvert$, và nó chỉ bằng $0$ với các phần tử có chuẩn $\pm1$.
3. Tập thứ nhất không phải là một nhóm: với $\alpha = 2$, số đối của ảnh sẽ ứng với một số nguyên có chuẩn $\pm2^{-n}$. Tập thứ hai là tập mọi $\log\lvert x\rvert$ với $x \in \mathbb{Q}^{\times}$. Nó trù mật trong $\mathbb{R}$, nên nó không rời rạc.
:::

::: answer chk:unth-dirichlet
1. Các ký số là $(2, 1)$, $(0, 2)$ và $(n, 0)$. Các hạng là $2$, $1$ và $n - 1$.
2. Ở đây $r = 0$, và không có chỉ số $i \neq k$ nào. Dãy không nhất thiết nhỏ dần ở đâu cả, và thương của hai phần tử sinh của cùng một iđêan là một phần tử khả nghịch có giá trị tuyệt đối $1$.
3. Chẳng hạn ma trận có các hàng $(1, -1)$ và $(-1, 1)$. Ở bước cuối, $\sum_ja_{ij} > 0$ không đúng, và $x = (1, 1)$ là một nghiệm của $Ax = 0$.
:::

::: answer chk:unth-regulator
1. $R_K = \log(2 + \sqrt3) = 1.316\ldots$. Vì $7 + 4\sqrt3 = (2 + \sqrt3)^2$ nên chỉ số là $2$.
2. Các lôgarit là $kv_1 + v_2$ và $lv_1 + v_2$. Định thức của các hệ số là $k - l$. Vậy điều kiện là $k - l = \pm1$.
3. $(-0.809\ldots)(-0.220\ldots) - (0.588\ldots)(-0.588\ldots) = 0.178\ldots + 0.346\ldots = 0.525\ldots$, như trước.
:::

::: answer chk:unth-finding
1. Các chuẩn là $6$ và $-6$. Thương là $\frac{4 + \sqrt{10}}{2 + \sqrt{10}} = \frac{(4 + \sqrt{10})(\sqrt{10} - 2)}{6} = \frac{1 + \sqrt{10}}3$, không nằm trong vành. Vậy hai iđêan khác nhau. Liên hợp $2 - \sqrt{10}$ cũng có chuẩn $-6$, và $\frac{4 + \sqrt{10}}{2 - \sqrt{10}} = -(3 + \sqrt{10})$ là một phần tử khả nghịch.
2. $(\sqrt[3]9 - 2)^{-1} = 4 + 3\sqrt[3]3 + 2\sqrt[3]9 = 12.48\ldots$. Ở đây $A_K = (219/4)^{1/3} = 3.79\ldots$ và $A_K^2 = 14.41\ldots$ lớn hơn. Vậy nghịch đảo của $\sqrt[3]9 - 2$ là phần tử khả nghịch cơ bản.
3. $A_K = 44^{1/3} = 3.53\ldots$, $A_K^2 = 12.4\ldots$ và $A_K^3 = 44$. Vậy $k \leq 2$: phần tử khả nghịch $u$ là $\varepsilon_1$ hoặc $\varepsilon_1^2$.
:::

::: answer chk:unth-cm
1. $\mathbb{Q}(\sqrt{-5})$ với $K^+ = \mathbb{Q}$, $\mathbb{Q}(\zeta_7)$ với $K^+ = \mathbb{Q}(\zeta_7 + \zeta_7^{-1})$ và $\mathbb{Q}(\sqrt2, \sqrt{-3})$ với $K^+ = \mathbb{Q}(\sqrt2)$. Trường $\mathbb{Q}(\sqrt[4]2)$ có các phép nhúng thực.
2. $1 + \zeta_5 = \zeta_5^3(\zeta_5^{-3} + \zeta_5^{-2}) = \zeta_5^3 \cdot 2\cos(4\pi/5) = -\zeta_5^3\varphi$, vì $2\cos(\pi/5) = \varphi$.
3. $m = 2$, chỉ số là $2$ và phần tử khả nghịch cơ bản của $\mathbb{Q}(\sqrt3)$ là $2 + \sqrt3$. Theo @eq:unth-cm-regulator, $R_K = \log(2 + \sqrt3) = 1.316\ldots$.
:::

::: answer chk:unth-s-units
1. Có một iđêan nguyên tố trên $2$, vì $x^3 - 2 \equiv x^3 \pmod 2$. Modulo $5$, đa thức $x^3 - 2$ là $(x - 3)$ nhân một đa thức bậc hai bất khả quy, nên có hai iđêan nguyên tố trên $5$. Hạng là $1 + 3 = 4$.
2. Các iđêan nguyên tố trên $3$ là $\mathfrak{p}_3 = (3, 1 + \sqrt{-5})$ và liên hợp $\bar{\mathfrak{p}}_3$ của nó. Cả hai đều không phải iđêan chính, vì $x^2 + 5y^2 = 3$ không có nghiệm. Số lớp là $2$, nên $\mathfrak{p}_3^2$ và $\mathfrak{p}_3\bar{\mathfrak{p}}_3 = (3)$ là các iđêan chính. Ta có $\mathfrak{p}_3^2 = (2 - \sqrt{-5})$: chuẩn của $2 - \sqrt{-5}$ là $9$, nó nằm trong $\mathfrak{p}_3$ vì $2 - \sqrt{-5} = 3 - (1 + \sqrt{-5})$, và nó không chia hết cho $3$. Một phần tử $S$-khả nghịch có các số mũ $(k, l)$ với $k + l$ chẵn, và $(2, 0)$, $(1, 1)$ là một cơ sở của các cặp này. Vậy $-1$, $3$ và $2 - \sqrt{-5}$ là các phần tử sinh.
3. Từ $1 + 1 = 2$ có ba nghiệm của @ex:unth-two. Từ $1 + 2 = 3$ có $(\frac13, \frac23)$, $(\frac23, \frac13)$, $(3, -2)$, $(-2, 3)$, $(\frac32, -\frac12)$ và $(-\frac12, \frac32)$.
:::

::: answer chk:unth-norm-equations
1. $E_1 = \{1, -1, i, -i\}$, vì chuẩn của các phần tử khác không là dương. Các iđêan có chuẩn $5$ là $(2 + i)$ và $(2 - i)$. Vậy có hai lớp, mỗi lớp bốn phần tử: $\pm(2 + i), \pm(1 - 2i)$ và $\pm(2 - i), \pm(1 + 2i)$.
2. Không, vì một bình phương không bao giờ là $2$ modulo $3$. Iđêan $(1)$ là iđêan duy nhất có chuẩn $1$. Nó cho một lớp với $x^2 - 3y^2 = 1$ và không cho lớp nào với $x^2 - 3y^2 = -1$.
3. $\varphi^2 = (3 + \sqrt5)/2$ và $\varphi^3 = 2 + \sqrt5$. Vậy $k = 3$.
:::

## Bài tập

::: solution exr:unth-ranks
$\mathbb{Q}(\zeta_7)$ có bậc $6$ và không có phép nhúng thực nào, vì một trường thực chỉ chứa các căn của đơn vị $\pm1$. Vậy ký số là $(0, 3)$ và $r = 2$. $\mathbb{Q}(\sqrt[3]2)$ có ký số $(1, 1)$ và $r = 1$. $\mathbb{Q}(\sqrt2, \sqrt3)$ có ký số $(4, 0)$ và $r = 3$.
:::

::: solution exr:unth-minus-three
Các số nguyên của trường là $u = (a + b\sqrt{-3})/2$ với $a \equiv b \pmod 2$, và chuẩn $(a^2 + 3b^2)/4$ là dương. Vậy $u$ khả nghịch khi và chỉ khi $a^2 + 3b^2 = 4$. Các nghiệm là $a = \pm2$, $b = 0$ và $a = \pm1$, $b = \pm1$. Đây là sáu số $\pm1$, $(\pm1 \pm \sqrt{-3})/2$.
:::

::: solution exr:unth-not-square
Cả hai số có chuẩn $1 - 2 = -1$, vì $\operatorname{N}(-1) = 1$ trong một trường bậc hai. Chuẩn của một bình phương $\beta^2$ là $\operatorname{N}(\beta)^2 \geq 0$. Vậy cả hai đều không phải là bình phương.
:::

::: solution exr:unth-finite
Theo @thm:unth-dirichlet, nhóm các phần tử khả nghịch hữu hạn khi và chỉ khi $r_1 + r_2 = 1$. Vậy $(r_1, r_2)$ là $(1, 0)$ hoặc $(0, 1)$, và bậc $r_1 + 2r_2$ là $1$ hoặc $2$. Trong trường hợp thứ nhất, $K = \mathbb{Q}$. Trong trường hợp thứ hai, $K$ là một trường bậc hai không có phép nhúng thực nào, nên nó là trường bậc hai ảo.
:::

::: solution exr:unth-fundamental
Theo @thm:unth-dirichlet, dàn $\Lambda_K$ có một cơ sở $v_1, \dots, v_r$. Chọn các phần tử khả nghịch $\varepsilon_i$ với $\operatorname{Log}_K(\varepsilon_i) = v_i$. Khi đó @eq:unth-form với $s = r$ là khẳng định.

Bây giờ cho $\varepsilon_1, \dots, \varepsilon_r$ là các phần tử khả nghịch bất kỳ, và $w_i = \operatorname{Log}_K(\varepsilon_i)$. Nếu mọi phần tử khả nghịch có một dạng $\zeta\varepsilon_1^{k_1}\cdots\varepsilon_r^{k_r}$ thì $\operatorname{Log}_K$ của nó là $\sum_ik_iw_i$, nên các $w_i$ sinh ra $\Lambda_K$. Ngược lại, cho các $w_i$ sinh ra $\Lambda_K$. Chúng sinh ra không gian $r$ chiều $H$, nên chúng độc lập tuyến tính. Với một phần tử khả nghịch $u$, có các số nguyên duy nhất $k_i$ với $\operatorname{Log}_K(u) = \sum_ik_iw_i$. Khi đó $\zeta = u\varepsilon_1^{-k_1}\cdots\varepsilon_r^{-k_r}$ nằm trong hạt nhân $\mu_K$ của $\operatorname{Log}_K$, và nó được xác định bởi $u$ và các $k_i$.
:::

::: solution exr:unth-regulator
Cho $w_1, \dots, w_r$ là các hàng của $M$, và cho $N$ là ma trận $(r + 1) \times (r + 1)$ có các hàng $w_1, \dots, w_r$ và $e = (1, \dots, 1)/\sqrt{r + 1}$.

Phần 1 và 3. Chọn một cột $j$ và cộng mọi cột khác vào nó. Định thức của $N$ không thay đổi. Các tọa độ của mỗi $w_i$ có tổng $0$, nên cột $j$ bây giờ là $0$ ở $r$ hàng đầu, và ở hàng cuối nó là $(r + 1)/\sqrt{r + 1} = \sqrt{r + 1}$. Ta khai triển theo cột $j$ và được
$$ \lvert\det N\rvert = \sqrt{r + 1}\,\lvert\det M_j\rvert , $$
trong đó $M_j$ là $M$ bỏ cột $j$. Vế trái không phụ thuộc vào $j$, đó là phần 1. Vectơ $e$ có độ dài $1$ và trực giao với $H$. Vậy $\lvert\det N\rvert$, thể tích của ô của $w_1, \dots, w_r, e$, là thể tích của ô của $w_1, \dots, w_r$ trong $H$ nhân $1$. Đây là phần 3.

Phần 2. Với một hệ phần tử khả nghịch cơ bản, các $w_i$ sinh ra $\Lambda_K$, nên chúng là một cơ sở của $H$. Cùng với $e$, chúng là một cơ sở của $\mathbb{R}^{r+1}$. Vậy $\det N \neq 0$, và số này dương. Nếu $w_1', \dots, w_r'$ ứng với một hệ thứ hai thì cả hai đều là cơ sở của nhóm abel tự do $\Lambda_K$. Vậy $M' = BM$ với một ma trận nguyên $B$ có định thức $\pm1$ (A3, @prop:fab-unimodular). Ta xóa cột cuối ở cả hai vế và được $\lvert\det M_{r+1}'\rvert = \lvert\det B\rvert\lvert\det M_{r+1}\rvert = \lvert\det M_{r+1}\rvert$.
:::

::: solution exr:unth-minus-23
1. Theo @prop:nrmd-trinomial với $n = 3$, biệt thức của $x^3 - x - 1$ là $-(27 - 4) = -23$. Nó không có nhân tử bình phương, nên $\mathcal{O}_K = \mathbb{Z}[a]$ và $d_K = -23$ (@cor:nrmd-squarefree). Từ $a^3 - a = 1$ ta được $a(a^2 - 1) = 1$, nên $a^2 - 1 = a^{-1}$.
2. Phần tử khả nghịch $\varepsilon$ là thực và không phải $\pm1$, nên nó có bậc $3$. Vì $d_K < 0$ nên các liên hợp kia là $z$ và $\bar z$, và $\varepsilon\lvert z\rvert^2$ là chuẩn. Nó dương, nên nó là $1$ và $\lvert z\rvert = \varepsilon^{-1/2}$. Vết là $s = \varepsilon + 2\operatorname{Re}z \geq \varepsilon - 2\varepsilon^{-1/2} > 1 - 2 = -1$. Nó là một số nguyên, nên $s \geq 0$.

Đa thức $g$ có $\varepsilon$ là nghiệm thực duy nhất, nên $g(y) < 0$ với $y < \varepsilon$ thực và $g(y) > 0$ với $y > \varepsilon$. Bây giờ $g(1) = t - s < 0$, nên $t \leq s - 1$. Với $a^3 - 1 = a$ ta được
$$ g(a) = a - sa^2 + ta \leq a - sa^2 + (s - 1)a = -sa(a - 1) \leq 0 . $$
Nhưng $a \geq \varepsilon$ cho $g(a) \geq 0$. Vậy $g(a) = 0$, và $a = \varepsilon$. Do đó không có phần tử khả nghịch nào nằm thực sự giữa $1$ và $a$, và $a$ là cơ bản.
:::

::: solution exr:unth-sqrt-ten
Vì $10 \equiv 2 \pmod 4$ nên $\mathcal{O}_K = \mathbb{Z}[\sqrt{10}]$. Cho $u = x + y\sqrt{10} > 1$ là một phần tử khả nghịch. Khi đó $\lvert u'\rvert = 1/u < 1$, nên $2x = u + u' > 0$ và $2y\sqrt{10} = u - u' > 0$. Do đó $x, y \geq 1$ và $x^2 = 10y^2 \pm 1$. Với $y = 1$ điều này cho $x = 3$, và với $y$ lớn hơn thì $x$ cũng lớn hơn. Vậy $3 + \sqrt{10}$, có chuẩn $-1$, là phần tử khả nghịch nhỏ nhất lớn hơn $1$. Nó là phần tử khả nghịch cơ bản, và $R_K = \log(3 + \sqrt{10}) = 1.818\ldots$.
:::

::: solution exr:unth-gauss-s-units
Các iđêan nguyên tố là $(1 + i)$, $(2 + i)$ và $(2 - i)$, tất cả là iđêan chính. Ở đây $r = 0$, nên hạng là $3$, và các phần tử $S$-khả nghịch là $i^k(1 + i)^a(2 + i)^b(2 - i)^c$ với $0 \leq k \leq 3$ và $a, b, c \in \mathbb{Z}$.

Ta có $\operatorname{N}(3 + i) = 10$ và $3 + i = (1 + i)(2 - i)$. Hơn nữa $10 = 2 \cdot 5 = -i(1 + i)^2(2 + i)(2 - i)$. Vậy
$$ \frac{3 + i}{10} = \frac{1}{-i(1 + i)(2 + i)} = i\,(1 + i)^{-1}(2 + i)^{-1} . $$
:::

::: solution exr:unth-finite-index
Cho $\varepsilon_1, \dots, \varepsilon_r$ là một hệ phần tử khả nghịch cơ bản, và $\eta_i = \zeta_i\prod_j\varepsilon_j^{a_{ij}}$ với $\zeta_i \in \mu_K$ và một ma trận nguyên $A = (a_{ij})$. Ánh xạ $\zeta\prod_j\varepsilon_j^{k_j} \mapsto (k_1, \dots, k_r)$ là một đồng cấu từ $\mathcal{O}_K^{\times}$ lên $\mathbb{Z}^r$ với hạt nhân $\mu_K$. Nó đưa $\mu_K\langle\eta_1, \dots, \eta_r\rangle$ tới nhóm sinh bởi các hàng của $A$. Vậy chỉ số của nhóm con là chỉ số của nhóm các hàng của $A$ trong $\mathbb{Z}^r$.

Cho $D$ và $D_0$ là định thức của các lôgarit của các $\eta_i$ và của các $\varepsilon_j$, sau khi xóa cột cuối. Ma trận của cái thứ nhất là $A$ nhân ma trận của cái thứ hai, nên $D = \det A \cdot D_0$ và $\lvert D_0\rvert = R_K$. Các vectơ $\operatorname{Log}_K(\eta_i)$ độc lập tuyến tính, nên $D \neq 0$, theo phép tính cho phần 3 của @prop:unth-regulator. Do đó $\det A \neq 0$, và chỉ số là $\lvert\det A\rvert = \lvert D\rvert/R_K$ (A3, @prop:fab-index-det).
:::

::: solution exr:unth-artin
1. Số thực $u \neq \pm1$ là một phần tử khả nghịch, nên nó không hữu tỉ, và nó có bậc $3$. Vậy $1, u, u^2$ là một cơ sở của $K$, và theo @thm:nrmd-index, chỉ số của $\mathbb{Z}[u]$ hữu hạn và $\lvert\operatorname{disc}\mathbb{Z}[u]\rvert \geq \lvert d_K\rvert$. Vì $d_K < 0$ nên các liên hợp kia $z, \bar z$ không thực. Chuẩn $u\lvert z\rvert^2$ là dương, nên nó là $1$, và $\lvert z\rvert = u^{-1/2} = x^{-1}$. Viết $z = x^{-1}e^{i\varphi}$. Khi đó
$$ \lvert u - z\rvert^2 = x^4 - 2xc + x^{-2} = 2x(\xi - c), \qquad \lvert z - \bar z\rvert^2 = 4x^{-2}(1 - c^2) . $$
Biệt thức là $(u - z)^2(u - \bar z)^2(z - \bar z)^2$. Giá trị tuyệt đối của nó là $4x^2(\xi - c)^2 \cdot 4x^{-2}(1 - c^2) = 16(1 - c^2)(\xi - c)^2$.
2. Vì $x > 1$ nên ta có $x^3 + x^{-3} > 2$, do đó $\xi > 1$. Cho $g(c) = (1 - c^2)(\xi - c)^2$ và $h(c) = 2c^2 - \xi c - 1$. Khi đó
$$ g'(c) = -2c(\xi - c)^2 - 2(1 - c^2)(\xi - c) = 2(\xi - c)h(c) . $$
Ta có $h(-\frac12) = \frac12(\xi - 1) > 0$, $h(0) = -1 < 0$ và $h(1) = 1 - \xi < 0$. Đồ thị của $h$ là một parabol mở lên trên. Vậy $h$ có một không điểm $c_0$ trong $(-\frac12, 0)$, nó dương trên $[-1, c_0)$ và âm trên $(c_0, 1]$. Do đó $g$ đạt giá trị lớn nhất tại $c_0$. Ở đó $\xi c_0 = 2c_0^2 - 1$, nên $(\xi - c_0)^2 = \xi^2 + 2 - 3c_0^2$ và $c_0^2\xi^2 = 4c_0^4 - 4c_0^2 + 1$. Điều này cho
$$ g(c_0) = (1 - c_0^2)(\xi^2 + 2 - 3c_0^2) = \xi^2 + 1 - c_0^2 - c_0^4 . $$
3. Cho $c_1 = -\frac1{2x^3}$, một số trong $(-\frac12, 0)$. Khi đó
$$ h(c_1) = \frac{x^{-6}}2 + \frac{1 + x^{-6}}4 - 1 = \frac34(x^{-6} - 1) < 0 . $$
Vậy $c_0 < c_1 < 0$, và $4c_0^2 > 4c_1^2 = x^{-6} = u^{-3}$. Bây giờ $16\xi^2 = 4(x^3 + x^{-3})^2 = 4u^3 + 8 + 4u^{-3}$. Gộp lại,
$$ \lvert d_K\rvert \leq \lvert\operatorname{disc}\mathbb{Z}[u]\rvert \leq 4u^3 + 24 + 4u^{-3} - 16c_0^2 - 16c_0^4 < 4u^3 + 24 . $$
:::

::: solution exr:unth-cm
1. Cho $w = u/\bar u$. Số $\bar u = c(u)$ cũng là một phần tử khả nghịch, nên $w$ là một số nguyên đại số. Với mọi phép nhúng $\sigma$ của $K$, ta có $\lvert\sigma(\bar u)\rvert = \lvert\overline{\sigma(u)}\rvert = \lvert\sigma(u)\rvert$ theo @eq:unth-conjugation. Vậy mọi liên hợp của $w$ có giá trị tuyệt đối $1$, và $w$ là một căn của đơn vị (@thm:nfld-kronecker).
2. Theo phần 1, ánh xạ $\phi \colon E \to \mu_K$, $\phi(u) = u/\bar u$, là một đồng cấu. Hạt nhân của nó gồm các phần tử khả nghịch với $\bar u = u$, nằm trong $K^+$. Vậy hạt nhân là $E^+$. Với $\zeta \in \mu_K$ ta có $\bar\zeta = \zeta^{-1}$, nên $\phi(\zeta) = \zeta^2$. Do đó $\phi(\mu_KE^+) = \mu_K^2$. Nếu $\phi(u) = \zeta^2$ với một $\zeta \in \mu_K$ nào đó thì $\phi(u\zeta^{-1}) = 1$, nên $u\zeta^{-1} \in E^+$ và $u \in \mu_KE^+$. Vậy $\mu_KE^+$ là tập mọi $u$ mà $\phi(u)$ nằm trong $\mu_K^2$. Nó là hạt nhân của đồng cấu $E \to \mu_K/\mu_K^2$. Nhóm $\mu_K$ là cyclic có cấp chẵn (@prop:nfld-roots-of-unity), nên $\mu_K/\mu_K^2$ có cấp $2$. Do đó chỉ số là $1$ hoặc $2$, và nó là $2$ khi và chỉ khi một $\phi(u)$ nào đó không nằm trong $\mu_K^2$.
:::

::: solution exr:unth-cyclic-cubic
Mọi phép nhúng của $K$ có cùng ảnh. Bậc là lẻ, nên có một phép nhúng thực, và cả ba đều thực. Nếu $\sigma_1$ là một trong số đó thì các phép nhúng kia là $\sigma_1\sigma$ và $\sigma_1\sigma^2$. Vậy với $v = \operatorname{Log}_K(u) = (l_1, l_2, l_3)$ theo thứ tự này, $\operatorname{Log}_K(\sigma(u)) = (l_2, l_3, l_1) = Tv$ với một ánh xạ tuyến tính $T$ và $T^3 = 1$. Các căn của đơn vị trong $K$ là $\pm1$, nên $v \neq 0$.

Giả sử rằng $v$ và $Tv$ phụ thuộc tuyến tính. Khi đó $Tv = cv$ với $c \in \mathbb{R}$, và $v = T^3v = c^3v$, nên $c = 1$. Khi đó $l_1 = l_2 = l_3$, và tổng $0$ cho $v = 0$, một mâu thuẫn. Vậy chúng độc lập, và @exr:unth-finite-index với $r = 2$ cho chỉ số hữu hạn. Điều tương tự đúng với $\sigma^2$, cũng sinh ra nhóm.

Trong một trường bậc hai thực, $u\sigma(u) = \pm1$. Vậy $\operatorname{Log}_K(\sigma(u)) = -\operatorname{Log}_K(u)$, và hai vectơ luôn phụ thuộc, chẳng hạn với $u = 1 + \sqrt2$.
:::

::: solution exr:unth-zeta-8
Số $\zeta = (1 + i)/\sqrt2$ là một căn nguyên thủy bậc tám của đơn vị, và $K = \mathbb{Q}(\zeta)$ với đa thức cực tiểu $x^4 + 1$. Cho $w$ là cấp của $\mu_K$. Khi đó $8$ chia hết $w$, và giá trị $\varphi(w)$ của hàm Euler chia hết $4$ (@prop:nfld-roots-of-unity), nên $w = 8$. Chuẩn của $\lambda = 1 - \zeta$ là giá trị $2$ của $x^4 + 1$ tại $1$, và $\lambda/\bar\lambda = -\zeta = \zeta^5$.

Giả sử chỉ số là $2$. Theo @prop:unth-cm, có một phần tử khả nghịch $u$ với $u/\bar u = \zeta^k$ và $k$ lẻ. Khi đó $\beta = u/\lambda$ có $\beta/\bar\beta = \zeta^{k-5}$ với một số mũ chẵn $k - 5 = 2j$. Vậy $\gamma = \zeta^{-j}\beta$ thỏa mãn $\gamma = \bar\gamma$, và $\gamma \in K^+ = \mathbb{Q}(\sqrt2)$. Do đó $\operatorname{N}_{K/\mathbb{Q}}(\gamma) = \operatorname{N}_{K^+/\mathbb{Q}}(\gamma)^2$ là bình phương của một số hữu tỉ. Mặt khác, các chuẩn từ $K$ là dương, nên $\operatorname{N}_{K/\mathbb{Q}}(\gamma) = 1/\operatorname{N}_{K/\mathbb{Q}}(\lambda) = \frac12$. Đây không phải là một bình phương, một mâu thuẫn. Vậy chỉ số là $1$. Theo @eq:unth-cm-regulator với $m = 2$, ta được $R_K = 2\log(1 + \sqrt2) = 1.762\ldots$.
:::

::: solution exr:unth-two-three
Cho $x + y = 1$ là một nghiệm. Viết $x = p/q$ và $y = p'/q$ với các số nguyên $p, p', q$ không có nhân tử chung. Khi đó $p + p' = q$, nên hai số bất kỳ trong ba số nguyên tố cùng nhau. Với mọi số nguyên tố $\ell \neq 2, 3$, ta có $v_\ell(p) = v_\ell(p') = v_\ell(q)$. Vậy không có số nguyên tố nào như thế chia hết một trong ba số, và mỗi số là $\pm2^a3^b$. Trong $p + p' - q = 0$, số hạng có giá trị tuyệt đối lớn nhất có giá trị tuyệt đối bằng tổng hai giá trị tuyệt đối kia. Vậy các giá trị tuyệt đối là $A \leq B < C$ với $A + B = C$.

Nhiều nhất một trong $A, B, C$ chia hết cho $2$, và nhiều nhất một số chia hết cho $3$. Vậy một trong chúng là $1$, và đó là $A$. Nếu $B = 1$ thì $C = 2$. Nếu $B > 1$ thì $B$ và $C$ là các số $2^a3^b$ nguyên tố cùng nhau và lớn hơn $1$. Vậy một số là $2^a$ và số kia là $3^b$ với $a, b \geq 1$, và $2^a - 3^b = \pm1$.

*Trường hợp* $2^a = 3^b + 1$. Khi đó $2^a \equiv 1 \pmod 3$, nên $a = 2c$ là chẵn và $3^b = (2^c - 1)(2^c + 1)$. Cả hai nhân tử là lũy thừa của $3$, và hiệu của chúng là $2$. Vậy chúng là $1$ và $3$, và $4 = 3 + 1$.

*Trường hợp* $3^b = 2^a + 1$. Với $a = 1$, đây là $3 = 2 + 1$. Với $a \geq 2$ ta có $3^b \equiv 1 \pmod 4$, nên $b = 2c$ là chẵn và $2^a = (3^c - 1)(3^c + 1)$. Cả hai nhân tử là lũy thừa của $2$, và hiệu của chúng là $2$. Vậy chúng là $2$ và $4$, và $9 = 8 + 1$.

Vậy $(A, B, C)$ là $(1, 1, 2)$, $(1, 2, 3)$, $(1, 3, 4)$ hoặc $(1, 8, 9)$. Ngược lại, $A + B = C$ cho các nghiệm
$$ \frac AC + \frac BC = 1, \qquad \frac CA - \frac BA = 1, \qquad \frac CB - \frac AB = 1 , $$
mỗi nghiệm với hai thứ tự của các số hạng. Đây là $6$ nghiệm cho mỗi bộ ba với $A \neq B$. Với $A = B = 1$, nghiệm thứ nhất như nhau theo cả hai thứ tự, và nghiệm thứ hai và thứ ba bằng nhau, nên có $3$ nghiệm. Một nghiệm $(x, y)$ xác định $p, p', q$ sai khác một dấu chung, nên nó xác định bộ ba. Tổng số nghiệm là $3 + 3 \cdot 6 = 21$.
:::

::: solution exr:unth-remak
1. Cho $\varepsilon > 1$ là phần tử khả nghịch cơ bản, nên $R = R_K = \log\varepsilon$ và $\varepsilon' = \pm\varepsilon^{-1}$. Vì $\mathcal{O}_K = \mathbb{Z}[(d_K + \sqrt{d_K})/2]$ nên ta có thể viết $\varepsilon = (x + y\sqrt{d_K})/2$ với các số nguyên $x, y$. Khi đó $y\sqrt{d_K} = \varepsilon - \varepsilon' > 0$, nên $y \geq 1$ và
$$ \sqrt{d_K} \leq \varepsilon - \varepsilon' \leq \varepsilon + \varepsilon^{-1} = 2\cosh R . $$
Đẳng thức xảy ra khi và chỉ khi $y = 1$ và $\varepsilon' = -\varepsilon^{-1}$. Khi đó $\operatorname{N}(\varepsilon) = (x^2 - d_K)/4 = -1$ và $d_K = x^2 + 4$, trong đó $x = \varepsilon + \varepsilon' > 0$. Ngược lại, cho $d_K = x^2 + 4$ với $x \geq 1$. Khi đó $\eta = (x + \sqrt{d_K})/2$ là một phần tử khả nghịch với $\eta + \eta^{-1} = \sqrt{d_K}$. Mọi phần tử khả nghịch $u > 1$ thỏa mãn $u + u^{-1} \geq u - u' \geq \sqrt{d_K}$ như trước, và $t + t^{-1}$ tăng với $t \geq 1$. Vậy $\eta$ là phần tử khả nghịch cơ bản, và đẳng thức xảy ra. Các ví dụ là $d_K = 5, 8, 13, 29$.
2. Cho $\varepsilon > 1$ là phần tử khả nghịch cơ bản trong phép nhúng thực. Khi đó $r = 1$ và $R_K = \log\varepsilon$, và @lem:unth-artin cho $\lvert d_K\rvert < 4\varepsilon^3 + 24 = 4e^{3R_K} + 24$.
3. Cho $K_q = \mathbb{Q}(\sqrt2, \sqrt{-q})$. Nó là một trường CM với trường con thực $\mathbb{Q}(\sqrt2)$, có số điều chỉnh $\log(1 + \sqrt2)$. Theo @eq:unth-cm-regulator với $m = 2$, số điều chỉnh của nó là $2\log(1 + \sqrt2)$ hoặc $\log(1 + \sqrt2)$. Các trường con bậc hai của $K_q$ là $\mathbb{Q}(\sqrt2)$, $\mathbb{Q}(\sqrt{-q})$ và $\mathbb{Q}(\sqrt{-2q})$. Vậy các trường $K_q$ khác nhau với các $q$ khác nhau. Theo định lý Hermite (@thm:geon-hermite), chỉ có hữu hạn trường trong số đó có $\lvert d_K\rvert \leq X$, với mỗi $X$. Vậy biệt thức của chúng không bị chặn, mặc dù các số điều chỉnh bị chặn.
:::

::: solution exr:unth-pure-table
Phép tìm kiếm của @alg:unth-cubic cho phần tử khả nghịch với mọi $m$ trừ $23$ và $29$. Với hai số này, chúng tôi đã tìm một phần tử khả nghịch theo cách khác, và dưới đây ta kiểm tra rằng nó không phải là lũy thừa. Với $\theta = \sqrt[3]m$, các kết quả như sau.

| $m$ | $\varepsilon$ | $R_K$ |
|---|---|---|
| $2$ | $1 + \theta + \theta^2$ | $1.347\ldots$ |
| $3$ | $4 + 3\theta + 2\theta^2$ | $2.524\ldots$ |
| $5$ | $41 + 24\theta + 14\theta^2$ | $4.811\ldots$ |
| $6$ | $109 + 60\theta + 33\theta^2$ | $5.789\ldots$ |
| $7$ | $4 + 2\theta + \theta^2$ | $2.441\ldots$ |
| $10$ | $(23 + 11\theta + 5\theta^2)/3$ | $3.148\ldots$ |
| $11$ | $89 + 40\theta + 18\theta^2$ | $5.587\ldots$ |
| $12$ | $55 + 24\theta + \tfrac{21}2\theta^2$ | $5.105\ldots$ |
| $13$ | $94 + 40\theta + 17\theta^2$ | $5.642\ldots$ |
| $14$ | $29 + 12\theta + 5\theta^2$ | $4.465\ldots$ |
| $15$ | $5401 + 2190\theta + 888\theta^2$ | $9.692\ldots$ |
| $17$ | $324 + 126\theta + 49\theta^2$ | $6.879\ldots$ |
| $19$ | $(14 + 5\theta + 2\theta^2)/3$ | $2.629\ldots$ |
| $20$ | $11 + 4\theta + \tfrac32\theta^2$ | $3.493\ldots$ |
| $21$ | $1705 + 618\theta + 224\theta^2$ | $8.539\ldots$ |
| $22$ | $793 + 283\theta + 101\theta^2$ | $7.774\ldots$ |
| $23$, xem bên dưới | $2166673601 + 761875860\theta + 267901370\theta^2$ | $22.595\ldots$ |
| $26$ | $9 + 3\theta + \theta^2$ | $3.283\ldots$ |
| $28$ | $(10 + 4\theta + \theta^2)/6$ | $1.654\ldots$ |
| $29$ | xem bên dưới | $40.270\ldots$ |
| $30$ | $811 + 261\theta + 84\theta^2$ | $7.796\ldots$ |

Bốn số còn lại cho các trường đã có trong bảng, vì $\sqrt[3]4 = \sqrt[3]2^{\,2}$, $\sqrt[3]9 = \sqrt[3]3^{\,2}$, $\sqrt[3]{18} = \sqrt[3]{12}^{\,2}/2$ và $\sqrt[3]{25} = \sqrt[3]5^{\,2}$. Số điều chỉnh nhỏ nhất là $1.347\ldots$ với $m = 2$ và $m = 4$. Số lớn nhất là $40.270\ldots$ với $m = 29$.

Với $m = 23$ phép tìm kiếm sẽ cần $267901370$ bước, và với $m = 29$ khoảng $10^{16}$ bước. Ở đó ta dùng các dàn. Với $s \geq 0$, gán cho $\alpha \in \mathcal{O}_K$ độ dài
$$ q_s(\alpha) = e^{-2s}\alpha^2 + 2e^s\lvert\sigma_2(\alpha)\rvert^2 . $$
Theo bất đẳng thức giữa trung bình cộng và trung bình nhân, $q_s(\alpha) \geq 3\lvert\operatorname{N}(\alpha)\rvert^{2/3} \geq 3$ với $\alpha \neq 0$. Với $s = \log\varepsilon$ ta có $q_s(\varepsilon) = 3$, nên $\varepsilon$ là một vectơ ngắn nhất. Cho $s$ tăng theo các bước nhỏ. Rút gọn lại cơ sở của bước trước đối với $q_s$ mới, và kiểm tra xem các vectơ ngắn có chuẩn $1$ không. Với $m = 29$, sau khoảng $160$ bước cỡ $1/4$, điều này cho
$$ \varepsilon = 102866541757601689 + 33481749309704842\,\theta + 10897883001448120\,\theta^2 . $$

Số $\varepsilon$ của bảng với $m = 23$ đến từ cùng phương pháp đó. Còn phải chứng tỏ rằng cả hai phần tử khả nghịch là cơ bản, trước hết với $m = 29$. Nếu $\varepsilon = \varepsilon_1^k$ thì $k \leq \log\varepsilon/\log A_K = 13.9\ldots$. Vậy chỉ cần $\varepsilon$ không phải là lũy thừa bậc $n$ với các số nguyên tố $n \leq 13$. Như trong @ex:unth-pure-cubics, ta lấy một số nguyên tố $p \equiv 1 \pmod n$ và một số nguyên $t$ với $t^3 \equiv 29 \pmod p$. Ánh xạ $\theta \mapsto t$ đưa $\varepsilon$ tới một lớp $w$ modulo $p$. Nếu $w^{(p-1)/n} \not\equiv 1$ thì $\varepsilon$ không phải là lũy thừa bậc $n$.

| $n$ | $2$ | $3$ | $5$ | $7$ | $11$ | $13$ |
|---|---|---|---|---|---|---|
| $p$ | $5$ | $7$ | $11$ | $71$ | $23$ | $53$ |
| $t$ | $4$ | $1$ | $6$ | $40$ | $8$ | $40$ |
| $w$ | $2$ | $2$ | $7$ | $2$ | $8$ | $4$ |
| $w^{(p-1)/n}$ | $4$ | $4$ | $5$ | $30$ | $18$ | $44$ |

Với $m = 23$, chuẩn của $\varepsilon$ là $1$ và $\log\varepsilon/\log A_K = 8.28\ldots$. Vậy các số nguyên tố $n \leq 7$ là đủ, bây giờ với $t^3 \equiv 23 \pmod p$.

| $n$ | $2$ | $3$ | $5$ | $7$ |
|---|---|---|---|---|
| $p$ | $11$ | $31$ | $11$ | $29$ |
| $t$ | $1$ | $12$ | $1$ | $25$ |
| $w$ | $2$ | $3$ | $2$ | $20$ |
| $w^{(p-1)/n}$ | $10$ | $25$ | $4$ | $7$ |

Cận $\varepsilon \leq A_K^2$ chứng minh ngay rằng phần tử khả nghịch là cơ bản với $m = 2, 3, 4, 7, 9, 14, 19, 20, 26, 28$. Trường hợp sát nhất là $m = 3$ với $\varepsilon = 12.48\ldots$ và $A_K^2 = 14.41\ldots$. Với các $m$ khác, ta cần lập luận của phép tìm kiếm hoặc một phép kiểm tra bằng các thặng dư.
:::

::: solution exr:unth-lean
```lean
import Mathlib.NumberTheory.Zsqrtd.Basic

example (k : ℕ) : IsUnit ((⟨1, 1⟩ : ℤ√2) ^ k) := by
  have h : (⟨1, 1⟩ : ℤ√2) * ⟨-1, 1⟩ = 1 := by
    ext <;> simp
  exact (IsUnit.of_mul_eq_one _ h).pow k
```
:::
