---
title: Phương pháp Euler
source: content/N1-calculus/17-differential-equations/07-ode-euler.md
source_hash: "9f8c3a6f"
translator: agent
reviewed_by: ""
---

Với một phương trình không có công thức nghiệm, ta vẫn có thể tính nghiệm. Trường hướng chỉ đường: từ điểm xuất phát, đi theo đoạn của trường một bước ngắn, rồi đi theo đoạn tại điểm mới, và cứ thế tiếp tục.

::: definition def:euler-method (Phương pháp Euler)
Cho $f : D \to \mathbb{R}$, $(x_0, y_0) \in D$ và $h > 0$. **Phương pháp Euler** với bước $h$ tính các điểm $x_k = x_0 + kh$ và các giá trị
$$ y_{k+1} = y_k + h\, f(x_k, y_k), \qquad k = 0, 1, 2, \dots , $$ {#eq:ode-euler-step}
chừng nào $(x_k, y_k) \in D$. Giá trị $y_k$ là xấp xỉ của $y(x_k)$, và đường gấp khúc đi qua các điểm $(x_k, y_k)$ là đa giác Euler.
:::

::: lean def:euler-method
:::

::: algorithm alg:euler-method (Phương pháp Euler)
1. đầu vào: hàm $f$, điểm xuất phát $(x_0, y_0)$, bước $h > 0$ và số bước $n$
2. với $k = 0, 1, \dots, n - 1$: đặt $x_k = x_0 + kh$ và $y_{k+1} = y_k + h f(x_k, y_k)$
3. trả về $y_0, y_1, \dots, y_n$
:::

::: lean alg:euler-method
:::

Chương trình Go của chương này làm đúng điều đó.

```go file=examples/N1/euler/euler.go region=euler
for k := 0; k < n; k++ {
    x := x0 + float64(k)*h
    ys[k+1] = ys[k] + h*f(x, ys[k])
}
```

Với $y' = y$, $y(0) = 1$, một bước cho $y_{k+1} = (1 + h) y_k$, nên $y_k = (1 + h)^k$. Với $h = 1/n$ giá trị tại $x = 1$ là $y_n = (1 + 1/n)^n$, dần tới $e$ theo @def:euler-number. Đây là tiền lãi của @ex:ode-interest, được cộng $n$ lần mỗi năm. @fig:ode-euler-method cho thấy các đa giác Euler với ba bước.

::: figure fig:ode-euler-method {fig=n1-euler-method width=0.8}
Các đa giác Euler cho $y' = y$, $y(0) = 1$ trên $[0, 2]$ với các bước $h = 0.5$, $0.25$ và $0.1$, và nghiệm $e^x$ (vẽ bằng màu). Tại $x = 2$ chúng cho $1.5^4 = 5.06$, $1.25^8 = 5.96$ và $1.1^{20} = 6.73$, so với $e^2 = 7.39$. Mỗi đa giác nằm dưới $e^x$, vì $1 + h < e^h$ và do đó $(1 + h)^k < e^{kh}$.
:::

## Sai số của phương pháp Euler

Sai số tại $x_k$ có hai nguồn. Trong mỗi bước phương pháp đi theo một đường thẳng, trong khi nghiệm thì cong; đây là sai số địa phương. Và từ bước thứ hai trở đi, phương pháp dùng hệ số góc tại $(x_k, y_k)$ thay cho hệ số góc tại $(x_k, y(x_k))$, nên sai số của các bước trước được mang theo. Điều kiện Lipschitz kiểm soát nguồn thứ hai.

::: proposition prop:euler-method-error (Sai số của phương pháp Euler)
Cho $f$ thỏa mãn một điều kiện Lipschitz theo $y$ với hằng số $L > 0$ trên $[x_0, x_0 + T] \times \mathbb{R}$. Cho $y$ là một nghiệm của @eq:ode-ivp trên $[x_0, x_0 + T]$, khả vi hai lần, với $|y''| \le K$ ở đó. Cho $h > 0$ và $nh \le T$. Khi đó các giá trị Euler thỏa mãn, với $k = 0, 1, \dots, n$,
$$ |y(x_k) - y_k| \le \frac{Kh}{2L} \left( e^{L(x_k - x_0)} - 1 \right) . $$ {#eq:ode-euler-bound}
:::

::: proof
Theo định lý Taylor với phần dư Lagrange (@thm:taylor-lagrange), với mỗi $k < n$ có một $\xi_k$ nằm giữa $x_k$ và $x_{k+1}$ sao cho
$$ y(x_{k+1}) = y(x_k) + h\, y'(x_k) + \tfrac12 h^2 y''(\xi_k) = y(x_k) + h f(x_k, y(x_k)) + \tau_k, \qquad |\tau_k| \le \tfrac12 K h^2 . $$
Trừ đi @eq:ode-euler-step, và đặt $e_k = y(x_k) - y_k$. Khi đó $e_{k+1} = e_k + h\big( f(x_k, y(x_k)) - f(x_k, y_k) \big) + \tau_k$, và điều kiện Lipschitz cho
$$ |e_{k+1}| \le (1 + hL)\, |e_k| + \tfrac12 K h^2 . $$
Vì $e_0 = 0$, quy nạp theo $k$ cho
$$ |e_k| \le \tfrac12 K h^2 \sum_{j=0}^{k-1} (1 + hL)^j = \tfrac12 K h^2\, \frac{(1 + hL)^k - 1}{hL} = \frac{Kh}{2L} \big( (1 + hL)^k - 1 \big) . $$
Cuối cùng $1 + hL \le e^{hL}$, nên $(1 + hL)^k \le e^{Lkh} = e^{L(x_k - x_0)}$.
:::

::: lean prop:euler-method-error
:::

Vậy tại một điểm $x$ cố định, sai số không vượt quá một hằng số nhân với $h$: nếu bước giảm một nửa thì cận cũng giảm một nửa. Một phương pháp có tính chất này có cấp 1. Với $y' = y$ trên $[0, 1]$ ta có $L = 1$ và $|y''| = e^x \le e$, nên cận tại $x = 1$ là $\tfrac12 e (e - 1)\, h = 2.34\, h$. Sai số thực sự gần với $\tfrac12 e\, h = 1.36\, h$.

## Phương pháp Heun

Phương pháp Euler chỉ dùng hệ số góc tại đầu mút trái của mỗi bước. Phương pháp Heun trước hết thực hiện một bước Euler để đoán đầu mút phải, rồi bước đi với trung bình của các hệ số góc tại hai đầu mút. Đây là công thức hình thang của Chương 13 cho tích phân trong @eq:ode-integral-equation.

::: algorithm alg:heun-method (Phương pháp Heun)
1. đầu vào: hàm $f$, điểm xuất phát $(x_0, y_0)$, bước $h > 0$ và số bước $n$
2. với $k = 0, 1, \dots, n - 1$:
3. $\quad$ đặt $s_1 = f(x_k, y_k)$ và $s_2 = f(x_k + h, y_k + h s_1)$
4. $\quad$ đặt $y_{k+1} = y_k + \tfrac12 h (s_1 + s_2)$
5. trả về $y_0, y_1, \dots, y_n$
:::

::: lean alg:heun-method
:::

```go file=examples/N1/euler/euler.go region=heun
for k := 0; k < n; k++ {
    x := x0 + float64(k)*h
    s1 := f(x, ys[k])             // the slope at the left end
    s2 := f(x+h, ys[k]+h*s1)      // the slope at the Euler guess for the right end
    ys[k+1] = ys[k] + h*(s1+s2)/2 // step with the mean slope
}
```

Sai số của phương pháp Heun tại một $x$ cố định không vượt quá một hằng số nhân với $h^2$, nếu $f$ đủ trơn. Chứng minh đi theo chứng minh của @prop:euler-method-error, với sai số địa phương có độ lớn $h^3$. Các phép thử của ví dụ tính cả hai phương pháp cho $y' = y$, $y(0) = 1$, và in ra sai số tại $x = 1$ với $h = 1/n$. Lần chạy này thực hiện trên một máy chủ Linux với Go 1.26:

| $n$ | $h$ | sai số Euler | tỉ số | sai số Heun | tỉ số |
| --- | --- | --- | --- | --- | --- |
| 10 | 0.1 | $1.2454 \times 10^{-1}$ | | $4.2010 \times 10^{-3}$ | |
| 20 | 0.05 | $6.4984 \times 10^{-2}$ | 1.916 | $1.0908 \times 10^{-3}$ | 3.851 |
| 40 | 0.025 | $3.3218 \times 10^{-2}$ | 1.956 | $2.7788 \times 10^{-4}$ | 3.925 |
| 640 | 0.0015625 | $2.1206 \times 10^{-3}$ | 1.997 | $1.1048 \times 10^{-6}$ | 3.995 |
| 1280 | 0.00078125 | $1.0611 \times 10^{-3}$ | 1.999 | $2.7636 \times 10^{-7}$ | 3.998 |

Bảng bỏ qua các dòng với $n = 80, 160, 320$. Tỉ số là sai số với bước $2h$ chia cho sai số với bước $h$. Nó dần tới 2 với Euler và tới 4 với Heun. Tại $n = 1280$ chương trình in ra $n \cdot \text{error} = 1.3582$ với Euler, so với $e/2 = 1.3591$, và $n^2 \cdot \text{error} = 0.4528$ với Heun, so với $e/6 = 0.4530$. @fig:ode-euler-error cho thấy cùng các sai số này trên thang lôgarit, ở đó chúng nằm trên các đường thẳng có hệ số góc 1 và 2.

::: figure fig:ode-euler-error {fig=n1-euler-error width=0.8}
Sai số tại $x = 1$ cho $y' = y$, $y(0) = 1$, theo bước $h$, trên thang lôgarit: phương pháp Euler (các điểm tô đặc) và phương pháp Heun (các điểm rỗng, vẽ bằng màu), với $h = 0.1 \cdot 2^{-j}$, $j = 0, \dots, 7$. Các đường nét đứt có hệ số góc 1 và 2. Để có thêm một chữ số đúng, Euler cần số bước gấp 10 lần, còn Heun cần khoảng 3.2 lần.
:::

Phương trình logistic $y' = y(1 - y)$, $y(0) = 0.1$ cho cùng một bức tranh. Giá trị đúng là $y(4) = 0.858486$. Với $h = 0.1$ cùng lần chạy đó in ra các sai số $1.96 \times 10^{-3}$ với Euler và $3.46 \times 10^{-4}$ với Heun, và với $h = 0.01$ các sai số $1.84 \times 10^{-4}$ và $3.49 \times 10^{-6}$.

Mỗi bước cũng thêm một sai số làm tròn khoảng $10^{-16}$ trong `float64`. Với $y' = y$, ngay cả $n = 10^9$ bước cũng cho sai số $1.359 \times 10^{-9}$ tại $x = 1$, bằng $\tfrac12 e h$ tới bốn chữ số, nên ở đây sai số làm tròn chưa có ảnh hưởng.

::: pitfall pit:ode-euler-unstable (Một bước nhỏ chưa đủ nhỏ)
Với $y' = -20y$, $y(0) = 1$, nghiệm $e^{-20x}$ giảm nhanh. Phương pháp Euler cho $y_k = (1 - 20h)^k$. Với $h = 0.125$ đây là $(-1.5)^k$, dao động và lớn dần: $y_{8} = 25.6$ tại $x = 1$, nơi nghiệm bằng $2 \times 10^{-9}$. Các giá trị chỉ giảm khi $h < 0.1$. Cận sai số @eq:ode-euler-bound vẫn đúng, nhưng với $L = 20$ thừa số $e^{20}$ của nó làm nó trở nên vô dụng. Những phương trình như vậy được gọi là phương trình cứng, và chúng cần các phương pháp khác (@exr:ode-euler-stability).
:::

::: check chk:ode-euler
1. Thực hiện hai bước Euler với $h = 0.5$ cho $y' = x + y$, $y(0) = 1$, và so sánh với nghiệm $y = 2e^x - x - 1$ tại $x = 1$.
2. Chứng minh rằng một bước của phương pháp Heun cho $y' = y$ cho $y_1 = 1 + h + h^2/2$, và so sánh với $e^h$.
3. Phải giảm $h$ đi bao nhiêu lần để có thêm một chữ số đúng với phương pháp Euler? Với phương pháp Heun?
:::
