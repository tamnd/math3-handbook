---
title: Hàm gamma, tích Wallis và công thức Stirling
source: content/N1-calculus/12-techniques/07-tech-gamma-stirling.md
source_hash: "73785c31"
translator: agent
reviewed_by: ""
---

Giai thừa $n! = 1 \cdot 2 \cdots n$ được định nghĩa cho các số nguyên. Liệu $(\tfrac12)!$ có một giá trị tự nhiên không? Euler trả lời bằng một tích phân suy rộng. Cùng một nhóm ý tưởng cho hai công thức cổ điển, cho $\pi$ và cho $n!$.

## Hàm gamma

::: definition def:gamma-function (Hàm gamma)
Với số thực $x > 0$, **hàm gamma** là
$$ \Gamma(x) = \int_0^\infty t^{x-1} e^{-t} \, dt . $$ {#eq:tech-gamma}
:::

Tích phân này suy rộng ở cả hai đầu khi $x < 1$, và suy rộng tại $\infty$ với mọi $x$. Nó hội tụ với mọi $x > 0$. Ta tách nó tại 1, như trong @def:improper-converges. Trên $(0, 1]$, $0 < t^{x-1} e^{-t} \le t^{x-1}$, và $\int_0^1 t^{x-1} \, dt$ hội tụ khi $x > 0$ theo phần 2 của @ex:tech-power-integrals với $p = 1 - x < 1$. Trên $[1, \infty)$, lấy một số nguyên $n \ge x + 1$. Khi đó $t^{x+1} \le t^n$ với $t \ge 1$, và $t^n e^{-t} \to 0$ khi $t \to \infty$ theo @prop:exp-dominates-polynomials. Vậy có một $t_0$ sao cho $t^{x+1} e^{-t} \le 1$ với $t \ge t_0$, tức là $t^{x-1} e^{-t} \le t^{-2}$. Tích phân trên $[t_0, \infty)$ hội tụ khi so sánh với $t^{-2}$, và tích phân trên $[1, t_0]$ là tích phân thông thường của một hàm liên tục.

::: proposition prop:gamma-factorial (Hàm gamma mở rộng giai thừa)
$\Gamma(1) = 1$, và $\Gamma(n + 1) = n \, \Gamma(n)$ với mọi số nguyên $n \ge 1$. Vậy $\Gamma(n + 1) = n!$ với mọi số nguyên $n \ge 0$.
:::

::: proof
$\Gamma(1) = \int_0^\infty e^{-t} \, dt = 1$ theo @ex:tech-exponential-tail. Cho $n \ge 1$. Với $n \ge 1$ hàm dưới dấu tích phân $t^n e^{-t}$ liên tục trên $[0, \infty)$, nên tích phân chỉ suy rộng tại $\infty$. Tích phân từng phần trên $[0, b]$, với $f(t) = t^n$ và $g(t) = -e^{-t}$:
$$ \int_0^b t^n e^{-t} \, dt = \big[ -t^n e^{-t} \big]_0^b + n \int_0^b t^{n-1} e^{-t} \, dt = -b^n e^{-b} + n \int_0^b t^{n-1} e^{-t} \, dt . $$
Khi $b \to \infty$, $b^n e^{-b} \to 0$ theo @prop:exp-dominates-polynomials, và các tích phân dần tới $\Gamma(n + 1)$ và $\Gamma(n)$. Với $n = 1$ tích phân cuối là $\int_0^b e^{-t} \, dt$, và giới hạn lại là $\Gamma(1)$. Vậy $\Gamma(n + 1) = n \, \Gamma(n)$, và quy nạp từ $\Gamma(1) = 1 = 0!$ cho $\Gamma(n + 1) = n!$.
:::

::: lean prop:gamma-factorial
:::

Cũng phép tích phân từng phần đó trên $[c, b]$ cho $\Gamma(x + 1) = x \, \Gamma(x)$ với mọi số thực $x > 0$ (@exr:tech-gamma-recursion). @fig:tech-gamma cho thấy đồ thị đi qua các giai thừa.

::: figure fig:tech-gamma {fig=n1-gamma width=0.9}
Hàm gamma trên $(0, 4.2]$. Nó đi qua các điểm $(n, (n - 1)!)$: $(1, 1)$, $(2, 1)$, $(3, 2)$ và $(4, 6)$, và tăng nhanh sau đó, với $\Gamma(5) = 24$. Giá trị nhỏ nhất của nó trên $(0, \infty)$ khoảng $0.8856$, gần $x \approx 1.4616$. Tại $x = \tfrac12$ nó nhận giá trị $\sqrt \pi \approx 1.7725$, và $\Gamma(x) \to \infty$ khi $x \to 0^+$.
:::

::: example ex:tech-gamma-half (Giá trị tại một phần hai)
Trong $\Gamma(\tfrac12) = \int_0^\infty t^{-1/2} e^{-t} \, dt$, đổi biến $t = u^2$ trên $[c, b]$ với $0 < c < b$ (@thm:substitution với $g(u) = u^2$, $g'(u) = 2u$):
$$ \int_{c}^{b} t^{-1/2} e^{-t} \, dt = \int_{\sqrt c}^{\sqrt b} \frac{1}{u} e^{-u^2} \cdot 2u \, du = 2 \int_{\sqrt c}^{\sqrt b} e^{-u^2} \, du . $$
Khi $c \to 0^+$ và $b \to \infty$, vế phải dần tới $2 \cdot \frac{\sqrt \pi}{2}$ theo @thm:gaussian-integral. Vậy $\Gamma(\tfrac12) = \sqrt \pi$, và với hệ thức truy hồi, $(\tfrac12)! = \Gamma(\tfrac32) = \tfrac12 \sqrt \pi \approx 0.8862$.
:::

## Tích Wallis

Với $n \ge 0$ đặt
$$ W_n = \int_0^{\pi/2} \sin^n x \, dx . $$
Khi đó $W_0 = \pi/2$ và $W_1 = [-\cos x]_0^{\pi/2} = 1$. Với $n \ge 2$, tích phân từng phần $\sin^{n-1} x \cdot \sin x$, với $g = -\cos$:
$$ W_n = \big[ -\sin^{n-1} x \cos x \big]_0^{\pi/2} + (n - 1) \int_0^{\pi/2} \sin^{n-2} x \cos^2 x \, dx = (n - 1)(W_{n-2} - W_n) , $$
vì $\cos^2 = 1 - \sin^2$ và số hạng biên bằng 0. Vậy $n W_n = (n - 1) W_{n-2}$, và
$$ W_{2n} = \frac\pi2 \cdot \frac{1 \cdot 3 \cdots (2n - 1)}{2 \cdot 4 \cdots (2n)} , \qquad W_{2n+1} = \frac{2 \cdot 4 \cdots (2n)}{3 \cdot 5 \cdots (2n + 1)} . $$ {#eq:tech-wallis-integrals}
Các tích phân chỉ số lẻ chính là các tích phân $I_n = \int_0^1 (1 - x^2)^n \, dx$ của @ex:ftc-parts-recursion. Phép đổi biến $x = \cos \theta$ cho thấy $I_n = W_{2n+1}$, và công thức của @exr:ftc-wallis-integrals khớp với điều này. Số $\pi$ chỉ xuất hiện trong các tích phân chỉ số chẵn. So sánh hai loại cho một tích biểu diễn $\pi$.

::: theorem thm:wallis-product (Tích Wallis)
$$ \lim_{n \to \infty} \prod_{k=1}^{n} \frac{2k}{2k - 1} \cdot \frac{2k}{2k + 1} = \frac\pi2 , \qquad\text{tức là}\qquad \frac21 \cdot \frac23 \cdot \frac43 \cdot \frac45 \cdot \frac65 \cdot \frac67 \cdots = \frac\pi2 . $$ {#eq:tech-wallis-product}
:::

::: proof
Trên $[0, \pi/2]$ ta có $0 \le \sin x \le 1$, nên $\sin^{n+1} x \le \sin^n x$, và $W_{n+1} \le W_n$ theo tính thứ tự của @thm:integral-properties. Do đó $W_{2n+1} \le W_{2n} \le W_{2n-1}$. Ta chia cho $W_{2n+1} > 0$ và dùng $W_{2n-1}/W_{2n+1} = (2n + 1)/(2n)$:
$$ 1 \le \frac{W_{2n}}{W_{2n+1}} \le \frac{2n + 1}{2n} . $$
Vậy $W_{2n}/W_{2n+1} \to 1$ theo định lý kẹp. Theo @eq:tech-wallis-integrals, $W_{2n}/W_{2n+1} = \frac\pi2 / P_n$, trong đó $P_n$ là tích trong @eq:tech-wallis-product tới $k = n$. Do đó $P_n \to \pi/2$.
:::

Tích này hội tụ chậm. Chứng minh cho $P_n \le \frac\pi2 \le P_n \frac{2n + 1}{2n}$, nên sai số sau $n$ thừa số không quá $P_n/(2n) < \frac{\pi}{4n}$. Với $n = 10$, $P_{10} \approx 1.5339$ so với $\pi/2 \approx 1.5708$, sai số khoảng $0.037$.

## Công thức Stirling

$n!$ lớn đến đâu? Lôgarit biến tích thành tổng, $\ln n! = \sum_{k=1}^n \ln k$, và @sec:tech-integral-test so sánh các tổng như vậy với tích phân. Ở đây phép so sánh dùng các hình thang nằm dưới đồ thị lõm của $\ln$. @fig:tech-stirling-ratio cho thấy kết quả.

::: theorem thm:stirling (Công thức Stirling)
$$ \lim_{n \to \infty} \frac{n!}{\sqrt{2\pi n} \, (n/e)^n} = 1 . $$ {#eq:tech-stirling}
Hơn nữa, tỉ số này giảm theo $n$, nên $n! \ge \sqrt{2\pi n} \, (n/e)^n$ với mọi $n \ge 1$.
:::

::: proof
Bước 1: các hình thang. Hàm $\ln$ lõm trên $(0, \infty)$, vì $\ln'' x = -1/x^2 < 0$ (@prop:convex-second-derivative). Với $k \ge 1$ đặt
$$ a_k = \int_k^{k+1} \ln x \, dx - \frac{\ln k + \ln(k + 1)}{2} , $$
là diện tích giữa đồ thị của $\ln$ và dây cung của nó trên $[k, k + 1]$. Một đồ thị lõm nằm trên các dây cung của nó, nên $a_k \ge 0$. Nó cũng nằm dưới tiếp tuyến tại $m = k + \tfrac12$, nên $\ln x \le \ln m + (x - m)/m$ trên $[k, k + 1]$ (phần 3 của @prop:convex-second-derivative, áp dụng cho $-\ln$). Số hạng tuyến tính có tích phân bằng 0 trên $[k, k + 1]$, nên
$$ a_k \le \ln\big( k + \tfrac12 \big) - \frac{\ln k + \ln(k + 1)}{2} = \frac12 \ln \Big( 1 + \frac{1}{4k(k + 1)} \Big) \le \frac{1}{8k(k + 1)} , $$
trong đó bước cuối dùng $\ln(1 + u) \le u$, tức là $e^u \ge 1 + u$ (@prop:elem-exp-positive). Vì $\sum_{k \ge 1} \frac{1}{k(k + 1)} = 1$ theo tính rút gọn, $\sum_{k \ge 1} a_k$ hội tụ, với tổng $A \le \tfrac18$.

Bước 2: tổng. Nguyên hàm $x \ln x - x$ của @sec:tech-table cho $\int_1^n \ln x \, dx = n \ln n - n + 1$. Các hình thang trên $[1, n]$ có tổng $\sum_{k=1}^{n-1} \frac{\ln k + \ln(k + 1)}{2} = \ln n! - \frac12 \ln n$. Vậy
$$ \sum_{k=1}^{n-1} a_k = n \ln n - n + 1 - \ln n! + \frac12 \ln n . $$
Đặt $s_n = \dfrac{n! \, e^n}{n^{n + 1/2}}$. Đẳng thức cuối nói rằng $\ln s_n = 1 - \sum_{k=1}^{n-1} a_k$. Vậy $(s_n)$ giảm, và $s_n \to C = e^{1 - A}$, với $C \ge e^{7/8} > 0$.

Bước 3: hằng số. Theo định nghĩa của $s_n$, $n! = s_n \, n^{n + 1/2} e^{-n}$ và $(2n)! = s_{2n} (2n)^{2n + 1/2} e^{-2n}$. Ta đưa chúng vào một thương được tích Wallis kiểm soát:
$$ \frac{2^{2n} (n!)^2}{(2n)! \sqrt n} = \frac{2^{2n} s_n^2 \, n^{2n+1} e^{-2n}}{s_{2n} \, 2^{2n + 1/2} \, n^{2n + 1/2} e^{-2n} \sqrt n} = \frac{s_n^2}{\sqrt 2 \, s_{2n}} \to \frac{C}{\sqrt 2} . $$
Mặt khác, tích của @eq:tech-wallis-product là $P_n = \frac{2^{4n} (n!)^4}{((2n)!)^2 (2n + 1)}$. Kiểm tra điều này bằng cách viết $\prod (2k)^2 = (2^n n!)^2$ và $\prod (2k - 1)(2k + 1) = \frac{(2n)! \, (2n + 1)!}{(2^n n!)^2}$. Vậy
$$ \Big( \frac{2^{2n} (n!)^2}{(2n)! \sqrt n} \Big)^2 = P_n \cdot \frac{2n + 1}{n} \to \frac\pi2 \cdot 2 = \pi . $$
Do đó $C^2/2 = \pi$, và $C = \sqrt{2\pi}$. Cuối cùng $\frac{n!}{\sqrt{2\pi n} (n/e)^n} = \frac{s_n}{\sqrt{2\pi}}$, giảm về 1.
:::

::: figure fig:tech-stirling-ratio {fig=n1-stirling-ratio width=0.9}
Tỉ số $n! / \big( \sqrt{2\pi n} \, (n/e)^n \big)$ với $n = 1, \dots, 20$ (các chấm). Nó bắt đầu tại $e/\sqrt{2\pi} \approx 1.0844$ và giảm về 1. Đường cong nét đứt là cận trên $e^{1/(12n)}$ của @exr:tech-stirling-bounds. Tại $n = 10$ tỉ số khoảng $1.00837$, nên công thức lệch ít hơn 1 phần trăm.
:::

Công thức có sai số tương đối, không phải sai số tuyệt đối. Tại $n = 10$, $10! = 3628800$, và $\sqrt{20\pi} (10/e)^{10} \approx 3598696$. Hiệu khoảng 30000, nhưng nhỏ hơn 1 phần trăm của $10!$. Sai số tương đối gần với $\frac{1}{12n}$, và @exr:tech-stirling-bounds chứng minh cận $e^{1/(12n)}$. Công thức Stirling trả lời các câu hỏi về độ lớn của các hệ số nhị thức và của các xác suất. Chẳng hạn, $\binom{2n}{n} \approx \frac{4^n}{\sqrt{\pi n}}$ (@exr:tech-central-binomial), nên xác suất được đúng $n$ lần mặt ngửa trong $2n$ lần tung một đồng xu cân đối là khoảng $1/\sqrt{\pi n}$.

::: check chk:tech-gamma-stirling
1. Tính $\Gamma(4)$ và $\int_0^\infty t^3 e^{-2t} \, dt$.
2. Tính $W_4$ và $W_5$ từ @eq:tech-wallis-integrals.
3. Dùng công thức Stirling để ước lượng $20!$, và so sánh với $20! \approx 2.4329 \times 10^{18}$.
:::
