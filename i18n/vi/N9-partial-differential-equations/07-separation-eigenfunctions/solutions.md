---
title: "Lời giải"
source: content/N9-partial-differential-equations/07-separation-eigenfunctions/solutions.md
source_hash: "33eec7fc"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:psv-rod
1. Từ $X T' = X'' T - XT$ ta được $X = \sin kx$ và $T' = -(k^2 + 1) T$. Vậy các tích là $e^{-(k^2 + 1)t} \sin kx$, $k \ge 1$, sai khác một thừa số.
2. Cần thời gian $4\tau$. Hàm $u(\frac x2, \frac t4)$ giải phương trình trên thanh dài hơn.
3. Ở Phần 2: thác triển lẻ $G$ chỉ liên tục khi có các giá trị này, và định lý Fejér cần một hàm $G$ liên tục để có hội tụ đều.
4. Không. Điều kiện góc $g'' = 0$ không thỏa mãn, vì $g'' = -2$ tại cả hai đầu.
:::

::: answer chk:psv-rectangles
1. Đó là $50$, với $(m, k) = (1, 7)$, $(5, 5)$ và $(7, 1)$. Không số nào nhỏ hơn là tổng của hai bình phương dương theo ba cách, kể cả thứ tự.
2. Các trị riêng là $\pi^2 \big( \frac{m^2}{4} + k^2 \big)$. Ba trị riêng đầu tiên là $\frac{5\pi^2}{4} = 12.34$, $2\pi^2 = 19.74$ và $\frac{13\pi^2}{4} = 32.08$.
3. Với mỗi $p$ có một tập có độ đo không gồm các điểm $x_n$ phải bỏ đi. Hợp của một họ đếm được các tập có độ đo không là một tập có độ đo không.
:::

::: answer chk:psv-disc
1. Các số $\frac{j_{m,k}^2}{4}$ cho $1.4458$ (đơn), $3.6705$ (kép) và $6.5937$ (kép).
2. Với mỗi $\lambda$, phương trình có hai nghiệm độc lập, và một tổ hợp của chúng bằng $0$ tại $r = 1$. Vậy nếu không có điều kiện này thì mọi $\lambda$ đều được phép. Chứng minh dùng nó ở Bước 3, để loại $f_2$.
3. Hệ số bằng $\int_0^1 J_0(jr) \, r \, dr = \frac{J_1(j)}{j}$ chia cho $\frac12 J_1(j)^2$. Vậy $1 = \sum_k \frac{2}{j_{0,k} J_1(j_{0,k})} J_0(j_{0,k} r)$ trong $L^2$.
4. Các tần số tỉ lệ với $\frac1a$. Vậy chúng là $50$ Hz và $1.5933 \cdot 50 = 79.7$ Hz.
:::

::: answer chk:psv-sphere
1. Có $1 + 3 + 5 + 7 = 16$ hàm.
2. Ta có $x_3^2 = \frac13 + \big( x_3^2 - \frac13 \big)$. Trên $S$, phần thứ hai bằng $\frac13 (2x_3^2 - x_1^2 - x_2^2)$, có bậc $2$.
3. Đa thức $x_1 x_2$ điều hòa, nên $u(x) = x_1 x_2$.
4. Hàm $g - \frac12$ lẻ theo độ cao, còn $P_l$ chẵn khi $l$ chẵn. Vậy tích phân của tích hai hàm bằng $0$.
:::

::: answer chk:psv-general
1. Không. Theo @eq:psv-gradient, gradient của nó bằng $0$, nên $D(u, u) = 0$, trái với @eq:psv-poincare.
2. Chỉ điều kiện về các bản tịnh tiến. Các hàm $R^{1 - n/2} v(x/R)$ đều có cùng $D$, và chuẩn của chúng tăng như $R$. Các bản dịch chuyển của một hàm không có chặn chung cho phần đuôi.
3. Ta có $\lambda_1 = \lambda_2 = j_{0,1}^2 = 5.7832$, mỗi hình tròn cho một trị riêng. Vậy @prop:psv-first cần một tập liên thông.
4. Nó điều hòa. Vậy bổ đề Weyl, tính chất giá trị trung bình và nguyên lý cực đại mạnh áp dụng được cho nó.
:::

::: answer chk:psv-evolution
1. Số hạng đầu tiên có $c_k \ne 0$.
2. Có. Với $g = \varphi_1$ thì dấu bằng xảy ra.
3. Khi $\tau = 0$, các thừa số $\lambda_k^{2j} e^{2\varepsilon\sqrt{\lambda_k}}$ không bị chặn. Giá trị ban đầu $g$ không nhất thiết trơn.
:::

::: answer chk:psv-minmax
1. Ta có $\frac{2\pi^2}{4} = 4.93 \le \lambda_1 \le \frac{5\pi^2}{4} = 12.34$.
2. Không gian sinh bởi các $\varphi_i$ với $i$ lớn có cực tiểu lớn, nên cực đại theo $E$ của cực tiểu sẽ bằng $\infty$.
3. Không, mọi thương đều ít nhất bằng $\lambda_1$. Một chặn dưới đến từ một tập lớn hơn hoặc từ bất đẳng thức Poincaré.
:::

