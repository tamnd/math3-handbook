---
title: "Số nguyên đại số"
source: content/A8-representations-of-finite-groups/07-burnside-paqb/02-bpq-integers.md
source_hash: "608eff6e"
translator: agent
reviewed_by: ""
---

Các số $i$, $\sqrt 2$ và $\omega = e^{2\pi i/3}$ không phải là số nguyên, nhưng mỗi số là nghiệm của một đa thức có hệ số nguyên và hệ số cao nhất bằng $1$: $x^2 + 1$, $x^2 - 2$ và $x^2 + x + 1$. Số $\frac12$ là nghiệm của $2x - 1$, và không là nghiệm của đa thức nào như vậy. Mục này chứng minh rằng các số thuộc loại thứ nhất tạo thành một vành, rằng vành này chứa mọi giá trị của đặc trưng, và rằng các phần tử hữu tỉ của nó là các số nguyên.

## Định nghĩa và ví dụ

::: definition def:bpq-algebraic-integer (Số nguyên đại số)
Một số phức $\alpha$ là một **số nguyên đại số** nếu $f(\alpha) = 0$ với một đa thức monic $f = x^n + a_{n-1}x^{n-1} + \dots + a_0$ nào đó, trong đó $n \ge 1$ và $a_0, \dots, a_{n-1} \in \mathbb{Z}$.
:::

::: lean def:bpq-algebraic-integer
:::

Mỗi số nguyên $m$ là một số nguyên đại số, là nghiệm của $x - m$. Mỗi căn của đơn vị $\varepsilon$ với $\varepsilon^n = 1$ là một số nguyên đại số, là nghiệm của $x^n - 1$. Tỉ số vàng $\varphi = \frac{1 + \sqrt 5}{2}$ là một số nguyên đại số, là nghiệm của $x^2 - x - 1$. Mỗi số nguyên đại số là một [[algebraic-number|số đại số]], nhưng không phải mỗi số đại số đều là số nguyên đại số.

Với $\alpha \in \mathbb{C}$, gọi $\mathbb{Z}[\alpha]$ là tập các số $f(\alpha)$ với $f \in \mathbb{Z}[x]$. Nó là vành con nhỏ nhất của $\mathbb{C}$ chứa $\alpha$. Vì $\omega^2 = -1 - \omega$, mỗi lũy thừa của $\omega$ có dạng $a + b\omega$ với $a, b \in \mathbb{Z}$. Vậy $\mathbb{Z}[\omega]$ là tập các số này, một dàn trong mặt phẳng (@fig:bpq-lattice). Tích của hai điểm dàn lại là một điểm dàn. Chẳng hạn,
$$ (2 + \omega)(1 - \omega) = 2 - \omega - \omega^2 = 3 . $$

::: figure fig:bpq-lattice {fig=a8-bpq-lattice width=0.8}
Vành $\mathbb{Z}[\omega]$, với $\omega = e^{2\pi i/3}$, được xem như dàn các điểm $a + b\omega$ với $a, b \in \mathbb{Z}$. Hai điểm $2 + \omega$ và $1 - \omega$ có tích bằng $3$. Như một $\mathbb{Z}$-môđun, vành này có cơ sở $1, \omega$.
:::

## Một phép thử bằng môđun

Dàn $\mathbb{Z}[\omega]$ được sinh như một $\mathbb{Z}$-môđun bởi hai số $1$ và $\omega$. Tính hữu hạn sinh như vậy là phép thử cho số nguyên đại số. Với $\frac12$ phép thử thất bại, vì các lũy thừa $2^{-k}$ có mẫu số ngày càng lớn.

::: proposition prop:bpq-module-criterion (Phép thử bằng môđun)
Với $\alpha \in \mathbb{C}$, các khẳng định sau là tương đương.

1. $\alpha$ là một số nguyên đại số.
2. $\mathbb{Z}[\alpha]$ là một $\mathbb{Z}$-môđun hữu hạn sinh.
3. Có một $\mathbb{Z}$-môđun con hữu hạn sinh $M$ của $\mathbb{C}$ với $1 \in M$ và $\alpha M \subseteq M$.
:::

