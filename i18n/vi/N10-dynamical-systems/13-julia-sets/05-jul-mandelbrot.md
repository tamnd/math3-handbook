---
title: Tập Mandelbrot
source: content/N10-dynamical-systems/13-julia-sets/05-jul-mandelbrot.md
source_hash: "8f19ef55"
translator: agent
reviewed_by: ""
---

@rem:jul-one-cycle nói rằng quỹ đạo của $0$ chi phối $f_c$. Các tham số được chia theo số phận của quỹ đạo duy nhất đó.

::: definition def:jul-mandelbrot (Tập Mandelbrot)
**Tập Mandelbrot** là tập $M$ các tham số $c$ sao cho quỹ đạo $0, c, c^2 + c, \ldots$ của $0$ dưới $f_c$ bị chặn, tức là $M = \{ c : 0 \in K_c \}$.
:::

$M$ nằm trong mặt phẳng tham số, còn mỗi $K_c$ nằm trong mặt phẳng của biến $z$. Phép thử thoát của @sec:jul-quadratic chuyển sang được với một bán kính không phụ thuộc vào $c$.

::: theorem thm:jul-mandelbrot-disc (M nằm trong một đĩa)
1. Nếu $|c| > 2$ thì $c \notin M$.
2. $c \in M$ khi và chỉ khi $|f_c^n(0)| \le 2$ với mọi $n \ge 1$.
3. $M$ là compact.
:::

::: proof
1. Cho $|c| > 2$, nên bán kính thoát là $R = |c|$. Khi đó $|f_c^2(0)| = |c^2 + c| \ge |c|(|c| - 1) > |c| = R$, và theo @thm:jul-escape, quỹ đạo của $0$ không bị chặn.
2. Nếu $|c| \le 2$ thì $R = 2$, và đây là phần 2 của @thm:jul-escape với $z = 0$. Nếu $|c| > 2$ thì $c \notin M$ theo phần 1, và $|f_c(0)| = |c| > 2$, nên cả hai vế đều sai.
3. Với mỗi $n$, ánh xạ $c \mapsto f_c^n(0)$ là một đa thức theo $c$, nên $\{ c : |f_c^n(0)| \le 2 \}$ là tập đóng. Theo phần 2, $M$ là giao của các tập này, một tập đóng và nằm trong $D_2$, do đó compact.
:::

Có một cách thứ hai để đọc định nghĩa. Vì $f(0) = c$ và $K_c$ bất biến hoàn toàn (@thm:jul-invariant), $0 \in K_c$ khi và chỉ khi $c \in K_c$. Vậy $M$ là tập các $c$ nằm trong chính tập Julia đặc của mình. Với $c = 1$, quỹ đạo của $c$ là $1, 2, 5, 26, \ldots$, quỹ đạo này thoát, còn với $c = -2$ quỹ đạo là $-2, 2, 2, \ldots$, quỹ đạo này vẫn bị chặn. Vậy $1 \notin M$ và $-2 \in M$. Thuật toán thời gian thoát với $z = 0$, bán kính $2$ và biến $c$ vẽ ra $M$. @fig:jul-mandelbrot cho thấy kết quả. Phần lớn nhất của nó có hình trái tim với một điểm lùi tại $1/4$, và một đĩa gắn vào bên trái của nó.

::: figure fig:jul-mandelbrot {fig=n10-jul-mandelbrot panels=1 width=1.0}
Tập Mandelbrot, phần bên trong của $|f_c^{60}(0)| = 2$. Các đường màu nhấn bao đường tim chính và đĩa $|c + 1| < 1/4$. Được đánh dấu: điểm lùi $1/4$, điểm $-3/4$ nơi chúng tiếp xúc, đầu mút $-2$, máy bay $-1.7549$ và con thỏ $-0.1226 + 0.7449 i$.
:::

::: definition def:jul-main-cardioid (Đường tim chính)
**Đường tim chính** là tập các $c = \lambda/2 - \lambda^2/4$ với $|\lambda| < 1$.
:::

::: proposition prop:jul-cardioid (Điểm bất động hút)
$f_c$ có một điểm bất động hút khi và chỉ khi $c$ nằm trong đường tim chính. Biên của nó là đường cong $c = e^{it}/2 - e^{2it}/4$, có một điểm lùi tại $c = 1/4$ và đi qua $-3/4$ tại $t = \pi$.
:::