::: answer chk:psv-weyl
1. Luật dự đoán $\frac{\omega_3^2}{(2\pi)^3} \lambda^{3/2} = \frac{2}{9\pi} \lambda^{3/2} \approx 0.0707 \, \lambda^{3/2}$ trị riêng.
2. Hàm $u$ không nhất thiết bằng $0$ trên các mặt của một hình lập phương ngoài. Phép tích phân từng phần @eq:psv-by-parts đặt hàm sin ở phía của $\nabla u$, nên không có số hạng biên, và nó dẫn tới các hệ số côsin của $u$.
3. Ở Bước 4, để có $|\overline U| = |U|$.
4. Trước hết là $\lambda \to \infty$. Với $\lambda$ cố định và $a$ nhỏ, không hình lập phương nào có trị riêng dưới $\lambda$, và chặn dưới bằng $0$.
:::

::: answer chk:psv-computing
1. Bất đẳng thức $0.16^s \le 10^{-6}$ đúng khi $s \ge 7.54$, nên cần $8$ bước.
2. Ta được $\frac{4 \cdot 19.69866 - 19.57739}{3} = 19.73908$, so với $2\pi^2 = 19.73921$.
:::

## Bài tập

::: solution exr:psv-rod-two
Giá trị ban đầu là một tổng hữu hạn của các sóng, nên $u = e^{-t} \sin x + 3 e^{-4t} \sin 2x$. Tỉ số giữa hai biên độ là $3e^{-3t}$. Tỉ số này bằng $0.01$ khi $t = \frac13 \ln 300 = 1.901$.
:::

::: solution exr:psv-square-five
Các trị riêng là $\pi^2 (m^2 + k^2)$. Các tổng là $2$, $5$, $8$, $10$, $13$ với các bội $1$, $2$, $1$, $2$, $2$, lần lượt từ $(1,1)$; $(1,2)$, $(2,1)$; $(2,2)$; $(1,3)$, $(3,1)$; $(2,3)$, $(3,2)$. Các giá trị là $19.74$, $49.35$, $78.96$, $98.70$, $128.30$. Không còn trị riêng nào khác trong khoảng này, vì $(1, 4)$ cho $17$ và $(3, 3)$ cho $18$.
:::

::: solution exr:psv-disc-data
Ta có $\cos^2\theta = \frac12 + \frac12 \cos 2\theta$, nên $u = \frac12 + \frac12 r^2 \cos 2\theta = \frac12 (1 + x^2 - y^2)$.

Đặt $a_m = \frac1\pi \int_0^{2\pi} g \cos m\theta \, d\theta$ và $b_m = \frac1\pi \int_0^{2\pi} g \sin m\theta \, d\theta$. Nghiệm là
$$ u = \frac{a_0}{2} + \sum_{m=1}^\infty r^m (a_m \cos m\theta + b_m \sin m\theta) . $$
Các hệ số không vượt quá $2 \max |g|$, nên với $r \le \rho < 1$, chuỗi và các chuỗi đạo hàm của nó hội tụ như $\sum m^j \rho^m$, và $u$ điều hòa. Thay các tích phân vào và tính tổng chuỗi hình học $1 + 2 \sum r^m \cos m(\theta - \varphi) = \frac{1 - r^2}{1 - 2r\cos(\theta - \varphi) + r^2}$. Đây là công thức Poisson, nên @thm:pgn-dirichlet-ball cho các giá trị biên.
:::

::: solution exr:psv-p2
Từ $P_2(c) = \frac12 (3c^2 - 1)$ ta được $r^2 P_2 = \frac12 (3z^2 - r^2) = \frac12 (2z^2 - x^2 - y^2)$. Toán tử Laplace của nó bằng $\frac12 (4 - 2 - 2) = 0$. Từ $P_3(c) = \frac12 (5c^3 - 3c)$ ta được $r^3 P_3 = \frac12 (5z^3 - 3z r^2) = \frac12 (2z^3 - 3zx^2 - 3zy^2)$.

Trên mặt cầu ta có $z^2 = \frac13 + \frac23 P_2$. Vậy $u = \frac13 + \frac23 r^2 P_2 = \frac13 + z^2 - \frac{r^2}{3}$.
:::

::: solution exr:psv-insulated
Gọi $G$ là thác triển chẵn của $g$ với chu kỳ $2L$. Hàm này liên tục. Đặt $a_k = \frac2L \int_0^L g \cos \frac{k\pi x}{L} \, dx$ và
$$ u(x, t) = \frac{a_0}{2} + \sum_{k=1}^\infty a_k e^{-(k\pi/L)^2 t} \cos \frac{k\pi x}{L} \quad (t > 0) , \qquad u(x, 0) = g(x) . $$
Với $t \ge \tau > 0$, mọi chuỗi đạo hàm đều hội tụ đều, như trong Phần 1 của chứng minh @thm:psv-rod. Vậy $u_t = u_{xx}$, và $u_x = 0$ tại hai đầu vì mỗi hàm sin bằng $0$ ở đó.

