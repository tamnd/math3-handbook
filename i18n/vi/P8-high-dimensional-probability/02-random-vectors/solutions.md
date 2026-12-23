---
title: "Lời giải"
source: content/P8-high-dimensional-probability/02-random-vectors/solutions.md
source_hash: "d2aca249"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rvd-opening
1. Hình cầu bán kính $1 - t$ chiếm phần $(1 - t)^{1000}$, và phần này bằng $\frac12$ khi $t = 1 - 2^{-1/1000} = 0.00069$.
2. Mật độ $r e^{-r^2/2}$ của $\lvert g \rvert$ đạt giá trị lớn nhất tại $r = 1$. Với một diện tích nhỏ cố định, $g$ có khả năng rơi nhiều nhất vào vùng quanh gốc tọa độ, nơi mật độ của $g$ lớn nhất. Một vành quanh bán kính $1$ có xác suất lớn hơn chỉ vì diện tích của nó lớn hơn.
:::

::: answer chk:rvd-norm
1. Độ dài đúng bằng $\sqrt n$, nên hiệu là $0$. Định lý đúng nhưng yếu: với $K = 1/\sqrt{\log 2}$, nó cho một cận không phụ thuộc vào $n$.
2. Bất đẳng thức Bernstein cho tổng của các $Y_i$. Trong @ex:rvd-mixture, các tọa độ không độc lập, và kết luận sai.
3. Áp dụng định lý cho $X/\sigma$, có các tọa độ với chuẩn không quá $K/\sigma$. Kết quả là $\big\lVert \lvert X \rvert - \sigma \sqrt n \big\rVert_{\psi_2} \le C \sigma (K/\sigma)^2 = C K^2 / \sigma$.
:::

::: answer chk:rvd-isotropic
1. Không. Tích của hai tọa độ là $\varepsilon^2 = 1$, nên phần tử $\Sigma_{12}$ là $1$. Hình chiếu lên $(1, -1)$ luôn bằng $0$.
2. $\mathbb{E} \lvert AX \rvert^2 = \mathbb{E} \operatorname{tr}(A X X^{\mathsf T} A^{\mathsf T}) = \operatorname{tr}(A A^{\mathsf T}) = \sum_{i,j} a_{ij}^2$.
3. Có thể có kỳ vọng $(1, 0, \ldots, 0)$: lấy $X_1 = 1$, và các dấu ngẫu nhiên độc lập cho các tọa độ khác. Không thể có kỳ vọng $(2, 0, \ldots, 0)$, vì khi đó $\mathbb{E}[X_1^2] \ge (\mathbb{E} X_1)^2 = 4$.
:::

::: answer chk:rvd-gallery
1. Hình lập phương của các dấu và vectơ Gauss.
2. Có. Tổng là $2 e_1 e_1^{\mathsf T} + 2 e_2 e_2^{\mathsf T} = 2 I_2$, nên $A = 2$ và $N = 4$, và $\sqrt2 \, u_J$ đẳng hướng.
3. Mặt cầu $S^0$ là $\{-1, 1\}$, và $\theta$ là một dấu ngẫu nhiên, tức là dấu của $g_1$.
:::

::: answer chk:rvd-sub-gaussian
1. Ta có $\langle X, x \rangle = X_1 \sum x_i$, và $\lvert \sum x_i \rvert$ không vượt quá $\sqrt n$ với một vectơ đơn vị, có dấu bằng khi $x = (1, \ldots, 1)/\sqrt n$. Vậy chuẩn là $\sqrt n \, \lVert X_1 \rVert_{\psi_2} = \sqrt{n / \log 2}$. Nhân tử $\sqrt n$ trong @eq:rvd-crude có thể xuất hiện thật.
2. $2 e^{-375 t^2} \le 10^{-6}$ đúng khi $t \ge \sqrt{\log(2 \cdot 10^6) / 375} = 0.197$.
3. Có. $\langle \xi g, x \rangle^2 \le 2 \langle g, x \rangle^2$, nên chuẩn không vượt quá $\sqrt2 \cdot \sqrt{8/3} < 2.31$. Vậy một vectơ đẳng hướng có chuẩn dưới Gauss bị chặn không nhất thiết có độ dài gần $\sqrt n$.
:::

::: answer chk:rvd-maxwell
1. Không. Vectơ $\theta$ nằm trên mặt cầu, là một tập có độ đo $0$ trong $\mathbb{R}^n$. Với $k = n - 1$, số mũ trong @eq:rvd-coordinates là $-\frac12$, nên mật độ lớn ở gần $\lvert y \rvert = 1$.
2. Mật độ là $\frac34 (1 - x^2)$ trên $[-1, 1]$, và $\mathbb{P}(\lvert \theta_1 \rvert \le \frac12) = 2 \cdot \frac34 \big( \frac12 - \frac1{24} \big) = \frac{11}{16} = 0.6875$.
3. $0.0316 = 1/\sqrt{1000}$, nên phần cần tìm là $\mathbb{P}(\lvert \sqrt n \, \theta_1 \rvert \le 1)$. Giá trị này gần với $\mathbb{P}(\lvert Z \rvert \le 1) = 0.683$ của một biến chuẩn tắc $Z$.
:::

