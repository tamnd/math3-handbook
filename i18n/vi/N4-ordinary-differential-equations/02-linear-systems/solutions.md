---
title: Lời giải
source: content/N4-ordinary-differential-equations/02-linear-systems/solutions.md
source_hash: "744d3f6f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lsys-systems
1. Với $x_1 = y$ và $x_2 = y'$: $x_1' = x_2$ và $x_2' = x_1 - tx_2 + \sin t$. Hệ là tuyến tính, với ma trận $\begin{bmatrix} 0 & 1 \\ 1 & -t \end{bmatrix}$ và số hạng cưỡng bức $(0, \sin t)$. Ma trận phụ thuộc vào $t$, nên các hệ số không phải là hằng.
2. Phương trình là $y''' = 2y'' - y$, nên $a_2 = -2$, $a_1 = 0$, $a_0 = 1$ và $C = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ -1 & 0 & 2 \end{bmatrix}$.
3. Các vật nặng chuyển động ngược nhau khi $u = x_1 + x_2 = 0$ với mọi $t$, tức là khi $x_2(0) = -x_1(0)$ và $x_2'(0) = -x_1'(0)$.
:::

::: answer chk:lsys-exponential
1. Ở đây $A^2 = 0$, nên $e^{tA} = I + tA = \begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix}$. Đạo hàm của nó là $\begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix} = A$, và $Ae^{tA} = A + tA^2 = A$.
2. Theo @eq:lsys-group và @eq:lsys-exp-bound, $\lVert \mathbf{x}_0 \rVert = \lVert e^{-tA}e^{tA}\mathbf{x}_0 \rVert \le e^{|t|\lVert A \rVert}\lVert e^{tA}\mathbf{x}_0 \rVert$. Vậy một nghiệm với $\mathbf{x}_0 \ne \mathbf{0}$ không bao giờ bằng $\mathbf{0}$. Điều này cũng suy ra từ tính duy nhất, vì $\mathbf{0}$ là một nghiệm.
3. $\det e^{tA} = e^{t \operatorname{tr} A} = 1$.
:::

::: answer chk:lsys-computing
1. Ở đây $\tau = 0$ và $q = -1$, nên $w = 1$, $c = \cos t$, $s = \sin t$, và $e^{tA} = (\cos t)I + (\sin t)A = \begin{bmatrix} \cos t & \sin t \\ -\sin t & \cos t \end{bmatrix}$.
2. $P_1 = A - \lambda_1 I = 0$ đúng khi $A = \lambda_1 I$. Khi đó mọi $P_k$ với $k \ge 1$ đều bằng $0$, và công thức cho $e^{tA} = r_1(t)I = e^{\lambda_1 t}I$.
3. Dạng Jordan là một khối cỡ $3$ với $\lambda = -1$, nên theo @eq:lsys-jordan-exp các phần tử là tổ hợp của $e^{-t}$, $te^{-t}$ và $t^2e^{-t}$.
:::

::: answer chk:lsys-planar
1. Ma trận thứ nhất có $T = 5$ và $D = -2 < 0$: một điểm yên ngựa. Ma trận thứ hai có $T = -2$ và $D = 5 > T^2/4 = 1$: một điểm tiêu ổn định với các trị riêng $-1 \pm 2i$, quay cùng chiều kim đồng hồ vì $a_{21} = -2 < 0$.
2. Ma trận $\begin{bmatrix} 0 & 1 \\ -1 & -c \end{bmatrix}$ có $T = -c$ và $D = 1$. Nó là một tâm với $c = 0$, một điểm tiêu ổn định với $0 < c < 2$, một điểm nút suy biến với $c = 2$ và một điểm nút ổn định với $c > 2$.
3. Dọc theo đường thẳng riêng của trị riêng $2$, hướng không ổn định.
:::

::: answer chk:lsys-forced
1. Với $A = -1$, $b = 1$, $t_0 = 0$ và $x_0 = 0$: $x(t) = \int_0^t e^{-(t - s)} \, ds = 1 - e^{-t}$. Đây là nghiệm mà công thức cho phương trình tuyến tính của Chương 1 cho ta.
2. Điểm cân bằng $-A^{-1}\mathbf{b}$, theo @eq:lsys-step.
3. Nếu $i\omega$ là một trị riêng thì $i\omega I - A$ không khả nghịch và phương trình cho $\mathbf{p}$ không có nghiệm với một số $\mathbf{c}$. Ví dụ: $y'' + y = \cos t$, hệ với $A = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}$ và $\omega = 1$. Các nghiệm của nó là $\frac12 t\sin t$ cộng các hàm tuần hoàn, theo @ex:lsys-undetermined, và không nghiệm nào trong số đó tuần hoàn.
:::

::: answer chk:lsys-order-n
1. Các nghiệm của $\lambda^3 = 1$ là $1$ và $-\frac12 \pm \frac{\sqrt 3}{2}i$, nên một cơ sở là $e^t$, $e^{-t/2}\cos\frac{\sqrt 3}{2}t$ và $e^{-t/2}\sin\frac{\sqrt 3}{2}t$.
2. Số $1$ là nghiệm kép của $(x - 1)^2$, nên $y = t^2(a + bt)e^t$. Khi đó $D^2(at^2 + bt^3) = 2a + 6bt = t$ cho $y = \frac16 t^3 e^t$.
3. Ở đây $\omega_0 = 2$, và @prop:lsys-resonance cho một đỉnh đúng khi $0 < c < 2\sqrt 2$.
:::

::: answer chk:lsys-laplace
1. Theo quy tắc dịch chuyển, $\dfrac{s + 1}{(s + 1)^2 + 4}$.
2. $sY + Y = 1/s$, nên $Y = \dfrac{1}{s(s + 1)} = \dfrac1s - \dfrac{1}{s + 1}$ và $y = 1 - e^{-t}$.
3. $H(s) = \dfrac{1}{s^2 + 4}$, và $h(t) = \frac12 \sin 2t$.
:::

## Bài tập

::: solution exr:lsys-third-order
Với $\mathbf{x} = (y, y', y'')$, $C = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ -1 & 0 & 0 \end{bmatrix}$, có đa thức đặc trưng $\lambda^3 + 1$. Các trị riêng là $-1$ và $\frac12 \pm \frac{\sqrt 3}{2}i$. Theo @thm:lsys-order-n-basis, một cơ sở thực là $e^{-t}$, $e^{t/2}\cos\frac{\sqrt 3}{2}t$ và $e^{t/2}\sin\frac{\sqrt 3}{2}t$.
:::

::: solution exr:lsys-exp-simple
Với ma trận đường chéo, $e^{tA} = \operatorname{diag}(e^{2t}, e^{-t}, 1)$ và $\mathbf{x}(t) = (e^{2t}, e^{-t}, 1)$.

Với ma trận thứ hai $N$, $N^2$ có một số $1$ duy nhất ở góc $(1, 3)$ và $N^3 = 0$. Vậy
$$ e^{tN} = I + tN + \frac{t^2}{2}N^2 = \begin{bmatrix} 1 & t & t^2/2 \\ 0 & 1 & t \\ 0 & 0 & 1 \end{bmatrix}, \qquad \mathbf{x}(t) = \Big(1 + t + \frac{t^2}{2}, \ 1 + t, \ 1\Big) . $$
:::

::: solution exr:lsys-classify-five
1. $T = 4$, $D = 3 < T^2/4 = 4$: một điểm nút không ổn định, với các trị riêng $1$ và $3$. Nó không ổn định.
2. $T = 0$, $D = 9$: một tâm, các trị riêng $\pm 3i$, ngược chiều kim đồng hồ vì $a_{21} = 3 > 0$. Nó ổn định, nhưng các nghiệm không dần tới $\mathbf{0}$: chúng chạy trên các elip.
3. $T = -2$, $D = 2 > 1$: một điểm tiêu ổn định, các trị riêng $-1 \pm i$, ngược chiều kim đồng hồ vì $a_{21} = 1$. Mọi nghiệm dần tới $\mathbf{0}$.
4. $T = 2$, $D = -3$: một điểm yên ngựa, các trị riêng $3$ và $-1$. Nó không ổn định.
5. $T = -4$, $D = 4 = T^2/4$: trị riêng kép $-2$, và $A \ne -2I$, nên đây là một điểm nút suy biến ổn định. Mọi nghiệm dần tới $\mathbf{0}$.
:::

::: solution exr:lsys-order-n-solve
Các nghiệm của $\lambda^2 - 3\lambda + 2$ là $1$ và $2$, nên $y = c_1 e^t + c_2 e^{2t}$. Các điều kiện $c_1 + c_2 = 1$ và $c_1 + 2c_2 = 0$ cho $y = 2e^t - e^{2t}$.

Các nghiệm của $\lambda^2 + 4$ là $\pm 2i$, nên $y = c_1 \cos 2t + c_2 \sin 2t$. Khi đó $c_1 = 0$ và $2c_2 = 2$, và $y = \sin 2t$.
:::

::: solution exr:lsys-putzer-compute
Ở đây $P_0 = I$, $P_1 = A - I = \begin{bmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}$ và $P_2 = (A - I)P_1 = \begin{bmatrix} 0 & 0 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 1 \end{bmatrix}$. Các hàm là $r_1 = e^t$; $r_2' = r_2 + e^t$ với $r_2(0) = 0$, nên $r_2 = te^t$; và $r_3' = 2r_3 + te^t$ với $r_3(0) = 0$. Thử $r_3 = (a + bt)e^t + ce^{2t}$: các hệ số của $te^t$ và $e^t$ cho $b = 2b + 1$ và $a + b = 2a$, nên $a = b = -1$, và $r_3(0) = 0$ cho $c = 1$. Vậy $r_3 = e^{2t} - (1 + t)e^t$, và
$$ e^{tA} = e^t I + te^t P_1 + \big(e^{2t} - (1 + t)e^t\big)P_2 = \begin{bmatrix} e^t & te^t & 0 \\ 0 & e^t & 0 \\ 0 & 0 & e^{2t} \end{bmatrix} . $$
Ma trận là chéo khối với khối Jordan $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ và khối $[2]$, có hàm mũ là $e^t\begin{bmatrix} 1 & t \\ 0 & 1 \end{bmatrix}$ và $e^{2t}$, khớp với kết quả.
:::

::: solution exr:lsys-real-form
$T = 2$ và $D = -3 + 8 = 5$, nên $\lambda = 1 \pm \sqrt{1 - 5} = 1 \pm 2i$. Với $\lambda = 1 + 2i$, hàng đầu tiên của $A - \lambda I$ là $(2 - 2i, -2)$, nên $\mathbf{v} = (1, 1 - i)$, với $\mathbf{u} = (1, 1)$ và $\mathbf{w} = (0, -1)$. Kiểm tra: $A\mathbf{u} = (1, 3) = \mathbf{u} - 2\mathbf{w}$ và $A\mathbf{w} = (2, 1) = 2\mathbf{u} + \mathbf{w}$, như @prop:lsys-real-pair khẳng định với $a = 1$, $b = 2$. Với $P = \begin{bmatrix} 1 & 0 \\ 1 & -1 \end{bmatrix} = P^{-1}$, $c = \cos 2t$ và $s = \sin 2t$,
$$ e^{tA} = Pe^{tM}P^{-1} = e^t\begin{bmatrix} c + s & -s \\ 2s & c - s \end{bmatrix} . $$
@alg:lsys-expm2 cho $\tau = 1$, $q = -4$, $w = 2$ và $e^{tA} = e^t\big(cI + \frac{s}{2}(A - I)\big)$ với $A - I = \begin{bmatrix} 2 & -2 \\ 4 & -2 \end{bmatrix}$: cùng một ma trận.
:::

::: solution exr:lsys-steady
Theo @ex:lsys-forced-spring với $\omega_0 = 1$ và $c = 1$, trạng thái dừng là $a(\omega)\cos(\omega t - \varphi(\omega))$ với
$$ a(\omega) = \frac{1}{\sqrt{(1 - \omega^2)^2 + \omega^2}}, \qquad \varphi(\omega) = \arg(1 - \omega^2 + i\omega) \in (0, \pi) . $$
Theo @prop:lsys-resonance, vì $c^2 = 1 < 2$, biên độ lớn nhất tại $\omega_r = 1/\sqrt 2 \approx 0.707$, ở đó $a = 1/\sqrt{3/4} = 2/\sqrt 3 \approx 1.155$. Tại $\omega = 1$, $1 - \omega^2 + i\omega = i$, nên $\varphi = \pi/2$, $a = 1$, và trạng thái dừng là $\cos(t - \pi/2) = \sin t$: nó trễ một phần tư chu kỳ so với lực.
:::

::: solution exr:lsys-laplace-tsin
Cho $|f(t)| \le Me^{\alpha t}$ và $s > \alpha$. Với $|h| < (s - \alpha)/2$,
$$ \frac{F(s + h) - F(s)}{h} + \int_0^\infty te^{-st}f(t) \, dt = \int_0^\infty e^{-st}f(t)\Big(\frac{e^{-ht} - 1}{h} + t\Big) dt . $$
Theo công thức Taylor, $|e^{-ht} - 1 + ht| \le \frac12 h^2t^2e^{|h|t}$, nên vế phải không vượt quá $\frac{|h|}{2}\int_0^\infty Mt^2e^{-(s - \alpha - |h|)t} \, dt = \frac{|h|M}{(s - \alpha - |h|)^3}$, dần tới $0$. Vậy $F'(s) = -\mathcal{L}\{tf\}(s)$. Khi đó
$$ \mathcal{L}\{t\sin t\} = -\frac{d}{ds}\frac{1}{s^2 + 1} = \frac{2s}{(s^2 + 1)^2}, \qquad \mathcal{L}\{t\cos t\} = -\frac{d}{ds}\frac{s}{s^2 + 1} = \frac{s^2 - 1}{(s^2 + 1)^2} . $$
:::

::: solution exr:lsys-undetermined-solve
Với $y'' + 2y' + y = e^{-t}$, số $-1$ là nghiệm kép của $(x + 1)^2$. Thử $y = at^2e^{-t}$: $p(x - 1) = x^2$, và $D^2(at^2) = 2a = 1$. Nghiệm tổng quát là $y = \big(\frac12 t^2 + c_1 + c_2 t\big)e^{-t}$.

Với $y'' + y = t^2$, số $0$ không phải là một nghiệm. Thử $y = at^2 + bt + c$: $2a + at^2 + bt + c = t^2$ cho $a = 1$, $b = 0$, $c = -2$. Nghiệm tổng quát là $y = t^2 - 2 + c_1 \cos t + c_2 \sin t$.
:::

::: solution exr:lsys-laplace-resonance
Phép biến đổi cho $(s^2 + 1)Y = \frac{1}{s^2 + 1}$, nên $Y = \frac{1}{(s^2 + 1)^2}$. Theo @exr:lsys-laplace-tsin và bảng,
$$ \mathcal{L}\{\sin t\} - \mathcal{L}\{t\cos t\} = \frac{s^2 + 1}{(s^2 + 1)^2} - \frac{s^2 - 1}{(s^2 + 1)^2} = \frac{2}{(s^2 + 1)^2} . $$
Vậy $y = \frac12(\sin t - t\cos t)$. Kiểm tra: $y' = \frac12 t\sin t$, $y'' = \frac12(\sin t + t\cos t)$, và $y'' + y = \sin t$, với $y(0) = y'(0) = 0$. Số hạng $-\frac12 t\cos t$ tăng dần: lực tác động đúng tần số riêng.
:::

::: solution exr:lsys-picard-series
Quy nạp theo $k$: nếu $\mathbf{x}_k(t) = \sum_{j=0}^{k}\frac{t^jA^j}{j!}\mathbf{x}_0$ thì
$$ \mathbf{x}_{k+1}(t) = \mathbf{x}_0 + \int_0^t \sum_{j=0}^{k}\frac{s^jA^{j+1}}{j!}\mathbf{x}_0 \, ds = \mathbf{x}_0 + \sum_{j=0}^{k}\frac{t^{j+1}A^{j+1}}{(j+1)!}\mathbf{x}_0 , $$
chính là tổng riêng tiếp theo. Với $|t| \le T$, các số hạng bị chặn bởi $\frac{(T\lVert A \rVert)^j}{j!}\lVert \mathbf{x}_0 \rVert$, có tổng hội tụ, nên theo tiêu chuẩn Weierstrass các tổng riêng hội tụ đều trên $[-T, T]$, tới $e^{tA}\mathbf{x}_0$. Có thể đưa một giới hạn đều vào trong tích phân, nên giới hạn $\mathbf{x}$ thỏa $\mathbf{x}(t) = \mathbf{x}_0 + \int_0^t A\mathbf{x}(s) \, ds$. Hàm dưới dấu tích phân liên tục, nên theo định lý cơ bản của giải tích $\mathbf{x}' = A\mathbf{x}$, với $\mathbf{x}(0) = \mathbf{x}_0$. Điều này chứng minh sự tồn tại mà không cần @prop:lsys-exp-derivative.
:::

::: solution exr:lsys-node-proof
Trong tọa độ $\mathbf{x} = y_1\mathbf{v}_1 + y_2\mathbf{v}_2$, nghiệm là $c_1e^{\lambda_1 t}\mathbf{v}_1 + c_2e^{\lambda_2 t}\mathbf{v}_2$. Nếu $c_2 = 0$, quỹ đạo là một nửa của đường thẳng của $\mathbf{v}_1$ hoặc điểm $\mathbf{0}$. Cho $c_2 \ne 0$. Khi $t \to \infty$, $e^{-\lambda_2 t}\mathbf{x}(t) = c_1e^{(\lambda_1 - \lambda_2)t}\mathbf{v}_1 + c_2\mathbf{v}_2 \to c_2\mathbf{v}_2$, vì $\lambda_1 - \lambda_2 < 0$. Vậy $\mathbf{x}(t) \to \mathbf{0}$, và vectơ đơn vị $\mathbf{x}(t)/\lVert \mathbf{x}(t) \rVert$ dần tới $c_2\mathbf{v}_2/\lVert c_2\mathbf{v}_2 \rVert$: quỹ đạo đi vào tiếp xúc với đường thẳng của $\mathbf{v}_2$. Khi $t \to -\infty$ với $c_1 \ne 0$, $e^{-\lambda_1 t}\mathbf{x}(t) = c_1\mathbf{v}_1 + c_2e^{(\lambda_2 - \lambda_1)t}\mathbf{v}_2 \to c_1\mathbf{v}_1$, vì bây giờ $(\lambda_2 - \lambda_1)t \to -\infty$. Vậy $\lVert \mathbf{x}(t) \rVert \to \infty$ và hướng của nó dần tới hướng của $c_1\mathbf{v}_1$. Nếu $c_1 = 0$, quỹ đạo là một nửa của đường thẳng của $\mathbf{v}_2$, luôn song song với $\mathbf{v}_2$. Cùng phép tính cho $\mathbf{x}'(t) = c_1\lambda_1e^{\lambda_1 t}\mathbf{v}_1 + c_2\lambda_2e^{\lambda_2 t}\mathbf{v}_2$ cho thấy tiếp tuyến của quỹ đạo cũng dần tới hướng của $\mathbf{v}_2$ khi $t \to \infty$ và của $\mathbf{v}_1$ khi $t \to -\infty$.
:::

::: solution exr:lsys-companion
Quy nạp theo $n$. Với $n = 1$, $C = [-a_0]$ và $\det(x + a_0) = x + a_0$. Với $n > 1$, khai triển $\det(xI - C)$ theo cột đầu tiên, cột này có $x$ ở trên cùng, $a_0$ ở dưới cùng và các số không ở giữa. Định thức con của $x$ là $xI - C'$ với ma trận đồng hành $C'$ của $x^{n-1} + a_{n-1}x^{n-2} + \dots + a_1$, nên nó đóng góp $x(x^{n-1} + \dots + a_1)$. Định thức con của $a_0$ là của một ma trận tam giác dưới với $-1$ trên đường chéo, có định thức $(-1)^{n-1}$, và dấu của nó trong khai triển là $(-1)^{n+1}$. Vậy nó đóng góp $a_0$, và tổng là $p(x)$.

Nếu $C\mathbf{v} = \lambda\mathbf{v}$ thì $n - 1$ hàng đầu nói rằng $v_{k+1} = \lambda v_k$, nên $\mathbf{v} = v_1(1, \lambda, \dots, \lambda^{n-1})$. Mỗi không gian riêng có số chiều $1$. Một ma trận chéo hóa được đúng khi tổng số chiều của các không gian riêng của nó bằng $n$, ở đây nghĩa là có $n$ trị riêng phân biệt, tức là $n$ nghiệm phân biệt của $p$.
:::

::: solution exr:lsys-bounded
Cho $A = PJP^{-1}$ với dạng Jordan phức $J$. Các nghiệm thực bị chặn trên $[0, \infty)$ đúng khi $e^{tA}$ bị chặn, vì các cột của nó là nghiệm và mọi nghiệm đều là $e^{tA}\mathbf{x}_0$. Các ma trận $P$ và $P^{-1}$ cố định, nên điều này đúng khi và chỉ khi $e^{tJ}$ bị chặn, tức là khi hàm mũ của mỗi khối bị chặn. Với một khối cỡ $m$ có trị riêng $\lambda$, @eq:lsys-jordan-exp có các phần tử $e^{\lambda t}t^k/k!$ với $0 \le k < m$, có giá trị tuyệt đối $e^{t\operatorname{Re}\lambda}t^k/k!$. Nếu $\operatorname{Re}\lambda < 0$ thì chúng dần tới $0$. Nếu $\operatorname{Re}\lambda > 0$ thì chúng không bị chặn. Nếu $\operatorname{Re}\lambda = 0$ thì chúng là $t^k/k!$, bị chặn đúng khi $m = 1$.
:::

::: solution exr:lsys-putzer-general
Cho $g_k$ là tổng ở vế phải. Khi đó $g_1 = e^{\lambda_1 t}$. Với $k \ge 2$, $g_k(0) = \sum_j 1/\prod_{i \ne j}(\lambda_j - \lambda_i) = 0$: tổng này là hệ số cao nhất của đa thức bậc nhỏ hơn $k$ nội suy hằng số $1$ tại $\lambda_1, \dots, \lambda_k$ theo dạng Lagrange, và đa thức đó là hằng số $1$. Tiếp theo,
$$ g_k' - \lambda_k g_k = \sum_{j=1}^{k}\frac{(\lambda_j - \lambda_k)e^{\lambda_j t}}{\prod_{i \le k, i \ne j}(\lambda_j - \lambda_i)} = \sum_{j=1}^{k-1}\frac{e^{\lambda_j t}}{\prod_{i \le k-1, i \ne j}(\lambda_j - \lambda_i)} = g_{k-1} , $$
vì số hạng $j = k$ bằng không và thừa số $\lambda_j - \lambda_k$ triệt tiêu. Vậy $g_k$ là nghiệm của cùng phương trình tuyến tính cấp một như $r_k$, với cùng giá trị ban đầu, và $g_k = r_k$ theo tính duy nhất. Khi các điểm trùng nhau, tỉ sai phân trở thành tỉ sai phân hợp lưu, với đạo hàm thay cho hiệu: chẳng hạn $r_2 = te^{\lambda_1 t} = \frac{\partial}{\partial\lambda}e^{\lambda t}$ tại $\lambda = \lambda_1 = \lambda_2$. Các hàm $r_k$ phụ thuộc liên tục vào các $\lambda_j$, như các nghiệm tường minh của @eq:lsys-putzer-system cho thấy, nên trường hợp hợp lưu là giới hạn của trường hợp phân biệt.
:::

::: solution exr:lsys-dubious
$T = -18$ và $D = -1519 + 1536 = 17$, nên các trị riêng là $-1$ và $-17$, với các vectơ riêng $(1, 2)$ và $(3, 4)$. Với $P = \begin{bmatrix} 1 & 3 \\ 2 & 4 \end{bmatrix}$ và $P^{-1} = \begin{bmatrix} -2 & 3/2 \\ 1 & -1/2 \end{bmatrix}$,
$$ e^A = \begin{bmatrix} -2e^{-1} + 3e^{-17} & \frac32(e^{-1} - e^{-17}) \\ -4e^{-1} + 4e^{-17} & 3e^{-1} - 2e^{-17} \end{bmatrix} \approx \begin{bmatrix} -0.7358 & 0.5518 \\ -1.4715 & 1.1036 \end{bmatrix} . $$
Các số hạng là $A^k/k! = P\operatorname{diag}((-1)^k, (-17)^k)P^{-1}/k!$, và phần với $17^k/k!$ lớn nhất gần $k = 16$, ở đó $17^{16}/16! \approx 2.3 \cdot 10^6$; nhân với các phần tử của $(3, 4)^T(1, -\frac12)$, ta được các số hạng cỡ khoảng $9 \cdot 10^6$. Các số hạng đổi dấu luân phiên và triệt tiêu nhau đến các phần tử cỡ khoảng $1$. Mỗi số hạng mang một sai số làm tròn khoảng $10^{-16}$ nhân với độ lớn của nó, nên tổng có sai số khoảng $10^{-9}$, và chỉ khoảng $9$ trong $16$ chữ số là đúng. Một chương trình xác nhận sai số tương đối $2.7 \cdot 10^{-9}$. Phương pháp co giãn và bình phương chia $A$ cho $2^8$ để đưa chuẩn xuống dưới $\frac12$. Khi đó các số hạng của chuỗi giảm ngay từ đầu và không có sự triệt tiêu nào, và tám lần bình phương chỉ làm mất vài chữ số: cùng chương trình đó cho sai số tương đối $1.8 \cdot 10^{-13}$.
:::

::: solution exr:lsys-atlas
Một chương trình chọn bốn phần tử, tính $T$ và $D$, và gọi `Classify` với một dung sai nhỏ như $10^{-12}$. Trong các lần chạy với nhiều ma trận, khoảng một nửa là điểm yên ngựa, khoảng $32$ phần trăm là điểm tiêu và khoảng $18$ phần trăm là điểm nút. Tỉ lệ một nửa cho điểm yên ngựa suy ra từ tính đối xứng: đổi chỗ hai hàng của một ma trận giữ nguyên phân phối và đổi dấu $D$. Các tâm, các điểm nút hình sao và điểm nút suy biến, và các ma trận với $D = 0$ không bao giờ xuất hiện, vì chúng nằm trên trục $T = 0$, trên parabol $D = T^2/4$ hoặc trên đường thẳng $D = 0$. Đây là các tập có xác suất bằng không, và một ma trận ngẫu nhiên tránh được chúng. Đây là mặt đếm của nhận xét sau @thm:lsys-classification: các loại nằm trên biên dễ thay đổi dưới các thay đổi nhỏ.
:::

::: solution exr:lsys-lean
`NormedSpace.exp_zero` nói rằng hàm mũ của $0$ là $1$, và `Matrix.exp_diagonal` nói rằng hàm mũ của một ma trận đường chéo là ma trận đường chéo của các hàm mũ. Với khẳng định cuối, `Pi.exp_def` tính hàm mũ của một vectơ theo từng phần tử, `Real.exp_eq_exp_ℝ` đồng nhất `Real.exp` với `NormedSpace.exp`, và `fin_cases` kiểm tra hai phần tử.

```lean
open NormedSpace

example : NormedSpace.exp (0 : Matrix (Fin 2) (Fin 2) ℝ) = 1 :=
  NormedSpace.exp_zero

example (v : Fin 2 → ℝ) :
    NormedSpace.exp (Matrix.diagonal v) = Matrix.diagonal (NormedSpace.exp v) :=
  Matrix.exp_diagonal v

example (a b : ℝ) :
    NormedSpace.exp (Matrix.diagonal ![a, b]) =
      Matrix.diagonal ![Real.exp a, Real.exp b] := by
  rw [Matrix.exp_diagonal, Pi.exp_def, Real.exp_eq_exp_ℝ]
  congr 1
  funext i
  fin_cases i <;> rfl
```
:::
