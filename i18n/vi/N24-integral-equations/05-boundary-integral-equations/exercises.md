---
title: "Bài tập"
source: content/N24-integral-equations/05-boundary-integral-equations/exercises.md
source_hash: "e67fecd7"
translator: agent
reviewed_by: ""
---

::: exercise exr:layr-gauss-circle {level=1}
Cho $\Gamma$ là đường tròn đơn vị, $x = (\rho, 0)$ với $\rho \ge 0$, và $y = (\cos\theta, \sin\theta)$.

1. Chỉ ra rằng với $y \ne x$
$$ \frac{\partial \Phi(x - y)}{\partial n(y)} = - \frac{1}{4\pi} \Big( 1 + \frac{1 - \rho^2}{1 - 2\rho\cos\theta + \rho^2} \Big) . $$
2. Chứng minh @lem:layr-gauss cho đường cong này. Dùng tính chất là nhân Poisson của hình tròn đơn vị có tích phân bằng 1.
:::

::: exercise exr:layr-double-cosine {level=1}
Cho $\Gamma$ là đường tròn đơn vị và $\varphi = \cos\theta$.

1. Tìm $D\varphi$ ở miền trong và ở miền ngoài.
2. Tính đạo hàm theo pháp tuyến của $D\varphi$ trên $\Gamma$ từ phía trong và từ phía ngoài. Bạn nhận thấy điều gì?
:::

::: exercise exr:layr-circle-kernel {level=1}
Cho $\Gamma$ là một đường tròn bán kính $r$.

1. Từ mỗi điểm của một đường tròn không nằm trên một cung có độ dài $\ell$, ta nhìn cung ấy dưới cùng một góc, bằng một nửa góc ở tâm. Tìm $k(x, y)$ từ tính chất này và @eq:layr-angle mà không cần tính gì thêm.
2. Viết ma trận của @alg:layr-dirichlet với $N$ nút cho đường tròn này, và giải hệ phương trình với mọi dữ kiện $f_0, \dots, f_{N-1}$.
:::

::: exercise exr:layr-single-constant {level=1}
Cho $\Gamma$ là đường tròn bán kính $r$ quanh 0 và $\psi = 1$.

1. Tìm $S_0\psi$ trong cả mặt phẳng. Dùng tổng điện tích và giá trị tại tâm.
2. Với $r$ nào thì $S_0\psi = 0$ trên $\Gamma$?
3. Kiểm tra bước nhảy của đạo hàm theo pháp tuyến.
:::

::: exercise exr:layr-graph {level=2}
Một phần của $\Gamma$ là đồ thị $y_2 = q(y_1)$ của một hàm $q$ lớp $C^2$, và $\Omega$ nằm phía dưới đồ thị.

1. Cho $x = (s, q(s))$ và $y = (t, q(t))$. Chỉ ra rằng
$$ k(x, y) \, \sqrt{1 + q'(t)^2} = \frac{q(s) - q(t) - q'(t)(s - t)}{2\pi \, \big( (s - t)^2 + (q(s) - q(t))^2 \big)} , \qquad s \ne t . $$
2. Tìm giới hạn khi $s \to t$ từ công thức này. So sánh giới hạn ấy với $-\frac{\kappa}{4\pi}$.
3. Tính hàm ở phần 1 với $q(t) = t^2$.
:::

::: exercise exr:layr-limit-infinity {level=2}
Cho $v$ là một hàm điều hòa và bị chặn trong miền $|x| > \rho$.

1. Chỉ ra rằng $v$ có một giới hạn $c$ ở vô cực, và $|v(x) - c| \le \frac{A}{|x|}$ và $|\nabla v(x)| \le \frac{A}{|x|^2}$ với $|x|$ lớn. Dùng @thm:layr-exterior cho một đường tròn.
2. Chỉ ra rằng $c$ là trung bình của $v$ trên đường tròn $|x| = R$ với mỗi $R > \rho$.
3. Cho một ví dụ về hàm $v$ điều hòa với $|x| > 1$, không có giới hạn ở vô cực nhưng thỏa mãn $\frac{v(x)}{|x|} \to 0$.
:::

::: exercise exr:layr-total-charge {level=2}
Cho $\psi \in C(\Gamma)$ và $Q = \int_\Gamma \psi \, ds$.