::: proof
Một điểm bất động $z$ có nhân tử $\lambda = 2z$. Vì $z^2 - z + c = 0$, ta được $c = z - z^2 = \lambda/2 - \lambda^2/4$. Ngược lại, với mọi $\lambda$, điểm $z = \lambda/2$ là một điểm bất động của $f_c$ với $c = \lambda/2 - \lambda^2/4$, và nhân tử của nó là $\lambda$. Vậy $f_c$ có một điểm bất động với nhân tử $\lambda$ khi và chỉ khi $c = \lambda/2 - \lambda^2/4$, và điều này chứng minh khẳng định thứ nhất. Tại $t = 0$, đường cong đi qua $1/4$ với đạo hàm bằng không, và tại $t = \pi$ nó cho $-1/2 - 1/4$.
:::

Với $c$ trong đường tim, @rem:jul-one-cycle nói rằng quỹ đạo của $0$ tiến tới điểm bất động hút. Vậy đường tim chính nằm trong $M$. Điều này dựa vào định lý của Fatou, định lý chỉ được chứng minh ở mục cuối cùng của chương.

Với chu kỳ $2$, ta chia bỏ các điểm bất động:
$$ f^2(z) - z = (z^2 - z + c)(z^2 + z + c + 1) . $$
Các nghiệm $z_1, z_2$ của thừa số thứ hai tạo thành chu trình chu kỳ $2$, và $z_1 z_2 = c + 1$. Theo @eq:jul-multiplier, nhân tử của chu trình này là $4z_1 z_2 = 4(c + 1)$. Vậy chu trình hút khi và chỉ khi $|c + 1| < 1/4$, một đĩa bán kính $1/4$ tiếp xúc với đường tim tại $-3/4$. Khi $c$ đi qua $-3/4$ từ bên phải dọc theo trục thực, điểm bất động mất tính ổn định và nhường cho chu trình chu kỳ $2$. Đây là lần nhân đôi chu kỳ đầu tiên của @sec:logi-period-doubling, nhìn trong mặt phẳng phức.

Đĩa này là một trong nhiều chồi gắn vào đường tim. Tại điểm của biên nơi điểm bất động có nhân tử $e^{2\pi i p/q}$, với $p/q$ tối giản, có một chồi được gắn vào, trong đó $f_c$ có một chu trình hút chu kỳ $q$ [@douady1984]. Đĩa chu kỳ $2$ là chồi $\frac12$, gắn tại $-3/4$, nơi nhân tử bằng $-1$. Mỗi chồi có một tâm, nơi $0$ nằm trên chu trình. Gói Go tìm các tâm bằng phương pháp Newton cho $f_c^q(0) = 0$, và với mỗi tâm, tìm argument của nhân tử $2\alpha$ của điểm bất động đẩy $\alpha$:

| chồi $p/q$ | tâm $c$ | $\lvert 2\alpha \rvert$ | argument của $2\alpha$ tính bằng vòng |
|---|---|---|---|
| $1/3$ | $-0.1226 + 0.7449 i$ | $1.107251$ | $0.333176$ |
| $1/4$ | $0.2823 + 0.5301 i$ | $1.061428$ | $0.249816$ |
| $1/5$ | $0.3795 + 0.3349 i$ | $1.039786$ | $0.199829$ |
| $2/5$ | $-0.5043 + 0.5628 i$ | $1.040016$ | $0.400016$ |

Argument luôn gần $p/q$. Trong tập Julia của tâm, $q$ phần của $K_c$ gặp nhau tại $\alpha$, và $f$ quay chúng $p/q$ vòng, như ba phần của con thỏ trong @fig:jul-rabbit.

## Trục thực

::: proposition prop:jul-real-line (Các điểm thực của M)
$M \cap \mathbb{R} = [-2, \tfrac14]$.
:::

::: proof
Cho $c > 1/4$ và $x_n = f^n(0)$. Khi đó $x_{n+1} - x_n = (x_n - \frac12)^2 + c - \frac14 \ge c - \frac14$, nên $x_n \ge n(c - \frac14) \to \infty$. Cho $c < -2$. Khi đó $c \notin M$ theo @thm:jul-mandelbrot-disc. Cho $-2 \le c \le 1/4$, và đặt $\beta = \frac12 + \sqrt{\frac14 - c}$, một điểm bất động thực. Với $|x| \le \beta$ ta được $f(x) \le \beta^2 + c = \beta$ và $f(x) \ge c$. Nếu $c \ge -1/2$ thì $c \ge -\beta$ vì $\beta \ge 1/2$. Nếu $c < -1/2$ thì $\beta \ge -c$ nghĩa là $\frac14 - c \ge (c + \frac12)^2$, tức là $c(c + 2) \le 0$, điều này đúng với $-2 \le c < 0$. Vậy $f$ ánh xạ $[-\beta, \beta]$ vào chính nó, và quỹ đạo của $0$ ở lại trong đó.
:::