::: proof
(1) kéo theo (2). Cho $\alpha^n = -(a_{n-1}\alpha^{n-1} + \dots + a_0)$ với các số nguyên $a_i$. Khi đó mỗi lũy thừa $\alpha^k$ với $k \ge n$ là một tổ hợp nguyên của các lũy thừa thấp hơn. Bằng quy nạp theo $k$, mọi $\alpha^k$ nằm trong $\mathbb{Z}$-bao tuyến tính của $1, \alpha, \dots, \alpha^{n-1}$, và $\mathbb{Z}[\alpha]$ cũng vậy.

(2) kéo theo (3). Lấy $M = \mathbb{Z}[\alpha]$.

(3) kéo theo (2). Cho $m_1, \dots, m_r$ sinh ra $M$, và cho $\pi: \mathbb{Z}^r \to M$ đưa $(c_i)$ tới $\sum_i c_im_i$. Vì $1 \in M$ và $\alpha M \subseteq M$, mọi lũy thừa của $\alpha$ nằm trong $M$, nên $\mathbb{Z}[\alpha] \subseteq M$. Nghịch ảnh ngược $N = \pi^{-1}(\mathbb{Z}[\alpha])$ là một môđun con của $\mathbb{Z}^r$. Nó tự do với hạng hữu hạn theo A4, @thm:snf-submodule-free, vì $\mathbb{Z}$ là một miền iđêan chính. Ảnh của một cơ sở của $N$ sinh ra $\pi(N) = \mathbb{Z}[\alpha]$.

(2) kéo theo (1). Cho $f_1(\alpha), \dots, f_s(\alpha)$ sinh ra $\mathbb{Z}[\alpha]$, với $f_i \in \mathbb{Z}[x]$, và cho $K$ lớn hơn bậc của mỗi $f_i$. Khi đó $\alpha^K = \sum_i c_if_i(\alpha)$ với các số nguyên $c_i$. Vậy $\alpha$ là một nghiệm của $x^K - \sum_i c_if_i$, một đa thức monic với hệ số nguyên.
:::

::: lean prop:bpq-module-criterion
:::

## Tổng và tích

::: theorem thm:bpq-ring (Các số nguyên đại số tạo thành một vành)
Nếu $\alpha$ và $\beta$ là các số nguyên đại số, thì $\alpha + \beta$, $\alpha\beta$ và $-\alpha$ cũng vậy. Do đó các số nguyên đại số tạo thành một vành con của $\mathbb{C}$.
:::

::: proof
Cho $\alpha$ và $\beta$ là nghiệm của các đa thức monic trong $\mathbb{Z}[x]$ có bậc $n$ và $m$. Gọi $M$ là $\mathbb{Z}$-bao tuyến tính của $nm$ số $\alpha^i\beta^j$ với $0 \le i < n$ và $0 \le j < m$. Khi đó $1 \in M$. Như trong chứng minh của @prop:bpq-module-criterion, $\alpha^n$ là một tổ hợp nguyên của $1, \dots, \alpha^{n-1}$, nên $\alpha M \subseteq M$. Tương tự, $\beta M \subseteq M$. Vậy $(\alpha + \beta)M \subseteq M$ và $\alpha\beta M \subseteq M$, và phần 3 của @prop:bpq-module-criterion áp dụng được cho $\alpha + \beta$ và cho $\alpha\beta$. Cuối cùng, $-\alpha$ là một nghiệm của $(-1)^nf(-x)$ nếu $\alpha$ là một nghiệm của $f$.
:::

::: lean thm:bpq-ring
:::

Chứng minh này không chỉ ra đa thức cụ thể nào. Với $\sqrt 2 + \sqrt 3$, bình phương hai lần cho $(x^2 - 5)^2 = 24$, nên nó là một nghiệm của $x^4 - 10x^2 + 1$.

## Số nguyên đại số hữu tỉ

::: proposition prop:bpq-rational (Số nguyên đại số hữu tỉ)
Cho $\alpha$ là một số nguyên đại số.