::: answer chk:rvd-almost-orthogonal
1. Điều kiện $10^6 \le e^{n/400}$ cho $n \ge 400 \log(10^6)$, tức là $n \ge 5527$.
2. Cận hợp không cần tính độc lập. Cận này cộng xác suất của các biến cố xấu.
3. Các vectơ $\pm e_1, \ldots, \pm e_n$ có các tích $0$ và $-1$. Điều kiện $\langle x_i, x_j \rangle \le 0$ cho phép các vectơ đối nhau, và các vectơ này không trực giao.
:::

::: answer chk:rvd-grothendieck
1. Với $u = v$, góc là $0$. Các dấu không bao giờ khác nhau, và kỳ vọng là $\frac2\pi \cdot \frac\pi2 = 1$. Với $u = -v$, góc là $\pi$. Các dấu khác nhau hầu chắc chắn, và kỳ vọng là $-1$.
2. Cả hai đều là $n$. Mỗi số hạng $\langle u_i, v_i \rangle$ không vượt quá $1$, và các dấu $s_i = t_i$ đạt giá trị này.
3. Trong Bước 2. Đẳng thức $\arcsin \sin y = y$ chỉ đúng khi $\lvert y \rvert \le \frac\pi2$.
:::

::: answer chk:rvd-computing
1. Xác suất của một hình nón nhỏ các hướng tỉ lệ với lũy thừa bậc $n$ của khoảng cách từ gốc tọa độ đến biên của hình lập phương theo hướng đó. Khoảng cách này là $1$ với $e_1$ và $\sqrt n$ với một đỉnh. Vậy các hướng của các đỉnh xuất hiện quá thường xuyên.
2. Lấy $\theta$ có phân phối đều trên mặt cầu và $u$ có phân phối đều trên $[0, 1]$, độc lập với nhau. Trả về $(1 + (2^n - 1) u)^{1/n} \, \theta$, vì thể tích bên trong bán kính $r$ tỉ lệ với $r^n - 1$.
:::

## Bài tập

::: solution exr:rvd-cube
1. $\mathbb{E}[U_i^2] = \int_0^1 x^2 \, dx = \frac13$, nên $\mathbb{E} \lvert U \rvert^2 = \frac n3$. Các tọa độ độc lập và có kỳ vọng $0$, nên $\mathbb{E}[U U^{\mathsf T}] = \frac13 I_n$, và $s = \sqrt3$.
2. Các tọa độ của $sU$ bị chặn bởi $\sqrt3$, nên có thể áp dụng @thm:rvd-norm, và $\lvert sU \rvert - \sqrt n$ có chuẩn dưới Gauss với một cận không phụ thuộc vào $n$. Một đỉnh có độ dài $\sqrt{3n}$. Vậy gần như toàn bộ thể tích của $[-\sqrt3, \sqrt3]^n$ nằm trong một lớp vỏ mỏng quanh mặt cầu bán kính $\sqrt n$, xa các đỉnh và xa tâm.
:::

::: solution exr:rvd-diagonal
1. $\cos \alpha = \langle d, e_1 \rangle / \lvert d \rvert = 1/\sqrt n = 0.01$, nên $\alpha = 89.43$ độ.
2. Với một vectơ đơn vị $x$, các côsin là $x_1, \ldots, x_n$, với $\sum x_i^2 = 1$. Nếu mọi $\lvert x_i \rvert < 1/\sqrt n$ thì tổng nhỏ hơn $1$, vô lý. Vậy các đường chéo là những vectơ mà giá trị tuyệt đối lớn nhất của các côsin là nhỏ nhất có thể.
:::

::: solution exr:rvd-three-points
1. Gọi $W$ là ma trận $3 \times 3$ có các cột $\frac{1}{\sqrt3} (a_i, 1)$, trong đó $a_i$ chiếm hai hàng. Khi đó
$$ W W^{\mathsf T} = \frac13 \sum_i \begin{pmatrix} a_i a_i^{\mathsf T} & a_i \\ a_i^{\mathsf T} & 1 \end{pmatrix} = \begin{pmatrix} \Sigma & 0 \\ 0 & 1 \end{pmatrix} . $$
Vậy $X$ đẳng hướng khi và chỉ khi $W$ trực giao, tức là khi $W^{\mathsf T} W = I$. Các phần tử của $W^{\mathsf T} W$ là $\frac13 (\langle a_i, a_j \rangle + 1)$. Điều kiện là $\lvert a_i \rvert^2 = 2$ và $\langle a_i, a_j \rangle = -1$ với $i \ne j$: ba điểm trên đường tròn bán kính $\sqrt2$ với các góc có côsin $-\frac12$, tức là $120$ độ.
2. Nếu kỳ vọng là $0$ thì hai điểm và gốc tọa độ nằm trên một đường thẳng. Hình chiếu lên hướng trực giao bằng $0$, nên phân phối không đẳng hướng. Các điểm $\sqrt2 e_1$ và $\sqrt2 e_2$ với các xác suất $\frac12$ cho phân phối thứ tư của @prop:rvd-gallery, với kỳ vọng $\frac{1}{\sqrt2}(1, 1)$.
:::

