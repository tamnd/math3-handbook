---
title: "Nguồn"
source: content/N9-partial-differential-equations/06-wave-equation/08-pwv-sources.md
source_hash: "fb9fcd36"
translator: agent
reviewed_by: ""
---

## Thế trễ

Một chiếc loa tác động lên không khí trong một khoảng thời gian. Đó là một nguồn $f(x, t)$ ở vế phải của phương trình. Theo nguyên lý Duhamel (@def:pht-duhamel), nghiệm là tổng của các sóng không có nguồn, mỗi sóng ứng với một thời điểm $s$. Với một phương trình chứa $u_{tt}$, một cú đẩy có độ mạnh $f(\cdot, s)$ trong một khoảng thời gian ngắn $ds$ làm vận tốc thay đổi một lượng $f(\cdot, s) \, ds$. Vậy sóng bắt đầu tại thời điểm $s$ có giá trị ban đầu $0$ và vận tốc ban đầu $f(\cdot, s)$. Trong $\mathbb{R}^3$, theo công thức Kirchhoff, sóng đó là $(t - s) M_{f(\cdot, s)}(x, t - s)$.

::: theorem thm:pwv-retarded (Sóng có nguồn) {lean="none: Mathlib has no Duhamel principle for the wave equation and no retarded potentials"}
Cho $f$ lớp $C^2$ trên $\mathbb{R}^3 \times [0, \infty)$. Với $x \in \mathbb{R}^3$ và $t \ge 0$, đặt
$$ u(x, t) = \int_0^t (t - s) \, M_{f(\cdot, s)}(x, t - s) \, ds . $$ {#eq:pwv-duhamel}

1. Hàm $u$ thuộc lớp $C^2$ trên $\mathbb{R}^3 \times [0, \infty)$. Hàm này là nghiệm của $u_{tt} - \Delta u = f$ với $u(x, 0) = 0$ và $u_t(x, 0) = 0$.
2. Với $T > 0$, không có nghiệm lớp $C^2$ nào khác trên $\mathbb{R}^3 \times [0, T]$.
3. Ta có
$$ u(x, t) = \frac{1}{4\pi} \int_{B(x, t)} \frac{f\big( y, \, t - |y - x| \big)}{|y - x|} \, dy . $$ {#eq:pwv-retarded}
:::

Tích phân @eq:pwv-retarded là **thế trễ** của $f$. Nó có dạng thế vị của một điện tích với mật độ $f$. Nhưng một điểm $y$ tác động lên $x$ bằng giá trị của $f$ tại thời điểm sớm hơn $t - |y - x|$, lúc tín hiệu rời khỏi $y$.

::: proof
*Bước 1: hàm dưới dấu tích phân.* Đặt
$$ N(x, t, s) = t \, M_{f(\cdot, s)}(x, t) = \frac{t}{4\pi} \int_{S^2} f(x + tz, s) \, d\sigma(z) \qquad (x \in \mathbb{R}^3, \ t \in \mathbb{R}, \ s \ge 0) . $$
Các đạo hàm của $f(x + tz, s)$ đến cấp $2$ liên tục theo $(x, t, s, z)$, và $z$ chạy trên một tập compact. Như trong chứng minh của @prop:pwv-epd, $N$ thuộc lớp $C^2$. Với mỗi $s$ cố định, Bước 1 của chứng minh @thm:pwv-kirchhoff cho
$$ N_{tt} = \Delta N , \qquad N(x, 0, s) = 0 , \qquad N_t(x, 0, s) = f(x, s) . $$ {#eq:pwv-duhamel-start}

*Bước 2: các đạo hàm của $u$.* Ta có $u(x, t) = \int_0^t N(x, t - s, s) \, ds$. Với một hàm $P(x, t, s)$ lớp $C^1$,
$$ \frac{\partial}{\partial t} \int_0^t P(x, t - s, s) \, ds = P(x, 0, t) + \int_0^t P_t(x, t - s, s) \, ds , $$
theo định lý cơ bản và phép lấy đạo hàm dưới dấu tích phân. Với $P = N$ rồi với $P = N_t$, @eq:pwv-duhamel-start cho
$$ u_t = \int_0^t N_t(x, t - s, s) \, ds , \qquad u_{tt} = f(x, t) + \int_0^t N_{tt}(x, t - s, s) \, ds . $$
Các đạo hàm theo $x$ đi vào dưới dấu tích phân, và $\Delta u = \int_0^t \Delta N(x, t - s, s) \, ds$. Vậy $u_{tt} - \Delta u = f$.

*Bước 3: lớp $C^2$ đến tận $t = 0$.* Với $s = t\varsigma$, mỗi tích phân này bằng $t \int_0^1 Q(x, t - t\varsigma, t\varsigma) \, d\varsigma$ với một hàm liên tục $Q$. Vậy nó liên tục theo $(x, t)$ khi $t \ge 0$. Điều tương tự đúng với $u_{x_i x_j}$ và $u_{t x_i}$. Tại $t = 0$, các tích phân cho $u$ và $u_t$ bằng $0$.

*Bước 4: tính duy nhất.* Hiệu của hai nghiệm là nghiệm của phương trình không có nguồn và có dữ kiện $0$. Theo @thm:pwv-kirchhoff, hiệu đó bằng $0$.

*Bước 5: dạng còn lại.* Đặt $\rho = t - s$ và dùng tọa độ cực quanh $x$ (@thm:cvar-polar):
$$ u(x, t) = \int_0^t \frac{\rho}{4\pi\rho^2} \int_{\partial B(x, \rho)} f(y, t - \rho) \, dS(y) \, d\rho = \frac{1}{4\pi} \int_{B(x, t)} \frac{f(y, t - |y - x|)}{|y - x|} \, dy . $$
Hàm dưới dấu tích phân khả tích, vì $\frac{1}{|y - x|}$ khả tích gần $x$ trong $\mathbb{R}^3$.
:::

Khi có dữ kiện ban đầu $g$ và $h$ như trong @thm:pwv-kirchhoff, hãy cộng thêm nghiệm của định lý đó. Với tốc độ $c$, cùng phép đổi thang như trong @eq:pwv-scale biến $f$ thành $\frac{1}{c^2} f$, và
$$ u(x, t) = \frac{1}{4\pi c^2} \int_{B(x, ct)} \frac{f\big( y, \, t - |y - x|/c \big)}{|y - x|} \, dy . $$ {#eq:pwv-retarded-speed}

::: example ex:pwv-switch (Một nguồn được bật lên)
Cho $f(y, t) = \varphi(y)$ với $\varphi \in C^2(\mathbb{R}^3)$ và $\varphi = 0$ bên ngoài $B(0, a)$. Nguồn bắt đầu tại $t = 0$ và sau đó không đổi. Khi $t \ge |x| + a$, hình cầu $B(x, t)$ chứa $B(0, a)$, và
$$ u(x, t) = \int_{\mathbb{R}^3} \frac{\varphi(y)}{4\pi |y - x|} \, dy . $$
Kể từ thời điểm này, $u(x, t)$ đúng bằng nghiệm dừng của $-\Delta u = \varphi$, tức là thế vị Newton của Chương 4. Khi $t \le |x| - a$, giá trị bằng $0$. Vậy trường dừng hình thành phía sau một mặt sóng di chuyển với tốc độ $1$. Trong $\mathbb{R}^2$ không có trường dừng: với $\varphi \ge 0$ không đồng nhất bằng $0$, cái đuôi @eq:pwv-tail làm cho $u(x, t)$ tăng ít nhất như một bội của $\ln t$.
:::

::: example ex:pwv-source-line (Một nguồn trên đường thẳng)
Trong một chiều, sóng bắt đầu tại thời điểm $s$ là $\frac{1}{2c} \int_{x - c(t - s)}^{x + c(t - s)} f(y, s) \, dy$. Vậy với $f$ lớp $C^1$ trên $\mathbb{R} \times [0, \infty)$, nghiệm với dữ kiện bằng không là
$$ u(x, t) = \frac{1}{2c} \int_0^t \int_{x - c(t - s)}^{x + c(t - s)} f(y, s) \, dy \, ds . $$ {#eq:pwv-source-line}
Đây là $\frac{1}{2c}$ nhân với tích phân của $f$ trên tam giác có đỉnh $(x, t)$ và có đáy là miền phụ thuộc. Với một dây chịu trọng lượng của chính nó, $f = -b$ với gia tốc trọng trường $b$. Tam giác có diện tích $ct^2$, và $u = -\frac12 bt^2$. Một dây vô hạn được buông ra sẽ rơi tự do.
:::

::: check chk:pwv-sources
1. Hãy tìm nghiệm trong $\mathbb{R}^3$ với $f = 1$ và dữ kiện bằng không, từ @eq:pwv-duhamel và từ @eq:pwv-retarded.
2. Ánh sáng Mặt Trời cần khoảng $500$ giây để đến Trái Đất. Để tính $u$ tại Trái Đất ở thời điểm $t$, @eq:pwv-retarded-speed dùng giá trị nào của $f$ tại một điểm của Mặt Trời?
3. Trong Bước 2, số hạng $f(x, t)$ trong $u_{tt}$ từ đâu ra? Vì sao không có số hạng như vậy trong $u_t$?
:::
