---
title: Phân phối bất biến, khuếch tán Langevin và phép đảo thời gian
source: content/P6-stochastic-calculus/12-feynman-kac/08-fkac-invariant.md
source_hash: "ac9b34de"
translator: agent
reviewed_by: ""
---

Một độ đo xác suất $\pi$ trên $\mathbb{R}^d$ là bất biến đối với một khuếch tán Itô nếu $\int P_t f \, d\pi = \int f \, d\pi$ với mọi $t \ge 0$ và mọi hàm Borel bị chặn $f$. Khi đó quỹ đạo xuất phát từ một điểm lấy theo $\pi$ có phân phối $\pi$ tại mọi thời điểm. Với $f \in C^2_c$, @eq:fkac-backward-derivative và định lý Fubini cho
$$ \begin{aligned} 0 = \int (P_t f - f) \, d\pi &= \int_0^t \int P_s \mathcal{L} f \, d\pi \, ds \\ &= t \int \mathcal{L} f \, d\pi . \end{aligned} $$
Vậy $\int \mathcal{L} f \, d\pi = 0$. Nếu $\pi$ có mật độ $q \in C^2$, $b \in C^1$ và $a \in C^2$ thì $\int f \, \mathcal{L}^* q \, dy = 0$ với mọi $f \in C^2_c$, và ta được $\mathcal{L}^* q = 0$ như ở cuối chứng minh của @thm:fkac-forward.