*Tính liên tục tại $t = 0$.* Gọi $G_N$ là các trung bình Fejér của $G$, chúng là các tổng hữu hạn của côsin, và gọi $v_N$ là cùng các tổng đó với các thừa số $e^{-(k\pi/L)^2 t}$. Theo @ex:pht-gaussian, $v_N(\cdot, t) = K_t * G_N$. Nhân dương và có tích phân bằng $1$, nên $|v_N - v_M| \le \max |G_N - G_M|$ với mọi $x$ và $t \ge 0$. Theo định lý Fejér, vế phải dần tới $0$. Vậy $v_N$ hội tụ đều tới một hàm liên tục, hàm này bằng $g$ tại $t = 0$ và bằng $u$ khi $t > 0$, như trong định lý.

*Giới hạn.* Ở đây $\frac{a_0}{2} = \frac1L \int_0^L g \, dx$ là giá trị trung bình. Với $\kappa = \frac\pi L$, $|a_k| \le 2 \max |g|$ và $t \ge 1$ ta có
$$ \Big| u - \frac{a_0}{2} \Big| \le e^{-\kappa^2 t} \cdot 2 \max |g| \sum_{k=1}^\infty e^{-(k^2 - 1)\kappa^2} . $$
Vậy tốc độ là $\big( \frac\pi L \big)^2$. Tổng nhiệt lượng $\int_0^L u \, dx$ không thay đổi.
:::

::: solution exr:psv-rectangle-ab
Theo @eq:psv-box và @prop:psv-rectangle, các trị riêng là $\pi^2 \big( \frac{m^2}{a^2} + \frac{k^2}{b^2} \big)$ với $m, k \ge 1$. Khi $ab = 1$, ta có $\lambda_1 = \pi^2 \big( \frac{1}{a^2} + \frac{1}{b^2} \big) \ge \frac{2\pi^2}{ab} = 2\pi^2$, và dấu bằng chỉ xảy ra khi $a = b$. Vậy hình vuông có $\lambda_1$ nhỏ nhất.

Giá trị kế tiếp đến từ $(2, 1)$ hoặc $(1, 2)$. Cặp thứ nhất cho $\frac{4}{a^2} + \frac{1}{b^2}$, không vượt quá $\frac{1}{a^2} + \frac{4}{b^2}$ vì $a \ge b$. Hai giá trị chỉ bằng nhau khi $a = b$. Khi $a > b$, trị riêng $\lambda_2$ chỉ ứng với $(2, 1)$, vì $(3, 1)$ cho giá trị lớn hơn. Vậy $\lambda_2$ là kép đúng khi hình chữ nhật là hình vuông.

Khi $a > b$, trị riêng thứ ba ứng với $(3, 1)$ hoặc $(1, 2)$. Ta có $\frac{9}{a^2} + \frac{1}{b^2} < \frac{1}{a^2} + \frac{4}{b^2}$ đúng khi $\frac{8}{a^2} < \frac{3}{b^2}$, tức là khi $\frac ab > \sqrt{8/3} = 1.633$. Khi đó nó ứng với $(3, 1)$. Khi $\frac ab < 1.633$ nó ứng với $(1, 2)$, và tại giá trị giới hạn, $\lambda_3 = \lambda_4$ ứng với cả hai.
:::

::: solution exr:psv-ball
Với một hàm của $r$, @eq:psv-axial cho $\Delta u = u_{rr} + \frac2r u_r = \frac1r (ru)_{rr}$. Ở đây $ru = \sin \pi r$, nên $\Delta u = -\pi^2 u$ khi $r > 0$. Hàm này là một chuỗi lũy thừa theo $r^2$, nên nó trơn, và phương trình cũng đúng tại $0$. Nó bằng $0$ khi $r = 1$. Theo @prop:psv-classical, $\pi^2$ là một trị riêng Dirichlet.

Khi $r < 1$ hàm này dương. Theo @prop:psv-first, một hàm riêng ứng với một trị riêng bất kỳ khác $\lambda_1$ đều nhận cả hai dấu. Vậy $\pi^2 = \lambda_1$.
:::

::: solution exr:psv-plucked
Hai lần tích phân từng phần trên mỗi nửa cho $a_k = \frac{8h}{k^2\pi^2} \sin \frac{k\pi}{2}$, và $b_k = 0$. Vậy $u = \sum a_k \cos \omega_k t \, \sin \frac{k\pi x}{L}$. Vì $\sum |a_k| < \infty$, chuỗi hội tụ đều trên $[0, L] \times \mathbb{R}$, và $\sum a_k \sin \frac{k\pi x}{L}$ là thác triển lẻ $G$ của $g$. Công thức biến đổi $2 \sin A \cos B$ cho $u = \frac12 (G(x + ct) + G(x - ct))$.

Hàm $G$ có các điểm gãy tại các điểm $\frac L2 + iL$, $i \in \mathbb{Z}$, và tuyến tính giữa các điểm đó. Vậy $u$ tuyến tính theo $(x, t)$, trừ trên các đường thẳng $x \pm ct = \frac L2 + iL$. Trên các đường đó, nghiệm không khả vi. Dây có dạng một đường gấp khúc: phần giữa nằm ngang và đi xuống.

