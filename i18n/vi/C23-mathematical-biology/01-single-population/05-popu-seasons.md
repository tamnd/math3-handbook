---
title: Các mùa
source: content/C23-mathematical-biology/01-single-population/05-popu-seasons.md
source_hash: "65cbaaab"
translator: agent
reviewed_by: ""
---

Thức ăn dồi dào vào mùa hè và khan hiếm vào mùa đông, nên sức chứa thay đổi theo mùa. Lấy luật logistic với một sức chứa dao động giữa 50 và 150 mỗi năm một lần. Quần thể có đi vào một nhịp hằng năm không, và trung bình của nó có còn gần sức chứa trung bình 100 không?

## Nghiệm tuần hoàn

Cho $T > 0$, và cho $r(t)$ và $K(t)$ là các hàm liên tục có chu kỳ $T$. Quần thể tuân theo
$$ x' = r(t) \, x \Big( 1 - \frac{x}{K(t)} \Big) . $$ {#eq:popu-seasonal}
Ta giả sử $K > 0$ và $r \ge 0$, và viết $\bar r = \frac1T \int_0^T r(t) \, dt$ cho tốc độ tăng trưởng trung bình.

::: theorem thm:popu-periodic (Một nhịp hằng năm hút các nghiệm) {lean="none: chứng minh giải một phương trình tuyến tính bằng thừa số tích phân; Mathlib có các công cụ, nhưng chưa có mệnh đề nào về nghiệm tuần hoàn của phương trình này"}
Giả sử $K > 0$, $r \ge 0$ và $\bar r > 0$. Khi đó @eq:popu-seasonal có đúng một nghiệm dương $x^*$ với chu kỳ $T$. Mọi nghiệm với $x(0) > 0$ tồn tại với mọi $t \ge 0$, và $x(t) - x^*(t) \to 0$ khi $t \to \infty$.
:::

Kế hoạch chứng minh có bốn bước.

1. Phép thế $y = 1/x$ làm phương trình trở thành tuyến tính.
2. Phương trình tuyến tính có một nghiệm tường minh, và nghiệm này luôn dương.
3. Một điểm bất động của ánh xạ qua một chu kỳ cho nghiệm tuần hoàn.
4. Hiệu của hai nghiệm của phương trình tuyến tính co lại theo hệ số $e^{-\bar r T}$ qua mỗi chu kỳ.

