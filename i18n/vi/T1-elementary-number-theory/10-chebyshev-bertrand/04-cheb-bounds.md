---
title: Các cận Chebyshev
source: content/T1-elementary-number-theory/10-chebyshev-bertrand/04-cheb-bounds.md
source_hash: "00456c7a"
translator: agent
reviewed_by: ""
---

Cận trên cho $\pi(x)$ cần một cận trên cho $\theta(x)$, lôgarit của tích các số nguyên tố đến $x$. Với một số nguyên $n \geq 1$, tích này là **giai thừa nguyên tố** $n\# = \prod_{p \leq n} p$. Vậy $10\# = 210$ và $\theta(n) = \log n\#$.

::: proposition prop:cheb-primorial (Cận của Erdős cho giai thừa nguyên tố)
Với mọi $n \geq 1$, $n\# < 4^n$. Một cách tương đương, $\theta(x) < x \log 4$ với mọi số thực $x \geq 1$.
:::

::: proof
Quy nạp theo $n$. Với $n = 1$ và $n = 2$, ta có $1 < 4$ và $2 < 16$. Cho $n \geq 3$. Nếu $n$ chẵn, thì $n$ không là số nguyên tố, và $n\# = (n - 1)\# < 4^{n - 1} < 4^n$. Nếu $n = 2m + 1$ lẻ, thì mỗi số nguyên tố $p$ với $m + 1 < p \leq 2m + 1$ chia hết $(2m + 1)!$ nhưng không chia hết $m!\,(m + 1)!$. Vậy tích các số nguyên tố này chia hết
$$
M = \binom{2m + 1}{m} = \frac{(2m + 1)!}{m!\,(m + 1)!} .
$$
Hai số hạng bằng nhau $\binom{2m + 1}{m}$ và $\binom{2m + 1}{m + 1}$ của hàng $2m + 1$ có tổng nhiều nhất là $2^{2m + 1}$, nên $M \leq 4^m$. Theo giả thiết quy nạp, $(m + 1)\# < 4^{m + 1}$. Vậy $n\# \leq (m + 1)\#\, M < 4^{m + 1} 4^m = 4^n$. Với $x$ thực, áp dụng điều này cho $n = \lfloor x \rfloor$.
:::

::: lean prop:cheb-primorial
:::

@fig:cheb-primorial so sánh $\theta(n)$ với cận này. Cận lệch đi một thừa số khoảng $\log 4 = 1.386$. Giá trị lớn nhất của $\theta(n)/n$ với $n \leq 1000$ là $0.970$, tại $n = 887$.

::: figure fig:cheb-primorial {fig=t1-cheb-primorial width=0.85}
Hàm $\theta(n)$ với $n \leq 1000$ (hình bậc thang), đường thẳng $y = n$ (nét đứt) và cận $y = n \log 4$ của @prop:cheb-primorial.
:::

## Các cận

Bây giờ cả hai chiều đều suy ra được. Ta phát biểu chúng cho các số nguyên. Các hằng số không phải là tốt nhất có thể, và nhận xét tiếp theo cho những hằng số tốt hơn.

::: theorem thm:cheb-bounds (Các cận Chebyshev)
Với mọi số nguyên $n \geq 2$,
$$
\frac{\log 2}{2} \cdot \frac{n}{\log n} \leq \pi(n) < 4 \cdot \frac{n}{\log n} .
$$
:::

::: proof
Cận dưới. Đặt $N = \binom{2m}{m}$ với $m \geq 1$. Theo @prop:cheb-central-primes (1), $N$ là tích của $\pi(2m)$ lũy thừa nguyên tố, mỗi lũy thừa không vượt quá $2m$. Vậy $N \leq (2m)^{\pi(2m)}$. Cùng với @prop:cheb-central-bounds,
$$
\pi(2m) \geq \frac{\log N}{\log 2m} \geq \frac{2m \log 2 - \log 2m}{\log 2m} \geq \frac{m \log 2}{\log 2m} ,
$$
trong đó bước cuối dùng $2^m \geq 2m$. Đây là khẳng định với $n = 2m$ chẵn. Với $n = 2m + 1$ lẻ, ta có $\pi(n) \geq \pi(2m)$ và $\log 2m < \log n$, nên chỉ cần $(2m \log 2 - \log 2m) \geq (m + 1/2) \log 2$. Điều này là $2^m/(2m) \geq \sqrt 2$, đúng với $m \geq 4$. Các số lẻ $n \leq 7$ có $\pi(3) = 2$, $\pi(5) = 3$ và $\pi(7) = 4$, đều lớn hơn cận.