Các tổng riêng $u_N$ là các nghiệm trơn và hội tụ đều tới $u$. Với $\psi \in C_c^\infty((0, L) \times \mathbb{R})$, hai lần tích phân từng phần cho $\iint u_N (\psi_{tt} - c^2 \psi_{xx}) \, dx \, dt = 0$, và nhờ hội tụ đều, đẳng thức đó cũng đúng cho $u$. Vậy $u$ giải phương trình theo nghĩa tích phân, với các đạo hàm đặt lên hàm thử.
:::

::: solution exr:psv-trial-square
Đặt $p(x) = x(1 - x)$. Khi đó $\int_0^1 p^2 = \frac{1}{30}$ và $\int_0^1 p'^2 = \int_0^1 (1 - 2x)^2 = \frac13$. Với $u = p(x)p(y)$ ta được $D(u, u) = 2 \cdot \frac13 \cdot \frac{1}{30}$ và $\lVert u \rVert^2 = \frac{1}{30^2}$. Thương bằng $20$, so với $2\pi^2 = 19.739$. Nó lớn hơn $1.3$ phần trăm. Từ $2\pi^2 \le 20$ suy ra $\pi \le \sqrt{10} = 3.1623$.
:::

::: solution exr:psv-poincare
Quay và tịnh tiến hệ tọa độ sao cho $0 < x_1 < d$ trên $U$. Cho $v \in C_c^\infty(U)$, thác triển bằng $0$. Cố định $x_2, \dots, x_n$ và đặt $w(s) = v(s, x_2, \dots, x_n)$ trên $[0, d]$. Hàm này trơn và bằng $0$ gần cả hai đầu mút. Gọi $b_k$ là các hệ số sin của nó. Tích phân từng phần cho thấy $w'$ có các hệ số côsin $\frac{k\pi}{d} b_k$, và trung bình của nó bằng $0$. Đẳng thức Parseval cho cả hai hệ của @prop:psv-rectangle với $n = 1$ cho
$$ \int_0^d w'^2 \, ds = \frac d2 \sum_{k=1}^\infty \Big( \frac{k\pi}{d} \Big)^2 b_k^2 \ge \Big( \frac\pi d \Big)^2 \frac d2 \sum_{k=1}^\infty b_k^2 = \Big( \frac\pi d \Big)^2 \int_0^d w^2 \, ds . $$
Lấy tích phân theo các biến còn lại. Ta được $\int v^2 \le \big( \frac d\pi \big)^2 \int (\partial_1 v)^2 \le \big( \frac d\pi \big)^2 D(v, v)$. Với $u \in V(U)$, lấy $v_j \to u$ như trong @def:psv-energy. Cả hai vế đều hội tụ, nên @eq:psv-poincare đúng.

*Không gian Hilbert.* Tập $V(U)$ là một không gian vectơ, $D$ song tuyến tính và đối xứng, và theo bất đẳng thức, $D(u, u) = 0$ kéo theo $u = 0$. Cho $(u_j)$ là một dãy Cauchy theo $D$. Theo bất đẳng thức, nó là một dãy Cauchy trong $L^2(U)$. Vậy $u_j \to u$ và $\nabla u_j \to F$ trong $L^2(U)$, với các $u$ và $F$ nào đó. Với mỗi $j$, chọn một hàm thử $v_j$ với $\lVert v_j - u_j \rVert + \lVert \nabla v_j - \nabla u_j \rVert \le \frac1j$. Khi đó $v_j \to u$ và $\nabla v_j \to F$. Vậy $u \in V(U)$, $\nabla u = F$, và $D(u_j - u, u_j - u) \to 0$.
:::

::: solution exr:psv-dimension
*Phần 1.* Với các đơn thức bậc $l$, $[x^\alpha, x^\beta]$ bằng $\alpha_1! \, \alpha_2! \, \alpha_3!$ nếu $\alpha = \beta$, và bằng $0$ nếu ngược lại. Vậy $[p, q]$ là một tích trong trên $\mathcal{P}_l$, nhận các đơn thức làm một cơ sở trực giao. Toán tử ứng với $r^2 s$ là $s(\partial) \Delta$, nên $[r^2 s, q] = [s, \Delta q]$ với $s \in \mathcal{P}_{l-2}$ và $q \in \mathcal{P}_l$. Do đó $q$ trực giao với $r^2 \mathcal{P}_{l-2}$ khi và chỉ khi $\Delta q \in \mathcal{P}_{l-2}$ trực giao với toàn bộ $\mathcal{P}_{l-2}$, tức là $\Delta q = 0$. Vậy $\mathcal{H}_l$ là phần bù trực giao của $r^2 \mathcal{P}_{l-2}$, và mỗi $p$ có đúng một dạng $q + r^2 s$.

Không gian $\mathcal{P}_l$ có số chiều $\frac{(l+1)(l+2)}{2}$, và ánh xạ $s \mapsto r^2 s$ là đơn ánh. Vậy $\dim \mathcal{H}_l = \frac{(l+1)(l+2)}{2} - \frac{(l-1)l}{2} = 2l + 1$. Điều này cũng đúng với $l = 0$ và $l = 1$.

