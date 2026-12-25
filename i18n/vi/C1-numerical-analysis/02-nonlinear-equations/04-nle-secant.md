---
title: Phương pháp cát tuyến
source: content/C1-numerical-analysis/02-nonlinear-equations/04-nle-secant.md
source_hash: "56abb1ef"
translator: agent
reviewed_by: ""
---

Phương pháp Newton cần $f'$. Nhiều khi $f'$ không có công thức, hoặc tốn kém hơn $f$. Hệ số góc của đường thẳng qua hai điểm cuối cùng thay thế nó, và phương pháp giữ được phần lớn tốc độ.

::: definition def:nle-secant (Phương pháp cát tuyến)
Từ hai điểm xuất phát $x_0 \ne x_1$, **phương pháp cát tuyến** lấy
$$ x_{n + 1} = x_n - f(x_n) \frac{x_n - x_{n - 1}}{f(x_n) - f(x_{n - 1})} \qquad (n \ge 1) , $$ {#eq:nle-secant}
không điểm của đường thẳng qua $(x_{n - 1}, f(x_{n - 1}))$ và $(x_n, f(x_n))$, miễn là $f(x_n) \ne f(x_{n - 1})$.
:::

::: lean def:nle-secant
:::

```go file=examples/C1/roots/newton.go region=secant
if f1 == f0 {
    break
}
dx := f1 * (xs[n] - xs[n-1]) / (f1 - f0)
xs = append(xs, xs[n]-dx)
if math.Abs(dx) <= tol {
    break
}
f0, f1 = f1, f(xs[n+1])
```

Một phản ví dụ: phương pháp dây cung cũng lấy không điểm của một dây cung, nhưng là dây cung qua hai đầu mút của một khoảng chứa nghiệm, không phải qua hai điểm cuối cùng. Điều đó giữ được khoảng chứa nghiệm nhưng mất tốc độ, như @prop:nle-regula-falsi-linear chỉ ra. Phương pháp cát tuyến không giữ khoảng chứa nghiệm.

Trên $x^3 - 2x - 5$ từ $x_0 = 3$ và $x_1 = 2$, ví dụ Go in ra $n$, $x_n$, $e_n$ và $e_{n + 1}/(e_n e_{n - 1})$:

```text
1 2 -9.46e-02 0.4173
2 2.0588235294117645 -3.57e-02 0.5942
3 2.0965586368192448  2.01e-03 0.5707
4 2.0945105535565185 -4.09e-05 0.5625
5 2.0945514353309673 -4.62e-08 0.5631
```

Sau đó $x_6$ có sai số $1.1 \cdot 10^{-12}$ và $x_7 = p$. Các thương tiến đến hằng số $C = f''(p)/(2 f'(p)) = 0.5630$ của phương pháp Newton.

## Bậc của phương pháp cát tuyến

::: theorem thm:nle-secant-order (Phương pháp cát tuyến có bậc φ) {lean="none: chứng minh cần công thức sai số của nội suy tuyến tính ở mỗi bước và một phép quy nạp với các số Fibonacci, và nó dài"}
Cho $f$ khả vi liên tục hai lần trên $I = [p - r, p + r]$ với $f(p) = 0$, $\lvert f' \rvert \ge m > 0$ và $\lvert f'' \rvert \le M$ trên $I$, và đặt $K = M/(2m)$.

1. Nếu $x_{n - 1} \ne x_n$ nằm trong $I$ thì $e_{n + 1} = \dfrac{f''(\xi_n)}{2 f'(\eta_n)} e_n e_{n - 1}$ với một số $\xi_n, \eta_n \in I$ nào đó.
2. Nếu $x_0, x_1 \in I$ và $\delta = K \max(\lvert e_0 \rvert, \lvert e_1 \rvert) < 1$ thì mọi điểm nằm trong $I$ và $K \lvert e_n \rvert \le \delta^{F_n}$, trong đó $F_0 = F_1 = 1$ và $F_{n + 1} = F_n + F_{n - 1}$.
:::

::: proof
1. Cho $L$ là đường thẳng qua hai điểm; hệ số góc của nó là $f'(\eta_n)$ theo định lý giá trị trung bình, và $L(x_{n + 1}) = 0$. Cố định $x \in I$ khác $x_{n - 1}, x_n$, và chọn $c$ sao cho $\varphi(t) = f(t) - L(t) - c (t - x_n)(t - x_{n - 1})$ bằng không tại $t = x$. Khi đó $\varphi$ có ba không điểm, nên theo định lý Rolle, $\varphi''(\xi) = f''(\xi) - 2c = 0$ với một $\xi \in I$ nào đó. Tại $x = p$, điều này cho $-L(p) = \tfrac12 f''(\xi) e_n e_{n - 1}$, trong khi $L(p) = L(p) - L(x_{n + 1}) = -f'(\eta_n) e_{n + 1}$. Nếu $p$ là một trong hai điểm thì cả hai vế đều bằng không.
2. Đặt $d_n = K \lvert e_n \rvert$. Phần 1 cho $d_{n + 1} \le d_n d_{n - 1}$ chừng nào các điểm còn nằm trong $I$, và khi đó $\lvert e_{n + 1} \rvert \le d_{n - 1} \lvert e_n \rvert \le \lvert e_n \rvert$, nên chúng vẫn nằm trong $I$. Quy nạp cho $d_n \le \delta^{F_n}$.
:::

Vì $F_n$ tăng như $\phi^{n + 1}/\sqrt{5}$ với tỉ số vàng $\phi = (1 + \sqrt{5})/2 = 1.618$, số chữ số đúng trong cận tăng lên $\phi$ lần ở mỗi bước. Cùng con số đó xuất hiện từ một phỏng đoán $\lvert e_{n + 1} \rvert \approx A \lvert e_n \rvert^q$. Thay nó vào $\lvert e_{n + 1} \rvert \approx \lvert C \rvert \lvert e_n \rvert \lvert e_{n - 1} \rvert$ và so sánh các lũy thừa của $\lvert e_n \rvert$: $q = 1 + 1/q$, nên $q = \phi$ và $A = \lvert C \rvert^{1/\phi}$. Với ví dụ của ta, $A = 0.7011$. @exr:nle-secant-full chứng minh rằng đây là hằng số sai số tiệm cận.

## Chi phí cho mỗi chữ số

Cho một giá trị của $f$ tốn 1 và một giá trị của $f'$ tốn $\theta$. Một bước Newton tốn $1 + \theta$ và nhân số chữ số đúng lên 2 lần; một bước cát tuyến tốn 1 và nhân chúng lên $\phi$ lần. Trên mỗi đơn vị chi phí, số chữ số tăng theo các thừa số $2^{1/(1 + \theta)}$ và $\phi$. Phương pháp cát tuyến thắng khi
$$ 1 + \theta > \frac{\log 2}{\log \phi} = 1.4404 , \qquad \text{tức là} \qquad \theta > 0.44 . $$ {#eq:nle-cost}
@fig:nle-orders tính mỗi giá trị của $f$ hay $f'$ là 1, nên $\theta = 1$.

::: figure fig:nle-orders {fig=c1-nle-orders width=0.9}
Các sai số của sáu phương pháp trên $x^3 - 2x - 5$ theo số giá trị của $f$ và $f'$. Phương pháp chia đôi và phương pháp dây cung giảm theo các đường thẳng, với các tốc độ $\tfrac12$ và $0.3684$. Các đường cong Illinois, cát tuyến và Newton cong xuống. Phương pháp Brent (các chấm) cần 8 giá trị.
:::

::: pitfall pit:nle-secant-form
Hãy viết bước lặp như một hiệu chỉnh của $x_n$, như trong @eq:nle-secant. Dạng tương đương $(x_{n - 1} f(x_n) - x_n f(x_{n - 1}))/(f(x_n) - f(x_{n - 1}))$ trừ hai tích gần bằng nhau ở gần nghiệm, và mất chữ số vì triệt tiêu.
:::

::: check chk:nle-secant
1. Thực hiện một bước cát tuyến cho $x^2 - 2$ từ $x_0 = 1$ và $x_1 = 2$.
2. Tìm $n$ nhỏ nhất với $F_n \ge 100$. Điều này nói gì về cận của @thm:nle-secant-order?
3. Nếu $f'$ tốn bằng $f$ thì phương pháp nào cho nhiều chữ số hơn trên mỗi đơn vị chi phí?
:::
