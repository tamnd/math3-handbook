---
title: "Lược đồ ngược gió"
source: content/N9-partial-differential-equations/02-transport-characteristics/08-pfo-upwind.md
source_hash: "112e1b0f"
translator: agent
reviewed_by: ""
---

@alg:pfo-characteristics đi theo các đường cong. Phần lớn các phương trình của cuốn sách này không có những đường cong như vậy, và với chúng người ta tính toán trên một lưới. Phương trình vận chuyển là nơi tốt nhất để học một phương pháp lưới hoạt động ra sao và có thể thất bại thế nào, vì ta biết nghiệm chính xác.

Cho $n = 1$, và cho vận tốc $b > 0$ là hằng. Lấy một bước $h > 0$ theo không gian và một bước $\tau > 0$ theo thời gian. Cho $U_j^k$ là giá trị tính được tại điểm $x = jh$ vào thời điểm $t_k = k\tau$, với $U_j^0 = g(jh)$. Gió thổi từ bên trái. Vậy giá trị mới tại $jh$ nên dùng các giá trị cũ tại $jh$ và tại điểm kề trái của nó $(j - 1)h$, tức là điểm ở phía gió thổi tới. Thay $u_t$ và $u_x$ bằng các tỉ sai phân:
$$ \frac{U_j^{k+1} - U_j^k}{\tau} + b \, \frac{U_j^k - U_{j-1}^k}{h} = 0 . $$

