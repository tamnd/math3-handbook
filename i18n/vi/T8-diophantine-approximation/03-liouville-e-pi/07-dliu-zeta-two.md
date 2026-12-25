---
title: 'Số $\pi$ không phải là số Liouville'
source: content/T8-diophantine-approximation/03-liouville-e-pi/07-dliu-zeta-two.md
source_hash: "61a0a095"
translator: agent
reviewed_by: ""
---

Các phân số có thể gần $\pi$ đến mức nào? Với $\pi^2$, một tích phân kép cho các phân số tốt. Ta dùng
$$ \zeta(2) = \sum_{n=1}^{\infty}\frac{1}{n^2} = \frac{\pi^2}{6} = \iint_{[0,1]^2}\frac{dx\,dy}{1-xy} . $$ {#eq:dliu-zeta-integral}
Tổng này được tính trong N5 (@prop:res-basel). Tích phân này là tích phân suy rộng tại góc $(1, 1)$, và N2 tính nó (@exr:mult-basel). Trong mục này, $d_n$ là bội chung nhỏ nhất của $1, 2, \dots, n$, và
$$ \delta = \Bigl(\frac{\sqrt5-1}{2}\Bigr)^5 = 0.0901\ldots, \qquad \log\frac1\delta = 2.4060\ldots $$

::: theorem thm:dliu-beukers (Các phân số Beukers cho $\zeta(2)$) {lean="none: not in Mathlib"}
Với $n \geq 1$, đặt $b_n = \sum_{k=0}^{n}\binom nk^2\binom{n+k}k$. Có các số hữu tỉ $a_n$ với $d_n^2a_n \in \mathbb{Z}$ và
$$ \bigl\lvert b_n\zeta(2) - a_n\bigr\rvert^{1/n} \to \delta \quad (n \to \infty), \qquad 1 \leq b_n \leq \varphi\,\delta^{-n}, \qquad \varphi = \frac{1+\sqrt5}{2} . $$
Số $b_n\zeta(2) - a_n$ có dấu $(-1)^n$, nên nó khác $0$.
:::

::: proof
*Hàm.* Đặt
$$ P_n(x) = \frac{1}{n!}\frac{d^n}{dx^n}\bigl(x^n(1-x)^n\bigr) = \sum_{k=0}^{n}(-1)^k\binom nk\binom{n+k}kx^k . $$ {#eq:dliu-legendre}
Đây là một đa thức Legendre, được chuyển về $[0, 1]$. Đặt
$$ I_n = \iint_{[0,1]^2}\frac{P_n(x)(1-y)^n}{1-xy}\,dx\,dy . $$ {#eq:dliu-beukers}
Giá trị tuyệt đối của hàm dưới dấu tích phân không quá một hằng số nhân với $\frac{1}{1-xy}$, nên tích phân suy rộng này tồn tại.

*Giá trị.* Cho $r, s \geq 0$. Với $K \geq 1$, tích phân của $x^ry^s\frac{1-(xy)^K}{1-xy}$ trên hình vuông là $\sum_{k<K}\frac{1}{(k+r+1)(k+s+1)}$. Phần còn lại không quá $\iint\frac{(xy)^K}{1-xy} = \zeta(2) - \sum_{k<K}\frac{1}{(k+1)^2}$, theo @eq:dliu-zeta-integral, và nó tiến đến $0$. Vậy
$$ \iint_{[0,1]^2}\frac{x^ry^s}{1-xy}\,dx\,dy = \sum_{k=0}^{\infty}\frac{1}{(k+r+1)(k+s+1)} . $$
Với $r = s$, tổng này là $\zeta(2) - \sum_{i=1}^{r}\frac{1}{i^2}$. Với $r > s$, đây là một tổng thu gọn có giá trị $\frac{1}{r-s}\sum_{i=s+1}^{r}\frac1i$, và với $r < s$, ta đổi chỗ $r$ và $s$. Nếu $r, s \leq n$, thì $i$ và $\lvert r-s\rvert$ là ước của $d_n$. Vậy $d_n^2$ nhân với mỗi tổng hữu hạn là một số nguyên. Bây giờ khai triển $P_n(x)(1-y)^n$ thành các lũy thừa. Các số hạng với $r = s = k$ có hệ số $(-1)^k\binom nk\binom{n+k}k \cdot (-1)^k\binom nk$. Gộp lại, chúng cho $b_n\zeta(2)$ trừ đi một số hữu tỉ. Do đó $I_n = b_n\zeta(2) - a_n$ với $d_n^2a_n \in \mathbb{Z}$.

*Độ lớn.* Với $y \in [0, 1)$ cố định, lấy tích phân từng phần $n$ lần theo $x$. Các số hạng ở biên bằng $0$, vì $x^n(1-x)^n$ có không điểm cấp $n$ tại $0$ và $1$. Đạo hàm cấp $n$ của $\frac{1}{1-xy}$ là $\frac{n!\,y^n}{(1-xy)^{n+1}}$. Vậy
$$ I_n = (-1)^n\iint_{[0,1]^2}w(x, y)^n\frac{dx\,dy}{1-xy}, \qquad w(x, y) = \frac{x(1-x)y(1-y)}{1-xy} . $$ {#eq:dliu-positive-integral}
Hàm dưới dấu tích phân dương ở bên trong hình vuông, và điều này cho dấu.

*Giá trị lớn nhất của $w$.* Đặt $xy = v^2$ với $0 < v < 1$. Khi đó $x + y \geq 2v$, nên $(1-x)(1-y) = 1 - (x+y) + v^2 \leq (1-v)^2$ và
$$ w(x, y) \leq \frac{v^2(1-v)^2}{1-v^2} = \frac{v^2(1-v)}{1+v} . $$
Đạo hàm lôgarit của vế phải là $\frac2v - \frac{2}{1-v^2}$. Nó đổi dấu từ dương sang âm tại nghiệm $v_0 = \frac{\sqrt5-1}{2}$ của $1 - v^2 = v$. Tại đó $1 - v_0 = v_0^2$ và $1 + v_0 = 1/v_0$, nên giá trị lớn nhất là $v_0^5 = \delta$, và $w$ đạt giá trị này tại $x = y = v_0$.

*Giới hạn.* Theo @eq:dliu-positive-integral, $\lvert I_n\rvert \leq \delta^n\zeta(2)$. Với chiều kia, cho $0 < \eta < \delta$. Vì $w$ liên tục, $w > \delta - \eta$ trên một hình vuông nhỏ quanh $(v_0, v_0)$. Gọi $E$ là diện tích của nó. Vì $\frac{1}{1-xy} \geq 1$, ta được $\lvert I_n\rvert \geq (\delta-\eta)^nE$. Vậy $\lvert I_n\rvert^{1/n}$ không quá $\delta\,\zeta(2)^{1/n}$ và ít nhất là $(\delta-\eta)E^{1/n}$. Các giới hạn khi $n \to \infty$ là $\delta$ và $\delta - \eta$, và $\eta$ là tùy ý.

*Các mẫu số.* Cho $t > 1$ và $u = t^{-2}$. Trong tích của ba tổng với các số hạng dương, chỉ giữ lại các số hạng có cùng $k$:
$$ b_n = \sum_{k=0}^{n}\binom nkt^k \cdot \binom nkt^k \cdot \binom{n+k}ku^k \leq (1+t)^n(1+t)^n(1-u)^{-n-1} . $$
Với $t = \varphi$, ta có $1 + t = \varphi^2$ và $1 - u = 1/\varphi$. Vậy $b_n \leq \varphi^{4n}\varphi^{n+1} = \varphi\,\delta^{-n}$. Số hạng $k = 0$ cho $b_n \geq 1$.
:::

@fig:dliu-beukers cho thấy vì sao với $n$ lớn, chỉ giá trị lớn nhất của $w$ là đáng kể.

::: figure fig:dliu-beukers {fig=t8-dliu-beukers width=0.95}
Hàm dưới dấu tích phân $w^n/(1-xy)$ trên hình vuông đơn vị với $n = 1$ và $n = 5$. Các đường cong là các mức $0.2$, $0.4$, $0.6$ và $0.8$ của cận trên đúng của nó. Với $n = 1$, cận này thuộc về góc $(1, 1)$. Với $n$ lớn, khối lượng tập trung gần $(v_0, v_0)$ với $v_0 = 0.618\ldots$.
:::

::: example ex:dliu-zeta-fractions (Các phân số đầu tiên)
Các số $b_0, \dots, b_4$ là $1, 3, 19, 147, 1251$. Các phân số $a_n/b_n$ với $n = 1, \dots, 4$ là
$$ \frac53, \qquad \frac{125}{76}, \qquad \frac{8705}{5292}, \qquad \frac{10975}{6672} . $$
Khoảng cách từ chúng đến $\zeta(2) = 1.644934\ldots$ vào khoảng $0.022$, $0.00020$, $0.0000017$ và $0.000000014$. Mỗi bước cho thêm khoảng hai chữ số thập phân.
:::

## Bội chung nhỏ nhất

Số $a_n$ không phải là số nguyên, và $d_n^2$ biến nó thành số nguyên. Vậy $d_n$ lớn đến mức nào? Theo định nghĩa, $\log d_n = \psi(n)$ với hàm Chebyshev $\psi(x) = \sum_{p^k \leq x}\log p$ (@def:cheb-theta-psi, @exr:cheb-lcm).

::: lemma lem:dliu-lcm (Cận trên của Chebyshev) {lean="none: Mathlib has only weaker bounds for the functions of Chebyshev"}
Có một hằng số tuyệt đối $C$ sao cho với mọi số thực $x \geq 2$
$$ \psi(x) \leq 1.1056\,x + C\log^2x . $$
Nói riêng, $d_n \leq e^{1.1056n + C\log^2n}$ với $n \geq 2$.
:::

::: proof
Với $x > 0$, đặt $T(x) = \log(\lfloor x\rfloor!)$. Trong $\lfloor x\rfloor!$, số nguyên tố $p$ có số mũ $\sum_k\lfloor x/p^k\rfloor$ (@thm:cheb-legendre-formula). Vì $\lfloor x/p^k\rfloor$ đếm các $j \geq 1$ với $p^k \leq x/j$, ta được $T(x) = \sum_{j \geq 1}\psi(x/j)$. Tổ hợp của Chebyshev là
$$ T(x) - T\bigl(\tfrac x2\bigr) - T\bigl(\tfrac x3\bigr) - T\bigl(\tfrac x5\bigr) + T\bigl(\tfrac x{30}\bigr) = \sum_{j=1}^{\infty}\varepsilon_j\,\psi\bigl(\tfrac xj\bigr) . $$ {#eq:dliu-chebyshev}
Ở đây, $\varepsilon_j$ là $1$ trừ đi số các ước của $j$ trong $2, 3, 5$, cộng thêm $1$ nếu $30 \mid j$. Nó chỉ phụ thuộc vào $j$ theo môđun $30$. Nó bằng $1$ với $j = 1, 7, 11, 13, 17, 19, 23, 29$. Nó bằng $-1$ với $j = 6, 10, 12, 15, 18, 20, 24, 30$, và nó bằng $0$ với các $j \leq 30$ khác. Vậy các dấu khác không luân phiên nhau: $1$ tại $j = 1$, $-1$ tại $6$, $1$ tại $7$, $-1$ tại $10$, và cứ thế tiếp tục. Hàm $\psi$ không giảm. Do đó tổng trong @eq:dliu-chebyshev ít nhất là $\psi(x) - \psi(x/6)$.

Để tính độ lớn của $T$, cho $y \geq 1$, và so sánh $\sum_{k \leq y}\log k$ với $\int_1^y\log u\,du = y\log y - y + 1$. Hiệu của chúng không quá $\log y$, nên $\lvert T(y) - y\log y + y\rvert \leq 1 + \log y$. Cho $x \geq 30$ và dùng điều này cho cả năm số hạng. Vì $1 - \frac12 - \frac13 - \frac15 + \frac1{30} = 0$, các số hạng $x\log x$ và $x$ triệt tiêu. Còn lại
$$ \psi(x) - \psi\bigl(\tfrac x6\bigr) \leq A_0x + 5(1+\log x), \qquad A_0 = \frac{\log2}2 + \frac{\log3}3 + \frac{\log5}5 - \frac{\log30}{30} = 0.92129\ldots $$

Điều này đúng với mọi số thực $x \geq 30$. Áp dụng nó cho $x, x/6, x/36, \dots$ chừng nào số đó còn ít nhất là $30$. Có không quá $1 + \log x$ bước, và số cuối cùng nhỏ hơn $30$. Cộng các bất đẳng thức lại:
$$ \psi(x) \leq A_0x\Bigl(1 + \frac16 + \frac1{36} + \dots\Bigr) + 5(1+\log x)^2 + \psi(30) . $$
Chuỗi hình học có tổng $\frac65$, và $\frac65A_0 = 1.10555\ldots < 1.1056$. Với $x \geq 2$, các số hạng khác không quá $C\log^2x$, và với $2 \leq x < 30$ thì $\psi(x) \leq \psi(30)$ cũng vậy.
:::

Theo định lý số nguyên tố, $\frac1n\log d_n \to 1$. @fig:dliu-lcm phù hợp với điều này, nhưng chứng minh của ta không cần đến nó.

::: figure fig:dliu-lcm {fig=t8-dliu-lcm width=0.85}
Các giá trị $\frac1n\log d_n$ với $n \leq 400$, cùng với các đường thẳng tại các hằng số Chebyshev $0.92129$ và $1.10555$. Giá trị lớn nhất là $1.0388\ldots$ tại $n = 113$.
:::

## Số mũ của $\pi^2$

::: theorem thm:dliu-pi-squared (Một độ đo cho $\pi^2$) {lean="none: not in Mathlib"}
Số $\pi^2$ vô tỉ, và $\mu(\pi^2) \leq 24.7$.
:::

::: proof
*Các số nguyên.* Ta muốn có một cơ số $r$ cho cả cận trên và cận dưới. Độ lớn của $d_n^2$ không được biết chính xác, nên ta nhân thêm cho đủ. Đặt $D = 2.2112$ và
$$ k_n = \bigl\lceil e^{Dn}/d_n^2\bigr\rceil, \qquad e^{Dn} \leq k_nd_n^2 \leq e^{Dn} + d_n^2 . $$
Theo @lem:dliu-lcm, $d_n^2 \leq e^{Dn + 2C\log^2n}$, nên $k_nd_n^2 = e^{Dn(1+o(1))}$. Các số $k_nd_n^2b_n$ và $k_nd_n^2a_n$ là số nguyên.

*Bổ đề.* Viết $\Lambda = \log(1/\delta) = 2.40605\ldots$. Theo @thm:dliu-beukers,
$$ \bigl\lvert k_nd_n^2b_n\zeta(2) - k_nd_n^2a_n\bigr\rvert = e^{-(\Lambda-D)n(1+o(1))}, \qquad k_nd_n^2b_n \leq e^{(\Lambda+D)n(1+o(1))} . $$
Vì $D < \Lambda$, @lem:dliu-sequence áp dụng được với $r = e^{-(\Lambda-D)}$ và $R = e^{\Lambda+D}$. Vậy $\zeta(2)$ vô tỉ, và
$$ \mu(\zeta(2)) \leq 1 + \frac{\Lambda+D}{\Lambda-D} = 24.695\ldots $$

*Từ $\zeta(2)$ đến $\pi^2$.* Nếu $\lvert\zeta(2) - \frac pq\rvert > cq^{-\nu}$ với mọi $p$ và $q \geq 1$, thì $\lvert\pi^2 - \frac pq\rvert = 6\lvert\zeta(2) - \frac{p}{6q}\rvert > 6c\,(6q)^{-\nu}$. Vậy theo @prop:dliu-measure-exponent, $\mu(\pi^2) \leq \mu(\zeta(2))$.
:::

@fig:dliu-two-bounds cho thấy tính vô tỉ của $\zeta(2)$ mà không cần bổ đề. Nếu $\zeta(2)$ có mẫu số $q$, thì $d_n^2\lvert b_n\zeta(2) - a_n\rvert$ sẽ ít nhất là $1/q$ với mỗi $n$. Nhưng nó tiến đến $0$.

::: figure fig:dliu-two-bounds {fig=t8-dliu-two-bounds width=0.85}
Lôgarit của $d_n^2\lvert b_n\zeta(2) - a_n\rvert$ với $n \leq 24$ (các chấm) và cận trên $\log(d_n^2\delta^n\zeta(2))$ của nó. Cận dưới $-\log q$ sẽ đúng nếu $\zeta(2)$ có mẫu số $q = 1000$. Tại $n = 10$, cận trên nhỏ hơn $-\log q$, và điều này là không thể.
:::

::: corollary cor:dliu-pi-measure (Một độ đo cho $\pi$) {lean="none: not in Mathlib"}
Số $\pi$ không phải là số Liouville, và $\mu(\pi) \leq 49.4$.
:::

::: proof
Cho $\nu > 24.7$. Theo @prop:dliu-measure-exponent, có $c > 0$ với $\lvert\pi^2 - P/Q\rvert > cQ^{-\nu}$ với mọi $P$ và $Q \geq 1$. Lấy $p/q$ với $\lvert\pi - p/q\rvert < 1$. Khi đó $\lvert\pi + p/q\rvert < 8$, và với $P = p^2$ và $Q = q^2$
$$ \Bigl\lvert\pi - \frac pq\Bigr\rvert = \frac{\lvert\pi^2 - p^2/q^2\rvert}{\lvert\pi + p/q\rvert} > \frac{c}{8q^{2\nu}} . $$
Với các phân số khác, sai số ít nhất là $1$. Vậy $\pi$ có một độ đo tính vô tỉ với số mũ $2\nu$ cho mỗi $\nu > 24.7$, và $\mu(\pi) \leq 49.4$.
:::

::: remark rem:dliu-pnt (Khi có định lý số nguyên tố)
Định lý số nguyên tố được phát biểu mà không chứng minh trong T1 (@rem:cheb-pnt). Nó cho $d_n = e^{n(1+o(1))}$. Khi đó $d_n^2b_n$ và $d_n^2a_n$ không cần thừa số $k_n$, và $D = 2$ cho $\mu(\pi^2) \leq 1 + \frac{\Lambda+2}{\Lambda-2} \leq 11.86$. Cận tốt nhất đã được phản biện cho chính $\pi$ là $\mu(\pi) \leq 7.1033$, của Zeilberger và Zudilin [@zeilbergerzudilin2020]. Một bản thảo năm 2026 tuyên bố rằng $\mu(\pi) = 2$ [@openai2026h]. Bản thảo này chưa được phản biện.
:::

::: check chk:dliu-zeta-two
1. Vì sao chứng minh của @thm:dliu-pi-squared cần giới hạn của $\lvert I_n\rvert^{1/n}$ chứ không chỉ một cận trên?
2. Tính $I_1 = 3\zeta(2) - 5$ từ @eq:dliu-beukers với $P_1(x) = 1 - 2x$.
3. Vì sao việc $2 \cdot 1.1056 < 2.4060$ lại quan trọng?
:::