Cận trên. Có nhiều nhất $\sqrt n$ số nguyên tố không vượt quá $\sqrt n$. Mỗi số nguyên tố $p$ với $\sqrt n < p \leq n$ có $\log p > \frac12 \log n$, nên có ít hơn $2\theta(n)/\log n$ số nguyên tố như vậy. Cùng với @prop:cheb-primorial,
$$
\pi(n) < \sqrt n + \frac{2 \theta(n)}{\log n} < \sqrt n + 2 \log 4 \cdot \frac{n}{\log n} .
$$
Vì $\log y \leq y/e$ với $y > 0$, lấy $y = \sqrt n$ ta được $\log n \leq (2/e) \sqrt n$, tức là $\sqrt n \leq (2/e)\, n/\log n$. Vậy $\pi(n) < (2 \log 4 + 2/e)\, n/\log n$, và $2 \log 4 + 2/e = 3.508\ldots < 4$.
:::

Hằng số dưới $\frac12 \log 2 = 0.3466$ đạt được tại $n = 2$. Đây là các cận Chebyshev ở dạng đơn giản nhất. Chúng cho thấy $\pi(n)$ có bậc $n/\log n$: tỉ số $\pi(n) \log n / n$ nằm giữa hai hằng số dương.

::: remark rem:cheb-chebyshev-constants
Chebyshev dùng $\frac{(30n)!\, n!}{(15n)!\, (10n)!\, (6n)!}$ thay cho $\binom{2n}{n}$, và chứng minh rằng $0.92129\, x < \psi(x) < 1.10555\, x$ với mọi $x$ đủ lớn [@chebyshev1852]. Trong một bản luận văn trước đó, ông chứng tỏ rằng nếu $\pi(x) \log x / x$ dần tới một giới hạn, thì giới hạn đó bằng 1.
:::

## Định lý số nguyên tố

Bảng của @sec:cheb-counting gợi ý rằng tỉ số này có giới hạn.

::: remark rem:cheb-pnt
**Định lý số nguyên tố** khẳng định rằng
$$
\lim_{x \to \infty} \frac{\pi(x)}{x / \log x} = 1 .
$$
Các dạng tương đương là $\theta(x)/x \to 1$ và $\psi(x)/x \to 1$ (@exr:cheb-theta-pi). Một dạng khác là $\pi(x)/\operatorname{li}(x) \to 1$, trong đó $\operatorname{li}(x) = \int_2^x dt/\log t$ là tích phân lôgarit, cộng dồn mật độ $1/\log t$ của Gauss. Hadamard và de la Vallée Poussin chứng minh định lý này một cách độc lập năm 1896, với hàm zeta Riemann xem như một hàm của biến phức [@hadamard1896; @vallee1896]. Selberg và Erdős tìm ra các chứng minh sơ cấp năm 1949. T3 chứng minh định lý này.
:::

Theo Chương 5, khẳng định $M(x)/x \to 0$ cho hàm Mertens cũng tương đương với định lý số nguyên tố. Định lý không nói gì về khoảng cách sau một số nguyên tố cho trước. @sec:cheb-bertrand chặn khoảng cách đó bằng hệ số nhị thức trung tâm.

::: check chk:cheb-bounds
1. Kiểm tra @thm:cheb-bounds với $n = 100$ và $n = 1000$.
2. Chứng tỏ trực tiếp rằng $\binom{2m + 1}{m} \leq 4^m$ với $m = 1, 2, 3$.
3. Vì sao cận trên của @thm:cheb-bounds kéo theo rằng các số nguyên tố có mật độ 0, tức là $\pi(n)/n \to 0$?
:::
