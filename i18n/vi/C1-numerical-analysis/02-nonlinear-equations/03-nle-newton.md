---
title: Phương pháp Newton
source: content/C1-numerical-analysis/02-nonlinear-equations/03-nle-newton.md
source_hash: "cf6d74c1"
translator: agent
reviewed_by: ""
---

[[newton-method|Phương pháp Newton]] $x_{n + 1} = x_n - f(x_n)/f'(x_n)$ của @def:newton-iteration trên $x^3 - 2x - 5$ từ $x_0 = 3$ đến được $p$ sau sáu bước. Ví dụ Go in ra $n$, $x_n$, $e_n$ và $e_{n + 1}/e_n^2$, rồi một lần chạy của ví dụ thứ hai ở dưới:

```text
0 3  9.05e-01 0.3238
1 2.3599999999999999  2.65e-01 0.4633
2 2.1271967801588163  3.26e-02 0.5485
3 2.095136036933634  5.85e-04 0.5627
4 2.0945516738242675  1.92e-07 0.5645
 3.0e-04 6.8e-08 3.3e-15 -2.2e-16
```

Các thương tiến đến $f''(p)/(2 f'(p)) = 6p/(2(3p^2 - 2)) = 0.5630$. Sau đó $x_5$ có sai số $2.1 \cdot 10^{-14}$ và $x_6 = p$. Bước lặp trong Go:

```go file=examples/C1/roots/newton.go region=newton
x := xs[n]
dx := f(x) / df(x)
xs = append(xs, x-dx)
if math.Abs(dx) <= tol || math.IsNaN(dx) {
    break
}
```

## Định lý địa phương

@thm:newton-quadratic chặn các sai số bởi $K e_n^2$. Định lý sau cho sai số chính xác và giới hạn của nó.

::: theorem thm:nle-newton-local (Sự hội tụ địa phương của phương pháp Newton) {lean="none: chứng minh cần định lý Taylor với phần dư ở mỗi bước và một phép quy nạp giữ các điểm trong khoảng, và nó dài"}
Cho $f$ khả vi liên tục hai lần trên $I = [p - r, p + r]$ với $f(p) = 0$, $\lvert f' \rvert \ge m > 0$ và $\lvert f'' \rvert \le M$ trên $I$, và đặt $K = M/(2m)$.

1. Nếu $x_n \in I$ thì $e_{n + 1} = \dfrac{f''(\xi_n)}{2 f'(x_n)} e_n^2$ với một $\xi_n$ nào đó nằm giữa $x_n$ và $p$.
2. Nếu $x_0 \in I$ và $K \lvert e_0 \rvert < 1$ thì mọi $x_n$ nằm trong $I$, $\lvert e_{n + 1} \rvert \le K e_n^2$, và $x_n \to p$.
3. Nếu thêm nữa $e_n \ne 0$ với mọi $n$ thì $e_{n + 1}/e_n^2 \to f''(p)/(2 f'(p))$.
:::

::: proof
1. Định lý Taylor tại $x_n$ cho $0 = f(p) = f(x_n) - f'(x_n) e_n + \tfrac12 f''(\xi_n) e_n^2$. Chia cho $f'(x_n)$ và dùng $x_{n + 1} = x_n - f(x_n)/f'(x_n)$.
2. Phần 1 cho $\lvert e_{n + 1} \rvert \le K e_n^2 = (K \lvert e_n \rvert) \lvert e_n \rvert < \lvert e_n \rvert$, nên $x_{n + 1} \in I$ và $K \lvert e_{n + 1} \rvert < K \lvert e_n \rvert$. Bằng quy nạp, $K \lvert e_n \rvert \le (K \lvert e_0 \rvert)^{2^n} \to 0$.
3. $\xi_n \to p$ và $x_n \to p$, và $f''$ và $f'$ liên tục.
:::

Với $x^3 - 2x - 5$ và $r = 0.5$, ta có $m = f'(p - r) = 5.628$, $M = f''(p + r) = 15.57$ và $K = 1.383$. Khi đó $K r = 0.69 < 1$, nên mọi $x_0$ trong $[1.59, 2.59]$ đều dùng được. Điểm xuất phát $x_0 = 3$ nằm ngoài khoảng này, và mệnh đề sau bao quát nó.

::: proposition prop:nle-newton-convex (Hội tụ đơn điệu) {lean="none: chứng minh cần định lý Taylor với phần dư ở mỗi bước và một giới hạn đơn điệu, và nó dài"}
Cho $f$ khả vi hai lần trên $[a, b]$ với một nghiệm $p$. Cho $f'$ không có không điểm và $f''$ có một dấu ($\ge 0$ hoặc $\le 0$) trên $[a, b]$. Nếu $f' f'' \ge 0$, phương pháp Newton hội tụ đơn điệu đến $p$ từ mọi $x_0 \in [p, b]$; nếu $f' f'' \le 0$, từ mọi $x_0 \in [a, p]$.
:::

::: proof
Với $f' > 0$ và $f'' \ge 0$, đây là @prop:num-newton-convex. Phương pháp Newton cho cùng các điểm với $-f$ như với $f$, và $-f$ đổi dấu của $f'$ và $f''$. Với $\tilde{f}(x) = f(-x)$ trên $[-b, -a]$, các điểm là $-x_n$, và dấu của $f'$ đổi còn dấu của $f''$ thì không. Hai phép đổi này đưa ba trường hợp còn lại về trường hợp đầu.
:::

Với $x^3 - 2x - 5$ trên $[2, 3]$, cả hai đạo hàm đều dương, nên $x_0 = 3$ hội tụ, từ phía trên. Một phản ví dụ: $f(x) = x^3 - 2x + 2$ từ $x_0 = 0$ cho $x_1 = 1$ và $x_2 = 0$, một chu trình không bao giờ hội tụ. Ở đây $f''$ đổi dấu tại 0.

## Phép chia và căn bậc hai

Phương pháp Newton cho $f(x) = 1/x - a$ cho $x_{n + 1} = x_n (2 - a x_n)$, không cần phép chia. Phần dư $r_n = 1 - a x_n$ thỏa mãn $r_{n + 1} = r_n^2$. Với $f(y) = 1/y^2 - a$, bước lặp là $y_{n + 1} = y_n (3 - a y_n^2)/2$, và $r_n = 1 - a y_n^2$ thỏa mãn $r_{n + 1} = (3 r_n^2 + r_n^3)/4$. Khi đó $\sqrt{a} = a \cdot (1/\sqrt{a})$. Với $a = 2$ từ $y_0 = 0.7$, nên $r_0 = 0.02$, dòng cuối của kết quả in ra cho thấy $r_1$ đến $r_4$, các giá trị này đạt đến mức làm tròn sau ba bước.

## Miền hút

Tập các điểm xuất phát mà từ đó phương pháp Newton hội tụ đến một nghiệm là miền hút của nghiệm đó. Trong mặt phẳng phức, các miền hút có thể có hình dạng phức tạp, như @fig:nle-newton-basins cho thấy với $z^3 = 1$.

::: figure fig:nle-newton-basins {fig=c1-nle-newton-basins width=0.6}
Các miền hút của ba căn bậc ba của 1 với phương pháp Newton $z \leftarrow z - (z^3 - 1)/(3 z^2)$, mỗi nghiệm một sắc màu. Hình có tính đối xứng của phép quay $120^\circ$. Gần mỗi đường nơi hai miền hút gặp nhau, cả ba sắc màu đều xuất hiện ở mọi tỉ lệ.
:::

## Nghiệm bội

Tại một nghiệm bội $m \ge 2$, ta có $f'(p) = 0$, và @thm:nle-newton-local không áp dụng được.

::: proposition prop:nle-multiple-root (Phương pháp Newton tại một nghiệm bội)
Cho $f(x) = (x - p)^m h(x)$ với $m \ge 2$, $h$ khả vi liên tục và $h(p) \ne 0$. Khi đó ánh xạ Newton $N$ có $(N(x) - p)/(x - p) \to (m - 1)/m$, nên sự hội tụ là tuyến tính. Ánh xạ cải biên $N_m(x) = x - m f(x)/f'(x)$ thỏa mãn
$$ \frac{N_m(x) - p}{(x - p)^2} \to \frac{h'(p)}{m h(p)} \qquad (x \to p) . $$
:::

::: proof
Đặt $e = x - p$. Khi đó $f'(x) = e^{m - 1} (m h + e h')$, nên $f/f' = e h/(m h + e h')$. Do đó
$$ N(x) - p = e \Bigl( 1 - \frac{h}{m h + e h'} \Bigr) , \qquad N_m(x) - p = \frac{e^2 h'}{m h + e h'} , $$
với $h$ và $h'$ lấy tại $x$. Cho $x \to p$.
:::

::: lean prop:nle-multiple-root
:::

Lấy $f(x) = (x - 1)^3 (x + 2)$, được lưu dưới dạng $x^4 - x^3 - 3x^2 + 5x - 2$, từ $x_0 = 2$. Các sai số của phương pháp thường giảm theo tỉ lệ $2/3$, và các sai số của phương pháp cải biên thỏa mãn $e_{n + 1} \approx e_n^2/9$, vì $h'(1)/(3 h(1)) = 1/9$. Ví dụ Go in ra các sai số của phương pháp thường tại $n = 10$ và $30$, thương $e_{20}/e_{19}$, và các sai số của phương pháp cải biên:

```text
plain: 2.0e-02 5.9e-06 rate 0.6667
 7.7e-02 6.4e-04 4.5e-08 4.5e-08
```

Không lần chạy nào đến được 1. Gần nghiệm, $f(x) \approx 3 e^3$, trong khi các sai số làm tròn của lược đồ Horner có cỡ $u \sum \lvert a_i \rvert = 12u$ theo @thm:flp-horner-backward, nên giá trị $f$ tính được chỉ còn là nhiễu khi $\lvert e \rvert \lesssim (4u)^{1/3} = 7.6 \cdot 10^{-6}$. Một nghiệm bội $m$ chỉ được tìm với độ chính xác khoảng $u^{1/m}$; xem @fig:nle-multiple-root.

::: figure fig:nle-multiple-root {fig=c1-nle-multiple-root width=0.85}
Phương pháp Newton tại nghiệm bội ba của $(x - 1)^3 (x + 2)$ từ $x_0 = 2$. Các sai số của phương pháp thường (các chấm) giảm theo tỉ lệ $2/3$ mỗi bước và dừng tại $4.4 \cdot 10^{-6}$, nơi $f$ được tính ra bằng 0. Các bước cải biên đạt $4.5 \cdot 10^{-8}$ sau ba bước. Đường nét đứt là $(4u)^{1/3}$.
:::

::: pitfall pit:nle-newton-unsafe
Đừng chạy phương pháp Newton mà không có khoảng chứa nghiệm hoặc một cận cho số bước. Một không điểm của $f'$ đẩy điểm kế tiếp đi rất xa, và một chu trình thì không bao giờ kết thúc.
:::

::: check chk:nle-newton
1. Thực hiện hai bước Newton cho $x^2 - 2$ từ $x_0 = 2$.
2. Chứng tỏ rằng $1 - a x_{n + 1} = (1 - a x_n)^2$ với bước chia.
3. Phương pháp Newton có tốc độ nào tại một nghiệm kép, và làm thế nào để khôi phục bậc 2?
:::
