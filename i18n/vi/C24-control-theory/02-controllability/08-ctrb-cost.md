---
title: Thời gian ngắn tốn bao nhiêu
source: content/C24-control-theory/02-controllability/08-ctrb-cost.md
source_hash: "e18ecbde"
translator: agent
reviewed_by: ""
---

Theo @thm:ctrb-energy, năng lượng nhỏ nhất để đưa $x^0$ tới $x^1$ trong thời gian $T$ là $d^{\mathsf T} W_T^{-1} d$ với $d = x^1 - e^{AT} x^0$. Khi $T$ dần tới $0$, ma trận $W_T$ dần tới $0$, và nghịch đảo của nó tăng lên. Mục này tìm xem nó tăng nhanh tới mức nào, và điều gì xảy ra khi $T$ tăng không giới hạn.

## Bộ tích phân kép

Trong @ex:ctrb-double-integrator, ta đã tìm được $W_T$ và $\det W_T = T^4/12$ với $x_1' = x_2$, $x_2' = u$. Vậy
$$ W_T^{-1} = \begin{bmatrix} 12/T^3 & -6/T^2 \\ -6/T^2 & 4/T \end{bmatrix} . $$
Một phép di chuyển qua quãng đường $1$ từ đứng yên tới đứng yên có $x^0 = 0$ và $x^1 = d = (1, 0)$, và nó tốn $12/T^3$. Trong một nửa thời gian đó, nó tốn gấp $8$ lần. Để đạt tốc độ $1$ từ trạng thái đứng yên và trở lại chỗ xuất phát tại thời điểm $T$, với $d = (0, 1)$, chỉ tốn $4/T$. Vị trí thì đắt, vì điều khiển tới được nó qua hai lần lấy tích phân, còn tốc độ chỉ qua một lần.

Các trị riêng của $W_T$ cho thấy cùng số mũ đó. Với $0 < T \le 1$, trị riêng lớn hơn $\lambda_{\max}$ ít nhất bằng $e_2^{\mathsf T} W_T e_2 = T$ và nhiều nhất bằng vết $T + T^3/3 \le 4T/3$. Trị riêng nhỏ hơn là $\lambda_{\min} = \det W_T / \lambda_{\max}$, nên
$$ \frac{T^3}{16} \le \lambda_{\min}(W_T) \le \frac{T^3}{12} \qquad (0 < T \le 1) . $$

## Số mũ của thời gian ngắn

Với một ma trận đối xứng $W$, ta có $\lambda_{\min}(W) = \min_{|w| = 1} w^{\mathsf T} W w$. Theo @thm:ctrb-energy với $x^0 = 0$, giá trị lớn nhất của năng lượng nhỏ nhất ứng với một đích $x^1$ có $|x^1| = 1$ là trị riêng lớn nhất của $W_T^{-1}$, tức là $1/\lambda_{\min}(W_T)$. Vậy kết quả tiếp theo cho biết cái giá của phép di chuyển đơn vị tệ nhất tăng như thế nào khi $T$ dần tới $0$.

::: proposition prop:ctrb-short-time (Số mũ của thời gian ngắn) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $(A, B)$ điều khiển được, và cho $k$ là số nhỏ nhất với $\operatorname{rank} [B, AB, \dots, A^k B] = n$. Có các hằng số $0 < c_1 \le c_2$ với
$$ c_1 T^{2k+1} \le \lambda_{\min}(W_T) \le c_2 T^{2k+1} \qquad \text{với mọi } 0 < T \le 1 . $$
:::

Theo @thm:ctrb-kalman, ma trận $\mathcal{C}(A, B)$ có hạng $n$, nên $k \le n - 1$. Mỗi lũy thừa của $A$ trong $A^j B$ ứng với một lần lấy tích phân giữa điều khiển và trạng thái.