1. Chỉ ra rằng $Q = - \lim_{|x| \to \infty} \frac{2\pi \, S_0\psi(x)}{\log|x|}$.
2. Chỉ ra rằng $Q = - \int_{|x| = R} \nabla S_0\psi \cdot \frac xR \, ds$ với mỗi $R$ sao cho $\Gamma$ nằm bên trong đường tròn. Trong công thức này không có giới hạn nào.
3. Cho $Q = 0$ và $p = \int_\Gamma y \, \psi(y) \, ds(y) \in \mathbb{C}^2$. Chỉ ra rằng $S_0\psi(x) = \frac{p \cdot x}{2\pi |x|^2} + O(|x|^{-2})$ khi $|x| \to \infty$. Kiểm tra điều này với $\psi = \cos\theta$ trên đường tròn đơn vị.
:::

::: exercise exr:layr-circle-fourier {level=2}
Cho $\Gamma$ là đường tròn bán kính $r$ quanh 0, và cho $f(\theta) = \sum_{n \in \mathbb{Z}} c_n e^{in\theta}$ với $\sum |c_n| < \infty$.

1. Giải $(K - \frac12)\varphi = f$ bằng cách so sánh các hệ số Fourier.
2. Chỉ ra rằng hàm $D\varphi$ với $\varphi = e^{in\theta}$, $n \ne 0$, bằng $-\frac12 \big( \frac{\rho}{r} \big)^{|n|} e^{in\theta}$ tại điểm có các tọa độ cực $\rho < r$ và $\theta$. Viết nghiệm của bài toán Dirichlet dưới dạng một chuỗi.
3. Cho $c_0 = 0$. Giải bài toán Neumann với $\partial_n^{\mathrm{in}} u = f$ theo cùng cách ấy.
:::

::: exercise exr:layr-outer-representation {level=2}
Cho $u$ điều hòa và bị chặn trong $\Omega'$, có đạo hàm theo pháp tuyến $\partial_n u = \partial_n^{\mathrm{ex}} u$ từ phía ngoài, và gọi $c$ là giới hạn của $u$ ở vô cực (@exr:layr-limit-infinity).

1. Chỉ ra rằng
$$ \int_\Gamma \Big( u(y) \, \frac{\partial \Phi(x - y)}{\partial n(y)} - \Phi(x - y) \, \partial_n u(y) \Big) \, ds(y) = \begin{cases} u(x) - c & \text{với } x \in \Omega' , \\ -c & \text{với } x \in \Omega . \end{cases} $$
2. Cho $c = 0$, và cho $w$ điều hòa trong $\Omega$, có đạo hàm theo pháp tuyến từ phía trong và thỏa mãn $w = u$ trên $\Gamma$. Chỉ ra rằng $S_0\psi$ với $\psi = \partial_n^{\mathrm{in}} w - \partial_n^{\mathrm{ex}} u$ bằng $w$ trong $\Omega$ và bằng $u$ trong $\Omega'$.
:::

::: exercise exr:layr-ellipse-operator {level=2}
Cho $0 \le q < 1$, và cho $\Gamma$ là elip gồm các điểm $e^{it} + q e^{-it}$ trong mặt phẳng phức. Các bán trục của elip là $1 + q$ và $1 - q$.

1. Cho $P_n(z)$, $n \ge 1$, là đa thức thỏa mãn $P_n \big( \zeta + \frac q\zeta \big) = \zeta^n + \big( \frac q\zeta \big)^n$ với $\zeta \ne 0$. Tìm $P_1$, $P_2$ và $P_3$. Vì sao $P_n$ tồn tại với mọi $n$?
2. Chỉ ra rằng $D \cos nt = -\frac12 \operatorname{Re} P_n$ và $D \sin nt = - \frac12 \operatorname{Im} P_n$ trong $\Omega$.
3. Bây giờ cho $\Gamma$ là elip có các bán trục 2 và 1, và cho $f = e^{x_1} \cos x_2$. Chỉ ra rằng $m(f) = \sum_{k \ge 0} \frac{(3/4)^k}{(k!)^2}$ và tính số này.
:::