Trên trục thực, họ bậc hai là họ logistic trong các tọa độ khác. Ánh xạ $z = \mu(\frac12 - x)$ liên hợp $f_\mu(x) = \mu x(1 - x)$ với $f_c$, trong đó
$$ c = \frac{\mu}{2} - \frac{\mu^2}{4} , $$ {#eq:jul-logistic-parameter}
bằng cùng phép tính như @eq:jul-logistic-chebyshev. Các tham số $\mu = 1, 3, 1 + \sqrt6, 1 + \sqrt8, 4$ của họ logistic đi tới $c = 1/4, -3/4, -5/4, -7/4, -2$, và điểm cuối $\mu_\infty$ của thác (@eq:logi-mu-infinity) đi tới $c = -1.401155$. @fig:jul-real cho thấy các tập hút của $f_c$ trên trục thực, bên dưới phần của $M$ gần trục đó. Cửa sổ chu kỳ $3$ mở ra tại $c = -7/4$, và máy bay $-1.7549$ là tâm của nó. Gói Go tìm các tâm $c_k$ của thác, nơi $0$ có chu kỳ $2^k$, bằng phương pháp Newton, với $c_0 = 0$ và $c_1 = -1$:

| chu kỳ | tâm $c_k$ | $(c_{k-1} - c_{k-2})/(c_k - c_{k-1})$ |
|---|---|---|
| $4$ | $-1.3107026413$ | $3.218511$ |
| $8$ | $-1.3815474844$ | $4.385678$ |
| $16$ | $-1.3969453597$ | $4.600949$ |
| $32$ | $-1.4002530812$ | $4.655130$ |
| $64$ | $-1.4009619629$ | $4.666112$ |
| $128$ | $-1.4011138049$ | $4.668549$ |

Các tâm là ảnh qua @eq:jul-logistic-parameter của các tham số siêu ổn định $s_k$ của @sec:logi-feigenbaum. Phép đổi tham số không afin, nên lúc đầu các tỉ số khác các tỉ số của $s_k$. Đạo hàm của nó tại $\mu_\infty$ khác $0$, nên cả hai dãy tỉ số đều tiến tới hằng số Feigenbaum của @thm:logi-feigenbaum.

::: figure fig:jul-real {fig=n10-jul-real panels=1 width=1.0}
Trên: phần của $M$ với $|\operatorname{Im} c| \le 0.3$. Dưới, trên cùng trục: với $c \in [-2, 1/4]$, $1000$ điểm cuối của quỹ đạo của $0$ sau $2000$ bước. Nét đứt: các điểm bất động $(1 \mp \sqrt{1 - 4c})/2$. Các đường nhạt: $c = -3/4$, $-5/4$, $-1.4012$ và $-7/4$.
:::

::: pitfall pit:jul-slow
Phép thử thoát cho $M$ chỉ có một chiều: một điểm chưa thoát sau $n_{\max}$ bước vẫn có thể thoát. Gần điểm lùi và gần $-3/4$, sự thoát diễn ra chậm. Gói Go và một phép kiểm tra với $60$ chữ số cùng cho thấy $c = 1/4 + \varepsilon$ thoát sau $30$, $312$ và $3140$ bước với $\varepsilon = 10^{-2}, 10^{-4}, 10^{-6}$, và $c = -3/4 + \varepsilon i$ thoát sau $33$, $315$ và $3143$ bước với $\varepsilon = 10^{-1}, 10^{-2}, 10^{-3}$. Các số đếm tăng như $\pi/\sqrt\varepsilon$ và $\pi/\varepsilon$ [@klebanoff2001]. Một hình vẽ với $n_{\max} = 100$ tính tất cả các điểm này vào $M$.
:::

Cạm bẫy này thể hiện trong các ước lượng diện tích của $M$. Hàm `Area` đếm các ô cạnh $h$ có tâm vượt qua phép thử, và cộng thêm miễn phí các ô của đường tim chính và của đĩa chu kỳ $2$. Với $h = 0.0025$, nó cho $1.5467$, $1.5103$ và $1.5068$ với $n_{\max} = 100, 10^3, 10^4$. Các ô khác với một ô kề phủ $0.065$, nên sai số lưới lớn hơn thay đổi cuối cùng. Diện tích chính xác của $M$ chưa được biết, và không có công thức đơn giản nào cho nó.

::: check chk:jul-mandelbrot
1. Chứng minh rằng $c = -2$ và $c = i$ nằm trong $M$, bằng cách tính quỹ đạo của $0$.
2. Tìm $\lambda$ với $c = \lambda/2 - \lambda^2/4$ khi $c = 0$ và khi $c = -3/4$.
3. $c = 1/2$ có nằm trong $M$ không? Quỹ đạo của $0$ cần bao nhiêu bước để rời khỏi $D_2$?
:::