::: solution exr:rvd-sum-isotropic
1. Do tính độc lập, $\mathbb{E}[X Y^{\mathsf T}] = \mu \nu^{\mathsf T}$. Ma trận là $2 I_n + \mu \nu^{\mathsf T} + \nu \mu^{\mathsf T}$.
2. Với $\mu = 0$, ma trận là $2 I_n$, nên $s = 1/\sqrt2$.
3. Trong số chiều $1$, ta cần $2 + 2 \mu \nu = 1$. Cho $X$ nhận các giá trị $0$ và $\sqrt2$ với các xác suất $\frac12$, và cho $-Y$ là một bản sao độc lập của $X$. Khi đó $\mathbb{E}[X^2] = 1$, $\mu = \frac{1}{\sqrt2} = -\nu$ và $\mu \nu = -\frac12$. Cụ thể, $X + Y$ là $\sqrt2$ hoặc $-\sqrt2$, mỗi giá trị với xác suất $\frac14$, và là $0$ trong trường hợp còn lại.
:::

::: solution exr:rvd-isotropic-proof
*Phần 1.* Theo @eq:rvd-sigma, điều kiện là $x^{\mathsf T} \Sigma x = \lvert x \rvert^2$ với mọi $x$. Điều kiện này đúng khi $\Sigma = I_n$. Ngược lại, công thức của bài tập cùng với điều kiện này cho $4 x^{\mathsf T} \Sigma y = \lvert x + y \rvert^2 - \lvert x - y \rvert^2 = 4 \langle x, y \rangle$ với mọi $x$ và $y$. Với $x = e_i$ và $y = e_j$, đây là $\Sigma_{ij} = \langle e_i, e_j \rangle$.

*Phần 2.* Ta có $\lvert X \rvert^2 = \operatorname{tr}(X X^{\mathsf T})$, và vết là một tổng hữu hạn các phần tử. Vậy $\mathbb{E} \lvert X \rvert^2 = \operatorname{tr} \Sigma = \operatorname{tr} I_n = n$.

*Phần 3.* Biến $\langle X, Y \rangle^2$ không âm và phân phối đồng thời là một tích, nên định lý Tonelli (@thm:fub-tonelli) cho phép lấy kỳ vọng theo $Y$ trước. Với $x$ cố định, $\mathbb{E} \langle x, Y \rangle^2 = \lvert x \rvert^2$ theo Phần 1. Vậy $\mathbb{E} \langle X, Y \rangle^2 = \mathbb{E} \lvert X \rvert^2 = n$ theo Phần 2.
:::

::: solution exr:rvd-whitening
1. $\mathbb{E}[A X (AX)^{\mathsf T}] = A \Sigma A^{\mathsf T} = (A \Sigma^{1/2}) (A \Sigma^{1/2})^{\mathsf T}$. Ma trận này là $I_n$ khi và chỉ khi $Q = A \Sigma^{1/2}$ trực giao, và khi đó $A = Q \Sigma^{-1/2}$.
2. Đặt $B = \Sigma^{1/2}$. Ma trận này xác định dương, với $\det B = \delta$. Các giá trị riêng $b_1, b_2$ của nó thỏa mãn $(b_1 + b_2)^2 = b_1^2 + b_2^2 + 2 b_1 b_2 = \operatorname{tr} \Sigma + 2 \delta$, nên $\operatorname{tr} B = \tau$. Định lý Cayley-Hamilton nói rằng $B^2 - \tau B + \delta I = 0$, và $B^2 = \Sigma$. Vậy $B = (\Sigma + \delta I)/\tau$.
3. $\det \Sigma = 4 - 2.25 = 1.75$, nên $\delta = 1.3229$ và $\tau = \sqrt{5 + 2.6458} = 2.7651$. Nghịch đảo của một ma trận đối xứng $2 \times 2$ có các hàng $(p, q)$ và $(q, r)$ có các hàng $(r, -q)$ và $(-q, p)$, chia cho định thức. Kết quả là
$$ \Sigma^{1/2} = \begin{pmatrix} 1.925 & 0.542 \\ 0.542 & 0.840 \end{pmatrix} , \qquad \Sigma^{-1/2} = \begin{pmatrix} 0.635 & -0.410 \\ -0.410 & 1.455 \end{pmatrix} . $$
:::