::: exercise exr:layr-dilation {level=2}
Cho $r > 0$ và $r\Gamma = \{ rx : x \in \Gamma \}$.

1. Chỉ ra rằng $r\Gamma$ và $\Gamma$ có cùng toán tử $K$, nếu ta so sánh mật độ $\varphi(x)$ trên $\Gamma$ với mật độ $\varphi(x/r)$ trên $r\Gamma$.
2. Tìm mật độ cân bằng của $r\Gamma$, và chỉ ra rằng $c(r\Gamma) = r \, c(\Gamma)$.
3. Một đường cong có dung lượng $.5$ nếu độ dài được đo bằng mét. Với đơn vị độ dài nào thì phương trình $S_0\psi = 1$ không có nghiệm trên đường cong này?
:::

::: exercise exr:layr-two-circles {level=2}
Một dây cáp có một vật dẫn trong với biên $|x| = r$ và một vật dẫn ngoài với biên $|x| = R$, trong đó $r < R$. Điện tích $Q$ nằm trên đường tròn thứ nhất, và điện tích $-Q$ nằm trên đường tròn thứ hai, cả hai đều có mật độ hằng.

1. Tìm thế vị $v$, tức là tổng của hai thế vị lớp đơn, trong cả mặt phẳng.
2. Tính năng lượng $\int_{\mathbb{R}^2} |\nabla v|^2 \, dx$ một cách trực tiếp và dưới dạng $\int \psi v \, ds$ trên cả hai đường tròn.
:::

::: exercise exr:layr-positive {level=3}
1. Cho $c(\Gamma) < 1$. Chỉ ra rằng $\int_\Gamma \psi \, \overline{S_0\psi} \, ds > 0$ với mỗi $\psi \in C(\Gamma)$ sao cho $\psi \ne 0$. Viết $\psi = a\psi_0 + \chi$ với $\int_\Gamma \chi \, ds = 0$.
2. Điều gì vẫn đúng với $c(\Gamma) = 1$ và với $c(\Gamma) > 1$?
3. Toán tử $S_0$ là compact và tự liên hợp trên $L^2(\Gamma)$, và các hàm riêng của toán tử này ứng với các trị riêng khác 0 là liên tục, theo @lem:fdet-regularity. Toán tử này có bao nhiêu trị riêng âm với $c(\Gamma) < 1$ và với $c(\Gamma) > 1$?
:::

::: exercise exr:layr-robin {level=3}
Một vật mất nhiệt qua biên của nó, và lượng nhiệt mất đi tỉ lệ với nhiệt độ ở đó. Từ đó ta có bài toán Robin: $\Delta u = 0$ trong $\Omega$ và $\partial_n^{\mathrm{in}} u + hu = g$ trên $\Gamma$, trong đó $g, h \in C(\Gamma)$ và $h > 0$.

1. Chỉ ra rằng có nhiều nhất một nghiệm $u$.
2. Cho $c(\Gamma) \ne 1$. Đặt $u = S_0\psi$, tìm một phương trình cho $\psi$, và chỉ ra rằng phương trình này có đúng một nghiệm với mỗi $g$.
3. Cho $c(\Gamma) = 1$. Chỉ ra rằng $u = S_0\psi + \int_\Gamma \psi \, ds$ dẫn đến một phương trình có đúng một nghiệm.
:::

::: exercise exr:layr-hole {level=3}
Cho $\Gamma_1$ và $\Gamma_2$ là hai đường cong kín lớp $C^2$, với $\Gamma_2$ nằm bên trong $\Gamma_1$. Gọi $\Omega$ là miền nằm giữa hai đường cong, đặt $\Gamma = \Gamma_1 \cup \Gamma_2$, và gọi $n$ là pháp tuyến hướng ra khỏi $\Omega$. Vậy trên $\Gamma_2$, pháp tuyến hướng vào trong lỗ. Các hệ thức bước nhảy đúng trên $\Gamma$ với cùng các dấu, vì thế vị của đường cong này trơn ở gần đường cong kia.