1. Đa thức monic $m \in \mathbb{Q}[x]$ có bậc nhỏ nhất với $m(\alpha) = 0$ có hệ số nguyên.
2. Nếu $\alpha$ hữu tỉ, thì $\alpha \in \mathbb{Z}$.
:::

::: proof
1. Cho $f \in \mathbb{Z}[x]$ là đa thức monic với $f(\alpha) = 0$. Khi đó $m$ chia hết $f$ trong $\mathbb{Q}[x]$, chẳng hạn $f = mh$ với $h$ monic. Chọn các số hữu tỉ dương $c$ và $d$ sao cho $cm$ và $dh$ nằm trong $\mathbb{Z}[x]$ và là nguyên bản, tức là các hệ số của chúng không có ước nguyên tố chung. Theo bổ đề Gauss (A4, @thm:pring-gauss-lemma), $cd\,f = (cm)(dh)$ là nguyên bản. Viết $cd = u/v$ dưới dạng tối giản. Khi đó $v$ chia hết mỗi hệ số của $uf$, nên chia hết $u$, vì $f$ là monic. Vậy $v = 1$, và $u = 1$ vì $uf$ là nguyên bản. Bây giờ $cd = 1$, và $c$ và $d$ là các hệ số cao nhất của $cm$ và $dh$, là các số nguyên dương. Vậy $c = 1$ và $m = cm \in \mathbb{Z}[x]$.
2. Với $\alpha$ hữu tỉ, $m = x - \alpha$. Theo phần 1, $\alpha \in \mathbb{Z}$.
:::

::: lean prop:bpq-rational
:::

Vậy một số hữu tỉ là nghiệm của một đa thức monic với hệ số nguyên thì là một số nguyên, và $\frac12$ không phải là số nguyên đại số.

## Các giá trị của đặc trưng

::: proposition prop:bpq-character-values (Các giá trị của đặc trưng là số nguyên đại số)
Cho $\chi$ là một đặc trưng của $G$. Mỗi giá trị $\chi(g)$ là một số nguyên đại số. Nếu $\chi(g)$ hữu tỉ, thì nó là một số nguyên.
:::

::: proof
Theo phần 2 của @prop:chor-basic, $\chi(g)$ là một tổng các căn của đơn vị. Mỗi căn của đơn vị là một số nguyên đại số, và tổng cũng vậy theo @thm:bpq-ring. Khẳng định thứ hai là phần 2 của @prop:bpq-rational.
:::

::: lean prop:bpq-character-values
:::

Giá trị $\varphi$ của một đặc trưng bậc $3$ của $A_5$ (@thm:ctab-a5) là một số nguyên đại số không hữu tỉ. Một đặc trưng bậc $2$ tại một phần tử cấp $5$ nhận giá trị $\varepsilon_1 + \varepsilon_2$ với hai căn bậc năm của đơn vị. @fig:bpq-sums cho thấy $15$ giá trị có thể có. Giá trị tuyệt đối của chúng là $2$, $\varphi$ và $\varphi - 1$.

::: figure fig:bpq-sums {fig=a8-bpq-sums width=0.7}
$15$ tổng $\zeta^a + \zeta^b$ với $0 \le a \le b \le 4$ và $\zeta = e^{2\pi i/5}$, cùng với đường tròn đơn vị. Năm số $2\zeta^a$ nằm trên đường tròn bán kính $2$. Năm tổng $\zeta^a + \zeta^{a+1}$ nằm trên đường tròn bán kính $\varphi \approx 1.618$, và năm tổng $\zeta^a + \zeta^{a+2}$ nằm trên đường tròn bán kính $\varphi - 1 \approx 0.618$. Cả $15$ số đều là số nguyên đại số.
:::

::: check chk:bpq-integers
1. Tìm một đa thức monic trong $\mathbb{Z}[x]$ có nghiệm $\sqrt 2 + i$.
2. $\frac{3 + \sqrt 5}{2}$ có phải là số nguyên đại số không? Còn $\frac{1 + \sqrt 3}{2}$ thì sao?
3. Một giá trị đặc trưng $\chi(g)$ thỏa mãn $2\chi(g) = 3$. Vì sao điều này không thể xảy ra?
:::