::: definition def:fkac-langevin (Khuếch tán Langevin)
Giả sử $U \in C^2(\mathbb{R}^d)$ có gradient Lipschitz, và $\int (1 + \lvert x \rvert) e^{-U(x)} \, dx < \infty$. **Khuếch tán Langevin** (Langevin diffusion) ứng với $U$ là khuếch tán Itô
$$ dX_t = -\nabla U(X_t) \, dt + \sqrt 2 \, dB_t . $$ {#eq:fkac-langevin}
Toán tử sinh của nó là $\mathcal{L} f = \Delta f - \nabla U \cdot \nabla f$. Phân phối Gibbs của $U$ là $\pi(dx) = Z^{-1} e^{-U(x)} \, dx$, với $Z = \int e^{-U} \, dx$.
:::

Độ trôi đẩy quỹ đạo xuống dốc trên $U$, nhiễu làm nó tản ra, và hai tác động này cân bằng nhau tại phân phối Gibbs.

::: proposition prop:fkac-gibbs (Phân phối Gibbs là bất biến)
Cho $X$ là khuếch tán Langevin ứng với $U$, và $\pi$ là phân phối Gibbs.

1. $\int \mathcal{L} g \, d\pi = 0$ với mọi hàm bị chặn $g \in C^2$ có các đạo hàm cấp một và cấp hai bị chặn.
2. Nếu thêm nữa $U \in C^3$ và các đạo hàm cấp hai và cấp ba của $U$ bị chặn thì $\pi$ là bất biến.
:::

::: proof
*Phần 1.* Vì $\nabla U$ là Lipschitz nên $\lvert \nabla U(x) \rvert \le c (1 + \lvert x \rvert)$, do đó $\mathcal{L} g \, e^{-U}$ khả tích, và $e^{-U} \mathcal{L} g = \nabla \cdot (e^{-U} \nabla g)$. Lấy $\psi \in C^2_c$ bằng $1$ trên hình cầu đơn vị, và $\psi_r(x) = \psi(x/r)$. Tích phân từng phần cho
$$ \begin{aligned} &\int \psi_r \, \nabla \cdot (e^{-U} \nabla g) \, dx \\ &\qquad = -\int e^{-U} \, \nabla \psi_r \cdot \nabla g \, dx . \end{aligned} $$
Vế phải không vượt quá $Z \sup \lvert \nabla \psi \rvert \sup \lvert \nabla g \rvert / r$, và định lý hội tụ bị trội khi $r \to \infty$ cho $\int \mathcal{L} g \, e^{-U} \, dx = 0$.

*Phần 2.* Định lý về tính trơn trong Mục 12.3 [@friedman1975b, Chapter 5] áp dụng được cho $-\nabla U$ và $\sigma = \sqrt 2 \, I$. Vậy với $f \in C^2_c$, hàm $u(t, x) = P_t f(x)$ thuộc $C^{1,2}$, có các đạo hàm cấp một và cấp hai theo $x$ bị chặn trên $[0, T] \times \mathbb{R}^d$, và $\lvert \partial_t u \rvert = \lvert \mathcal{L} u \rvert \le C (1 + \lvert x \rvert)$. Theo @thm:mct-parameter-derivative và phần 1, $\phi(t) = \int u(t, \cdot) \, d\pi$ có $\phi'(t) = \int \mathcal{L} u(t, \cdot) \, d\pi = 0$. Vậy $\int P_t f \, d\pi = \int f \, d\pi$ với $f \in C^2_c$. Các hàm $f$ như vậy tăng dần tới các hàm chỉ thị của các hộp mở, và các hộp mở là một hệ $\pi$ sinh ra các tập Borel. Do đó định lý hội tụ đơn điệu và @thm:salg-pi-lambda cho thấy phân phối $\int P_t \mathbf{1}_E \, d\pi$ của $X_t$ là $\pi$.
:::

Với $U(x) = x^2/2$ trong một chiều, @eq:fkac-langevin là $dX = -X \, dt + \sqrt 2 \, dB$, với phân phối Gibbs $N(0, 1)$ và $\mathcal{L} f = f'' - x f'$. Ở đây có thể tính được tốc độ hội tụ. Các đa thức Hermite $\mathrm{He}_n$ được cho bởi
$$ \begin{aligned} G(\theta, x) &= e^{\theta x - \theta^2/2} \\ &= \sum_{n \ge 0} \frac{\theta^n}{n!} \mathrm{He}_n(x) , \end{aligned} $$
tức là trường hợp $t = 1$ của @eq:itof-space-time. Khi đó $\mathcal{L} G = (\theta^2 - \theta x) G = -\theta \, \partial_\theta G$, và $\partial_\theta^n$ tại $\theta = 0$ cho $\mathcal{L} \mathrm{He}_n = -n \mathrm{He}_n$. Theo @cor:itof-time, $e^{nt} \mathrm{He}_n(X_t)$ không có số hạng theo $dt$, và số hạng theo $dB$ của nó là một martingale theo @prop:ssde-moments. Do đó
$$ P_t \mathrm{He}_n = e^{-nt} \mathrm{He}_n . $$ {#eq:fkac-hermite}
Ngoài ra $\int G(\theta, \cdot) \, d\pi = 1$, và lấy đạo hàm $n$ lần tại $\theta = 0$ (@thm:mct-parameter-derivative), ta được $\int \mathrm{He}_n \, d\pi = 0$ với $n \ge 1$. Vậy với một đa thức $f = \sum_{n \le N} c_n \mathrm{He}_n$, ta có $P_t f - \int f \, d\pi = \sum_{1 \le n \le N} c_n e^{-nt} \mathrm{He}_n$, và phân phối của $X_t$ tiến gần tới $\pi$ với tốc độ $e^{-t}$ trên các hàm này. Với phương trình $dX = -X \, dt + dB$ của Mục 12.7, $\mathcal{L} f = \frac12 f'' - x f'$, và $f(x) = g(\sqrt 2 x)$ cho $\mathcal{L} f(x) = (g'' - y g')(y)$ tại $y = \sqrt 2 x$. Vậy các hàm riêng của nó là $\mathrm{He}_n(\sqrt 2 x)$, với cùng các giá trị riêng $-n$.

::: example ex:fkac-double-well (Giếng thế đôi)
Lấy $U(x) = (x^2 - 1)^2$, với các cực tiểu tại $\pm 1$. Ở đây $U'(x) = 4x(x^2 - 1)$ chỉ là Lipschitz địa phương, và $\Lambda = 1 + U$ có $\mathcal{L} \Lambda = U'' - (U')^2 \le 12x^2 - 4 \le 12 \Lambda$, vì $12 \Lambda - 12 x^2 + 4 = 12 (x^2 - \frac32)^2 + 1$. Vậy nghiệm không bùng nổ (@thm:ssde-khasminskii). Phân phối Gibbs vẫn là bất biến; kết quả này ở đây chỉ phát biểu mà không chứng minh [@pavliotis2014, Chapter 4]. Công thức Simpson cho $Z = 1.9737$ và $\int x^2 \, d\pi = 0.8327$. Với hạt giống $125$, một quỹ đạo gồm $2 \cdot 10^6$ bước Euler có độ dài $0.005$ xuất phát từ $0$ cho trung bình theo thời gian của $X^2$ là $0.8270$, và tỉ lệ các điểm của nó nằm ở phía trên $0$ là $0.5215$. Quỹ đạo ở gần một cực tiểu trong một thời gian dài trước khi vượt qua rào thế, nên tỉ lệ này hội tụ chậm (@fig:fkac-langevin).
:::