1. Cho $\varphi = 1$ trên $\Gamma_2$ và $\varphi = 0$ trên $\Gamma_1$. Chỉ ra rằng $(K - \frac12)\varphi = 0$.
2. Chỉ ra rằng hạt nhân của $K - \frac12$ và hạt nhân của $K' - \frac12$ có số chiều 1. Xét các giá trị của $S_0\psi$ trong lỗ.
3. Cho $z$ là một điểm trong lỗ. Chỉ ra rằng phương trình
$$ \big( K - \tfrac12 \big) \varphi + \Big( \int_{\Gamma_2} \varphi \, ds \Big) \log|x - z| = f(x) , \qquad x \in \Gamma , $$
có đúng một nghiệm với mỗi $f \in C(\Gamma)$, và dùng phương trình này để giải bài toán Dirichlet trong $\Omega$. Để chứng minh tính duy nhất, tính thông lượng qua một đường cong bao quanh lỗ.
:::

::: exercise exr:layr-circle-spectrum {level=3}
Cho $\Gamma$ là đường tròn bán kính $r$ quanh 0.

1. Dùng nhân để chỉ ra rằng $-\frac12$ và 0 là các trị riêng duy nhất của $K$ và $K'$, và tìm các không gian riêng.
2. Cho một chứng minh thứ hai bằng năng lượng. Cho $\int_\Gamma \psi \, ds = 0$ và $v = S_0\psi$. Chỉ ra rằng $v(x^*) = v(x)$ với $x^* = \frac{r^2 x}{|x|^2}$, $x \neq 0$, và suy ra rằng năng lượng của $v$ ở miền trong bằng năng lượng ở miền ngoài.
3. Trong mọi elip, những elip nào chỉ có hai trị riêng này?
:::

::: exercise exr:layr-rank-one {level=4}
Cho $\Gamma$ là một đường cong kín lớp $C^2$, và giả sử rằng ảnh của $K$ trên $C(\Gamma)$ có số chiều 1. Chứng minh rằng $\Gamma$ là một đường tròn.
:::

::: exercise exr:layr-star {level=2 compute=true}
Cho $\Gamma$ là đường cong $\gamma(\theta) = (1 + .3 \cos 5\theta) \, (\cos\theta, \sin\theta)$, và cho $f = e^{x_1} \cos x_2$.

1. Lập bảng của @sec:layr-opening cho đường cong này, với các điểm $(.5, .3)$ và $(1.2, 0)$ và với $N = 16, 32, 64, 128, 256$.
2. Tại $(.5, .3)$, elip cần 64 nút để có sai số $10^{-10}$. Ở đây cần bao nhiêu nút? Đường cong này có gì khác?
3. Tính cả các sai số tại $(0, 0)$. Vì sao các sai số này nhỏ hơn?
:::

::: exercise exr:layr-lean {level=2 lean=true}
Ta nhìn một đa giác có các đỉnh $z_0, z_1, \dots, z_{n-1}$ trong $\mathbb{C}$ từ một điểm $x$ không nằm trên đa giác. Đặt $w_j = z_j - x$ và $w_n = w_0$. Góc nhìn cạnh từ $z_j$ đến $z_{j+1}$ là $\arg \frac{w_{j+1}}{w_j} \in (-\pi, \pi)$. Chứng minh bằng Lean:

1. Nếu mọi $w_j \ne 0$, thì $\sum_{j=0}^{n-1} \arg \frac{w_{j+1}}{w_j} = 2\pi k$ với một số nguyên $k$.
2. Nếu $n = 3$ và ba góc đều dương, thì tổng của chúng bằng $2\pi$.

Khi đó điểm $x$ nằm bên trong tam giác, và phần 2 là trường hợp thứ nhất của @lem:layr-gauss.
:::

## Cùng trao đổi

1. Một chương trình dùng một lưới bên trong miền tìm được nhiệt độ tại mọi điểm của lưới. Phương pháp của chương này trước hết tìm một mật độ trên biên. Trong tình huống nào bạn sẽ dùng chương trình nào?
2. Chứng minh cho bài toán ở miền trong xét một hàm ở miền ngoài. Kể lại câu chuyện của chứng minh này cho một người bạn, bằng các điện tích và không dùng công thức.
3. Dung lượng của một đoạn thẳng bằng một phần tư độ dài của nó, và là một số dương mặc dù đoạn thẳng không có diện tích. Những tập nào khác không có diện tích vẫn có thể có dung lượng dương?
