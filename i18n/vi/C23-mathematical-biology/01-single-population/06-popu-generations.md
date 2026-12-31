---
title: Các thế hệ tách rời
source: content/C23-mathematical-biology/01-single-population/06-popu-generations.md
source_hash: "09e979b0"
translator: agent
reviewed_by: ""
---

Nhiều loài côn trùng và cá sinh sản mỗi năm một lần, và con trưởng thành chết trước khi con non lớn lên. Khi đó cách ghi chép tự nhiên là một dãy: $x_n$ là cỡ của thế hệ $n$, và $x_{n+1} = F(x_n)$ với một ánh xạ $F$. Một tốc độ tăng trưởng bình quân đầu cá thể giảm dần có còn cho một cỡ ổn định, như ở @thm:popu-carrying-capacity, không?

## Hai ánh xạ

::: definition def:popu-maps (Các ánh xạ Beverton-Holt và Ricker) {lean="none: định nghĩa của hai ánh xạ, không có mệnh đề nào để kiểm tra"}
Cho $R > 0$, $M > 0$ và $r > 0$. **Ánh xạ Beverton-Holt** là
$$ B(x) = \frac{R x}{1 + x/M} , $$ {#eq:popu-beverton-holt}
và **ánh xạ Ricker** là
$$ f(x) = x \, e^{r(1 - x)} . $$ {#eq:popu-ricker}
:::

Trong cả hai ánh xạ, số con non trên mỗi con trưởng thành giảm khi số con trưởng thành tăng. Trong ánh xạ Beverton-Holt, số này giảm về $0$ một cách chậm chạp, như $RM/x$, nên thế hệ lớn hơn luôn có nhiều con non hơn. Trong ánh xạ Ricker, số này giảm về $0$ theo hàm mũ, nên một thế hệ lớn có ít con non. Ricker nghiên cứu quan hệ giữa một đàn cá và số con non mà nó sinh ra [@ricker1954]. Ánh xạ Ricker có sức chứa được đưa về $1$ bằng cách đổi thang đo; ánh xạ $x e^{r(1 - x/K)}$ trở thành @eq:popu-ricker với biến $x/K$.

::: proposition prop:popu-beverton-holt (Ánh xạ Beverton-Holt có dáng điệu đơn giản) {lean="none: chứng minh là một hệ thức truy hồi tuyến tính cho 1/x; Mathlib có các cấp số nhân, nhưng chưa có ánh xạ này"}
Cho $x_0 > 0$ và $x_{n+1} = B(x_n)$. Nếu $R > 1$ thì $x_n$ tiến đơn điệu tới $M(R - 1)$. Nếu $R \le 1$ thì $x_n \to 0$.
:::

::: proof
Mọi $x_n$ đều dương. Đặt $u_n = 1/x_n$. Khi đó
$$ u_{n+1} = \frac{1 + x_n/M}{R x_n} = \frac{u_n}{R} + \frac{1}{RM} . $$
Nếu $R > 1$, hệ thức truy hồi afin này có điểm bất động $u^* = 1/(M(R - 1))$, và $u_n - u^* = R^{-n} (u_0 - u^*)$. Vậy $u_n$ tiến đơn điệu tới $u^*$, và $x_n$ tiến đơn điệu tới $1/u^* = M(R - 1)$. Nếu $R = 1$ thì $u_n = u_0 + n/M \to \infty$. Nếu $R < 1$ thì $u_{n+1} \ge u_n/R$, nên $u_n \ge R^{-n} u_0 \to \infty$. Trong cả hai trường hợp, $x_n \to 0$.
:::

::: example ex:popu-beverton-holt (Bốn năm của một quần thể Beverton-Holt)
Lấy $R = 2$, $M = 100$ và $x_0 = 10$. Khi đó $x_1 = 20/1.1 = 18.18$, $x_2 = 30.77$, $x_3 = 47.06$ và $x_4 = 64.00$. Giới hạn là $M(R - 1) = 100$, và khoảng cách từ $1/x_n$ đến $1/100$ giảm một nửa mỗi năm.
:::

## Ánh xạ Ricker cho đến r = 2

Điểm bất động $1$ của ánh xạ Ricker có $f'(1) = 1 - r$. Với $0 < r < 2$ số này nằm trong $(-1, 1)$, nên $1$ là một [[attracting-fixed-point|điểm bất động hút]]. Đó là một sự kiện địa phương. Định lý dưới đây nói rằng mọi quỹ đạo dương tiến tới $1$. Điều đó đúng cả ở giá trị biên $r = 2$, nơi $f'(1) = -1$ và phép thử địa phương không cho biết gì. Chứng minh kẹp quỹ đạo giữa các đường thẳng $y = x$ và $y = 2 - x$ (@fig:popu-ricker).

::: lemma lem:popu-ricker-wedge (Hình nêm) {lean="none: Mathlib có chuỗi dùng trong chứng minh dưới tên Real.hasSum_log_sub_log_of_abs_lt_one, nhưng chưa có bổ đề; trường hợp r = 2 với x < 1 của nó là bài tập Lean @exr:popu-lean"}
Cho $0 < r \le 2$. Khi đó $x < f(x) < 2 - x$ với $0 < x < 1$, và $2 - x < f(x) < x$ với $1 < x < 2$.
:::

::: proof
Với $x \ne 1$, $f(x) > x$ khi và chỉ khi $x < 1$, vì $e^{r(1 - x)} > 1$ trong đúng trường hợp đó. Với bất đẳng thức còn lại, đặt $y = \lvert 1 - x \rvert \in (0, 1)$. Chuỗi lũy thừa của lôgarit cho
$$ \ln \frac{1 + y}{1 - y} = 2 \Big( y + \frac{y^3}{3} + \frac{y^5}{5} + \cdots \Big) > 2y \ge r y . $$ {#eq:popu-artanh}
Nếu $x = 1 - y < 1$, thì $f(x) < 2 - x$ có nghĩa là $(1 - y) e^{ry} < 1 + y$, tức là $ry < \ln((1 + y)/(1 - y))$, và đó là @eq:popu-artanh. Nếu $x = 1 + y > 1$, thì $f(x) > 2 - x$ có nghĩa là $(1 + y) e^{-ry} > 1 - y$, tức là lại có $ry < \ln((1 + y)/(1 - y))$.
:::

::: theorem thm:popu-ricker (Tính ổn định toàn cục của ánh xạ Ricker) {lean="none: Mathlib có các công cụ cho bổ đề và cho giới hạn của dãy, nhưng chưa có định lý này"}
Cho $0 < r \le 2$. Với mọi $x_0 > 0$, quỹ đạo $x_{n+1} = f(x_n)$ của ánh xạ Ricker tiến tới $1$.
:::

::: proof
Mọi $x_n$ đều dương. Trước hết, có một $x_N$ nằm trong $(0, 2)$. Giả sử ngược lại rằng $x_n \ge 2$ với mọi $n$. Vì $f(x) < x$ với $x > 1$, quỹ đạo giảm tới một giới hạn $L \ge 2$. Theo tính liên tục $f(L) = L$, nhưng điểm bất động dương duy nhất của $f$ là $1$. Đó là điều vô lý.

Đặt $V(x) = \lvert x - 1 \rvert$. Theo @lem:popu-ricker-wedge, $f$ ánh xạ $(0, 2)$ vào $(0, 2)$, và $V(f(x)) < V(x)$ với $x \in (0, 2)$, $x \ne 1$. Nếu có một $x_n = 1$, quỹ đạo ở lại $1$. Trong trường hợp còn lại, các số $V(x_n)$ với $n \ge N$ giảm, nên chúng có một giới hạn $v \ge 0$. Với $d = V(x_N) < 1$, mọi $x_n$ với $n \ge N$ nằm trong khoảng compact $[1 - d, 1 + d] \subset (0, 2)$. Lấy một dãy con $x_{n_k} \to p$ trong khoảng này. Khi đó $V(p) = v$, và $x_{n_k + 1} = f(x_{n_k}) \to f(p)$ theo tính liên tục, nên $V(f(p)) = v$ nữa. Nếu $p \ne 1$ thì $V(f(p)) < V(p)$, vô lý. Vậy $p = 1$, $v = 0$, và $x_n \to 1$.
:::

Hàm $V$ trong chứng minh này là một [[lyapunov-function|hàm Lyapunov]] rời rạc: nó giảm dọc theo mọi quỹ đạo trong $(0, 2)$, và lập luận compact biến sự giảm của $V$ thành sự hội tụ. Cùng lập luận đó chứng minh @prop:popu-beverton-holt với $V(x) = \lvert 1/x - 1/(M(R-1)) \rvert$.

::: figure fig:popu-ricker {fig=c23-popu-ricker width=0.6}
Ánh xạ Ricker với $r = 1.5$ và $r = 2$, cùng với đường chéo $y = x$ và đường thẳng $y = 2 - x$ (nét đứt). Cả hai đồ thị nằm trong hình nêm giữa hai đường thẳng, như @lem:popu-ricker-wedge khẳng định; đồ thị với $r = 2$ chạm đường nét đứt tại $(1, 1)$. Biểu đồ mạng nhện đi theo quỹ đạo của $0.2$ với $r = 1.5$.
:::

::: example ex:popu-ricker (Ba tốc độ tăng trưởng)
Với $r = 1.5$, quỹ đạo của $0.2$ là $0.664$, $1.099$, $0.947$, $1.025$, $0.987$, v.v., với $x_{10} = 1.0004$. Sau mỗi bước, sai số được nhân với khoảng $\lvert f'(1) \rvert = 0.5$.

Với $r = 2$, quỹ đạo của $0.5$ bắt đầu bằng $1.359$, $0.663$, $1.301$, $0.713$, và $x_{10} = 0.7825$. Quỹ đạo vẫn tiến tới $1$, như định lý khẳng định, nhưng chậm: $\lvert x_{100} - 1 \rvert = 0.083$ và $\lvert x_{1000} - 1 \rvert = 0.027$. Với nhân tử $-1$, sai số giảm như một lũy thừa của $n$, chứ không giảm theo cấp số nhân.

Với $r = 2.3$, điểm bất động đẩy, vì $f'(1) = -1.3$. Một chu trình có chu kỳ $2$, gọi là $\{p, q\}$, có $q = p e^{r(1-p)}$ và $p = q e^{r(1-q)}$. Nhân hai đẳng thức với nhau cho $e^{r(2 - p - q)} = 1$, nên $p + q = 2$. Với $p = 1 - y$, điều kiện trở thành $\ln((1 + y)/(1 - y)) = ry$, có nghiệm $y = 0.5922$. Vậy chu trình là $\{0.4078, 1.5922\}$, với nhân tử $f'(p) f'(q) = -0.165$, và nó hút.
:::

Chu trình tại $r = 2.3$ sinh ra tại $r = 2$ bởi một [[flip-bifurcation|rẽ nhánh nhân đôi chu kỳ]]. Đặt $x = 1 + \xi$ và $r = 2 + \mu$. Tại $\mu = 0$,
$$ (1 + \xi) e^{-2\xi} - 1 = -\xi + 0 \cdot \xi^2 + \frac23 \xi^3 + O(\xi^4) , $$
nên trong @eq:bif-flip-coefficient ta có $f_{xx} = 0$, $f_{xxx} = 4$ và $c = 2/3 > 0$. Nhân tử $\lambda(\mu) = -1 - \mu$ có $\lambda'(0) = -1$. Theo @thm:bif-flip, với $\mu > 0$ nhỏ có đúng một chu trình chu kỳ $2$ gần $1$, với $\xi^2 \approx 3\mu/2$ và nhân tử $1 - 4\mu(1 + o(1))$, và nó hút. Tại $\mu = 0.3$, các dự đoán này cho $\lvert \xi \rvert \approx 0.67$ và nhân tử $-0.2$, so với các giá trị đúng $0.592$ và $-0.165$.

::: pitfall pit:popu-ricker-local (Phép thử địa phương ở biên)
Tại $r = 2$, nhân tử ở $1$ là $-1$, và phép thử bằng $\lvert f'(1) \rvert < 1$ không áp dụng được. Ta có thể kết luận rằng điểm bất động không ổn định, hoặc rằng không thể nói gì. Cả hai đều sai: @thm:popu-ricker bao gồm $r = 2$. Ngược lại, với $r$ lớn hơn $2$ một chút, nhân tử gần $-1$, nhưng điểm bất động đẩy, và các quỹ đạo gần nó đi ra phía chu trình chu kỳ $2$.
:::

::: check chk:popu-generations
1. Tìm giới hạn của ánh xạ Beverton-Holt với $R = 3$ và $M = 50$, và cho biết quỹ đạo của $x_0 = 200$ tăng hay giảm.
2. Tính $f(0.5)$ và $f(1.5)$ cho ánh xạ Ricker với $r = 2$, và kiểm tra rằng cả hai nằm trong hình nêm của @lem:popu-ricker-wedge.
3. Với những $r$ nào thì điểm bất động $1$ của ánh xạ Ricker hút theo phép thử $\lvert f'(1) \rvert < 1$?
:::