::: algorithm alg:fkac-langevin (Một bộ lấy mẫu Langevin)
Hàm `Langevin` chạy lược đồ Euler-Maruyama và giữ lại mọi điểm.

```go file=examples/P6/feynmankac/feynmankac.go region=langevin
x += -grad(x)*h + sq*src.Normal()
```
:::

::: figure fig:fkac-langevin {fig=p6-fkac-langevin width=0.95 panels=2}
(a) Giếng thế đôi $U(x) = (x^2 - 1)^2$ trên $[-2, 2]$, với các cực tiểu tại $\pm 1$ và rào thế $U(0) = 1$. (b) Biểu đồ tần suất của $2 \cdot 10^6$ điểm của quỹ đạo Langevin trong @ex:fkac-double-well, với mật độ Gibbs $e^{-U}/Z$ được vẽ bằng một đường cong.
:::

**Phép đảo thời gian của một quá trình khuếch tán** (time reversal of a diffusion) $X$ trên $[0, T]$ là quá trình $Y_s = X_{T - s}$. Anderson phát hiện rằng đó lại là một quá trình khuếch tán, và Haussmann và Pardoux chứng minh điều này dưới các giả thiết yếu. Định lý của họ ở đây chỉ phát biểu mà không chứng minh [@anderson1982; @haussmannpardoux1986], với $(\nabla \cdot (a p))_i = \sum_j \partial_j (a_{ij} p)$.

::: theorem thm:fkac-time-reversal (Phép đảo thời gian, chỉ phát biểu)
Cho $X$ là nghiệm của @eq:fkac-sde trên $[0, T]$ xuất phát từ một điểm ngẫu nhiên $X_0$ độc lập với $B$. Giả sử các điều sau đúng.

1. Với $t > 0$, phân phối của $X_t$ có mật độ $p_t$.
2. Với mọi $t_0 > 0$ và mọi tập mở bị chặn $O$, ta có $\int_{t_0}^T \int_O \big( p_t^2 + \lvert \sigma^T \nabla p_t \rvert^2 \big) \, dy \, dt < \infty$, với $\nabla p_t$ theo nghĩa yếu.