*Phần 2.* Ở đây $Y = r^{-l} p$. Ta có $\Delta r^{-l} = l(l-1) r^{-l-2}$ và $\nabla r^{-l} = -l r^{-l-2} x$, và theo đồng nhất thức Euler, $x \cdot \nabla p = lp$. Cùng với $\Delta p = 0$, điều này cho
$$ \Delta Y = \big( l(l-1) - 2l^2 \big) r^{-l-2} p = -l(l+1) \, r^{-2} Y . $$
Trên $S$ ta có $r = 1$.

*Phần 3.* Cho $p \in \mathcal{H}_l$ và $q \in \mathcal{H}_k$. Trên $S$, đạo hàm theo pháp tuyến bằng $x \cdot \nabla p = lp$, và bằng $kq$ đối với $q$. Theo @eq:pgn-green-second trên hình cầu đơn vị, $0 = \int_S (p \cdot kq - q \cdot lp) \, dS = (k - l) \int_S pq \, dS$. Vậy tích phân bằng $0$ khi $k \ne l$.
:::

::: solution exr:psv-addition
*Trường hợp $l = 1$.* Theo tính đối xứng, $\int_S x_i x_j \, dS = 0$ khi $i \ne j$, và $\int_S x_i^2 \, dS = \frac13 \int_S 1 \, dS = \frac{4\pi}{3}$. Vậy các hàm $\sqrt{3/(4\pi)} \, x_i$ lập thành một cơ sở trực chuẩn. Tổng bằng $\frac{3}{4\pi} \, \omega \cdot y$, và $P_1(c) = c$. Mọi cơ sở trực chuẩn khác có được từ cơ sở này bằng một ma trận trực giao, và ma trận này không làm thay đổi tổng.

*Mọi $l$.* Cố định $\omega \in S$. Với mỗi hàm liên tục $g$ trên $S$, hình chiếu của $g$ lên các hàm điều hòa cầu bậc $l$ có giá trị tại $\omega$ là
$$ \int_S \Big( \sum_j Y_j(\omega) Y_j(y) \Big) g(y) \, dS(y) = \int_S \frac{2l+1}{4\pi} P_l(\omega \cdot y) \, g(y) \, dS(y) . $$
Vế trái là khai triển theo cơ sở trực chuẩn, còn vế phải là @eq:psv-laplace-series. Lấy $g$ là hiệu của hai nhân, một hàm liên tục theo $y$. Khi đó $\int_S g^2 \, dS = 0$, nên $g = 0$.
:::

::: solution exr:psv-monotone
*Phần 1.* Một hàm thử trên $U$, thác triển bằng $0$, là một hàm thử trên $U'$. Cho $v_j \to u$ như trong @def:psv-energy. Các hàm $v_j$ đã thác triển và gradient của chúng hội tụ trong $L^2(U')$ tới thác triển của $u$ và tới $\nabla u$. Vậy $u \in V(U')$, với cùng $D(u, u)$ và $\lVert u \rVert$. Do đó mỗi không gian con $E$ của $V(U)$ cũng là một không gian con của $V(U')$, và cực tiểu trong @eq:psv-minmax cho $U'$ được lấy trên một họ lớn hơn.

*Phần 2.* Gọi $E_i$ là không gian sinh bởi các hàm riêng của $U_i$ với trị riêng $\le \lambda$, thác triển bằng $0$. Số chiều của nó là $N_{U_i}(\lambda)$. Các hàm thuộc những $E_i$ khác nhau chỉ khác $0$ trên các tập rời nhau. Vậy tổng $E = E_1 + \dots + E_p$ là tổng trực tiếp, và với $u = \sum u_i$
$$ D(u, u) = \sum_{i=1}^p D(u_i, u_i) \le \lambda \sum_{i=1}^p \lVert u_i \rVert^2 = \lambda \lVert u \rVert^2 . $$
Vậy $V(U)$ có một không gian con số chiều $\sum N_{U_i}(\lambda)$ mà trên đó $D(u, u) \le \lambda \lVert u \rVert^2$. Theo @thm:psv-minmax, $N_U(\lambda)$ ít nhất bằng số này.

*Các cạnh cách nhiệt.* Hình vuông có trị riêng thứ hai bằng $\pi^2$. Lấy một hình chữ nhật dài $1.3$ và rộng $0.1$, nằm dọc theo đường chéo và có cùng tâm. Nó nằm gọn trong hình vuông, vì $1.3 + 0.1 < \sqrt2$. Các trị riêng của nó là $\pi^2 \big( \frac{m^2}{1.69} + 100 k^2 \big)$ với $m, k \ge 0$. Trị riêng thứ hai là $\frac{\pi^2}{1.69} = 5.84 < \pi^2 = 9.87$. Chứng minh của Phần 1 không dùng được ở đây, vì một hàm khác $0$ trên các cạnh sẽ có bước nhảy khi được thác triển bằng $0$.
:::