::: solution exr:rvd-variance-half
1. Tính lồi cho $\Gamma(\frac n2)^2 \le \Gamma(\frac{n-1}2) \, \Gamma(\frac{n+1}2) = \frac{2}{n-1} \, \Gamma(\frac{n+1}{2})^2$. Theo @eq:rvd-mean-length, $(\mathbb{E} \lvert g \rvert)^2 = 2 \, \Gamma(\frac{n+1}{2})^2 / \Gamma(\frac n2)^2 \ge n - 1$. Vậy $\operatorname{Var} \lvert g \rvert \le 1$. Với $n = 1$, phương sai là $1 - \frac2\pi$.
2. Với $z = \sqrt a$ và $a - 1 = (z-1)(z+1)$, vế trái là giá trị tuyệt đối của
$$ (z - 1) \Big( 1 - \frac{z+1}{2} + \frac{(z-1)(z+1)^2}{8} \Big) = (z-1)^2 \, \frac{(z+1)^2 - 4}{8} = \frac{(z-1)^3 (z+3)}{8} . $$
Vế phải là $\frac12 \lvert z - 1 \rvert^3 (z+1)^3$, và $z + 3 \le 3(z+1) \le 4 (z+1)^3$.
3. Các biến $Y_i = g_i^2 - 1$ có $\mathbb{E}[Y_i^2] = 2$ và $\mathbb{E}[Y_i^4] = 105 - 4 \cdot 15 + 6 \cdot 3 - 4 + 1 = 60$. Trong $\mathbb{E}[(\sum Y_i)^4]$ chỉ còn lại các số hạng có các chỉ số bằng nhau theo từng cặp, nên giá trị này là $60 n + 3 n(n-1) \cdot 4 = 12 n^2 + 48 n$. Chia cho $n^2$ và $n^4$, ta được hai công thức. Theo bất đẳng thức Cauchy-Schwarz
$$ \mathbb{E} \lvert a - 1 \rvert^3 \le \Big( \frac2n \cdot \frac{12 n^2 + 48 n}{n^4} \Big)^{1/2} \le \frac{C}{n^{3/2}} . $$
Phần 2 và $\mathbb{E}[a] = 1$ cho $\mathbb{E} \sqrt a = 1 - \frac{1}{4n} + \rho_n$ với $\lvert \rho_n \rvert \le C n^{-3/2}$. Vậy $(\mathbb{E} \lvert g \rvert)^2 = n (\mathbb{E} \sqrt a)^2 = n - \frac12 + \rho_n'$ với $\lvert \rho_n' \rvert \le C n^{-1/2}$, và $\operatorname{Var} \lvert g \rvert = n - (\mathbb{E} \lvert g \rvert)^2 \to \frac12$.
:::

::: solution exr:rvd-archimedes
1. Với $n = 3$ và $k = 1$, số mũ trong @eq:rvd-coordinates là $0$, nên mật độ là hằng số trên $[-1, 1]$. Một đới cầu có chiều cao $h$ có xác suất $\frac h2$, và diện tích của nó là $\frac h2 \cdot 4\pi = 2 \pi h$.
2. Các mặt phẳng ở các độ cao $\pm \sin 30^\circ = \pm \frac12$, nên $h = 1$ và phần cần tìm là $\frac12$. Một nửa bề mặt nằm trong đai này.
3. Số mũ $\frac{n-3}{2}$ chỉ âm khi $n = 2$, khi đó mật độ của $\theta_1$ là $\frac{1}{\pi \sqrt{1 - x^2}}$. Với $n = 1$, toàn bộ khối lượng nằm ở hai đầu.
:::