::: proof
Cho $x$ là một nghiệm với $x(0) = x_0 > 0$, trên khoảng tồn tại lớn nhất của nó. Vì $0$ là một nghiệm, tính duy nhất cho $x > 0$ ở đó. Đặt $y = 1/x$, $a(t) = r(t)/K(t)$ và $R(t) = \int_0^t r(s) \, ds$. Khi đó
$$ y' = -\frac{x'}{x^2} = -\frac{r(t)}{x} + \frac{r(t)}{K(t)} = -r(t) \, y + a(t) . $$ {#eq:popu-seasonal-linear}

Phương trình này tuyến tính, và nghiệm của nó với $y(0) = y_0 = 1/x_0$ là
$$ y(t) = e^{-R(t)} \Big( y_0 + \int_0^t e^{R(s)} a(s) \, ds \Big) , $$
xác định với mọi $t \in \mathbb{R}$. Vì $a \ge 0$, ta có $y(t) \ge e^{-R(t)} y_0 > 0$ với $t \ge 0$. Vậy $1/y$ là một nghiệm dương của @eq:popu-seasonal trên $[0, \infty)$, và theo tính duy nhất nó là $x$. Do đó $x$ tồn tại với mọi $t \ge 0$.

Ánh xạ $P(y_0) = y(T)$ qua một chu kỳ là
$$ P(y_0) = e^{-R(T)} y_0 + c , \qquad c = e^{-R(T)} \int_0^T e^{R(s)} a(s) \, ds . $$
Ở đây $R(T) = \bar r T > 0$, nên $P$ có hệ số góc nhỏ hơn $1$ và có đúng một điểm bất động
$$ y^*_0 = \frac{\int_0^T e^{R(s)} a(s) \, ds}{e^{R(T)} - 1} . $$ {#eq:popu-seasonal-fixed}
Nó dương, vì $a \ge 0$ và $a$ không đồng nhất bằng không, do $\bar r > 0$. Cho $y^*$ là nghiệm với $y^*(0) = y^*_0$. Hàm $t \mapsto y^*(t + T)$ là nghiệm của @eq:popu-seasonal-linear, vì $r$ và $a$ có chu kỳ $T$, và nó bắt đầu tại $y^*(T) = y^*_0$. Theo tính duy nhất nó bằng $y^*$, nên $y^*$ có chu kỳ $T$. Khi đó $x^* = 1/y^*$ là một nghiệm dương với chu kỳ $T$. Ngược lại, mọi nghiệm dương với chu kỳ $T$ bắt đầu tại một điểm bất động của $P$, nên nó là $x^*$.

Hiệu $y - y^*$ là nghiệm của phương trình không có $a$, nên
$$ y(t) - y^*(t) = e^{-R(t)} (y_0 - y^*_0) . $$
Vì $r \ge 0$, ta có $R(t) \ge \bar r T \lfloor t/T \rfloor \to \infty$, và $y - y^* \to 0$. Cho $m > 0$ là giá trị nhỏ nhất của hàm tuần hoàn liên tục $y^*$. Khi $t$ đủ lớn ta có $y(t) \ge m/2$, và khi đó
$$ \lvert x(t) - x^*(t) \rvert = \frac{\lvert y^*(t) - y(t) \rvert}{y(t) \, y^*(t)} \le \frac{2}{m^2} \lvert y(t) - y^*(t) \rvert \to 0 . $$
:::

::: example ex:popu-seasons-hand (Một sức chứa mà nghiệm làm phẳng đi)
Lấy $r = 1$, $T = 1$ và $1/K(t) = (1 + 0.5 \sin 2\pi t)/100$, sao cho $K$ dao động giữa $66.7$ và $200$. Khi đó @eq:popu-seasonal-linear là $y' = -y + (1 + 0.5 \sin 2\pi t)/100$. Thử $y^* = A + B \sin 2\pi t + C \cos 2\pi t$, và so sánh các hệ số:
$$ A = 0.01 , \qquad B = \frac{0.005}{1 + 4\pi^2} , \qquad C = -2\pi B . $$
Dao động của $y^*$ quanh $0.01$ có biên độ $\sqrt{B^2 + C^2} = 0.005/\sqrt{1 + 4\pi^2} = 0.000786$. Vậy $x^* = 1/y^*$ chỉ dao động giữa $92.71$ và $108.53$. Quần thể không theo kịp các thay đổi nhanh của sức chứa, và các dao động của nó đến muộn hơn.
:::

::: pitfall pit:popu-zero-mean (Tốc độ tăng trưởng trung bình bằng không)
Không thể bỏ giả thiết $\bar r > 0$. Lấy $K = 1$ và $r(t) = \cos 2\pi t$, có $\bar r = 0$ và có lúc âm. Với $s = R(t) = \sin(2\pi t)/(2\pi)$, phương trình trở thành $dx/ds = x(1 - x)$, nên
$$ x(t) = \frac{1}{1 + (1/x_0 - 1) \, e^{-R(t)}} . $$
Mọi nghiệm với $0 < x_0 \le 1$ có chu kỳ $1$. Vậy có vô hạn nghiệm tuần hoàn, và không nghiệm nào hút các nghiệm khác. Với $r(t) = \cos 2\pi t - 0.1$, tức là $\bar r < 0$, cùng công thức đó với $R(t) = \sin(2\pi t)/(2\pi) - 0.1 t$ đưa mọi nghiệm với $0 < x_0 < 1$ về $0$. Cũng không thể bỏ giả thiết $r \ge 0$. Với $r(t) = \cos 2\pi t + 0.1$, trung bình là $\bar r = 0.1 > 0$, nhưng $R(3/4) = 0.075 - 1/(2\pi) = -0.0842$. Một nghiệm với $x_0 > 1$ bùng nổ khi mẫu số chạm $0$, tức là khi $e^{R(t)} = 1 - 1/x_0$. Mọi điểm xuất phát $x_0 > 1/(1 - e^{-0.0842}) = 12.4$ bùng nổ trước thời điểm $3/4$.
:::

## Trung bình của nhịp

Một sức chứa thay đổi có lợi hay có hại cho quần thể xét theo trung bình? Với tốc độ tăng trưởng không đổi, ta có câu trả lời chính xác.

::: proposition prop:popu-variable-capacity (Sức chứa thay đổi làm giảm trung bình) {lean="none: chứng minh dùng bất đẳng thức Cauchy-Schwarz cho tích phân, có trong Mathlib, nhưng nghiệm tuần hoàn thì chưa có trong Mathlib"}
Cho $r > 0$ là hằng số, và cho $x^*$ là nghiệm tuần hoàn của @thm:popu-periodic. Viết $\langle f \rangle = \frac1T \int_0^T f(t) \, dt$ cho trung bình trên một chu kỳ. Khi đó
$$ \frac{1}{\langle 1/K \rangle} \le \langle x^* \rangle \le \langle K \rangle , $$
và đẳng thức xảy ra ở một trong hai phía chỉ khi $K$ là hằng số.
:::

::: proof
Ba đẳng thức về trung bình suy ra từ một sự kiện: đạo hàm của một hàm tuần hoàn có trung bình $0$. Từ $y^* = 1/x^*$ và @eq:popu-seasonal-linear, $0 = \langle (y^*)' \rangle = -r \langle y^* \rangle + r \langle 1/K \rangle$, nên $\langle 1/x^* \rangle = \langle 1/K \rangle$. Từ @eq:popu-seasonal, $0 = \langle (x^*)' \rangle = r \langle x^* \rangle - r \langle (x^*)^2/K \rangle$, nên $\langle x^* \rangle = \langle (x^*)^2/K \rangle$. Từ $(\ln x^*)' = r(1 - x^*/K)$ ta được $\langle x^*/K \rangle = 1$.

Với cận trên, bất đẳng thức Cauchy-Schwarz cho tích phân cho ta
$$ \langle x^* \rangle = \Big\langle \frac{x^*}{\sqrt K} \sqrt K \Big\rangle \le \Big\langle \frac{(x^*)^2}{K} \Big\rangle^{1/2} \langle K \rangle^{1/2} = \langle x^* \rangle^{1/2} \langle K \rangle^{1/2} , $$
nên $\langle x^* \rangle \le \langle K \rangle$. Đẳng thức chỉ xảy ra nếu $x^*/\sqrt K$ là một bội hằng số của $\sqrt K$, tức là $x^* = cK$. Khi đó $\langle x^*/K \rangle = 1$ cho $c = 1$, nên $x^* = K$ và $(x^*)' = r x^* (1 - 1) = 0$. Vậy $K$ là hằng số.

Với cận dưới, bất đẳng thức Cauchy-Schwarz cho $\sqrt{x^*}$ và $1/\sqrt{x^*}$ cho $1 \le \langle x^* \rangle \langle 1/x^* \rangle = \langle x^* \rangle \langle 1/K \rangle$. Đẳng thức chỉ xảy ra nếu $x^*$ là hằng số. Khi đó $0 = (x^*)' = r x^*(1 - x^*/K)$ cho $K = x^*$, nên $K$ là hằng số.
:::

::: example ex:popu-seasons (Sức chứa bằng 100 cộng trừ 50)
Lấy $r = 1$, $T = 1$ và $K(t) = 100(1 + 0.5 \sin 2\pi t)$. Hàm `Periodic` trong phần ví dụ tính ánh xạ $P$ qua một chu kỳ bằng phương pháp Runge-Kutta, và điểm bất động @eq:popu-seasonal-fixed của nó cho $x^*(0) = 80.16$. Nhịp đạt giá trị lớn nhất $94.40$ gần $t = 0.518$ và giá trị nhỏ nhất $79.59$ gần $t = 0.933$, trong khi $K$ cao nhất tại $t = 0.25$ và thấp nhất tại $t = 0.75$. Trung bình là $\langle x^* \rangle = 86.92$. Nó nằm giữa trung bình điều hòa $100\sqrt{0.75} = 86.60$ và trung bình cộng $100$ của $K$, như @prop:popu-variable-capacity nói, và gần với số nhỏ hơn.

Ánh xạ qua một chu kỳ co các khoảng cách của $y$ theo hệ số $e^{-1}$. Từ $x(0) = 50$, các giá trị ở cuối sáu năm đầu là $65.60$, $74.11$, $77.82$, $79.29$, $79.84$ và $80.04$, tiến gần tới $80.16$.
:::

::: check chk:popu-seasons
1. Với $r > 0$ và $K$ là hằng số, nghiệm tuần hoàn của @thm:popu-periodic là gì?
2. Trong @ex:popu-seasons-hand, hãy tìm trung bình của $1/x^*$ trong một năm mà không tính $x^*$.
3. Một quần thể có $r = 2$ và sức chứa $K(t) = 100 + 40 \sin 2\pi t$. Trung bình của $1/(1 + 0.4 \sin 2\pi t)$ trong một năm là $1/\sqrt{0.84}$. Theo @prop:popu-variable-capacity, trung bình của nhịp nằm giữa những cận nào?
:::