::: solution exr:psv-neumann-cube
1. Chia @eq:psv-cube cho $\lambda^{n/2}$ và cho $\lambda \to \infty$. Vì $R = \frac{a\sqrt\lambda}{\pi}$, cả hai thương đều dần tới $\frac{\omega_n}{2^n} \cdot \frac{a^n}{\pi^n} = \frac{\omega_n a^n}{(2\pi)^n}$.
2. Hàm $N_1$ đếm thêm các điểm có $m_1 = 0$ hoặc $m_2 = 0$. Đó là điểm $(0, 0)$ và $\lfloor R \rfloor$ điểm trên mỗi nửa trục, nên $N_1 - N_0 = 2\lfloor R \rfloor + 1$. Toàn bộ hình tròn gồm bốn phần tư mở, mỗi phần có $N_0$ điểm, bốn nửa trục và tâm. Vậy $L(R) = 4N_0 + 4\lfloor R \rfloor + 1$.
3. Ta có $N_0 = \frac{L(R) - 4\lfloor R \rfloor - 1}{4} = \frac{\pi R^2}{4} - R + o(R)$, và $N_1 = \frac{\pi R^2}{4} + R + o(R)$. Với $R = \frac{a\sqrt\lambda}{\pi}$ và chu vi $4a$, điều này là
$$ N = \frac{a^2 \lambda}{4\pi} \mp \frac{4a\sqrt\lambda}{4\pi} + o(\sqrt\lambda) , $$
với dấu trừ cho giá trị biên bằng không và dấu cộng cho các cạnh cách nhiệt. Giá trị không trên biên làm các sóng ngắn lại và loại bớt một số sóng.
:::

::: solution exr:psv-weyl-courant
*Phần 1.* Nếu $\mu = \mu_{i+j-1}(T_1 + T_2) = 0$ thì vế phải không nhỏ hơn. Cho $\mu > 0$, và gọi $E$ là không gian sinh bởi $i + j - 1$ vectơ riêng đầu tiên của $T_1 + T_2$. Trên $E$ ta có $\langle (T_1 + T_2) u, u \rangle \ge \mu \lVert u \rVert^2$. Theo định lý phổ, $\langle T_1 u, u \rangle \le \mu_i(T_1) \lVert u \rVert^2$ nếu $u$ trực giao với $i - 1$ vectơ riêng đầu tiên của $T_1$ ứng với các trị riêng dương, hoặc với tất cả các vectơ đó nếu có ít hơn. Điều tương tự đúng cho $T_2$ với $j - 1$ vectơ. Đó là nhiều nhất $i + j - 2$ điều kiện tuyến tính trên $E$, nên có một vectơ đơn vị $u \in E$ thỏa mãn tất cả. Với $u$ này, $\mu \le \langle T_1 u, u \rangle + \langle T_2 u, u \rangle \le \mu_i(T_1) + \mu_j(T_2)$.

*Phần 2.* Cho $0 < \delta < 1$. Với $k$ lớn, đặt $i = \lceil (1 - \delta) k \rceil$ và $j = \lfloor \delta k \rfloor$. Khi đó $i + j - 1 \le k$, nên
$$ k \mu_k(T_1 + T_2) \le \frac ki \, i \mu_i(T_1) + \frac kj \, j \mu_j(T_2) \to \frac{A}{1 - \delta} . $$
Ngược lại, $T_1 = (T_1 + T_2) + (-T_2)$. Với $j = \lceil \delta i \rceil$, điều này cho
$$ i \mu_i(T_1 + T_2) \ge i \mu_{i+j-1}(T_1) - i \mu_j(-T_2) \to \frac{A}{1 + \delta} . $$
Cho $\delta \to 0$.

*Phần 3, các hình vuông.* Trong phần này $C$ chỉ các hằng số chỉ phụ thuộc vào $U$. Diện tích của tập các điểm có khoảng cách tới $\partial U$ không quá $\rho$ cũng không vượt quá $C\rho$ khi $\rho \le 3$. Cho $2^J \le \sqrt\lambda < 2^{J+1}$. Với $0 \le i \le J$, xét các hình vuông đóng cạnh $2^{-i}$ có các đỉnh thuộc $2^{-i}\mathbb{Z}^2$. Lấy mọi hình vuông đơn vị nằm trong $U$, rồi với $i = 1, \dots, J$ lấy mọi hình vuông cạnh $2^{-i}$ nằm trong $U$ nhưng không nằm trong hình vuông lớn hơn nào đã lấy trước đó. Gọi $m_i$ là số các hình vuông như vậy.

Với $i \ge 1$, hình vuông cạnh $2^{1-i}$ chứa một hình vuông đã lấy thì gặp $U$ và không nằm trong $U$. Vậy nó chứa một điểm của $\partial U$, và hình vuông nhỏ nằm trong khoảng cách $2\sqrt2 \cdot 2^{-i}$ tới $\partial U$. So sánh diện tích, ta có $m_i 4^{-i} \le C 2^{-i}$, nên $m_i \le C 2^i$. Gọi $m_*$ là số các hình vuông cạnh $2^{-J}$ gặp $U$ và không nằm trong $U$. Tương tự, $m_* \le C 2^J$. Tất cả các hình vuông này cùng phủ $U$, với các phần trong rời nhau, và $m_*$ hình vuông kia có tổng diện tích không quá $C 2^{-J}$.