::: definition def:pfo-upwind (Lược đồ ngược gió)
Số $\lambda = \frac{b\tau}{h}$ là **số Courant**. **Lược đồ ngược gió** cho $u_t + bu_x = 0$ với $b > 0$ là
$$ U_j^{k+1} = (1 - \lambda) U_j^k + \lambda U_{j-1}^k , \qquad U_j^0 = g(jh) \qquad (j \in \mathbb{Z}, \; k \ge 0) . $$ {#eq:pfo-upwind}
:::

::: lean def:pfo-upwind
:::

Số Courant là quãng đường gió đi được trong một bước thời gian, đo bằng số ô có độ dài $h$. Với $0 \le \lambda \le 1$, giá trị mới là trung bình của hai giá trị cũ, với các trọng số $1 - \lambda$ và $\lambda$. Có một lý do hình học cho điều này. Nghiệm chính xác lấy giá trị tại $jh$ từ điểm $jh - b\tau = (j - \lambda)h$ ở thời điểm cũ. Với $0 \le \lambda \le 1$, điểm này nằm giữa hai điểm lưới, và lược đồ đọc giá trị ở đó bằng nội suy tuyến tính.

::: theorem thm:pfo-upwind (Sự hội tụ của lược đồ ngược gió) {lean="none: thư viện này chỉ có các cận của các giá trị tính được, chưa có cận của sai số"}
Cho $b > 0$, $h > 0$ và $\tau > 0$ với $0 < \lambda \le 1$, trong đó $\lambda = \frac{b\tau}{h}$. Cho $g$ là một hàm bị chặn trên $\mathbb{R}$.

1. Mọi giá trị tính được đều thỏa mãn $\inf g \le U_j^k \le \sup g$.
2. Cho $g \in C^2(\mathbb{R})$ với $|g''| \le M$ trên $\mathbb{R}$, và cho $u(x, t) = g(x - bt)$. Khi đó với mọi $j \in \mathbb{Z}$ và $k \ge 0$
$$ \big| U_j^k - u(jh, t_k) \big| \le \tfrac12 (1 - \lambda) \, b \, t_k M h . $$ {#eq:pfo-upwind-error}
Vậy tại các thời điểm $t_k \le t_{\max}$, sai số không vượt quá $C(\tau + h)$ với $C = \frac12 b M t_{\max}$. Với $\lambda = 1$, lược đồ là chính xác.
:::

::: proof
Kế hoạch: ta chứng minh các cận bằng quy nạp, rồi tìm sai số mà một bước gây ra trên nghiệm chính xác, rồi cộng các sai số này lại.

Bước 1, nguyên lý cực đại. Nếu $m \le U_j^k \le m'$ với mọi $j$ thì trung bình $U_j^{k+1}$ của hai giá trị như vậy nằm trong $[m, m']$. Quy nạp theo $k$ với $m = \inf g$ và $m' = \sup g$ cho phần 1. Tương tự, nếu các số $E_j^k$ thỏa mãn $E_j^{k+1} = (1 - \lambda)E_j^k + \lambda E_{j-1}^k + r_j^k$ với $|r_j^k| \le r$ thì
$$ \sup_j |E_j^{k+1}| \le \sup_j |E_j^k| + r . $$ {#eq:pfo-stability}

Bước 2, sai số của một bước. Đặt $u_j^k = u(jh, t_k)$ và $y = jh - bt_k$. Khi đó $u_j^k = g(y)$, $u_{j-1}^k = g(y - h)$ và $u_j^{k+1} = g(y - \lambda h)$. Áp dụng công thức Taylor tại điểm $z = y - \lambda h$, với $y - z = \lambda h$ và $(y - h) - z = -(1 - \lambda)h$:
$$ \begin{aligned} g(y) &= g(z) + \lambda h g'(z) + \tfrac12 \lambda^2 h^2 g''(z_1) , \\ g(y - h) &= g(z) - (1 - \lambda) h g'(z) + \tfrac12 (1 - \lambda)^2 h^2 g''(z_2) . \end{aligned} $$
Nhân hai đẳng thức với $1 - \lambda$ và $\lambda$ rồi cộng lại. Các số hạng chứa $g'(z)$ triệt tiêu, và
$$ \big| (1 - \lambda) u_j^k + \lambda u_{j-1}^k - u_j^{k+1} \big| \le \tfrac12 \lambda (1 - \lambda) \big( \lambda + (1 - \lambda) \big) h^2 M = \tfrac12 \lambda (1 - \lambda) h^2 M . $$

Bước 3, phép cộng. Sai số $E_j^k = U_j^k - u_j^k$ thỏa mãn hệ thức truy hồi của Bước 1 với $r = \frac12 \lambda(1 - \lambda)h^2 M$, và $E_j^0 = 0$. Theo @eq:pfo-stability, $\sup_j |E_j^k| \le kr$. Vì $k\lambda h = kb\tau = bt_k$, đây chính là @eq:pfo-upwind-error. Vì $1 - \lambda \le 1$ và $h \le \tau + h$, cận với hằng số $C$ suy ra từ đó.
:::

Chứng minh có hai phần, và hai phần này trở lại trong mọi chứng minh hội tụ của một phương pháp lưới. Lược đồ gần như đúng với nghiệm chính xác (Bước 2), và nó không làm sai số lớn lên (Bước 1). Phần thứ hai là tính ổn định của lược đồ, và đó là chỗ đã dùng $\lambda \le 1$.

Tính ổn định không còn khi $\lambda > 1$. Lấy $U_j^0 = (-1)^j \varepsilon$. Khi đó $U_{j-1}^0 = -U_j^0$, và mỗi bước nhân với $1 - 2\lambda < -1$. Một sai số cỡ $\varepsilon$ tăng như $(2\lambda - 1)^k \varepsilon$. Với $\lambda = 1.5$ và $50$ bước, thừa số là $2^{50} \approx 10^{15}$, nên sai số làm tròn phá hỏng kết quả.

## Lược đồ trung tâm

Sao không dùng cả hai điểm kề? Tỉ sai phân trung tâm $\frac{U_{j+1} - U_{j-1}}{2h}$ xấp xỉ $u_x$ tốt hơn tỉ sai phân một phía, và nó dẫn tới
$$ U_j^{k+1} = U_j^k - \frac{\lambda}{2} \big( U_{j+1}^k - U_{j-1}^k \big) . $$ {#eq:pfo-centered}

::: proposition prop:pfo-centered (Lược đồ trung tâm tăng không bị chặn)
Cho $\lambda > 0$ và $\theta \in \mathbb{R}$. Nếu $U_j^0 = e^{ij\theta}$ thì @eq:pfo-centered cho $U_j^k = (1 - i\lambda \sin \theta)^k e^{ij\theta}$, và
$$ |U_j^k| = \big( 1 + \lambda^2 \sin^2 \theta \big)^{k/2} . $$
Với dữ kiện bị chặn $U_j^0 = \cos \frac{j\pi}{2}$, các giá trị thỏa mãn $\sup_j |U_j^k| \ge \frac{1}{\sqrt2} (1 + \lambda^2)^{k/2}$.
:::

::: proof
Với $U_j = e^{ij\theta}$, ta có $U_{j+1} - U_{j-1} = (e^{i\theta} - e^{-i\theta}) U_j = 2i \sin \theta \, U_j$. Vậy một bước nhân với $1 - i\lambda \sin \theta$, số có môđun $(1 + \lambda^2 \sin^2 \theta)^{1/2}$. Lược đồ tuyến tính với hệ số thực, nên với phần thực và $\theta = \frac\pi2$ ta được $U_j^k = \operatorname{Re} \big( (1 - i\lambda)^k i^j \big)$. Với $j = 0$ và $j = 1$, đây là phần thực và phần ảo của $(1 - i\lambda)^k$, sai khác dấu. Số lớn hơn trong hai số này ít nhất bằng $\frac{1}{\sqrt2} |1 - i\lambda|^k$.
:::

::: lean prop:pfo-centered
:::

Vậy không có số Courant cố định nào giúp được: mọi sóng với $\sin \theta \ne 0$ đều tăng, và với một thời điểm cố định, số bước $k = \frac{t}{\tau}$ tiến ra vô cùng khi $h \to 0$. Một xấp xỉ tốt hơn của đạo hàm đã cho một lược đồ vô dụng. @fig:pfo-upwind cho thấy cả hai lược đồ trên một hàm bậc thang.

::: figure fig:pfo-upwind {fig=n9-pfo-upwind width=0.95}
Một bậc thang di chuyển sang phải, với số Courant $0.8$, sau $10$ bước thời gian. Đường liền là nghiệm chính xác. (a) Lược đồ ngược gió nằm giữa $0$ và $1$ và làm nhòe bậc thang qua vài ô. (b) Lược đồ trung tâm đạt tới các giá trị $3.16$ và $-1.18$.
:::

::: algorithm alg:pfo-upwind (Lược đồ ngược gió trên một lưới hữu hạn)
1. đầu vào: một danh sách $U_0, \dots, U_m$ các giá trị ban đầu, trong đó $U_0$ là giá trị hằng chảy vào từ bên trái, số Courant $\lambda \in [0, 1]$ và một số bước $K$
2. lặp $K$ lần: với $j = m, m - 1, \dots, 1$ đặt $U_j = (1 - \lambda) U_j + \lambda U_{j-1}$
3. trả về $U_0, \dots, U_m$
:::

Vòng lặp chạy từ phải sang trái. Khi đó $U_{j-1}$ vẫn là giá trị cũ lúc tính $U_j$, và một danh sách là đủ.

```go file=examples/N9/transport/transport.go region=upwind
for k := 0; k < steps; k++ {
    for j := len(v) - 1; j > 0; j-- {
        v[j] = (1-lambda)*v[j] + lambda*v[j-1]
    }
}
return v
```

Với cái bướu $g(x) = e^{-4x^2}$, ta có $M = 8$. Với $b = 1$, $\lambda = 0.8$ và $t = 1$, các sai số lớn nhất ứng với $h = \frac{1}{20}, \frac{1}{40}, \frac{1}{80}$ là $0.0377$, $0.0194$ và $0.0099$. Các cận @eq:pfo-upwind-error là $0.04$, $0.02$ và $0.01$. Sai số giảm một nửa cùng với $h$: lược đồ có cấp $1$.

## Số Courant và phần dữ kiện mà một giá trị nhìn thấy

Có một lý do cho điều kiện $\lambda \le 1$ không phụ thuộc vào công thức của lược đồ. Giá trị tính được $U_j^k$ chỉ dùng các dữ kiện $g(ih)$ với $j - k \le i \le j$. Giá trị chính xác là $g(jh - bt_k)$, và $jh - bt_k = (j - k\lambda)h$. Với $\lambda > 1$, điểm này nằm bên trái mọi dữ kiện mà lược đồ đã dùng. Ta có thể thay đổi $g$ gần điểm đó: nghiệm chính xác thay đổi, còn giá trị tính được thì không. Vậy khi $\lambda > 1$, không lược đồ nào với các điểm kề này có thể hội tụ với mọi dữ kiện trơn. Đây là điều kiện Courant, Friedrichs và Lewy [@courant1928]. Điều kiện này cần nhưng không đủ, vì lược đồ trung tâm thỏa mãn nó khi $\lambda \le 1$ mà vẫn thất bại (@exr:pfo-courant1928).

Với $b < 0$, gió đến từ bên phải, và lược đồ ngược gió dùng $U_{j+1}^k$ thay cho $U_{j-1}^k$. Với một vận tốc $b(x)$ đổi dấu, người ta chọn phía tại mỗi điểm lưới.

::: check chk:pfo-upwind
1. Cho $b = 2$ và $h = 0.1$. @thm:pfo-upwind cho phép những bước thời gian nào?
2. Thực hiện hai bước ngược gió với $\lambda = \frac12$ trên dữ kiện bậc thang $U_j^0 = 1$ khi $j \le 0$ và $U_j^0 = 0$ khi $j > 0$.
3. Vì sao lược đồ ngược gió với $\lambda = 1$ là chính xác, và vì sao điều này ít có ích cho một vận tốc $b(x)$ biến thiên?
:::
