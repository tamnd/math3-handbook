---
title: "Mẫu số nhỏ"
source: content/C8-classical-mechanics/11-perturbation-kam/04-kam-small-divisors.md
source_hash: "e4a04ebc"
translator: agent
reviewed_by: ""
---

Phép trung bình hóa dùng được cho đến thời điểm $1/\varepsilon$. Với các thời gian dài hơn ta muốn loại bỏ nhiễu bằng một phép đổi biến. Điều này dẫn đến một phương trình tuyến tính. Nghiệm của nó có các mẫu số có thể nhỏ tùy ý, và cả lý thuyết xoay quanh sự kiện này.

## Phương trình đồng điều

Ta tìm một phép đổi biến symplectic gần ánh xạ đồng nhất làm cho $H_0 + \varepsilon H_1$ chỉ phụ thuộc vào các tác dụng, sai khác các số hạng cỡ $\varepsilon^2$. Theo @prop:hjac-generating ta có thể lấy hàm sinh $\langle\varphi, J\rangle + \varepsilon S(\varphi, J)$. Khi đó $I = J + \varepsilon\,\partial S/\partial\varphi$, và
$$ H_0(I) + \varepsilon H_1(\varphi, I) = H_0(J) + \varepsilon\Bigl( \bigl\langle\nu(J), \tfrac{\partial S}{\partial\varphi}\bigr\rangle + H_1(\varphi, J) \Bigr) + O(\varepsilon^2) . $$ {#eq:kam-first-order}
Biểu thức trong ngoặc không được phụ thuộc vào $\varphi$. Trung bình của nó là trung bình của $H_1$. Với một $J$ cố định ta viết $h(\varphi) = H_1(\varphi, J)$, với các hệ số Fourier $h_z$. Vậy điều kiện là phương trình đồng điều
$$ \Bigl\langle\nu, \frac{\partial S}{\partial\varphi}\Bigr\rangle = -(h - h_0) . $$ {#eq:kam-homological}
Lấy các hệ số Fourier ở hai vế. Hệ số có chỉ số $z \in \mathbb{Z}^n$ cho $i\langle z, \nu\rangle S_z = -h_z$ với $z \ne 0$.

::: proposition prop:kam-homological (Nghiệm của phương trình đồng điều)
Cho $\nu \in \mathbb{R}^n$ và cho $h$ là một hàm liên tục trên $T^n$.

1. Cho $h$ là một đa thức lượng giác. Tồn tại một nghiệm $S$ thuộc lớp $C^1$ khi và chỉ khi $\langle z, \nu\rangle \ne 0$ với mỗi $z \ne 0$ có $h_z \ne 0$. Khi đó một nghiệm là
$$ S(\varphi) = -\sum_{z \ne 0,\, h_z \ne 0}\frac{h_z}{i\langle z, \nu\rangle}e^{i\langle z, \varphi\rangle} . $$ {#eq:kam-homological-series}

2. Giả sử $\lvert\langle z, \nu\rangle\rvert \ge \gamma\lvert z\rvert^{-\tau}$ với mọi $z \ne 0$, với $\gamma > 0$ và $\tau > 0$. Cũng giả sử $\lvert h_z\rvert \le M(1 + \lvert z\rvert)^{-r}$ với $r > \tau + n + 1$. Khi đó chuỗi @eq:kam-homological-series hội tụ đến một nghiệm thuộc lớp $C^1$, và nghiệm này là duy nhất sai khác một hằng số.
:::

::: proof
*Khẳng định 1.* Cho $S$ là một nghiệm $C^1$. Tích phân từng phần cho hệ số $iz_jS_z$ của $\partial S/\partial\varphi_j$. Vậy $i\langle z, \nu\rangle S_z = -h_z$ với $z \ne 0$, và $h_z \ne 0$ buộc $\langle z, \nu\rangle \ne 0$. Nếu điều kiện đúng, thì @eq:kam-homological-series là một tổng hữu hạn, và ta lấy đạo hàm nó từng số hạng.

*Khẳng định 2.* Ở đây $\lvert z\rvert$ là số lớn nhất trong các số $\lvert z_j\rvert$. Các số hạng của chuỗi, và của các đạo hàm cấp một của nó, nhiều nhất là $\lvert z\rvert\cdot\lvert h_z\rvert\cdot\lvert z\rvert^\tau/\gamma \le (M/\gamma)\lvert z\rvert^{\tau + 1 - r}$. Có nhiều nhất $2n\,3^{n - 1}m^{n - 1}$ vectơ $z$ với $\lvert z\rvert = m$. Vậy tổng trên mọi $z$ nhiều nhất là một hằng số nhân $\sum_mm^{\tau + n - r}$, và tổng này hội tụ vì $\tau + n - r < -1$. Theo @prop:nsp-m-test chuỗi và chuỗi các đạo hàm hội tụ đều, nên $S$ thuộc lớp $C^1$ và có các đạo hàm như ta mong đợi. Hàm $h$ có chuỗi Fourier hội tụ tuyệt đối, nên nó là tổng của chuỗi này. Thật vậy hiệu là liên tục và có mọi hệ số Fourier bằng $0$, nên nó bằng $0$ theo @thm:sw-complex. Do đó $S$ là nghiệm của phương trình.

Hiệu $u$ của hai nghiệm thỏa mãn $\langle\nu, \partial u/\partial\varphi\rangle = 0$. Vậy $u$ không đổi trên mỗi quỹ đạo $\varphi + t\nu$. Vì $\nu$ không cộng hưởng, mỗi quỹ đạo là trù mật theo @prop:larn-weyl, và $u$ là hằng số.
:::

::: lean prop:kam-homological
:::

::: example ex:kam-pendulum-first (Con lắc nhanh đến bậc hai)
Cho $n = 1$ và $H = \frac12I^2 + \varepsilon\cos\varphi$ với $I > 0$. Đây là một con lắc quay trọn vòng. Ở đây $\nu(J) = J$, nên $J\,\partial S/\partial\varphi = -\cos\varphi$ và $S = -\frac1J\sin\varphi$. Ta thay $I = J - \frac\varepsilon J\cos\varphi$ vào $H$:
$$ H = \frac{J^2}2 - \varepsilon\cos\varphi + \frac{\varepsilon^2\cos^2\varphi}{2J^2} + \varepsilon\cos\varphi = \frac{J^2}2 + \frac{\varepsilon^2}{2J^2}\cos^2\varphi . $$ {#eq:kam-pendulum-first}
Số hạng bậc nhất đã mất. Trung bình của phần còn lại gợi ý $E = \frac12J^2 + \varepsilon^2/(4J^2)$ sai khác các bậc cao hơn. Tác dụng thật xác nhận điều này. Nó là trung bình của $\sqrt{2(E - \varepsilon\cos\varphi)}$ theo $\varphi$, và giá trị ấy là $\sqrt{2E}\,\bigl( 1 - \varepsilon^2/(16E^2) + \cdots \bigr)$. Mẫu số là $J$. Các công thức vô dụng với $J$ nhỏ, nơi con lắc đu qua lại và không quay trọn vòng.
:::

Các số $\langle z, \nu\rangle$ là các **mẫu số nhỏ** của bài toán. Chúng không bao giờ bằng $0$ với một $\nu$ không cộng hưởng. Nhưng chúng đến gần $0$, và mệnh đề tiếp theo nói chúng phải đến gần thế nào.

@fig:kam-divisors so sánh một vectơ không cộng hưởng với một vectơ cộng hưởng.

::: figure fig:kam-divisors {fig=c8-kam-divisors width=0.95}
Giá trị nhỏ nhất của $\lvert\langle z, \nu\rangle\rvert$ với $0 < \lvert z\rvert \le m$, trên các thang lôgarit, với $\nu = (1, \alpha)$. (a) Với tỉ số vàng $\alpha = (\sqrt5 - 1)/2$ giá trị nhỏ nhất ở phía trên đường $0.38/m$. (b) Với số hữu tỉ $\alpha = 3/5$ nó bằng $0$ từ $m = 5$ trở đi, và đồ thị dừng ở đó.
:::

## Các tần số Diophantus

::: definition def:kam-diophantine (Điều kiện Diophantus)
Một vectơ $\nu \in \mathbb{R}^n$ thỏa mãn **điều kiện Diophantus** với các hằng số $\gamma > 0$ và $\tau > 0$ nếu
$$ \lvert\langle z, \nu\rangle\rvert \ge \frac\gamma{\lvert z\rvert^\tau} \qquad \text{với mọi } z \in \mathbb{Z}^n , \; z \ne 0 , $$ {#eq:kam-diophantine}
trong đó $\lvert z\rvert = \max_j\lvert z_j\rvert$. Ta cũng nói rằng $\nu$ là Diophantus.
:::

::: lean def:kam-diophantine
:::

Từ đây trở đi $\tau$ là số mũ này. Nó không phải là thời gian chậm của @sec:kam-averaging.

::: proposition prop:kam-dirichlet (Dirichlet: luôn có các mẫu số nhỏ)
Cho $n \ge 2$, $\nu \in \mathbb{R}^n$ và $\lvert\nu\rvert_1 = \lvert\nu_1\rvert + \cdots + \lvert\nu_n\rvert$. Với mỗi số nguyên $N \ge 1$ tồn tại một $z \in \mathbb{Z}^n$ với $0 < \lvert z\rvert \le N$ và
$$ \lvert\langle z, \nu\rangle\rvert \le \frac{\lvert\nu\rvert_1}{N^{n - 1}} . $$ {#eq:kam-dirichlet}
Vậy không vectơ nào thỏa mãn @eq:kam-diophantine với $\tau < n - 1$.
:::

::: proof
Xét $(N + 1)^n$ vectơ $w$ có các thành phần trong $\{0, 1, \dots, N\}$. Các số $\langle w, \nu\rangle$ nằm trong một khoảng có độ dài $N\lvert\nu\rvert_1$. Chia nó thành $(N + 1)^n - 1$ phần bằng nhau. Có hai vectơ khác nhau $w$ và $w'$ mà các số của chúng nằm trong cùng một phần. Khi đó $z = w - w'$ khác $0$, $\lvert z\rvert \le N$, và
$$ \lvert\langle z, \nu\rangle\rvert \le \frac{N\lvert\nu\rvert_1}{(N + 1)^n - 1} \le \frac{N\lvert\nu\rvert_1}{N^n} = \frac{\lvert\nu\rvert_1}{N^{n - 1}} . $$ {#eq:kam-pigeonhole}
Nếu $\nu$ thỏa mãn @eq:kam-diophantine với $\tau < n - 1$, thì $\gamma N^{-\tau} \le \lvert\nu\rvert_1N^{-(n - 1)}$ với mọi $N$. Điều này sai với $N$ lớn.
:::

::: lean prop:kam-dirichlet
:::

::: proposition prop:kam-diophantine-measure (Phần lớn các vectơ là Diophantus)
Cho $\tau > n - 1$. Tập mọi $\nu \in \mathbb{R}^n$ không thỏa mãn @eq:kam-diophantine với bất kỳ $\gamma > 0$ nào có độ đo không.
:::

::: lean prop:kam-diophantine-measure
:::

Bạn chứng minh điều này trong @exr:kam-diophantine-measure. Với một $z$ cố định các vectơ xấu nằm trong tấm $\lvert\langle z, \nu\rangle\rvert < \gamma\lvert z\rvert^{-\tau}$ quanh một siêu phẳng. Các tấm nhiều vô hạn và trù mật, nhưng tổng thể tích của chúng trong một hình cầu nhiều nhất là một hằng số nhân $\gamma$. @fig:kam-diophantine cho thấy chúng với $n = 2$.

::: figure fig:kam-diophantine {fig=c8-kam-diophantine width=0.7}
Hình vuông đơn vị gồm các vectơ $\nu$ với $n = 2$. Mỗi dải xám chứa các vectơ có $\lvert\langle z, \nu\rangle\rvert < \gamma\lvert z\rvert^{-\tau}$ với một $z$, với $\gamma = 0.1$, $\tau = 1.5$ và $\lvert z\rvert \le 12$. Các dải đi qua $0$ và trở nên mỏng khi $\lvert z\rvert$ tăng. Phần còn lại có màu trắng. Đường màu nhấn có hệ số góc vàng, và ở xa $0$ nó chạy trong phần trắng.
:::

Hợp của mọi dải thì kỳ lạ. Nó mở và trù mật, vì nó chứa một tập trù mật các vectơ cộng hưởng, mà nó vẫn nhỏ theo độ đo. Hai nghĩa của cụm từ “phần lớn” khác nhau ở đây.

::: example ex:kam-golden (Tỉ số vàng)
Cho $\nu = (1, \alpha)$ với $\alpha = (\sqrt5 - 1)/2$. Vectơ này là Diophantus với $\tau = n - 1 = 1$, giá trị nhỏ nhất mà @prop:kam-dirichlet cho phép. Bạn chứng minh trong @exr:kam-golden rằng $\gamma = (3 - \sqrt5)/2 \approx 0.382$ dùng được. Các kỷ lục đến từ các số Fibonacci.

| $\lvert z\rvert$ | 1 | 2 | 3 | 5 | 8 | 13 |
| --- | --- | --- | --- | --- | --- | --- |
| $z$ | $(1, -1)$ | $(-1, 2)$ | $(-2, 3)$ | $(-3, 5)$ | $(-5, 8)$ | $(-8, 13)$ |
| $\lvert\langle z, \nu\rangle\rvert$ | 0.3820 | 0.2361 | 0.1459 | 0.0902 | 0.0557 | 0.0344 |
| $\lvert z\rvert\cdot\lvert\langle z, \nu\rangle\rvert$ | 0.3820 | 0.4721 | 0.4377 | 0.4508 | 0.4458 | 0.4477 |
:::

## Chuỗi Lindstedt

Với một tần số, điều kiện Diophantus không có việc gì để làm. Nhưng ý tưởng của Lindstedt đã thấy rõ ở đó: khai triển tần số theo các lũy thừa của $\varepsilon$ cùng lúc với nghiệm.

::: definition def:kam-lindstedt-series (Chuỗi Lindstedt)
Cho $x'' + x = \varepsilon f(x, x')$. Một **chuỗi Lindstedt** của nghiệm tuần hoàn có $x(0) = A$ và $x'(0) = 0$ là một cặp chuỗi lũy thừa
$$ x = x_0(s) + \varepsilon x_1(s) + \varepsilon^2x_2(s) + \cdots , \qquad \nu = 1 + \varepsilon\nu_1 + \varepsilon^2\nu_2 + \cdots , \qquad s = \nu t , $$ {#eq:kam-lindstedt}
thỏa mãn phương trình ở mỗi bậc của $\varepsilon$, trong đó mọi $x_k$ có chu kỳ $2\pi$ theo $s$.
:::

::: lean def:kam-lindstedt-series
:::

::: algorithm alg:kam-lindstedt (Một bậc của chuỗi Lindstedt)
*Đầu vào:* các số hạng $x_0, \dots, x_{k-1}$ và $\nu_1, \dots, \nu_{k-1}$.

1. Thay @eq:kam-lindstedt vào $\nu^2x_{ss} + x = \varepsilon f(x, \nu x_s)$ và gom các số hạng có $\varepsilon^k$. Điều này cho $x_k'' + x_k = r_k(s)$, trong đó $r_k$ chứa số chưa biết $\nu_k$.
2. Chọn $\nu_k$ sao cho $r_k$ không có số hạng với $\cos s$. Nếu còn lại một số hạng với $\sin s$ thì dừng: không có chuỗi như vậy.
3. Giải tìm $x_k$ với $x_k(0) = 0$ và $x_k'(0) = 0$, mỗi lần một số hạng Fourier.

*Đầu ra:* $\nu_k$ và $x_k$.
:::

Bước 2 loại bỏ các số hạng trường kỳ. Một lực $\cos s$ lên một dao động tử có tần số $1$ cho nghiệm $\frac12s\sin s$, và nghiệm này không tuần hoàn. Đây là trường hợp $\langle z, \nu\rangle = 0$ của @prop:kam-homological dưới một dạng khác.

::: proposition prop:kam-lindstedt-duffing (Tần số của dao động tử Duffing)
Cho $x'' + x + \varepsilon x^3 = 0$ với $x(0) = A$, $x'(0) = 0$, và cho $\delta = \varepsilon A^2 \ge 0$. Chuỗi Lindstedt bắt đầu bằng
$$ \nu = 1 + \tfrac38\varepsilon A^2 + O(\varepsilon^2) , \qquad x = A\cos s + \varepsilon\,\frac{A^3}{32}(\cos 3s - \cos s) + O(\varepsilon^2) . $$ {#eq:kam-duffing-series}
Tần số thật thỏa mãn
$$ 1 + \tfrac38\delta - \tfrac{57}{256}\delta^2 \le \nu \le 1 + \tfrac38\delta . $$ {#eq:kam-duffing-bounds}
:::

::: lean prop:kam-lindstedt-duffing
:::

Bạn chứng minh điều này trong @exr:kam-duffing. Các cận là quan trọng: chúng biến một chuỗi hình thức thành một phát biểu về tần số thật. Gói kiểm tra chúng bằng tích phân chu kỳ của @prop:phpl-period.

```go file=examples/C8/kam/kam.go region=duffing
force := func(x float64) float64 { return -x - eps*x*x*x }
step := func(x, v, h float64) (float64, float64) {
    k1, l1 := v, force(x)
    k2, l2 := v+h/2*l1, force(x+h/2*k1)
    k3, l3 := v+h/2*l2, force(x+h/2*k2)
    k4, l4 := v+h*l3, force(x+h*k3)
    return x + h/6*(k1+2*k2+2*k3+k4), v + h/6*(l1+2*l2+2*l3+l4)
}
t, x, v := math.Pi/2/(1+3*eps*a*a/8), a, 0.0
for i := 0; i < m; i++ {
    x, v = step(x, v, t/float64(m))
}
for i := 0; i < 20 && math.Abs(x) > 1e-14*a; i++ {
    s := -x / v
    x, v = step(x, v, s)
    t += s
}
return math.Pi / 2 / t
```

| $\varepsilon$ | $A$ | $\nu$ | $1 + \frac38\varepsilon A^2$ | hiệu |
| --- | --- | --- | --- | --- |
| 0.01 | 1 | 1.003742 | 1.003750 | 0.000008 |
| 0.1 | 1 | 1.036717 | 1.037500 | 0.000783 |
| 0.1 | 2 | 1.138908 | 1.150000 | 0.011092 |
| 0.1 | 3 | 1.289811 | 1.337500 | 0.047689 |
| 1 | 1 | 1.317776 | 1.375000 | 0.057224 |

Bậc nhất vẫn tốt cho tần số ngay cả ở nơi các đường cong đi xa khỏi chuyển động điều hòa, như @fig:kam-duffing cho thấy.

::: figure fig:kam-duffing {fig=c8-kam-duffing width=0.95}
Dao động tử Duffing $x'' + x + \varepsilon x^3 = 0$. (a) Tần số theo $\varepsilon A^2$ (màu nhấn), bậc nhất $1 + \frac38\varepsilon A^2$ (nét đứt) và cận dưới của @eq:kam-duffing-bounds (màu nhạt). (b) Với $\varepsilon = 0.1$ và $A = 3$, nghiệm (màu nhấn), đường cong $A\cos t$ với tần số sai $1$ (màu nhạt), và $A\cos(\nu_*t)$ với $\nu_* = 1 + \frac38\varepsilon A^2$ (nét đứt).
:::

Với hai tần số trở lên, chuỗi Lindstedt có các mẫu số của @prop:kam-homological ở mỗi bậc. Nếu các chuỗi hội tụ trên một tập mở các tác dụng, hệ sẽ có $n$ tích phân đầu. Theo một định lý của Poincaré điều này nói chung là sai [@poincare1892], và bạn chứng minh một trường hợp của nó trong @exr:kam-poincare. Vậy còn lại câu hỏi chúng có hội tụ với một vectơ tần số Diophantus cố định hay không.

::: check chk:kam-small-divisors
1. Giải @eq:kam-homological với $h = \cos\varphi_1 + \cos(\varphi_1 - \varphi_2)$ và $\nu = (1, \alpha)$. Với những $\alpha$ nào không có nghiệm?
2. $\nu = (1, \sqrt2, 1 + \sqrt2)$ có là Diophantus không?
3. Điều gì hỏng trong @alg:kam-lindstedt với phương trình tắt dần $x'' + x = -\varepsilon x'$?
:::
