---
title: "Bậc và phép chia"
source: content/A18-noncommutative-rings/07-skew-polynomial-rings/03-skpl-division.md
source_hash: "1cc3399a"
translator: agent
reviewed_by: ""
---

Khi $R$ là một miền và $\sigma$ là đơn ánh, bậc của một tích bằng tổng các bậc. Trên một vành chia, ta chia có dư được ở một phía, và ở cả hai phía khi $\sigma$ là toàn ánh.

## Bậc

Trong mục này, $R$ là một vành, $\sigma$ là một tự đồng cấu vành, $\delta$ là một $\sigma$-đạo hàm và $S = R[x; \sigma, \delta]$. Cho $f = \sum_i r_i x^i \neq 0$ trong $S$. Bậc $\deg f$ của $f$ là số $n$ lớn nhất với $r_n \neq 0$, và $r_n$ là hệ số cao nhất của $f$. Phần tử $0$ không có bậc. Bằng quy nạp theo $n$, ta có
$$ x^n r = \sigma^n(r) \, x^n + (\text{các số hạng bậc} < n) \qquad (r \in R) . $$ {#eq:skpl-xn-r}
Bước quy nạp là $x \cdot \sigma^{n-1}(r) x^{n-1} = \sigma^n(r) x^n + \delta(\sigma^{n-1}(r)) x^{n-1}$, và tích của $x$ với một số hạng bậc $< n - 1$ có bậc $< n$.

::: proposition prop:skpl-domain (Hạng tử cao nhất và miền) {lean="none: Mathlib has no ring R[x; σ, δ] with a skew derivation"}
Cho $R$ là một vành, $\sigma$ là một tự đồng cấu vành của $R$, $\delta$ là một $\sigma$-đạo hàm và $S = R[x; \sigma, \delta]$.

1. Cho $f, g \in S$ khác không, với các bậc $m, n$ và các hệ số cao nhất $a, b$. Khi đó $f g = a \sigma^m(b) x^{m+n} + (\text{các số hạng bậc} < m + n)$.
2. Nếu $R$ là một miền và $\sigma$ là đơn ánh, thì $\deg(f g) = \deg f + \deg g$ với mọi $f, g$ khác không, và $S$ là một miền.
:::

::: proof

1. Viết $f = a x^m + f_1$ và $g = b x^n + g_1$, với $f_1, g_1$ bằng $0$ hoặc có bậc nhỏ hơn. Theo @eq:skpl-xn-r, $a x^m \cdot b x^n = a \sigma^m(b) x^{m+n} + (\text{các số hạng bậc thấp hơn})$. Các tích $a x^m g_1$, $f_1 b x^n$ và $f_1 g_1$ có bậc $< m + n$ theo @eq:skpl-xn-r.
2. Vì $b \neq 0$ và $\sigma$ là đơn ánh, ta có $\sigma^m(b) \neq 0$, và $a \sigma^m(b) \neq 0$ vì $R$ là một miền. Vậy phần 1 cho bậc của tích, và $f g \neq 0$. Ngoài ra $S \neq 0$, vì $R \neq 0$.
:::

Điều kiện trên $\sigma$ là cần thiết. Cho $k$ là một trường và cho $\sigma$ là tự đồng cấu của $k[u]$ với $\sigma(u) = 0$, nên $\sigma(f) = f(0)$. Cho $\delta(f) = \bigl( f - f(0) \bigr) / u$. Bạn có thể kiểm tra @eq:skpl-twisted-leibniz cho $\delta$. Trong $k[u][v; \sigma, \delta]$, ta được $v u = \sigma(u) v + \delta(u) = 1$. Vậy tích $v u$ của một phần tử bậc $1$ theo $v$ và một phần tử bậc $0$ có bậc $0$. Đây là trường hợp $q = 0$ của đại số Weyl lượng tử trong @sec:skpl-quantum-weyl.

Một vành chia $D$ là một miền, và mọi tự đồng cấu vành $\sigma$ của $D$ đều là đơn ánh, vì hạt nhân của $\sigma$ là một iđêan không chứa $1$. Vậy trên $D$, công thức bậc đúng mà không cần điều kiện nào trên $\sigma$.

## Phép chia có dư

::: proposition prop:skpl-division (Phép chia có dư) {lean="none: Mathlib has no division with remainder for skew polynomials"}
Cho $D$ là một vành chia, $\sigma$ là một tự đồng cấu vành của $D$, $\delta$ là một $\sigma$-đạo hàm và $S = D[x; \sigma, \delta]$.

1. Với $f, g \in S$ và $g \neq 0$, có duy nhất một cặp $q, r \in S$ sao cho $f = q g + r$, với $r = 0$ hoặc $\deg r < \deg g$.
2. Mọi iđêan trái của $S$ đều có dạng $S g$. Vậy $S$ là Noether trái.
3. Nếu $\sigma$ là toàn ánh, thì với $f, g \in S$ và $g \neq 0$, có duy nhất một cặp $q', r' \in S$ sao cho $f = g q' + r'$, với $r' = 0$ hoặc $\deg r' < \deg g$. Mọi iđêan phải đều có dạng $g S$, và $S$ là Noether phải.
:::

::: proof

1. *Sự tồn tại.* Ta dùng quy nạp theo bậc của $f$. Nếu $f = 0$ hoặc $\deg f < \deg g$, ta lấy $q = 0$ và $r = f$. Trong trường hợp còn lại, cho $a x^m$ và $b x^n$ là các hạng tử cao nhất của $f$ và $g$, với $m \geq n$. Khi đó $\sigma^{m-n}(b) \neq 0$, và ta đặt $c = a \, \sigma^{m-n}(b)^{-1}$. Theo @prop:skpl-domain, $c x^{m-n} g$ có hạng tử cao nhất $c \sigma^{m-n}(b) x^m = a x^m$. Vậy $f - c x^{m-n} g$ bằng $0$ hoặc có bậc $< m$. Theo giả thiết quy nạp, phần tử này bằng $q_1 g + r$ với $r$ như yêu cầu, và $f = (c x^{m-n} + q_1) g + r$.

   *Tính duy nhất.* Cho $q g + r = q_1 g + r_1$, với cả hai số dư như yêu cầu. Khi đó $(q - q_1) g = r_1 - r$. Nếu $q \neq q_1$, thì vế trái có bậc $\geq \deg g$ theo @prop:skpl-domain, còn vế phải bằng $0$ hoặc có bậc $< \deg g$. Điều này không thể xảy ra, nên $q = q_1$ và $r = r_1$.

2. Cho $L$ là một iđêan trái. Nếu $L = 0$, thì $L = S \cdot 0$. Trong trường hợp còn lại, cho $g \in L$ là một phần tử khác không có bậc nhỏ nhất. Với $f \in L$, phần 1 cho $f = q g + r$, và $r = f - q g \in L$. Theo cách chọn $g$, ta có $r = 0$. Vậy $L = S g$. Mọi iđêan trái đều hữu hạn sinh, nên $S$ là Noether trái (A4, @thm:noeth-equivalent, cho các iđêan trái).

3. Chứng minh của phần 1 dùng được ở phía bên kia với một thay đổi. Hạng tử cao nhất của $g \, c x^{m-n}$ là $b \sigma^n(c) x^m$ theo @prop:skpl-domain. Ta cần $b \sigma^n(c) = a$, tức là $\sigma^n(c) = b^{-1} a$. Vì $\sigma$ là toàn ánh, $\sigma^n$ cũng là toàn ánh, nên một phần tử $c$ như vậy tồn tại. Tính duy nhất và kết luận về các iđêan phải được suy ra như trong các phần 1 và 2.
:::

Nếu $\sigma$ không là toàn ánh, phép chia bên phải có thể không thực hiện được. Trong vành $K[t; \sigma]$ của Chương 2, với $K = k(s)$ và $\sigma(s) = s^2$, ta thử viết $s t = t q' + r'$ với $r' \in K$. Khi đó $q'$ có bậc $0$, và $t q' = \sigma(q') t$. Vậy $\sigma(q') = s$. Nhưng $\sigma(K) = k(s^2)$, và $s \notin k(s^2)$ theo @eq:oreq-even-odd. @prop:oreq-one-sided là trường hợp $\delta = 0$ của phần 1.

## Phép liên hợp làm phép xoắn

::: example ex:skpl-conjugate (Phép chia với phép liên hợp phức)
Cho $\sigma$ là phép liên hợp phức trên $\mathbb{C}$, và cho $S = \mathbb{C}[x; \sigma]$. Vậy $x z = \bar z x$ với $z \in \mathbb{C}$, và $x^2 z = z x^2$. Ta thực hiện phép chia bên trái $f = x^3$ cho $g = x + i$. Các bước của chứng minh cho các số dư
$$ x^3 - x^2 g = -i x^2 , \qquad -i x^2 + i x \, g = x , \qquad x - g = -i . $$
Ở đây $x^2 g = x^3 + i x^2$, vì $x^2 i = i x^2$, và $i x g = i x^2 + i x i = i x^2 - i^2 x = i x^2 + x$, vì $x i = -i x$. Vậy $x^3 = (x^2 - i x + 1)(x + i) - i$. Ở bên phải, các bước có cùng dạng, và chúng cho $x^3 = (x + i)(x^2 + i x + 1) - i$. Hai thương khác nhau. @fig:skpl-division vẽ phép chia bên trái.
:::

::: figure fig:skpl-division {fig=a18-skpl-division width=0.85}
Phép chia bên trái $x^3$ cho $x + i$ trong $\mathbb{C}[x; \sigma]$. Mỗi hàng chứa các hệ số của một số dư, và mỗi bước hạ bậc đi một.
:::

::: check chk:skpl-division

1. Trong $\mathbb{C}[x; \sigma]$ với phép liên hợp phức, tìm $q$ và $r$ sao cho $x^2 = q (x - i) + r$.
2. Cho $S = K[t; \sigma]$ như trong Chương 2. $S t$ có phải là một iđêan hai phía không?
3. Vì sao tính duy nhất trong phần 1 của @prop:skpl-division không còn đúng khi thay $D$ bằng $\mathbb{Z}/4$, với $\sigma = 1$ và $\delta = 0$?
:::