::: proof
Đặt $a = \lVert A \rVert$ và $b = \lVert B \rVert$, với các chuẩn toán tử. Với một vectơ đơn vị $w$, cho $f_w(s) = B^{\mathsf T} e^{A^{\mathsf T} s} w \in \mathbb{R}^m$. Theo @eq:ctrb-gramian-form, $w^{\mathsf T} W_T w = \int_0^T |f_w(s)|^2 \, ds$. Chuỗi của hàm mũ cho
$$ f_w(s) = \sum_{j \ge 0} \frac{s^j}{j!} v_j , \qquad v_j = B^{\mathsf T} (A^{\mathsf T})^j w , \qquad |v_j| \le a^j b . $$
Với $0 \le s \le 1$ và mọi $q \ge 0$, cận $(q + i)! \ge q! \, i!$ cho
$$ \Big| \sum_{j \ge q} \frac{s^j}{j!} v_j \Big| \le s^q a^q b \sum_{i \ge 0} \frac{a^i}{(q + i)!} \le \frac{a^q b e^a}{q!} \, s^q . $$ {#eq:ctrb-tail}

Cận trên. Ma trận $[B, \dots, A^{k-1} B]$ có hạng nhỏ hơn $n$, nên có một vectơ đơn vị $w$ với $w^{\mathsf T} A^j B = 0$ với $j < k$. Với $k = 0$, mọi vectơ đơn vị $w$ đều dùng được. Khi đó $v_j = 0$ với $j < k$, và @eq:ctrb-tail với $q = k$ cho $|f_w(s)| \le a^k b e^a s^k / k!$. Vậy
$$ \lambda_{\min}(W_T) \le \int_0^T |f_w|^2 \, ds \le \Big( \frac{a^k b e^a}{k!} \Big)^2 \frac{T^{2k+1}}{2k+1} . $$

Cận dưới gần $0$. Cho $M = [B, AB, \dots, A^k B]$. Vectơ $M^{\mathsf T} w$ xếp chồng $v_0, \dots, v_k$. Vì $M$ có hạng $n$, ánh xạ $w \mapsto M^{\mathsf T} w$ là đơn ánh. Vậy hàm liên tục $|M^{\mathsf T} w|$ có một giá trị nhỏ nhất dương $\sigma$ trên mặt cầu đơn vị, vì mặt cầu này compact. Cho $H$ là ma trận cỡ $(k+1) \times (k+1)$ với các phần tử $H_{ij} = \int_0^1 \tau^{i+j} \, d\tau / (i! \, j!)$ với $0 \le i, j \le k$. Với $c \in \mathbb{R}^{k+1}$, số $c^{\mathsf T} H c = \int_0^1 \big( \sum_j c_j \tau^j / j! \big)^2 d\tau$ là dương trừ khi $c = 0$, vì một đa thức khác không chỉ có hữu hạn nghiệm. Vậy $H$ xác định dương. Cho $\gamma > 0$ là trị riêng nhỏ nhất của nó. Áp dụng cho mỗi tọa độ trong $m$ tọa độ, điều này cho, với các vectơ $c_0, \dots, c_k \in \mathbb{R}^m$,
$$ \int_0^1 \Big| \sum_{j=0}^k \frac{\tau^j}{j!} c_j \Big|^2 d\tau \ge \gamma \sum_{j=0}^k |c_j|^2 . $$

Tách $f_w = p_w + r_w$, trong đó $p_w$ là tổng theo $j \le k$. Thế $s = T\tau$ và dùng bất đẳng thức vừa rồi với $c_j = T^j v_j$. Vì $T^{2j} \ge T^{2k}$ với $T \le 1$,
$$ \int_0^T |p_w|^2 \, ds = T \int_0^1 \Big| \sum_{j=0}^k \frac{\tau^j}{j!} T^j v_j \Big|^2 d\tau \ge \gamma T^{2k+1} \sum_{j=0}^k |v_j|^2 = \gamma T^{2k+1} |M^{\mathsf T} w|^2 \ge \gamma \sigma^2 T^{2k+1} . $$
Theo @eq:ctrb-tail với $q = k + 1$, ta có $|r_w(s)| \le \rho s^{k+1}$ với $\rho = a^{k+1} b e^a / (k+1)!$. Bất đẳng thức tam giác trong $L^2(0, T; \mathbb{R}^m)$ cho
$$ \Big( \int_0^T |f_w|^2 \Big)^{1/2} \ge \sqrt{\gamma} \, \sigma \, T^{k + 1/2} - \frac{\rho \, T^{k + 3/2}}{\sqrt{2k + 3}} . $$
Cho $T_0 = 1$ nếu $\rho = 0$, và $T_0 = \min \big( 1, \sqrt{\gamma} \, \sigma \sqrt{2k+3} / (2\rho) \big)$ trong trường hợp còn lại. Với $0 < T \le T_0$, vế phải ít nhất bằng $\sqrt{\gamma} \, \sigma \, T^{k+1/2} / 2$. Điều này đúng với mọi vectơ đơn vị $w$, nên $\lambda_{\min}(W_T) \ge \gamma \sigma^2 T^{2k+1} / 4$.

Cận dưới trên $[T_0, 1]$. Với $T_0 \le T \le 1$, ma trận $W_T - W_{T_0} = \int_{T_0}^T e^{As} B B^{\mathsf T} e^{A^{\mathsf T} s} \, ds$ nửa xác định dương. Vậy $\lambda_{\min}(W_T) \ge \lambda_{\min}(W_{T_0}) \ge \gamma \sigma^2 T_0^{2k+1} / 4 \ge (\gamma \sigma^2 T_0^{2k+1} / 4) \, T^{2k+1}$.

Vậy $c_1 = \gamma \sigma^2 T_0^{2k+1} / 4$ dùng được trên toàn bộ $(0, 1]$. Cho $c_2$ là hằng số của cận trên. Tại $T = 1$ cả hai cận đều đúng, nên $c_1 \le \lambda_{\min}(W_1) \le c_2$.
:::

Với bộ tích phân kép, $\operatorname{rank} B = 1$ và $\operatorname{rank} [B, AB] = 2$, nên $k = 1$ và số mũ là $3$, như ta đã tính. Với ba bộ tích phân nối tiếp nhau, số mũ là $5$. Tốc độ tăng $T^{-(2k+1)}$ chỉ đúng với hướng tệ nhất. Trong bộ tích phân kép, tốc độ với vị trí trở lại chỗ xuất phát chỉ tốn $4/T$.

## Ma trận Gram trên một thời gian vô hạn

Khi mọi trị riêng của $A$ có phần thực âm, hàm dưới dấu tích phân của $W_T$ giảm dần, và $W_T$ có một giới hạn khi $T \to \infty$. Chương 1 gọi một ma trận như vậy là một ma trận Hurwitz.

::: proposition prop:ctrb-infinite-gramian (Ma trận Gram trên một thời gian vô hạn) {lean="none: chưa có kế hoạch gắn với Lean"}
Giả sử mọi trị riêng của $A$ có phần thực âm. Khi đó tích phân
$$ W_\infty = \int_0^\infty e^{As} B B^{\mathsf T} e^{A^{\mathsf T} s} \, ds $$
hội tụ, và $W_\infty$ là ma trận $W$ cỡ $n \times n$ duy nhất với
$$ A W + W A^{\mathsf T} + B B^{\mathsf T} = 0 . $$ {#eq:ctrb-lyapunov}
Hạt nhân của nó là $(\operatorname{im} \mathcal{C}(A, B))^\perp$. Vậy $W_\infty$ xác định dương khi và chỉ khi $(A, B)$ điều khiển được.
:::

::: proof
Sự giảm dần. Theo @thm:jor-existence, $A = P J P^{-1}$ với một ma trận phức khả nghịch $P$ và một ma trận Jordan $J$. Mỗi phần tử của $e^{Js}$ bằng $0$ hoặc bằng $s^j e^{\lambda s} / j!$ với một trị riêng $\lambda$ của $A$ và một $j < n$ nào đó. Cho $2\alpha > 0$ là số nhỏ nhất trong các số $-\operatorname{Re} \lambda$. Khi đó $|s^j e^{\lambda s}| \le s^j e^{-\alpha s} e^{-\alpha s}$, và $s^j e^{-\alpha s}$ bị chặn trên $[0, \infty)$. Vậy có một $K$ với $\lVert e^{As} \rVert \le K e^{-\alpha s}$ với $s \ge 0$. Hàm dưới dấu tích phân có chuẩn nhiều nhất là $K^2 \lVert B \rVert^2 e^{-2\alpha s}$, nên tích phân hội tụ, và $W_T \to W_\infty$ khi $T \to \infty$.

Phương trình. Theo @prop:lsys-exp-derivative, $\frac{d}{ds} e^{As} = A e^{As} = e^{As} A$. Vậy
$$ \frac{d}{ds} \big( e^{As} B B^{\mathsf T} e^{A^{\mathsf T} s} \big) = A e^{As} B B^{\mathsf T} e^{A^{\mathsf T} s} + e^{As} B B^{\mathsf T} e^{A^{\mathsf T} s} A^{\mathsf T} . $$
Lấy tích phân trên $[0, T]$: $e^{AT} B B^{\mathsf T} e^{A^{\mathsf T} T} - B B^{\mathsf T} = A W_T + W_T A^{\mathsf T}$. Khi $T \to \infty$, số hạng đầu tiên dần tới $0$, và giới hạn là @eq:ctrb-lyapunov với $W = W_\infty$.

Tính duy nhất. Áp dụng @cor:tp-sylvester cho các ma trận $A$ và $A^{\mathsf T}$ thay cho $A$ và $B$ của hệ quả đó. Ma trận $A^{\mathsf T}$ có cùng các trị riêng với $A$. Với hai trị riêng $\lambda$ và $\mu$, ta có $\operatorname{Re}(\lambda + \mu) < 0$, nên $\lambda + \mu \ne 0$. Vậy phương trình $AX + XA^{\mathsf T} = -B B^{\mathsf T}$ có đúng một nghiệm phức, và $W_\infty$ là nghiệm này.

Hạt nhân. Ma trận $W_\infty$ đối xứng và nửa xác định dương, nên $W_\infty w = 0$ khi và chỉ khi $w^{\mathsf T} W_\infty w = 0$. Số $w^{\mathsf T} W_T w$ không giảm khi $T$ tăng, và nó dần tới $w^{\mathsf T} W_\infty w$. Vậy $w^{\mathsf T} W_\infty w = 0$ khi và chỉ khi $w^{\mathsf T} W_T w = 0$ với mọi $T > 0$. Theo @thm:ctrb-image, mỗi $\ker W_T$ là $(\operatorname{im} W_T)^\perp = (\operatorname{im} \mathcal{C}(A, B))^\perp$. Vậy $\ker W_\infty = (\operatorname{im} \mathcal{C}(A, B))^\perp$, và khẳng định cuối suy ra từ @thm:ctrb-kalman.
:::

Phương trình Lyapunov @thm:lyap-equation của N4 có dạng $A^{\mathsf T} P + PA = -Q$ với một $Q$ xác định dương. Khi thay $A$ bằng $A^{\mathsf T}$, @eq:ctrb-lyapunov có dạng này với $Q = B B^{\mathsf T}$. Nhưng $B B^{\mathsf T}$ có hạng nhiều nhất là $m$, nên khi $m < n$ nó chỉ nửa xác định dương, và định lý đó không áp dụng được. Mệnh đề này thay thế định lý đó: tính điều khiển được đóng vai trò của một $Q$ xác định dương.

Giới hạn này có một ý nghĩa đối với cái giá. Cho $(A, B)$ điều khiển được, và cho $x^1 \ne 0$. Một điều khiển đưa $0$ tới $x^1$ trong thời gian $T$ cũng làm được điều đó trong một thời gian $T' > T$. Trước hết cho $u = 0$ trong thời gian $T' - T$, để trạng thái đứng yên tại $0$. Vậy năng lượng nhỏ nhất $(x^1)^{\mathsf T} W_T^{-1} x^1$ không tăng theo $T$. Vì $W_T \to W_\infty$ và $W_\infty$ khả nghịch, năng lượng này dần tới $(x^1)^{\mathsf T} W_\infty^{-1} x^1 > 0$. Không có thời gian chờ nào làm cái giá xuống dưới số này.

## Một vệ tinh với một động cơ đẩy

::: example ex:ctrb-satellite (Một vệ tinh với một động cơ đẩy)
Một vệ tinh chuyển động trên một quỹ đạo tròn với tốc độ góc $\omega$. Chương 3 dùng cùng các phương trình này cho các độ lệch nhỏ, trong các tọa độ quay theo quỹ đạo. Với đơn vị thời gian $1/\omega$, các phương trình là $r'' = 3r + 2s'$ và $s'' = -2r' + u$. Ở đây $r$ là sai số của bán kính, $s$ là sai số của góc dọc theo quỹ đạo, và $u$ là một lực đẩy dọc theo quỹ đạo. Một vòng quỹ đạo mất thời gian $2\pi$. Với trạng thái $x = (r, r', s, s')$,
$$ A = \begin{bmatrix} 0 & 1 & 0 & 0 \\ 3 & 0 & 0 & 2 \\ 0 & 0 & 0 & 1 \\ 0 & -2 & 0 & 0 \end{bmatrix} , \qquad b = e_4 . $$
Khi đó $Ab = (0, 2, 1, 0)$, $A^2 b = (2, 0, 0, -4)$ và $A^3 b = (0, -2, -4, 0)$. Định thức của $\mathcal{C}(A, b)$ là $-12$, và ba cột đầu tiên có hạng $3$. Vậy cặp này điều khiển được, với $k = 3$ trong @prop:ctrb-short-time.

Một lực đẩy theo phương bán kính, với $b = e_2$, cho một cặp không điều khiển được. Ở đây $w = (2, 0, 0, 1)$ thỏa $w^{\mathsf T} A = 0$ và $w^{\mathsf T} e_2 = 0$, nên $2r + s'$ không bao giờ thay đổi, dù điều khiển làm gì đi nữa. Thật vậy, $(2r + s')' = 2r' + (-2r') = 0$. Hạng của $\mathcal{C}(A, e_2)$ là $3$.

Lấy lực đẩy tiếp tuyến, và dời vệ tinh dọc theo quỹ đạo của nó một góc $1$: từ trạng thái đứng yên tới $x^1 = (0, 0, 1, 0)$. Năng lượng nhỏ nhất $(x^1)^{\mathsf T} W_T^{-1} x^1$, tính bằng chương trình `examples/C24/linsys`, xấp xỉ $1.0953 \times 10^4$ với $T = 1$, $80.02$ với $T = 2$ và $0.01960$ với $T = 6$. Với thời gian ngắn, cái giá tăng như $T^{-7}$: từ $T = 0.25$ tới $T = 0.125$, nó tăng theo hệ số $128.1$, gần với $2^7 = 128$.

Ở đây thời gian dài thì rẻ. Một lực đẩy nhỏ làm thay đổi bán kính của quỹ đạo, và một quỹ đạo có bán kính khác thì có tốc độ khác. Với $u = 0$, nghiệm $r = c$, $s = -3ct/2$ cho thấy sự trôi này. Khi đó góc tự thay đổi, và động cơ đẩy chỉ bắt đầu và dừng sự trôi. @fig:ctrb-energy so sánh vệ tinh với bộ tích phân kép.
:::

::: figure fig:ctrb-energy {fig=c24-ctrb-energy width=0.6}
Năng lượng nhỏ nhất theo thời gian $T$, trên các thang lôgarit. Đường thẳng là $12/T^3$, tức là phép di chuyển của bộ tích phân kép qua quãng đường $1$ từ đứng yên tới đứng yên, với hệ số góc $-3$. Đường cong là vệ tinh của @ex:ctrb-satellite được dời dọc theo quỹ đạo của nó một góc $1$, với các chấm tại $T = 1$, $2$ và $6$. Hệ số góc của nó gần $T = 0.5$ xấp xỉ $-7$.
:::

::: check chk:ctrb-cost
1. Với bộ tích phân kép, một phép di chuyển qua quãng đường $1$ từ đứng yên tới đứng yên tốn bao nhiêu trong thời gian $2$? Trong thời gian $2$, để đạt tốc độ $1$ từ trạng thái đứng yên và trở lại chỗ xuất phát thì tốn bao nhiêu?
2. Cho $m = n$ và cho $B$ khả nghịch. Giá trị $k$ trong @prop:ctrb-short-time là bao nhiêu, và $\lambda_{\min}(W_T)$ thay đổi như thế nào khi $T$ nhỏ?
3. Giải @eq:ctrb-lyapunov với $A = \operatorname{diag}(-1, -2)$ và $B = (1, 1)^{\mathsf T}$. Nghiệm có xác định dương không?
:::