*Phần 3, phép đếm.* Với một hình vuông cạnh $s = 2^{-i}$ và $R = \frac{s\sqrt\lambda}{\pi}$, bất đẳng thức @eq:psv-cube cho, vì $s\sqrt\lambda \ge 1$,
$$ N_0 \ge \frac\pi4 R^2 - \frac{\pi}{\sqrt2} R \ge \frac{s^2\lambda}{4\pi} - C s\sqrt\lambda , \qquad N_1 \le \frac\pi4 (R + \sqrt2)^2 \le \frac{s^2\lambda}{4\pi} + C s\sqrt\lambda . $$
Theo phần 2 của @cor:psv-monotone, $N(\lambda)$ ít nhất bằng tổng của $N_0$ trên các hình vuông nằm trong $U$. Bước 3 trong chứng minh của @thm:psv-weyl đúng với mọi phủ hữu hạn bởi các hình vuông đóng có phần trong rời nhau. Vậy $N(\lambda)$ không vượt quá tổng của $N_1$ trên mọi hình vuông. Các diện tích cho $\frac{|U|\lambda}{4\pi}$ với sai khác không quá $C 2^{-J} \lambda \le 2C\sqrt\lambda$. Các số hạng còn lại không vượt quá
$$ C\sqrt\lambda \Big( \sum_{i=0}^J m_i 2^{-i} + m_* 2^{-J} \Big) \le C\sqrt\lambda \, (J + 2) \le C\sqrt\lambda \log\lambda \qquad (\lambda \ge 2) , $$
vì $J \le \log_2 \sqrt\lambda$. Các hằng số $C$ trong cùng một dòng có thể khác nhau.
:::

::: solution exr:psv-isospectral
*Phần 1.* Theo @thm:psv-weyl, hàm $N(\lambda)$ xác định $|U|$.

