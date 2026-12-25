---
title: "Số lớp của các trường bậc hai"
source: content/T2-algebraic-number-theory/10-dedekind-zeta/07-dzet-quadratic.md
source_hash: "ac774d23"
translator: agent
reviewed_by: ""
---

Với một trường bậc hai, công thức trở thành một phép tính với các số nguyên. Ở đây $K$ là một trường bậc hai có biệt thức $d$ và đặc trưng $\chi_d$, và $w$, $h$ là $w_K$, $h_K$. Với $d > 0$, cho $\varepsilon > 1$ là phần tử khả nghịch cơ bản.

::: proposition prop:dzet-quadratic-factorization (Hai nhân tử) {lean="none: chứng minh dùng tích Euler của hàm zeta Dedekind, mà Mathlib không có"}
Ta có $\zeta_K(s) = \zeta(s)L(s, \chi_d)$ với $\operatorname{Re} s > 1$. Do đó
$$ L(1, \chi_d) = \frac{2\pi h}{w\sqrt{\lvert d\rvert}} \quad (d < 0), \qquad L(1, \chi_d) = \frac{2h\log\varepsilon}{\sqrt d} \quad (d > 0) . $$ {#eq:dzet-l-one}
:::

@exr:dzet-quadratic yêu cầu chứng minh khẳng định thứ nhất. Khẳng định thứ hai suy ra từ nó: thặng dư của $\zeta$ tại $1$ là $1$, và thặng dư của $\zeta_K$ có trong @ex:dzet-residues. Vậy @eq:dzet-imaginary đúng với mỗi trường bậc hai ảo. @fig:dzet-l-values cho thấy ba trong các chuỗi này. Chúng hội tụ chậm. Bây giờ ta thay chúng bằng các tổng hữu hạn.

::: figure fig:dzet-l-values {fig=t2-dzet-l-values width=0.9}
Các tổng riêng của $\sum\chi_d(m)/m$ với $d = -4$, $-23$ và $5$, và các giá trị $\pi/4$, $3\pi/\sqrt{23}$ và $2\log\varepsilon/\sqrt5$ (nét đứt).
:::

## Tổng Gauss cùng với dấu của nó

Ta mở rộng $\chi_d$ ra mọi số nguyên với chu kỳ $\lvert d\rvert$. Theo @thm:qfld-character, ta có $\chi_d(-a) = \chi_d(a)$ với $d > 0$ và $\chi_d(-a) = -\chi_d(a)$ với $d < 0$. Ta viết $e(x) = e^{2\pi ix}$. Trong mục này, $\sqrt d$ là căn dương với $d > 0$, và $\sqrt d = i\sqrt{\lvert d\rvert}$ với $d < 0$.

::: theorem thm:dzet-gauss-sum (Tổng Gauss của một trường bậc hai) {lean="none: giá trị của tổng Gauss của một biệt thức cơ bản cần dấu của tổng Gauss bậc hai, mà Mathlib không có"}
Cho $d$ là một biệt thức cơ bản. Với mọi số nguyên $k$
$$ G_d(k) = \sum_{a=1}^{\lvert d\rvert}\chi_d(a)\,e\!\left(\frac{ak}{\lvert d\rvert}\right) = \chi_d(k)\sqrt d . $$
:::

T1 tìm bình phương của tổng này với một số nguyên tố lẻ $\lvert d\rvert$ (@thm:rcp-gauss-sum-square). Bình phương không biết dấu. Với chúng ta, dấu quyết định số lớp tính ra có dương hay không. Chứng minh của chúng tôi so sánh hai phần tử của $\mathbb{Z}[\zeta_p]$ ở gần nguyên tố trên $p$.

::: proof
*Từ $k = 1$ tới $k$ nguyên tố cùng nhau với môđun.* Nếu $\gcd(k, d) = 1$ thì $ak$ chạy qua mọi lớp cùng với $a$. Vậy $G_d(k) = \chi_d(k)G_d(1)$.

*Các tích.* Cho $d = d_1d_2$ với các biệt thức cơ bản nguyên tố cùng nhau. Mỗi lớp modulo $\lvert d\rvert$ là $a_1\lvert d_2\rvert + a_2\lvert d_1\rvert$ với một cặp lớp $a_1$ modulo $\lvert d_1\rvert$ và $a_2$ modulo $\lvert d_2\rvert$. Vì $\chi_d = \chi_{d_1}\chi_{d_2}$ nên ta được
$$ G_d(k) = \eta\,G_{d_1}(k)G_{d_2}(k), \qquad \eta = \chi_{d_1}(\lvert d_2\rvert)\,\chi_{d_2}(\lvert d_1\rvert) . $$ {#eq:dzet-gauss-product}
Ta khẳng định rằng $\eta = -1$ nếu $d_1$ và $d_2$ đều âm, và $\eta = 1$ nếu không. Cả hai vế của khẳng định có tính nhân theo $d_1$ và theo $d_2$. Vậy chỉ cần kiểm tra các biệt thức nguyên tố (@lem:qfld-prime-discriminants). Với các số nguyên tố lẻ $p \neq q$, số $\eta = \left(\frac qp\right)\left(\frac pq\right)$ là $-1$ khi và chỉ khi $p \equiv q \equiv 3 \pmod 4$, theo luật thuận nghịch bậc hai. Với $p^*$ và $-4$, $8$, $-8$, nó là $\left(\frac{-1}{p}\right)$, $\left(\frac2p\right)\left(\frac2p\right) = 1$ và $\left(\frac2p\right)\left(\frac{-2}{p}\right) = \left(\frac{-1}{p}\right)$. Trong mỗi trường hợp, khẳng định đúng. Nếu $d_1$ và $d_2$ đều âm thì $\sqrt{d_1}\sqrt{d_2} = i^2\sqrt{d_1d_2} = -\sqrt d$. Vậy luôn có $\eta\sqrt{d_1}\sqrt{d_2} = \sqrt d$, và định lý cho $d_1$ và $d_2$ cho định lý với $d$. Còn phải chứng minh nó cho các biệt thức nguyên tố.

*Số nguyên tố $2$.* Với $d = -4$ ta có $G_d(1) = i - (-i) = 2i$. Với $d = 8$, các giá trị của $\chi_d$ tại $1, 3, 5, 7$ là $1, -1, -1, 1$, và $G_d(1) = 4\cos\frac{\pi}{4} = 2\sqrt2$. Với $d = -8$, chúng là $1, 1, -1, -1$, và $G_d(1) = 4i\sin\frac{\pi}{4} = 2\sqrt2\,i$. Cho $k$ chẵn. Số $\lvert d\rvert/2$ là $2$ hoặc $4$, và $\chi_d(a + \lvert d\rvert/2) = -\chi_d(a)$ với $a$ lẻ, trong khi $e(ak/\lvert d\rvert)$ không thay đổi. Vậy $G_d(k) = 0$.

*Một số nguyên tố lẻ $p$.* Cho $d = p^*$, $\zeta = e(1/p)$, $q = (p-1)/2$ và $g = G_d(1) = \sum_{a=1}^{p-1}\left(\frac ap\right)\zeta^a$. Với $p \mid k$, tổng $G_d(k)$ là $\sum\left(\frac ap\right) = 0$. Với $k = 1$, ta so sánh $g$ với tích
$$ P = \prod_{j=1}^{q}(\zeta^{2j-1} - \zeta^{-(2j-1)}) . $$

*Giá trị của $P$.* Các nhân tử là $\zeta^c - \zeta^{-c} = 2i\sin(2\pi c/p)$ với các số lẻ $c$ từ $1$ tới $p - 2$. Giá trị tuyệt đối của một nhân tử là $\lvert 1 - \zeta^{2c}\rvert = \lvert 1 - \zeta^{-2c}\rvert$, và các số $\pm2c$ chạy qua mọi lớp khác $0$. Vậy $\lvert P\rvert^2 = \prod_{a=1}^{p-1}\lvert 1 - \zeta^a\rvert = p$. Sin là âm với các số lẻ $c$ nằm giữa $p/2$ và $p$. Với $p = 4u + 1$ và với $p = 4u + 3$, có $u$ số $c \leq p - 2$ như vậy. Vậy $P/\lvert P\rvert$ là $i^{2u}(-1)^u = 1$ trong trường hợp thứ nhất và $i^{2u+1}(-1)^u = i$ trong trường hợp thứ hai. Do đó $P = \sqrt{p^*}$.

*Dấu.* Theo @thm:rcp-gauss-sum-square, $g^2 = p^* = P^2$, nên $g = P$ hoặc $g = -P$. Cho $\lambda = 1 - \zeta$. Với $p \nmid a$, mỗi số trong hai số $1 - \zeta^a$ và $\lambda$ chia hết số kia trong $\mathbb{Z}[\zeta]$, và $\prod_{a=1}^{p-1}(1 - \zeta^a) = p$. Vậy $(p) = (\lambda)^{2q}$ (@lem:cyfd-lambda). Ta tính modulo $\lambda^{q+1}$, một số chia hết $p$. Tiêu chuẩn Euler cho $\left(\frac ap\right) \equiv a^q \pmod p$, và $\zeta^a = (1 - \lambda)^a = \sum_j\binom aj(-\lambda)^j$. Vậy
$$ q!\,g \equiv \sum_{j=0}^{q}(-\lambda)^j\sum_{a=1}^{p-1}q!\binom aja^q \pmod{\lambda^{q+1}} . $$
Ở đây $q!\binom aj$ là một đa thức của $a$ có hệ số nguyên và có bậc $j$. Modulo $p$, tổng của $a^i$ theo $1 \leq a \leq p - 1$ là $0$ với $0 < i < p - 1$ và là $-1$ với $i = p - 1$. Các số mũ xuất hiện ít nhất là $q$ và nhiều nhất là $q + j$. Vậy chỉ $j = q$ cho một đóng góp, đó là số hạng $a^{q}\cdot a^{q}$, và $q!\,g \equiv -(-\lambda)^q$.

Với $P$ ta có $\zeta^{c} - \zeta^{-c} = \zeta^{-c}((1 - \lambda)^{2c} - 1) \equiv -2c\lambda \pmod{\lambda^2}$. Vậy
$$ P \equiv (-\lambda)^q\prod_{j=1}^{q}(4j - 2) = (-\lambda)^q\,\frac{(2q)!}{q!} \pmod{\lambda^{q+1}} . $$
Theo định lý Wilson, $(2q)! = (p-1)! \equiv -1$, nên $q!\,P \equiv -(-\lambda)^q$. Do đó $\lambda^{q+1}$ chia hết $q!(g - P)$. Nếu $g = -P$ thì nó chia hết $2q!\,P$, và do đó nó chia hết $P$, vì $2q!$ nguyên tố cùng nhau với $p$. Khi đó $\lambda^{2q+2}$ chia hết $P^2 = p^*$. Đây là một mâu thuẫn. Vậy $g = P$.
:::

## Một tổng hữu hạn cho số lớp

::: theorem thm:dzet-finite-formula (Các công thức hữu hạn của Dirichlet) {lean="none: chứng minh dùng sự phân tích hàm zeta của một trường bậc hai và tổng Gauss của đặc trưng của nó, và Mathlib không có cả hai"}
Cho $d$ là một biệt thức cơ bản.

1. Nếu $d < 0$ thì $\displaystyle h = -\frac{w}{2\lvert d\rvert}\sum_{0 < a < \lvert d\rvert}a\,\chi_d(a)$. Vậy $\displaystyle h = -\frac{1}{\lvert d\rvert}\sum_{0 < a < \lvert d\rvert}a\,\chi_d(a)$ với $d < -4$.
2. Nếu $d > 0$ thì $\displaystyle h\log\varepsilon = -\frac12\sum_{0 < a < d}\chi_d(a)\log\sin\frac{\pi a}{d}$.
:::

::: proof
Theo @thm:dzet-gauss-sum, $\chi_d(m)\sqrt d = \sum_a\chi_d(a)e(am/\lvert d\rvert)$. Ta chia cho $m$ và cộng theo mọi $m \geq 1$:
$$ \sqrt d\,L(1, \chi_d) = \sum_{0 < a < \lvert d\rvert}\chi_d(a)\sum_{m=1}^{\infty}\frac{e(am/\lvert d\rvert)}{m} = -\sum_{0 < a < \lvert d\rvert}\chi_d(a)\operatorname{Log}\bigl(1 - e(a/\lvert d\rvert)\bigr) . $$
Chuỗi bên trong hội tụ, vì $z = e(a/\lvert d\rvert) \neq 1$ (N5, @ex:cps-boundary). Với $0 < t < 1$ ta có $\sum z^mt^m/m = -\operatorname{Log}(1 - tz)$. Định lý Abel (N1, @thm:abel) cho phần thực và phần ảo cho giá trị tại $t = 1$, vì $\operatorname{Log}$ liên tục tại $1 - z$. Với $x = a/\lvert d\rvert$ ta có $1 - e(x) = -2i\sin(\pi x)\,e^{\pi ix} = 2\sin(\pi x)\,e^{i(\pi x - \pi/2)}$, và $\pi x - \pi/2$ nằm giữa $-\pi/2$ và $\pi/2$. Vậy
$$ \operatorname{Log}(1 - e(x)) = \log 2 + \log\sin(\pi x) + i\left(\pi x - \frac{\pi}{2}\right) . $$
Tổng của mọi $\chi_d(a)$ là $G_d(0) = 0$. Vậy các hằng số $\log 2$ và $-i\pi/2$ biến mất, và
$$ \sqrt d\,L(1, \chi_d) = -\sum_{0 < a < \lvert d\rvert}\chi_d(a)\log\sin\frac{\pi a}{\lvert d\rvert} - \frac{\pi i}{\lvert d\rvert}\sum_{0 < a < \lvert d\rvert}a\,\chi_d(a) . $$ {#eq:dzet-two-sums}
Bây giờ ta thay $a$ bằng $\lvert d\rvert - a$. Sin không thay đổi. Với $d < 0$, đặc trưng đổi dấu, nên tổng thứ nhất là $0$. Với $\sqrt d = i\sqrt{\lvert d\rvert}$ và @eq:dzet-l-one ta được phần 1. Với $d > 0$, đặc trưng không thay đổi, nên $\sum a\chi_d(a) = \sum(d - a)\chi_d(a) = -\sum a\chi_d(a)$, và tổng thứ hai là $0$. Với @eq:dzet-l-one ta được phần 2.
:::

::: example ex:dzet-minus-23 (Trường $\mathbb{Q}(\sqrt{-23})$ lần cuối)
Theo @ex:qfld-chi-23, các số $a < 23$ với $\chi_{-23}(a) = 1$ là $1, 2, 3, 4, 6, 8, 9, 12, 13, 16, 18$, các bình phương modulo $23$. Tổng của chúng là $92$. Tổng của mọi $a$ từ $1$ tới $22$ là $253$, nên mười một số kia có tổng $161$. Do đó $h = -\frac{92 - 161}{23} = 3$. Ta không dùng iđêan nào, dạng nào và cận nào (@fig:dzet-finite-sum).
:::

::: figure fig:dzet-finite-sum {fig=t2-dzet-finite-sum width=0.9}
Các số hạng $a\chi_{-23}(a)$ với $0 < a < 23$. Các cột phía trên trục cộng lại thành $92$ và các cột phía dưới trục thành $161$. Hiệu là $3 \cdot 23$.
:::

::: example ex:dzet-real (Hai trường thực)
1. Với $d = 5$, các giá trị của $\chi_d$ tại $1, 2, 3, 4$ là $1, -1, -1, 1$. Công thức cho
$$ h\log\varepsilon = \log\frac{\sin 72^\circ}{\sin 36^\circ} = \log(2\cos 36^\circ) = \log\frac{1 + \sqrt5}{2} . $$
Vì $\varepsilon = (1 + \sqrt5)/2$ nên ta được $h = 1$.
2. Với $d = 229$, tổng của $228$ lôgarit cho $h\log\varepsilon = 8.137\ldots$. Phần tử khả nghịch cơ bản là $\varepsilon = (15 + \sqrt{229})/2$ với $\log\varepsilon = 2.712\ldots$. Vậy $h = 3$. Một sai số nhỏ hơn $1$ trong tổng vẫn sẽ cho thấy điều này, vì $h$ là một số nguyên.
:::

::: algorithm alg:dzet-class-number (Số lớp từ công thức hữu hạn) {lean="none: đặc tả của thuật toán là công thức số lớp hữu hạn của Dirichlet, mà Mathlib không có"}
Đầu vào: một biệt thức cơ bản $d < 0$. Đầu ra: số lớp $h(d)$.

```go file=examples/T2/zeta/zeta.go region=classnumber
// ClassNumber returns the class number of the imaginary quadratic field of
// discriminant d, from the sum of a chi_d(a) for 0 < a < |d|.
func ClassNumber(d int64) int64 {
    w := int64(2)
    switch d {
    case -3:
        w = 6
    case -4:
        w = 4
    }
    sum := int64(0)
    for a := int64(1); a < -d; a++ {
        sum += a * int64(quadratic.Chi(d, a))
    }
    return -w * sum / (2 * -d) // the division is exact
}
```
:::

Thuật toán cần khoảng $\lvert d\rvert$ bước, và @alg:qfld-class-number với các dạng rút gọn cần ít hơn. Vậy nó không phải là cách tính tốt nhất, nhưng nó là một phép kiểm tra độc lập: hai thuật toán cho cùng kết quả với mọi $d$ cơ bản có $-2000 < d < 0$. Công thức cũng cho các định lý. Với $d < -4$, nó có thể được biến thành
$$ h = \frac{1}{2 - \chi_d(2)}\sum_{0 < a < \lvert d\rvert/2}\chi_d(a) $$ {#eq:dzet-half-sum}
(@exr:dzet-half-sum). Vì $h > 0$ nên hơn một nửa các bình phương modulo một số nguyên tố $p \equiv 3 \pmod 4$, $p > 3$, nằm dưới $p/2$ (@exr:dzet-residues). Phát biểu thì sơ cấp, nhưng chứng minh đi qua một giới hạn tại $s = 1$.

::: check chk:dzet-quadratic
1. Tính $h(-15)$ từ @thm:dzet-finite-formula.
2. Kiểm tra @thm:dzet-gauss-sum với $d = -3$ và $k = 1, 2, 3$.
3. $L(1, \chi_8)$ có giá trị nào? Cho bốn số hạng đầu tiên khác $0$ của chuỗi.
:::