Khi đó với mỗi $t_0 > 0$, quá trình $Y_s = X_{T - s}$, $0 \le s \le T - t_0$, là một nghiệm yếu (@def:wsol-weak-solution, với các hệ số phụ thuộc vào $s$) của $dY_s = \bar b(s, Y_s) \, ds + \sigma(Y_s) \, dW_s$, trong đó
$$ \bar b(s, y) = -b(y) + \frac{\nabla \cdot (a \, p_{T - s})(y)}{p_{T - s}(y)} , $$ {#eq:fkac-reversed-drift}
và thương được hiểu là $0$ ở những điểm mà $p_{T - s} = 0$.
:::

Với $\sigma = I$, độ trôi là $-b + \nabla \log p_{T - s}$, nên quỹ đạo đảo ngược cần đến hàm điểm theo $x$ (score), tức là số hạng $\nabla \log p_t$, của các phân phối theo chiều tiến.

::: example ex:fkac-reversal (Hai điểm, tản ra rồi được đưa trở lại)
Cho $dX = -X \, dt + \sqrt 2 \, dB$, và $X_0$ là $\pm 1$, mỗi giá trị có xác suất $\frac12$. Theo @prop:ssde-ou, $p_t$ là hỗn hợp với trọng số bằng nhau của $N(m, v)$ và $N(-m, v)$, trong đó $m = e^{-t}$ và $v = 1 - e^{-2t}$. Một phép tính ngắn cho hàm điểm theo $x$
$$ \partial_y \log p_t(y) = \frac{-y + m \tanh(m y / v)}{v} . $$
Mật độ $p_t$ này thỏa mãn các giả thiết của @thm:fkac-time-reversal, và @eq:fkac-reversed-drift là $y + 2 \, \partial_y \log p_{T - s}(y)$. Lấy $T = 3$. Hàm `Reverse` với hạt giống $126$ lấy $2000$ hạt theo $p_3$, vốn gần với $N(0, 1)$, và chạy $3000$ bước Euler đến $s = T - 0.01$. Ở cuối, $\lvert Y \rvert$ có trung bình $0.9855$ và độ lệch chuẩn $0.1397$, so với $e^{-0.01} = 0.9900$ và $\sqrt{1 - e^{-0.02}} = 0.1407$ của $p_{0.01}$, và tỉ lệ các hạt ở phía trên $0$ là $0.5110$ (@fig:fkac-reversal).
:::

::: algorithm alg:fkac-reverse (Một bộ lấy mẫu bằng phương trình đảo ngược)
Hàm `Reverse` dời mọi hạt theo một bước Euler của phương trình đảo ngược, hết bước này đến bước khác.

```go file=examples/P6/feynmankac/feynmankac.go region=reverse
y := end[i]
end[i] = y + (y+2*Score(T-s, y))*h + sq*src.Normal()
```
:::

::: figure fig:fkac-reversal {fig=p6-fkac-reversal width=0.95 panels=2}
(a) Các mật độ $p_t$ của @ex:fkac-reversal tại $t = 0.05$, $0.3$, $1$ và $3$. Với $t = 0.05$, có hai đỉnh hẹp ở gần $\pm e^{-t}$. Với $t = 0.3$, hai đỉnh thấp và rộng, ở gần $\pm 0.5$, với một chỗ trũng nông tại $0$ ở giữa. Với $t = 1$ và $3$, chúng đã nhập thành một bướu duy nhất tại $0$, gần với $N(0, 1)$. (b) Các biểu đồ tần suất của $2000$ hạt ở lúc bắt đầu phương trình đảo ngược (nhạt) và ở lúc cuối (đậm), với các mật độ $p_3$ và $p_{0.01}$ được vẽ bằng các đường cong.
:::

Năm 2020, Ho, Jain và Abbeel dựng một mô hình sinh (generative model) cho hình ảnh bằng ý tưởng này [@hojainabbeel2020]. Một xích Markov thêm dần nhiễu Gauss vào dữ liệu theo từng bước, và một xích thứ hai, được học từ dữ liệu, khử nhiễu đó. Năm 2021, Song và các đồng tác giả dùng một quá trình khuếch tán có độ trôi tuyến tính. Họ sinh mẫu bằng dạng của @eq:fkac-reversed-drift dành cho các hệ số phụ thuộc vào thời gian, với hàm điểm theo $x$ được một mạng nơ-ron học từ dữ liệu [@song2021]. Đây là một **mô hình khuếch tán dựa trên hàm điểm** (score-based diffusion model). Trong @ex:fkac-reversal, hàm điểm theo $x$ là chính xác, và các con số được so với $p_{0.01}$. Vậy sai số chỉ đến từ bước thời gian và từ nhiễu lấy mẫu của $2000$ hạt. Sai số chuẩn của trung bình của $\lvert Y \rvert$ là khoảng $0.003$, và sai số chuẩn của tỉ lệ ở phía trên $0$ là khoảng $0.011$.

::: check chk:fkac-invariant
1. Với $U(x) = \lvert x \rvert^2/2$ trong $\mathbb{R}^d$, phân phối Gibbs là gì, và những giả thiết nào của @prop:fkac-gibbs được thỏa mãn?
2. Trong @ex:fkac-reversal, độ trôi đảo ngược trở thành gì khi $T - s$ lớn, tức là khi $m$ gần $0$ và $v$ gần $1$?
:::
