---
title: Các phương pháp số
source: content/N4-ordinary-differential-equations/07-boundary-value/07-bvp-numerics.md
source_hash: "101a50af"
translator: agent
reviewed_by: ""
---

Ít bài toán biên có nghiệm ở dạng đóng. Mục này đưa ra hai phương pháp số. Phương pháp thứ nhất đưa bài toán về các bài toán giá trị ban đầu và một nghiệm của một hàm một biến. Phương pháp thứ hai thay các đạo hàm bởi các sai phân và giải một hệ tuyến tính.

## Phương pháp bắn

Cho $y'' = f(t, y, y')$ trên $[a, b]$ với $y(a) = \alpha$ và $y(b) = \beta$. Với một số $m$, cho $y(t; m)$ là nghiệm của bài toán giá trị ban đầu với $y(a) = \alpha$ và $y'(a) = m$, và đặt
$$ F(m) = y(b; m) - \beta . $$ {#eq:bvp-miss}
Các nghiệm của bài toán biên là các hàm $y(\cdot\,; m)$ với $F(m) = 0$. **Phương pháp bắn** tính $F$ bằng một bộ giải cho bài toán giá trị ban đầu và tìm các nghiệm của nó bằng một phương pháp cho phương trình một biến, như [[bisection-method|phương pháp chia đôi]] hay phương pháp cát tuyến. @fig:bvp-opening cho thấy các đường cong $y(\cdot\,; m)$ với $y'' = \frac32 y^2$, và các độ trượt $F(m)$ là độ cao của chúng tại $t = 1$ trừ đi đích $1$.

::: proposition prop:bvp-shooting (Độ trượt như một hàm của hệ số góc)
Cho $f$ thuộc lớp $C^1$, và cho $y(\cdot\,; m)$ tồn tại trên $[a, b]$ với các hệ số góc $m$ trong một khoảng mở $I$.

1. $F$ khả vi trên $I$, và $F'(m) = z(b)$, trong đó $z$ là nghiệm của phương trình biến phân
$$ z'' = f_y(t, y, y') \, z + f_{y'}(t, y, y') \, z' , \qquad z(a) = 0 , \quad z'(a) = 1 , $$ {#eq:bvp-variational}
dọc theo $y = y(\cdot\,; m)$.
2. Nếu phương trình tuyến tính, $y'' + p y' + q y = g$, thì $F(m) = F(0) + m \, z(b)$, trong đó $z$ là nghiệm của $z'' + p z' + q z = 0$ với $z(a) = 0$, $z'(a) = 1$. Bài toán biên có đúng một nghiệm khi và chỉ khi $z(b) \ne 0$, và một bước của phương pháp cát tuyến từ hai hệ số góc bất kỳ $m_0 \ne m_1$ cho ra nghiệm đó.
:::

::: proof
Viết phương trình thành hệ $x_1' = x_2$, $x_2' = f(t, x_1, x_2)$ với giá trị ban đầu $(\alpha, m)$. Theo @thm:dep-differentiable, nghiệm thuộc lớp $C^1$ theo giá trị ban đầu, và đạo hàm của nó theo hướng $(0, 1)$ là nghiệm của hệ biến phân $z_1' = z_2$, $z_2' = f_y z_1 + f_{y'} z_2$ với $z(a) = (0, 1)$. Đây là @eq:bvp-variational với $z = z_1$, và $F'(m) = z_1(b)$.

Với một phương trình tuyến tính, $y(t; m) - y(t; 0)$ là nghiệm của phương trình thuần nhất với các giá trị ban đầu $0$ và $m$, nên nó bằng $m z(t)$, và $F(m) = F(0) + m z(b)$. Nếu $z(b) \ne 0$, $F$ có đúng một nghiệm. Nếu $z(b) = 0$, thì $z$ là một nghiệm khác không của bài toán thuần nhất với $y(a) = y(b) = 0$, và @thm:bvp-alternative loại trừ một nghiệm duy nhất. Cát tuyến qua hai điểm của đồ thị một hàm affine với $F(m_0) \ne F(m_1)$ chính là đồ thị đó, nên nghiệm của nó là nghiệm của $F$.
:::

::: algorithm alg:bvp-shooting (Phương pháp bắn với phương pháp cát tuyến)
1. đầu vào: hàm $f$, các đầu mút $a < b$, các giá trị $\alpha$, $\beta$, hai hệ số góc $m_0 \ne m_1$, số bước Runge-Kutta $n$, một dung sai $\varepsilon$ và một số lần lặp lớn nhất $K$
2. tính $F(m_0)$ và $F(m_1)$ từ @eq:bvp-miss, bằng @alg:foe-rk4 với $n$ bước trên hệ $y' = v$, $v' = f(t, y, v)$
3. với $k = 1, \dots, K$:
4. $\quad$ nếu $|F(m_1)| < \varepsilon$, trả về $m_1$
5. $\quad$ nếu $F(m_1) = F(m_0)$, dừng với thất bại
6. $\quad$ đặt $m_2 = m_1 - F(m_1) \frac{m_1 - m_0}{F(m_1) - F(m_0)}$, rồi $m_0 = m_1$, $m_1 = m_2$, và tính $F(m_1)$
7. dừng với thất bại
:::

Gói Go `bvp` của tập này có phương pháp này dưới dạng hàm `Shoot`, hàm này gọi `Miss` cho @eq:bvp-miss với bộ giải Runge-Kutta của Chương 1. Các bước 2 đến 6 là những dòng sau.

```go file=examples/N4/bvp/bvp.go region=shooting
f0 := Miss(f, a, b, alpha, beta, m0, n)
f1 := Miss(f, a, b, alpha, beta, m1, n)
for k := 0; k < maxit; k++ {
    if math.Abs(f1) < tol {
        return m1, nil
    }
    if f1 == f0 {
        break
    }
    m0, m1 = m1, m1-f1*(m1-m0)/(f1-f0)
    f0, f1 = f1, Miss(f, a, b, alpha, beta, m1, n)
}
```

Với $y'' = \frac32 y^2$ với $y(0) = 4$ và $y(1) = 1$, hàm $y = \frac{4}{(1 + t)^2}$ có $y'' = \frac{24}{(1 + t)^4} = \frac32 y^2$ và đúng các giá trị đầu mút, nên hệ số góc $-8$ là một nghiệm của $F$. Phương pháp cát tuyến từ $m_0 = -7$, $m_1 = -9$ tìm được nó sau $6$ bước. Từ $m_0 = -30$, $m_1 = -40$, nó tìm được nghiệm thứ hai $-35.8585$ sau $5$ bước. Nghiệm nào được phương pháp tìm ra phụ thuộc vào điểm xuất phát, và việc quét $F$ trên một khoảng hệ số góc, như trong @fig:bvp-opening, cho thấy có bao nhiêu nghiệm.

::: pitfall pit:bvp-shooting-unstable (Bắn qua một nghiệm tăng nhanh)
Phương pháp bắn cần $y(b; m)$ phụ thuộc vào $m$ một cách hợp lý. Với $y'' = k^2 y$ trên $[0, 1]$ với $y(0) = y(1) = 1$, hàm $z$ của @prop:bvp-shooting là $\sinh(kt)/k$, nên $F'(m) = \sinh(k) / k$. Với $k = 50$, giá trị này là $5.2 \cdot 10^{19}$. Nghiệm gần $m = -50$, và sai số làm tròn của nó trong độ chính xác kép vào khoảng $50 \cdot 1.1 \cdot 10^{-16}$, làm $y(1)$ thay đổi khoảng $3 \cdot 10^{5}$. Không hệ số góc dấu phẩy động nào trúng đích. Cách chữa là phương pháp bắn nhiều lần, bắt đầu các bài toán giá trị ban đầu mới tại một vài điểm của $[a, b]$ và ghép chúng lại [@ascherbook1995, Chapter 4], hoặc một phương pháp xử lý mọi điểm cùng một lúc, như phương pháp tiếp theo.
:::

## Sai phân hữu hạn

Lấy $n$ bước bằng nhau $h = \frac{b - a}{n}$ và lưới $t_i = a + i h$ với $0 \le i \le n$. Theo định lý Taylor, một hàm thuộc lớp $C^4$ thỏa
$$ \frac{y(t_{i-1}) - 2 y(t_i) + y(t_{i+1})}{h^2} = y''(t_i) + \frac{h^2}{12} \, y''''(\xi_i) $$ {#eq:bvp-central-difference}
với một $\xi_i \in (t_{i-1}, t_{i+1})$ nào đó. **Phương pháp sai phân hữu hạn** cho $-y'' + q y = g$ với $y(a) = \alpha$, $y(b) = \beta$ thay $y''(t_i)$ bởi thương sai phân và tìm các số $y_0, \dots, y_n$ với $y_0 = \alpha$, $y_n = \beta$ và
$$ -y_{i-1} + \big( 2 + h^2 q(t_i) \big) y_i - y_{i+1} = h^2 g(t_i) , \qquad 1 \le i \le n - 1 . $$ {#eq:bvp-scheme}
Đây là $n - 1$ phương trình tuyến tính cho $y_1, \dots, y_{n-1}$, và mỗi phương trình chỉ chứa ba giá trị lân cận, nên ma trận là ba đường chéo. [[gaussian-elimination|Phép khử Gauss]] trên một ma trận ba đường chéo chỉ động tới ba đường chéo, và số phép tính của nó tăng như $n$, không phải như $n^3$. Ở dạng này nó được gọi là thuật toán Thomas.

::: algorithm alg:bvp-tridiagonal (Sai phân hữu hạn với thuật toán Thomas)
1. đầu vào: các hàm $q$, $g$, các đầu mút $a < b$, các giá trị $\alpha$, $\beta$ và số bước $n \ge 2$
2. đặt $h = (b - a)/n$; với $1 \le i \le n - 1$ đặt $l_i = -1$, $d_i = 2 + h^2 q(t_i)$, $u_i = -1$ và $r_i = h^2 g(t_i)$; cộng $\alpha$ vào $r_1$ và $\beta$ vào $r_{n-1}$
3. đặt $m_1 = d_1$ và $x_1 = r_1 / m_1$
4. với $i = 2, \dots, n - 1$: đặt $c_{i-1} = u_{i-1} / m_{i-1}$, $m_i = d_i - l_i c_{i-1}$ và $x_i = (r_i - l_i x_{i-1}) / m_i$
5. đặt $y_{n-1} = x_{n-1}$, và với $i = n - 2, \dots, 1$ đặt $y_i = x_i - c_i y_{i+1}$
6. trả về $y_0 = \alpha$, $y_1, \dots, y_{n-1}$ và $y_n = \beta$
:::

Trong gói, hàm `FiniteDifference` lập các hàng của bước 2,

```go file=examples/N4/bvp/bvp.go region=fd
for i := 0; i < k; i++ {
    t := ts[i+1]
    l[i], d[i], u[i] = -1, 2+h*h*q(t), -1
    r[i] = h * h * g(t)
}
r[0] += alpha
r[k-1] += beta
```

và hàm `Thomas` thực hiện các bước 3 đến 5, với các chỉ số được dịch để bắt đầu từ $0$ và các giá trị $y_i$ được lưu vào chỗ của các $x_i$.

```go file=examples/N4/bvp/bvp.go region=thomas
m := d[0]
x[0] = r[0] / m
for i := 1; i < n; i++ {
    c[i-1] = u[i-1] / m
    m = d[i] - l[i]*c[i-1]
    x[i] = (r[i] - l[i]*x[i-1]) / m
}
for i := n - 2; i >= 0; i-- {
    x[i] -= c[i] * x[i+1]
}
```

Thuật toán chia cho các phần tử trụ $m_i$ mà không tìm một phần tử trụ lớn hơn. Với $q \ge 0$ điều này an toàn. Ta có $m_1 = d_1 \ge 2$, và nếu $m_{i-1} \ge 1$, thì $c_{i-1} = -1/m_{i-1}$ và $m_i = d_i - 1/m_{i-1} \ge 2 - 1 = 1$. Vậy mọi phần tử trụ đều ít nhất bằng $1$. Với $q = 0$ chúng là $m_i = \frac{i + 1}{i}$.

## Sai số của phương pháp sai phân hữu hạn

Các giá trị $y_i$ xấp xỉ $y(t_i)$ với sai số cấp $h^2$. Chứng minh là nguyên lý cực đại của @sec:bvp-maximum trên lưới.

::: theorem thm:bvp-finite-difference (Sai số của phương pháp sai phân hữu hạn)
Cho $q \ge 0$ và $g$ liên tục trên $[a, b]$, và cho nghiệm $y$ của $-y'' + q y = g$, $y(a) = \alpha$, $y(b) = \beta$ thuộc lớp $C^4$ với $|y''''| \le M_4$. Khi đó hệ @eq:bvp-scheme với $y_0 = \alpha$, $y_n = \beta$ có đúng một nghiệm, và
$$ |y_i - y(t_i)| \le \frac{h^2 M_4}{24} (t_i - a)(b - t_i) \le \frac{h^2 (b - a)^2 M_4}{96} , \qquad 0 \le i \le n . $$ {#eq:bvp-fd-error}
:::

::: proof
Viết $(A w)_i = -w_{i-1} + (2 + h^2 q_i) w_i - w_{i+1}$ với $1 \le i \le n - 1$, với $q_i = q(t_i)$. Trước hết ta chứng minh một nguyên lý cực đại rời rạc: nếu $(A w)_i \le 0$ với $1 \le i \le n - 1$, $w_0 \le 0$ và $w_n \le 0$, thì $w_i \le 0$ với mọi $i$. Giả sử $M = \max_i w_i > 0$, và cho $i$ là chỉ số nhỏ nhất với $w_i = M$. Khi đó $0 < i < n$, và
$$ (A w)_i = (w_i - w_{i-1}) + (w_i - w_{i+1}) + h^2 q_i w_i \le 0 . $$
Cả ba số hạng đều ít nhất bằng $0$, và số hạng thứ nhất dương vì $w_{i-1} < M$ theo cách chọn $i$. Đây là một mâu thuẫn.

Nếu $w$ là nghiệm của hệ thuần nhất, $A w = 0$ với $w_0 = w_n = 0$, nguyên lý áp dụng cho $w$ và cho $-w$ cho $w = 0$. Vậy hệ vuông @eq:bvp-scheme có đúng một nghiệm.

Đặt $Y_i = y(t_i)$ và $e_i = Y_i - y_i$. Theo @eq:bvp-central-difference và $-y'' + q y = g$,
$$ (A Y)_i = h^2 \big( -y''(t_i) + q_i Y_i \big) - \frac{h^4}{12} y''''(\xi_i) = h^2 g(t_i) - \frac{h^4}{12} y''''(\xi_i) , $$
và trừ đi @eq:bvp-scheme cho $|(A e)_i| \le \frac{h^4 M_4}{12}$ với $e_0 = e_n = 0$. Đặt $W_i = \frac{h^2 M_4}{24} (t_i - a)(b - t_i)$. Sai phân trung tâm là chính xác với các đa thức bậc $2$, nên $-W_{i-1} + 2 W_i - W_{i+1} = -h^2 \cdot \frac{h^2 M_4}{24} \cdot (-2) = \frac{h^4 M_4}{12}$, và với $h^2 q_i W_i \ge 0$ ta được $(A W)_i \ge \frac{h^4 M_4}{12}$. Vậy $A(e - W) \le 0$ và $A(-e - W) \le 0$, với giá trị bằng không tại cả hai đầu. Nguyên lý cực đại rời rạc cho $\pm e_i \le W_i$, chính là @eq:bvp-fd-error, vì $(t - a)(b - t) \le \frac14 (b - a)^2$.
:::

Cận này là một dạng rời rạc của @eq:bvp-max-bound, với sai số của thương sai phân thay cho $g$. @fig:bvp-fd-error kiểm tra nó trên $-y'' + (1 + t) y = g$ trên $[0, 1]$, với $g$ được chọn để $y = \sin \pi t + t$, khi đó $M_4 = \pi^4$. Các sai số tại $h = \frac14, \frac18, \frac1{16}, \frac1{32}$ là $4.57 \cdot 10^{-2}$, $1.12 \cdot 10^{-2}$, $2.79 \cdot 10^{-3}$ và $6.98 \cdot 10^{-4}$. Mỗi lần chia đôi $h$ làm sai số giảm khoảng $4$ lần, và mỗi sai số đều nằm dưới cận $\frac{h^2 \pi^4}{96}$. Các kiểm thử Go của gói kiểm tra tỉ số này và cận đó.

::: figure fig:bvp-fd-error {fig=n4-bvp-fd-error width=1.0}
Sai số lớn nhất của phương pháp sai phân hữu hạn cho $-y'' + (1 + t) y = g$ trên $[0, 1]$ với nghiệm chính xác $y = \sin \pi t + t$, với $h = 2^{-2}, \dots, 2^{-10}$, trên thang lôgarit (các chấm). Đường nét đứt là cận $\frac{h^2 \pi^4}{96}$ của @thm:bvp-finite-difference. Cả hai có hệ số góc $2$.
:::

Các bài toán phi tuyến dẫn tới các hệ phi tuyến. Với bài toán Bratu @eq:bvp-bratu, lược đồ là $y_{i-1} - 2 y_i + y_{i+1} + h^2 \lambda e^{y_i} = 0$, và [[newton-method|phương pháp Newton]] cho hệ này giải một hệ ba đường chéo ở mỗi bước. Hàm `Bratu` của gói làm điều này. Với $\lambda = 1$ và $400$ bước, điểm xuất phát $y = 0$ dẫn tới nghiệm phía dưới với $u(\frac12) \approx 0.1405$, và điểm xuất phát $4 \sin \pi t$ dẫn tới nghiệm phía trên với $u(\frac12) \approx 4.09$, như trong bảng của @sec:bvp-nonlinear.

::: check chk:bvp-numerics
1. Phương pháp bắn cho bài toán tuyến tính $y'' = y$ trên $[0, 1]$ với $y(0) = 0$, $y(1) = 1$: tìm $F(m)$, và hệ số góc mà bước cát tuyến đầu tiên cho từ $m_0 = 0$, $m_1 = 1$.
2. Viết hệ @eq:bvp-scheme cho $-y'' = 1$ trên $[0, 1]$ với các giá trị đầu mút bằng không và $h = \frac14$, và giải nó. So sánh với $\frac12 t (1 - t)$.
3. Cận @eq:bvp-fd-error thay đổi thế nào khi $h$ được chia cho $10$?
:::