*Phần 2, ánh xạ.* Ký hiệu $f_i$ là hàm trên tam giác $i$, được gấp về $T$ bằng các phép phản xạ. Gọi $f'$ là hàm trên $U'$ với
$$ \begin{aligned} f_0' &= f_1 + f_2 + f_4 , & f_1' &= f_0 + f_5 - f_4 , & f_2' &= f_0 + f_3 - f_1 , & f_4' &= f_0 + f_6 - f_2 , \\ f_6' &= f_2 - f_5 - f_3 , & f_5' &= f_4 - f_3 - f_6 , & f_3' &= f_1 - f_6 - f_5 . \end{aligned} $$
Cho $f$ là một hàm thử trên $U$. Hai hàm $f_i$ và $f_j$ trùng nhau trên cạnh mà tại đó tam giác $i$ và tam giác $j$ được dán, và $f_i = 0$ trên mỗi cạnh của $i$ nằm trên $\partial U$. Vậy trên các cạnh của $T$
$$ \begin{aligned} a&: & f_0 &= f_1 , & f_2 &= f_5 , & f_3 &= f_4 = f_6 = 0 , \\ b&: & f_0 &= f_2 , & f_4 &= f_3 , & f_1 &= f_5 = f_6 = 0 , \\ c&: & f_0 &= f_4 , & f_1 &= f_6 , & f_2 &= f_3 = f_5 = 0 . \end{aligned} $$
Ta kiểm tra cạnh $a$ của $U'$. Các tam giác $0'$ và $1'$ được dán ở đó, và $f_0' = f_0 + f_2 = f_0 + f_5 = f_1'$. Các tam giác $4'$ và $3'$ cũng được dán, và $f_4' = f_0 - f_2 = f_1 - f_5 = f_3'$. Ba tam giác còn lại có cạnh này nằm trên $\partial U'$, và $f_2' = f_0 - f_1 = 0$, $f_6' = f_2 - f_5 = 0$, $f_5' = 0$. Trên $b$ và $c$ việc kiểm tra cũng vậy, vì phép đổi $a \to b \to c \to a$, $1 \to 2 \to 4 \to 1$, $5 \to 3 \to 6 \to 5$, kể cả với dấu phẩy, biến mọi quy tắc thành chính chúng. Vậy $f'$ liên tục, trơn trên mỗi tam giác đóng, và bằng $0$ trên $\partial U'$. Do đó $f' \in V(U')$, như trong chứng minh của @prop:psv-classical, nhưng ở đây các gradient của các bản làm trơn hội tụ trong $L^2$. Qua giới hạn, $f \mapsto f'$ là một ánh xạ bị chặn $M$ từ $V(U)$ vào $V(U')$.

*Phần 2, chiều ngược lại.* Với $v \in V(U')$, gọi $M^* v$ là hàm trên $U$ ứng với ma trận chuyển vị:
$$ \begin{aligned} & v_1' + v_2' + v_4' , \quad v_0' - v_2' + v_3' , \quad v_0' - v_4' + v_6' , \quad v_2' - v_6' - v_5' , \\ & v_0' - v_1' + v_5' , \quad v_1' - v_6' - v_3' , \quad v_4' - v_5' - v_3' \end{aligned} $$
trên các tam giác $0, 1, \dots, 6$. Cùng cách kiểm tra cho thấy $M^* v \in V(U)$. Chẳng hạn, trên $a$ các tam giác $0$ và $1$ được dán, và ở đó $v_1' + v_4' = v_0' + v_3'$. Các phép phản xạ bảo toàn tích phân của $uv$ và của $\nabla u \cdot \nabla v$. Vậy quy tắc của ma trận chuyển vị cho $\langle Mf, v \rangle = \langle f, M^* v \rangle$ và $D(Mf, v) = D(f, M^* v)$. Nếu $f$ là một hàm riêng của $U$ ứng với $\lambda$, thì với mọi $v \in V(U')$
$$ D(Mf, v) = D(f, M^* v) = \lambda \langle f, M^* v \rangle = \lambda \langle Mf, v \rangle . $$

*Phần 2, không hàm riêng nào bị mất.* Cho $Mf = 0$. Đặt $s = f_3 + f_5 + f_6$. Phương trình $f_0' = 0$ và tổng của $f_1' = f_2' = f_4' = 0$ cho $3f_0 + s = 0$. Tổng của ba phương trình cuối cho $-2s = 0$. Vậy $s = 0$ và $f_0 = 0$, và khi đó $f_5 = f_4$, $f_3 = f_1$, $f_6 = f_2$. Bây giờ $f_6' = f_2 - f_4 - f_1 = 2f_2$, và tương tự $f_4 = f_1 = 0$. Vậy $M$ là đơn ánh, và ma trận chuyển vị cũng vậy. Do đó các không gian riêng ứng với $\lambda$ trong $U$ và trong $U'$ có cùng số chiều.

*Phần 3.* Gọi $\alpha$, $\beta$, $\gamma$ là các góc của $T$ đối diện với $a$, $b$, $c$, tất cả đều gần $60$ độ. Trong cả hai miền, bốn tam giác gặp nhau tại mỗi đỉnh của tam giác $0$ hoặc $0'$. Vậy các góc duy nhất lớn hơn $180$ độ là $4\alpha$, $4\beta$ và $4\gamma$, và chúng khác nhau. Một phép dời hình giữa hai miền sẽ biến đỉnh có góc $4\beta$ thành đỉnh có góc $4\beta$. Trong $U$, các tam giác tại đó là $6, 1, 0, 4$, và cả hai cạnh biên kết thúc tại đó đều có độ dài $a$. Trong $U'$, chúng là $1', 0', 4', 3'$, và cả hai cạnh đều có độ dài $c$. Vì $a \ne c$, không có phép dời hình nào như vậy.
:::

::: solution exr:psv-count-disc
Hàm `CountDisc` trong `examples/N9/eigen` cộng số các không điểm của $J_m$ trong $(0, \sqrt\lambda]$, tính một lần với $m = 0$ và hai lần với $m \ge 1$.

| $\lambda$ | $N(\lambda)$ | $\frac\lambda4$ | $\frac\lambda4 - \frac{\sqrt\lambda}{2}$ |
|---|---|---|---|
| $100$ | $21$ | $25$ | $20$ |
| $400$ | $92$ | $100$ | $90$ |
| $1000$ | $232$ | $250$ | $234.2$ |
| $2500$ | $604$ | $625$ | $600$ |
| $10000$ | $2456$ | $2500$ | $2450$ |

Thương của $N$ và $\frac\lambda4$ tăng từ $0.84$ đến $0.98$. Với số hạng thứ hai, $\frac{2\pi\sqrt\lambda}{4\pi} = \frac{\sqrt\lambda}{2}$, sai số không quá $6$ trong toàn bảng. Ta có thể dừng ở $m$ đầu tiên không có không điểm nào, vì $j_{m,1}$ tăng theo $m$ (@ex:frob-interlace).
:::

::: solution exr:psv-lean
Đạo hàm của sóng theo $x$ được tìm trước hết như một hàm, rồi được tìm thêm một lần nữa tại điểm đó.

```lean
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv
import Mathlib.Analysis.SpecialFunctions.ExpDeriv

open Real

theorem rod_mode (n : ℕ) (x t : ℝ) :
    deriv (fun s => exp (-(n : ℝ) ^ 2 * s) * sin (n * x)) t =
      deriv (deriv fun y => exp (-(n : ℝ) ^ 2 * t) * sin (n * y)) x ∧
    exp (-(n : ℝ) ^ 2 * t) * sin (n * 0) = 0 ∧
    exp (-(n : ℝ) ^ 2 * t) * sin (n * π) = 0 := by
  have h1 : deriv (fun y : ℝ => exp (-(n : ℝ) ^ 2 * t) * sin (n * y)) =
      fun y => exp (-(n : ℝ) ^ 2 * t) * (cos (n * y) * n) := by
    funext y
    have h := ((hasDerivAt_id y).const_mul (n : ℝ)).sin.const_mul (exp (-(n : ℝ) ^ 2 * t))
    simpa using h.deriv
  have h2 := ((hasDerivAt_id x).const_mul (n : ℝ)).cos.mul_const (n : ℝ)
  have h3 := h2.const_mul (exp (-(n : ℝ) ^ 2 * t))
  have h4 := ((hasDerivAt_id t).const_mul (-(n : ℝ) ^ 2)).exp.mul_const (sin (n * x))
  refine ⟨?_, by simp, by simp⟩
  rw [h1]
  have h3' := h3.deriv
  have h4' := h4.deriv
  simp only [id, mul_one] at h3' h4'
  rw [h3', h4']
  ring
```
:::