::: solution exr:rvd-two-random
1. Các vectơ $\sqrt n \, \theta$ và $\sqrt n \, \theta'$ độc lập và đẳng hướng. Phần 3 của @prop:rvd-isotropic cho $n^2 \, \mathbb{E} \langle \theta, \theta' \rangle^2 = n$.
2. Theo bất đẳng thức Markov cho bình phương, $\mathbb{P}(\lvert \langle \theta, \theta' \rangle \rvert \ge 2/\sqrt n) \le \frac14$. Với $\theta'$ cố định, cận sau @eq:rvd-density-bound cho $\mathbb{P}(\lvert \langle \theta, \theta' \rangle \rvert \le \frac{1}{2 \sqrt n}) \le 0.4$, và định lý Tonelli cho cùng cận đó với $\theta'$ ngẫu nhiên. Phần còn lại có xác suất ít nhất là $1 - 0.25 - 0.4 = 0.35$.
3. Với $n = 2$, mật độ có số mũ $-\frac12$ và không lớn nhất tại $0$, nên không bị chặn bởi $c_2$. Góc giữa $\theta$ và $\theta'$ có phân phối đều trên $[0, \pi]$. Vậy xác suất là $\frac2\pi \arcsin \frac{1}{2 \sqrt2} = 0.230$.
:::

::: solution exr:rvd-basis-norm
1. Cho $s > 0$. Với một vectơ đơn vị $x$ và $y_i = x_i^2$, kỳ vọng là $F(y) = \frac1n \sum_i e^{n y_i / s^2}$. Đây là một hàm lồi trên đơn hình $\{ y_i \ge 0, \sum y_i = 1 \}$. Một điểm của đơn hình là trung bình của các đỉnh với các trọng số $y_i$, nên $F$ không vượt quá giá trị lớn nhất trong các giá trị của nó tại các đỉnh. Mọi đỉnh đều cho $\frac1n (e^{n/s^2} + n - 1)$. Giá trị này không vượt quá $2$ khi và chỉ khi $e^{n/s^2} \le n + 1$, tức là $s \ge \sqrt{n/\log(n+1)}$.
2. Từ $n \ge \frac12 e^{n/K^2}$ ta được $K \ge \sqrt{n / \log(2n)}$. Tỉ số của hai số này tiến tới $1$. Vậy cơ sở có chuẩn gần như nhỏ nhất có thể đối với một phân phối đẳng hướng trên $n$ điểm.
3. Các điểm $\pm \sqrt n \, e_i$ với các xác suất bằng nhau. Dấu không làm thay đổi $\langle X, x \rangle^2$, nên ma trận các mômen cấp hai và chuẩn vẫn như cũ.
:::

::: solution exr:rvd-small-ball
1. $\mathbb{E} e^{-\lambda X_i^2} \le M \int_{\mathbb{R}} e^{-\lambda x^2} \, dx = M \sqrt{\pi/\lambda}$.
2. Biến cố là $\sum X_i^2 \le t^2 n$. Bất đẳng thức Markov cho $\exp(-\lambda \sum X_i^2)$ và tính độc lập cho
$$ \mathbb{P}(\lvert X \rvert \le t \sqrt n) \le e^{\lambda t^2 n} \prod_{i=1}^n \mathbb{E} e^{-\lambda X_i^2} \le \big( e^{\lambda t^2} M \sqrt{\pi/\lambda} \big)^n . $$
Với $\lambda = \frac{1}{2 t^2}$, biểu thức trong ngoặc là $\sqrt e \, M \sqrt{2 \pi} \, t$. Với vectơ Gauss, $M = 1/\sqrt{2\pi}$, và $t = 0.1$ cho $(0.1 \sqrt e)^n = 0.165^n$. Trong @eq:rvd-norm-tail, độ lệch là $0.9 \sqrt n$ và $K^4 = \frac{64}{9}$, nên cận chỉ là $2 e^{-0.0046 n}$. Khi $t$ nhỏ dần, cận mới tiến tới $0$, còn cận cũ thì không.
3. Trong @ex:rvd-sparse, $\mathbb{P}(\lvert X \rvert = 0) = (1 - p)^n > 0$. Vậy với mọi $M$, xác suất lớn hơn $(C M t)^n$ khi $t$ đủ nhỏ.
:::

::: solution exr:rvd-ball
1. Theo @alg:rvd-sphere, $U = u^{1/n} \theta$ với $\mathbb{P}(\lvert U \rvert \le \rho) = \rho^n$, nên $\mathbb{E} \lvert U \rvert^2 = \int_0^1 \rho^2 \, n \rho^{n-1} \, d\rho = \frac{n}{n+2}$. Các nhân tử $u^{1/n}$ và $\theta$ độc lập, nên $\mathbb{E}[U U^{\mathsf T}] = \frac{n}{n+2} \cdot \frac1n I_n$, và $X$ đẳng hướng.
2. Với một vectơ đơn vị $x$, $\lvert \langle X, x \rangle \rvert \le \sqrt{n+2} \; \lvert \langle \theta, x \rangle \rvert = \sqrt{\frac{n+2}{n}} \; \lvert \langle \sqrt n \, \theta, x \rangle \rvert$. Chuẩn tăng theo giá trị tuyệt đối, nên theo @thm:rvd-sphere, chuẩn không vượt quá $\sqrt{\frac{n+2}{n}} \sqrt{\frac83} \le \sqrt3 \sqrt{\frac83} = \sqrt8$.
:::

::: solution exr:rvd-five-cycle
1. Hai vectơ ứng với hai đỉnh kề nhau tạo thành góc $\frac{4\pi}{5}$, tức là $144$ độ. Tổng là $5 \cdot \frac{1 - \cos 144^\circ}{2} = 4.5225$.
2. Gọi $G$ là ma trận kề. Tổng theo các cạnh là $\sum \langle u_i, u_j \rangle = \frac12 \sum_{i,j} G_{ij} \langle u_i, u_j \rangle$. Với mỗi tọa độ của các vectơ, dạng toàn phương của $G$ ít nhất bằng giá trị riêng nhỏ nhất nhân với tổng các bình phương. Vậy tổng ít nhất là $\frac12 \cdot 2 \cos \frac{4\pi}{5} \cdot 5 = 5 \cos \frac{4\pi}{5}$, và $M_v \le \frac52 (1 - \cos \frac{4\pi}{5})$, là giá trị trong phần 1. Các giá trị riêng của $G$ là $2 \cos \frac{2 \pi k}{5}$, với các vectơ riêng $(e^{2 \pi i k j / 5})_j$, và giá trị nhỏ nhất ứng với $k = 2$.
3. Theo @lem:rvd-sign-identity, mỗi cạnh bị cắt với xác suất $\frac{144}{180}$, nên kỳ vọng là $5 \cdot \frac45 = 4$. Một lát cắt của một chu trình có một số chẵn cạnh, vì sau một vòng ta trở lại phần ban đầu. Vậy $M \le 4$, và có một lát cắt với $4$ cạnh. Cả hai tỉ số đều là $4/4.5225 = 0.8845$. Giá trị của lát cắt đã làm tròn không bao giờ lớn hơn $4$ và có kỳ vọng $4$, nên nó bằng $4$ hầu chắc chắn.
:::

::: solution exr:rvd-psd-grothendieck
1. Vì $B$ nửa xác định dương, $b_{ij} = \sum_k w_{ki} w_{kj}$ với ma trận $W = B^{1/2}$. Vậy $\sum a_{ij} b_{ij} = \sum_k \big( \sum_{i,j} a_{ij} w_{ki} w_{kj} \big)$, và mỗi biểu thức trong ngoặc là một giá trị của dạng toàn phương của $A$.
2. Lấy $g$ trong không gian sinh bởi các $u_i$ và $s_i = \operatorname{sgn} \langle g, u_i \rangle$. Theo @lem:rvd-sign-identity
$$ 1 \ge \mathbb{E} \sum_{i,j} a_{ij} s_i s_j = \frac2\pi \sum_{i,j} a_{ij} \arcsin \langle u_i, u_j \rangle . $$
Hàm arcsin có khai triển $\arcsin s = s + \sum_{q \ge 3, \text{ lẻ}} \gamma_q s^q$ với $\gamma_q > 0$, và chuỗi hội tụ khi $\lvert s \rvert \le 1$. Theo @eq:rvd-tensor-power, ma trận $(\langle u_i, u_j \rangle^q)_{i,j}$ là một ma trận các tích trong, nên nó nửa xác định dương. Phần 1 cho thấy mỗi số hạng với $q \ge 3$ thêm vào một số không âm. Vậy $\sum a_{ij} \arcsin \langle u_i, u_j \rangle \ge \sum a_{ij} \langle u_i, u_j \rangle$.
3. Trên các họ gồm $N$ vectơ, $(u, v) \mapsto \sum a_{ij} \langle u_i, v_j \rangle$ là một dạng song tuyến tính đối xứng, và nó nửa xác định dương: hãy áp dụng dạng toàn phương của $A$ cho từng tọa độ. Bất đẳng thức Cauchy-Schwarz chặn giá trị tuyệt đối của dạng này bởi căn của tích các giá trị tại $(u, u)$ và $(v, v)$, và mỗi giá trị này không vượt quá $\frac\pi2$ theo phần 2.
:::

::: solution exr:rvd-frame
1. Theo @eq:rvd-frame, $x = \frac1A \sum \langle x, u_i \rangle u_i$. Vậy các $u_i$ sinh ra $\mathbb{R}^n$, và $N \ge n$.
2. Sai số là $\frac1A \sum z_i u_i$. Các $z_i$ không tương quan, nên kỳ vọng của bình phương sai số là $\frac{\sigma^2}{A^2} \sum \lvert u_i \rvert^2 = \frac{\sigma^2}{A^2} \, nA = \frac{n \sigma^2}{A}$. Với các vectơ đơn vị, $A = \frac Nn$, và kỳ vọng là $\frac{n^2 \sigma^2}{N}$. Một cơ sở trực chuẩn cho $n \sigma^2$, nên nhờ các vectơ thừa ra, sai số giảm $\frac Nn$ lần.
3. Hệ thức @eq:rvd-frame với $x = u_j$ cho $A \lvert u_j \rvert^2 = \sum_i \langle u_j, u_i \rangle^2 \ge \lvert u_j \rvert^4$, nên $\lvert u_j \rvert^2 \le A$. Các số còn lại cho
$$ \sum_{i \ne j} \langle x, u_i \rangle u_i = (A I_n - u_j u_j^{\mathsf T}) \, x . $$
Ma trận này có giá trị riêng $A - \lvert u_j \rvert^2$ theo hướng của $u_j$ và $A$ theo các hướng trực giao. Nếu $\lvert u_j \rvert^2 < A$ thì ma trận khả nghịch, và ta biết $x$. Nếu $\lvert u_j \rvert^2 = A$ thì bất đẳng thức ở trên là một đẳng thức, nên $\langle u_j, u_i \rangle = 0$ với mọi $i \ne j$. Khi đó các số còn lại là như nhau với $x$ và với $x + u_j$.
:::

::: solution exr:rvd-total-variation
*Phần 1.* Tích phân của $\lvert f_n - \varphi_k \rvert$ không vượt quá $2$, nên cận đúng khi $n < 20k$. Cả hai mật độ có tích phân $1$, nên
$$ \int \lvert f_n - \varphi_k \rvert = 2 \int (f_n - \varphi_k)_+ = 2 \int \varphi_k \Big( \frac{f_n}{\varphi_k} - 1 \Big)_+ \le 2 \Big( \sup \frac{f_n}{\varphi_k} - 1 \Big) . $$

*Phần 2.* Cho $n \ge 20k$ và đặt $m = \frac{n-k-2}{2} > 0$. Khi đó $h'(s) = \frac12 - \frac{m}{n-s}$ bằng $0$ khi $n - s = 2m$, tức là khi $s = k + 2$. Đạo hàm cấp hai là $h''(s) = - \frac{m}{(n-s)^2} < 0$, nên $h$ đạt giá trị lớn nhất tại $s_0$. Với $s \le \frac n2$, $\lvert h''(s) \rvert \le \frac n2 \cdot \frac{4}{n^2} = \frac2n$. Ngoài ra, $s_0 \le 3k \le \frac{3n}{20}$ nằm trong $[0, \frac n2]$. Công thức Taylor tại $s_0$ cho ta khẳng định cần chứng minh.

*Phần 3.* Theo @prop:rvd-coordinates, $f_n(x) / \varphi_k(x) = b \, e^{h(\lvert x \rvert^2)}$ với một hằng số $b$. Tích phân của $f_n$ là $1$, nên $b \, \mathbb{E} e^{h(S)} = 1$, và cận trên đúng là $b \, e^{h(s_0)} = 1 / \mathbb{E} e^{h(S) - h(s_0)}$. Dùng $e^y \ge 1 + y$ và Phần 2, ta được
$$ \mathbb{E} e^{h(S) - h(s_0)} \ge \mathbb{E} \Big[ \Big( 1 - \frac{(S - s_0)^2}{n} \Big) \mathbf{1}\{ S \le \tfrac n2 \} \Big] \ge 1 - \mathbb{P}\big( S > \tfrac n2 \big) - \frac{2k+4}{n} . $$
Ở đây $S$ là một tổng của $k$ bình phương của các biến chuẩn, với kỳ vọng $k$ và phương sai $2k$, nên $\mathbb{E}[(S - k - 2)^2] = 2k + 4 \le 6k$. Bất đẳng thức Chebyshev với $\frac n2 - k \ge \frac{9n}{20}$ và $n \ge 20$ cho
$$ \mathbb{P}\big( S > \tfrac n2 \big) \le \frac{2k \cdot 400}{81 n^2} \le \frac{k}{2n} . $$
Vậy kỳ vọng ít nhất là $1 - w$ với $w = 6.5 \, \frac kn \le 0.325$. Tích phân không vượt quá $2 \big( \frac{1}{1-w} - 1 \big) = \frac{2w}{1-w} \le \frac{13}{0.675} \cdot \frac kn \le 20 \, \frac kn$.

*Phần 4.* Cho $X_1, X_2, \ldots$ là một dãy sao cho phân phối của $X^{(n)} = (X_1, \ldots, X_n)$ bất biến dưới các phép quay với mọi $n$. Ta chứng tỏ cả dãy là một hỗn hợp: lấy $r \ge 0$ theo một phân phối $\mu$ nào đó, rồi lấy các biến độc lập có phân phối $N(0, r^2)$.

*Độ dài và hướng.* Cho $\theta$ có phân phối đều trên $S^{n-1}$ và độc lập với $X = X^{(n)}$. Do tính bất biến, $\mathbb{E} \, e^{i \langle \xi, X \rangle}$ chỉ phụ thuộc vào $\lvert \xi \rvert$, nên có thể thay $\xi$ bằng $\lvert \xi \rvert \theta$. Với $X$ cố định, biến $\langle \theta, X \rangle$ có phân phối của $\lvert X \rvert \, \theta_1$, và với $\xi$ cố định, biến $\langle \xi, \theta \rangle$ có phân phối của $\lvert \xi \rvert \, \theta_1$. Vậy
$$ \mathbb{E} \, e^{i \langle \xi, X \rangle} = \mathbb{E} \, e^{i \lvert \xi \rvert \langle \theta, X \rangle} = \mathbb{E} \, e^{i \lvert \xi \rvert \lvert X \rvert \theta_1} = \mathbb{E} \, e^{i \langle \xi , \lvert X \rvert \theta \rangle} . $$
Theo @prop:chf-vector-uniqueness, $X$ có phân phối của $\lvert X \rvert \, \theta$, trong đó $\theta$ độc lập với $\lvert X \rvert$. Độ dài được phép bằng $0$.

*Hỗn hợp với $n$ hữu hạn.* Gọi $\mu_n$ là phân phối của $r_n = \lvert X^{(n)} \rvert / \sqrt n$, và gọi $Z$ là một vectơ Gauss chuẩn tắc trong $\mathbb{R}^k$. Cho $n > k$. Với một giá trị cố định $r$ của $r_n$, vectơ $(X_1, \ldots, X_k)$ có phân phối của $k$ tọa độ đầu tiên của $r \sqrt n \, \theta$. Theo Phần 3 và định lý Tonelli, với mọi hàm Borel $f$ trên $\mathbb{R}^k$ có $\lvert f \rvert \le 1$
$$ \Big\lvert \mathbb{E} f(X_1, \ldots, X_k) - \int \mathbb{E} f(rZ) \, d\mu_n(r) \Big\rvert \le \frac{40 k}{n} . $$

*Không có khối lượng nào bị mất.* Lấy $k = 1$ và $a > 0$. Nếu $r_n > a$ và $\lvert Z \rvert > 1$ thì $r_n \lvert Z \rvert > a$, và $\mathbb{P}(\lvert Z \rvert > 1) = 0.317 > \frac14$. Vậy cận vừa rồi, với $f$ là hàm chỉ thị của $\lvert x \rvert > a$, cho
$$ \mathbb{P}(\lvert X_1 \rvert > a) \ge \tfrac14 \, \mathbb{P}(r_n > a) - \frac{40}{n} . $$
Ở đây $\mathbb{P}(\lvert X_1 \rvert > a) \to 0$ khi $a \to \infty$, và xác suất này không phụ thuộc vào $n$. Vậy họ các phân phối $\mu_n$ là chặt. Theo định lý Prokhorov (@thm:wconv-prokhorov), một dãy con hội tụ yếu đến một phân phối $\mu$ trên $[0, \infty)$.

*Giới hạn.* Cho $f$ liên tục với $\lvert f \rvert \le 1$. Theo định lý hội tụ bị trội, $r \mapsto \mathbb{E} f(rZ)$ liên tục, và hàm này bị chặn. Vậy dọc theo dãy con, cận ở trên cho $\mathbb{E} f(X_1, \ldots, X_k) = \int \mathbb{E} f(rZ) \, d\mu(r)$. Phân phối $\mu$ không phụ thuộc vào $k$, nên đẳng thức này đúng với mọi $k$, và đó là khẳng định cần chứng minh.

*Bài báo.* Định lý trong đó nói về các dãy hữu hạn: nếu phân phối của $n$ biến bất biến dưới các phép quay thì phân phối của $k$ biến đầu tiên là một hỗn hợp, với sai số cỡ $k/n$. Bước thứ hai ở trên chứng minh điều này với hằng số $40$. Chúng tôi trích dẫn mà không chứng minh cận tốt hơn @eq:rvd-diaconis-freedman và việc cỡ $k/n$ là đúng.
:::

::: solution exr:rvd-greedy
1. Với hạt giống $1$, hàm giữ $108$, $161$ và $214$ vectơ. Mỗi khi số lần thử tăng $10$ lần, có thêm khoảng $53$ vectơ, nên số vectơ tăng như lôgarit: càng giữ nhiều vectơ thì xác suất để một vectơ mới phù hợp càng nhỏ.
2. Mệnh đề cho $e^{50 \cdot 0.09 / 4} = 3.08$, nên $N = 3$. Một lý do là cận đuôi, $2 e^{-2.25} = 0.21$ cho một cặp, trong khi xác suất đúng là $0.032$. Ngay cả với số đúng này, cận hợp vẫn chỉ cho $N = 8$. Phần mất nhiều nhất là do yêu cầu $N$ vectơ ngẫu nhiên đầu tiên không có một cặp xấu nào. Phép tìm kiếm tham lam loại bỏ các vectơ xấu.
3. Trong số chiều $1$, mọi tích đều là $\pm 1$. Với $\varepsilon = 0.1$ và $n = 50$, một tích điển hình là $1/\sqrt{50} = 0.14$, đã quá lớn, nên hầu như mọi vectơ mới đều bị loại. Với $10000$ lần thử, chỉ $12$ vectơ được giữ, trong khi một cơ sở trực chuẩn có $50$ vectơ. Theo @ex:rvd-rank, không phương pháp nào tìm được nhiều hơn $\frac{50}{1 - 50 \cdot 0.01} = 100$ vectơ.
:::

::: solution exr:rvd-lean-trace
Bình phương của chuẩn là $\sum_i X_i^2$. Tích phân của tổng là tổng của các tích phân, vì mỗi $X_i^2$ khả tích. Kết quả là vết của ma trận trong `hiso`:

```lean
open MeasureTheory

example {Ω : Type*} {mΩ : MeasurableSpace Ω} {P : Measure Ω} {n : ℕ}
    {X : Ω → EuclideanSpace ℝ (Fin n)}
    (hint : ∀ i, Integrable (fun ω ↦ X ω i * X ω i) P)
    (hiso : (Matrix.of fun i j ↦ ∫ ω, X ω i * X ω j ∂P) = (1 : Matrix (Fin n) (Fin n) ℝ)) :
    ∫ ω, ‖X ω‖ ^ 2 ∂P = n := by
  have h : ∫ ω, ‖X ω‖ ^ 2 ∂P
      = Matrix.trace (Matrix.of fun i j ↦ ∫ ω, X ω i * X ω j ∂P) := by
    simp only [EuclideanSpace.real_norm_sq_eq, Matrix.trace, Matrix.diag, Matrix.of_apply]
    simp only [pow_two]
    exact integral_finsetSum _ fun i _ ↦ hint i
  rw [h, hiso, Matrix.trace_one, Fintype.card_fin]
```

Giả thiết `hint` làm cho chứng minh ngắn hơn, nhưng nó suy ra từ `hiso`. Trong Lean, tích phân của một hàm không khả tích có giá trị $0$, còn các phần tử trên đường chéo là $1$.
:::
