---
title: "Lời giải"
source: content/C13-monte-carlo-methods/02-generating-random-variables/solutions.md
source_hash: "c00f8031"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rvgn-opening

1. $U = k \, 2^{-53}$ với một số nguyên $0 \le k < 2^{53}$. Nó bằng $0$ khi 53 bit cao nhất của $B_1$ đều bằng không, với xác suất $2^{-53}$. Nó không bao giờ bằng $1$, vì giá trị lớn nhất của nó là $1 - 2^{-53}$.
2. $U$ có thể bằng $0$, và khi đó $-\log U$ bằng vô cùng. Số $1 - U$ nằm trong $[2^{-53}, 1]$, nên $E = -\log(1 - U)$ hữu hạn và không vượt quá $53 \log 2 = 36.7368$.
3. Theo @thm:rejection-correct, một vòng chấp nhận với xác suất $1/M = 0.760173$.
4. Gọi $S$ là dấu. Với một tập Borel $B$, tính độc lập cho $\mathbb{P}(S \lvert Z \rvert \in B) = \frac12 \mathbb{P}(\lvert Z \rvert \in B) + \frac12 \mathbb{P}(-\lvert Z \rvert \in B)$. Với mật độ $2\varphi$ của $\lvert Z \rvert$ và tính chẵn của $\varphi$, biểu thức này bằng $\int_B \varphi$. Một dấu phụ thuộc vào $\lvert Z \rvert$ có thể phá vỡ điều này. Với quy tắc “dấu cộng khi $\lvert Z \rvert \ge 1$, một dấu công bằng trong trường hợp ngược lại”, $Z$ không bao giờ nhỏ hơn $-1$, nên phân phối của nó không đối xứng.
:::

::: answer chk:rvgn-uniform

1. Đặt $h = 2^{-53}$ và $K = 2^{53} = 1/h$. Khi đó $\mathbb{E} U^2 = h^2 \sum_{k < K} k^2 = h^2 (K - 1) K (2K - 1)/6 = (1 - h)(2 - h)/6$. Vậy $\mathbb{E} U^2 - \frac13 = -\frac{h}{2} + \frac{h^2}{6}$. Hàm $x^2$ có hằng số Lipschitz $L = 2$ trên $[0, 1]$, nên phần 2 cho phép một sai số đến $h$. Sai số $\frac{h}{2} - \frac{h^2}{6}$ nhỏ hơn $h$, nên kết quả phù hợp.
2. $c_1 + c_2 a = -5 + 5 = 0$. Các điểm $(u_k, u_{k+1})$ nằm trên các đường thẳng $-5 x_1 + x_2 = j$. Trong hình vuông mở, $-5 < -5 x_1 + x_2 < 1$, nên $j \in \{-4, \dots, 0\}$: năm đường thẳng, như trong phần 1 của @thm:rvgn-lcg-lattice.
3. $A 0 = 0$, nên trạng thái $0$ là điểm bất động và có chu kỳ $1$. Vì $A$ khả nghịch, một trạng thái khác không không bao giờ đi đến $0$. Định lý nói về $2^s - 1$ trạng thái khác không.
:::

::: answer chk:rvgn-inverse

1. $F(x) = x^2$ trên $[0, 1]$, nên $F^{-1}(u) = \sqrt u$.
2. $J = j$ khi và chỉ khi $j/m \le U < (j + 1)/m$. Với một biến đều $U$, khoảng này có xác suất $1/m$, với mỗi $j = 0, \dots, m - 1$.
3. Ta cần $80 \cdot 2^{-s} \le 10^{-6}$, tức là $2^s \ge 8 \cdot 10^7$. Vì $2^{26} = 67\,108\,864$ và $2^{27} = 134\,217\,728$, ta cần $27$ bước.
:::

::: answer chk:rvgn-rejection

1. $M - \int 0 = M$: mỗi vòng đều tính $f$, và số vòng trung bình là $M$.
2. Không. Với $\ell(x) = -\log(1 + x^2)$, ta có $\ell''(x) = 2(x^2 - 1)/(1 + x^2)^2$, là số dương khi $\lvert x \rvert > 1$. Vậy $\log f$ không lõm.
3. Chứng minh dùng $\int_m^x f \le 1$. Không có điều này thì cận sai. Hàm $f$ bằng $1$ trên $[0, 10]$ và bằng $0$ ở chỗ khác là lõm loga với $c = 1$ và $m = 0$, nhưng $f(5) = 1 > e^{1 - 5}$. Tích phân của nó là $10$.
:::

::: answer chk:rvgn-ratio

1. Với $t > 0$, phần 2 với $t h$ thay cho $h$ cho mật độ $t h / \int t h = h / \int h$. Chỉ có miền thay đổi, còn phân phối của $V/U$ giữ nguyên.
2. $a = \sup \sqrt{h} = 1$. Hàm $x e^{-x/2}$ đạt giá trị lớn nhất tại $x = 2$, nên $b_+ = 2/e$. Với $x < 0$, $h(x) = 0$, và tại $x = 0$, tích $x \sqrt{h(x)}$ bằng $0$, nên $b_- = 0$.
3. $V/U = 0$ nghĩa là $V = 0$. Đó là các điểm $(u, 0)$ với $0 < u \le \sqrt{h(0)}$, tạo thành một đoạn thẳng. Đoạn này có diện tích $0$, nên giá trị $0$ có xác suất $0$, đúng như phải xảy ra với một mật độ.
:::

::: answer chk:rvgn-ziggurat

1. Vòng cần bộ lấy mẫu đuôi khi $I = 0$ và $X \ge r$. Điều này có xác suất $\frac18 \int_r^\infty f / v = \frac18 (1 - r f(r)/v)$. Theo bảng, $r f(r) = 2.338372 \cdot 0.064960 = 0.151901$, nên xác suất là $\frac18 (1 - 0.862215) = 0.137785/8 = 0.017223$.
2. Với $X < x_{I-1}$, một hàm $f$ giảm cho $f(X) > f(x_{I-1}) \ge Y$. Vậy điểm $(X, Y)$ nằm dưới đồ thị, và bước 2 của chứng minh đúng. Với một hàm $f$ không giảm, lối tắt này có thể chấp nhận các điểm nằm trên đồ thị.
3. Mật độ $e^{-x} / \int_r^\infty e^{-x} \, dx = e^{-(x - r)}$ trên $(r, \infty)$ là mật độ của phân phối của $r + E$ với $E \sim \operatorname{Exp}(1)$. Đây là tính không nhớ của phân phối mũ.
:::

::: answer chk:rvgn-gamma-vectors

1. Với $W \le 0$, giá trị $X = d W^3$ không dương, và mật độ gamma bằng $0$ ở đó. Trong bộ lấy mẫu loại bỏ của chứng minh, mật độ mục tiêu của $Z$ bằng $0$ trên $\{ w \le 0 \}$. Vậy một vòng như vậy luôn bị loại bỏ. Hơn nữa, $\log W$ không xác định.
2. $A = \begin{pmatrix} 1 & 0 \\ 1 & 0 \end{pmatrix}$ có $A A^\top = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$. Khi đó $A Z = (Z_1, Z_1)$: một giá trị chuẩn trên đường chéo, tức là phân phối $\mathcal{N}(0, \Sigma)$ với $\Sigma$ suy biến.
3. Lấy $X = \Theta \, U^{1/d}$ với $U$ độc lập với $\Theta$. Với một tập Borel $B \subseteq S^{d-1}$ và $0 < s \le 1$, theo @prop:omeas-dilation, $\mathbb{P}(\Theta \in B, \, U^{1/d} \le s) = \sigma(B) s^d = \lambda(s \, C(B)) / \lambda(\mathbb{B})$. Đây là các giá trị của phân phối đều trên $\mathbb{B}$ tại các tập $s \, C(B)$. Như trong chứng minh của @prop:rvgn-sphere, các tập như vậy xác định phân phối.
:::

::: answer chk:rvgn-combinatorial

1. $2^{64} = 4^{32} \equiv 1 \pmod 3$, nên $t = 1$. Một từ được giữ lại với xác suất $(2^{64} - 1)/2^{64}$. Số từ có phân phối hình học với kỳ vọng $2^{64}/(2^{64} - 1) = 1 + 5.4 \cdot 10^{-20}$.
2. $1/n$. Theo @prop:rvgn-reservoir với $t = n - 1$, ô chứa mỗi phần tử trong $n$ phần tử với cùng một xác suất.
3. Điểm thứ nhất là điểm nhỏ hơn trong hai điểm đều độc lập của $[0, 1]$. Hàm phân phối của nó là $1 - (1 - t)^2$, nên mật độ của nó là $2(1 - t)$ trên $[0, 1]$.
:::

::: answer chk:rvgn-next

1. Các bộ ba chồng lên nhau có chung tọa độ, nên chúng không độc lập. Khi đó các số đếm không có phân phối đa thức, và kỳ vọng và phân phối của $X^2$ từ P1 không áp dụng được. Các bộ ba rời nhau của một bộ sinh lý tưởng thì độc lập.
2. Nhóm $\ge 20$ chứa các khoảng cách $j \ge 20$, với xác suất $\sum_{j \ge 20} p (1 - p)^j = (1 - p)^{20} = 0.9^{20} = 0.121577$.
:::

## Bài tập

::: solution exr:rvgn-weibull
Giải $u = 1 - e^{-x^k}$: $F^{-1}(u) = (-\log(1 - u))^{1/k}$. Với $u = 0.5$ và $k = 2$, mẫu là $\sqrt{\log 2} = 0.832555$.
:::

::: solution exr:rvgn-geometric
Đặt $X = \lfloor \log U / \log(1 - p) \rfloor$. Cả hai lôgarit đều không vượt quá $0$, và $\log(1 - p) < 0$, nên tỉ số ít nhất bằng $0$. Ta có $X = j$ khi và chỉ khi $j \le \log U / \log(1 - p) < j + 1$. Nhân với $\log(1 - p) < 0$: điều này tương đương với $(j + 1) \log(1 - p) < \log U \le j \log(1 - p)$, tức là $(1 - p)^{j+1} < U \le (1 - p)^j$. Với $U$ đều trên $(0, 1]$, biến cố này có xác suất $(1 - p)^j - (1 - p)^{j+1} = p (1 - p)^j$.
:::

::: solution exr:rvgn-half-normal-rate
Tỉ số là $2 \varphi(x) / (\theta e^{-\theta x}) = (2\varphi(0)/\theta) \, e^{\theta x - x^2/2}$. Số mũ $\theta x - x^2/2 = \frac{\theta^2}{2} - \frac12 (x - \theta)^2$ lớn nhất tại $x = \theta$. Vậy $M(\theta) = 2 \varphi(0) e^{\theta^2/2} / \theta$. Đạo hàm của $\log M(\theta) = \log(2\varphi(0)) + \theta^2/2 - \log \theta$ là $\theta - 1/\theta$. Nó âm trên $(0, 1)$ và dương trên $(1, \infty)$, nên $\theta = 1$ cho giá trị nhỏ nhất $M(1) = 2 \varphi(0) \sqrt e = 1.3154892$. Tỉ lệ chấp nhận là $1/M(1) = 0.760173$.
:::

::: solution exr:rvgn-exp-region
Theo phần 1 của @thm:rvgn-ratio-of-uniforms, diện tích là $\frac12 \int_0^\infty e^{-x} \, dx = \frac12$. Theo phần 3 và câu trả lời cho @chk:rvgn-ratio, $a = 1$, $b_+ = 2/e$ và $b_- = 0$, nên $C_h$ nằm trong $[0, 1] \times [0, 2/e]$. Tỉ lệ chấp nhận là $\frac12 / (2/e) = e/4 = 0.679570$.
:::

::: solution exr:rvgn-box-muller
Cho $Z = (Z_1, Z_2)$, $R = |Z|$ và $\Theta = Z/R$. Theo @prop:rvgn-sphere, $\Theta$ có phân phối $\sigma$ trên $S^1$ và độc lập với $R$. Đặt $R' = \sqrt{-2 \log U}$ và $\Theta' = (\cos 2\psi V, \sin 2\psi V)$. Chúng độc lập. Nếu $R'$ có phân phối của $R$ và $\Theta'$ có phân phối $\sigma$, thì $(R', \Theta')$ và $(R, \Theta)$ có cùng phân phối, và $R' \Theta'$ có phân phối của $R \Theta = Z$.

Phân phối của $R$. Ánh xạ tọa độ cực $(r, \theta) \mapsto (r \cos \theta, r \sin \theta)$ là một vi phôi $C^1$ từ $(0, \infty) \times (0, 2\psi)$ lên mặt phẳng bỏ đi tia $[0, \infty) \times \{0\}$, là một tập có độ đo không. Định thức Jacobi của nó là $r$. Theo @thm:cvar-change-of-variables và định lý Tonelli,
$$ \mathbb{P}(R \le s) = \int_0^{2\psi} \int_0^s \frac{e^{-r^2/2}}{2\psi} \, r \, dr \, d\theta = 1 - e^{-s^2/2} . $$
Ngoài ra $\mathbb{P}(R' \le s) = \mathbb{P}(U \ge e^{-s^2/2}) = 1 - e^{-s^2/2}$.

Phân phối của $\Theta'$. Với một cung $B = \{ (\cos \theta, \sin \theta) : \alpha < \theta < \beta \}$ với $0 \le \alpha < \beta \le 2\psi$, nón $C(B)$ là một hình quạt. Cùng phép đổi biến đó cho $\lambda(C(B)) = \int_\alpha^\beta \int_0^1 r \, dr \, d\theta = (\beta - \alpha)/2$, và $\lambda(\mathbb{B}) = \psi$. Vậy $\sigma(B) = (\beta - \alpha)/(2\psi) = \mathbb{P}(2\psi V \in (\alpha, \beta))$. Họ gồm các cung và tập rỗng đóng với phép giao và sinh ra các tập Borel của $S^1$ bỏ đi điểm $(1, 0)$, là điểm có xác suất $0$ dưới cả hai phân phối. Theo @prop:salg-sigma-finite-uniqueness, phân phối của $\Theta'$ là $\sigma$.
:::

::: solution exr:rvgn-randu-recurrence
Ta có $x_{k+1} \equiv a x_k$ và $x_{k+2} \equiv a^2 x_k \pmod{2^{31}}$. Theo @ex:rvgn-randu, $a^2 \equiv 6a - 9$. Vậy $x_{k+2} \equiv 6 a x_k - 9 x_k \equiv 6 x_{k+1} - 9 x_k$. Điều này nói rằng $9 x_k - 6 x_{k+1} + x_{k+2} \equiv 0$, nên $c = (9, -6, 1)$, là vectơ của @ex:rvgn-randu.
:::

::: solution exr:rvgn-taylor-squeeze
Vì $e^{-t} \ge 1 - t$, ta có $f(x) = 2\varphi(0) e^{-x^2/2} \ge 2\varphi(0)(1 - x^2/2)$. Hơn nữa $f \ge 0$, nên $0 \le s \le f$, và $s$ liên tục, nên nó là một hàm kẹp. Nó bằng không khi $x \ge \sqrt 2$, và
$$ \int s = 2\varphi(0) \int_0^{\sqrt 2} \Big( 1 - \frac{x^2}{2} \Big) dx = 2\varphi(0) \Big( \sqrt 2 - \frac{\sqrt 2}{3} \Big) = \frac{4 \sqrt 2 \, \varphi(0)}{3} = 0.752253 . $$
Theo @prop:rvgn-squeeze, số lần tính trung bình là $M - \int s = 1.315489 - 0.752253 = 0.563236$. Hàm kẹp của @ex:rvgn-half-normal-squeeze cần $0.3737$. Nó chứa nhiều diện tích hơn, vì nó đi theo hàm bao $M e^{-y}$ chứ không đi theo hình dạng của $f$ tại $0$.
:::

::: solution exr:rvgn-cauchy-ratio
Với $u > 0$, điều kiện $u \le \sqrt{h(v/u)}$ có dạng $u^2 \le u^2 / (u^2 + v^2)$, tức là $u^2 + v^2 \le 1$. Vậy $C_h$ là nửa hình tròn. Trong tọa độ cực, như trong @exr:rvgn-box-muller, diện tích của nó là $\int_{-\psi/2}^{\psi/2} \int_0^1 r \, dr \, d\theta = \psi/2$. Phần 1 cho $\frac12 \int (1 + x^2)^{-1} \, dx = \psi/2$, cùng một giá trị.
:::

::: solution exr:rvgn-beta
Cặp $(X, Y)$ có mật độ $x^{a-1} y^{b-1} e^{-x-y} / (\Gamma(a) \Gamma(b))$ trên $(0, \infty)^2$. Ánh xạ $(s, t) \mapsto (s t, s (1 - t))$ là một vi phôi $C^1$ từ $(0, \infty) \times (0, 1)$ lên $(0, \infty)^2$, với ánh xạ ngược $(x, y) \mapsto (x + y, x/(x + y))$. Định thức Jacobi của nó là $\det \begin{pmatrix} t & s \\ 1 - t & -s \end{pmatrix} = -s$. Theo P1, @thm:jd-change-of-variables, cặp $(S, T) = (X + Y, X/(X + Y))$ có mật độ
$$ \frac{(st)^{a-1} (s(1 - t))^{b-1} e^{-s} s}{\Gamma(a) \Gamma(b)} = \frac{s^{a+b-1} e^{-s}}{\Gamma(a) \Gamma(b)} \cdot t^{a-1} (1 - t)^{b-1} . $$
Mật độ này là tích của một hàm theo $s$ và một hàm theo $t$. Vậy $S$ và $T$ độc lập, và mỗi biến có mật độ tỉ lệ với thừa số của nó. Do đó $S \sim \operatorname{Gamma}(a + b)$ và $T$ có phân phối beta của @def:beta-law với các tham số $a$ và $b$.
:::

::: solution exr:rvgn-sphere-angles
Theo @prop:rvgn-sphere, $\Theta = Z/|Z|$, nên $\Theta_3^2 = Z_3^2 / (Z_1^2 + Z_2^2 + Z_3^2)$. Với $x > 0$, $\mathbb{P}(Z_i^2/2 \le x) = 2 \int_0^{\sqrt{2x}} \varphi$. Đạo hàm của nó là $2 \varphi(\sqrt{2x}) (2x)^{-1/2} = x^{-1/2} e^{-x} / \sqrt{\psi}$. Vậy $Z_i^2 / 2 \sim \operatorname{Gamma}(\frac12)$, và $\Gamma(\frac12) = \sqrt\psi$. Theo @exr:rvgn-beta, $(Z_1^2 + Z_2^2)/2 \sim \operatorname{Gamma}(1)$, và khi đó $\Theta_3^2 \sim \operatorname{Beta}(\frac12, 1)$. Mật độ của nó là $\frac12 t^{-1/2}$ trên $(0, 1)$. Vậy với $0 \le y \le 1$,
$$ \mathbb{P}(\lvert \Theta_3 \rvert \le y) = \mathbb{P}(\Theta_3^2 \le y^2) = \int_0^{y^2} \tfrac12 t^{-1/2} \, dt = y . $$
Phép đổi dấu $Z_3 \mapsto -Z_3$ giữ nguyên phân phối của $Z$, nên $\Theta_3$ và $-\Theta_3$ có cùng phân phối. Do đó $\mathbb{P}(0 < \Theta_3 \le y) = y/2$, và $\Theta_3$ đều trên $[-1, 1]$.

Với một góc cực đều $\Phi$ trên $[0, \psi]$, $\Theta_3 = \cos \Phi$. Khi đó $\lvert \cos \Phi \rvert > 0.9$ khi và chỉ khi $\Phi < \arccos 0.9$ hoặc $\Phi > \psi - \arccos 0.9$. Điều này có xác suất $2 \arccos(0.9)/\psi = 0.287133$, chứ không phải $0.1$.
:::

::: solution exr:rvgn-reservoir-count
Theo @prop:rvgn-reservoir với $t = n - 1$, các ô chứa một tập con đều cỡ $k$ của $n$ phần tử. Trong $\binom{n}{k}$ tập con, có $\binom{n-1}{k-1}$ tập chứa $x_t$. Vậy xác suất là $\binom{n-1}{k-1} / \binom{n}{k} = k/n$.

Để có các cận, ta có $1/s \le \int_{s-1}^{s} dx/x$ và $1/s \ge \int_s^{s+1} dx/x$, vì $1/x$ giảm. Lấy tổng theo $s = k + 1, \dots, n$:
$$ \log \frac{n + 1}{k + 1} \le H_n - H_k \le \log \frac{n}{k} . $$
Nhân với $k$. Với $n = 10^6$ và $k = 10$, các cận là $114.18$ và $115.13$, ở hai bên giá trị chính xác $114.6376$.
:::

::: solution exr:rvgn-three-samplers
Dùng các hàm BoxMuller, NormalRatio và Zig128.Normal của examples/C13/rng, mỗi hàm với một hạt giống riêng, và đếm số vòng. Đo thời gian một vòng lặp gồm $10^6$ giá trị và lấy thời gian tốt nhất của năm lần chạy. Thời gian của chúng tôi nằm trong bảng của @sec:rvgn-opening, còn thời gian của bạn phụ thuộc vào máy.

Phương pháp Box-Muller không có phép loại bỏ: một cặp biến đều cho hai giá trị. Với một phương pháp có tỉ lệ chấp nhận $p$, số vòng cho mỗi giá trị có phân phối hình học với kỳ vọng $1/p$ và phương sai $(1 - p)/p^2$. Vậy trung bình của $n$ giá trị có sai số chuẩn $\sqrt{1 - p} / (p \sqrt n)$. Với phương pháp tỉ số các biến đều, $p = 0.7306$ và $n = 10^6$ cho sai số chuẩn $0.00071$, và @ex:rvgn-normal-ratio đo được $1.36923 \pm 0.00071$ vòng với hạt giống $51$. Với ziggurat, $p = 1/M = 0.987789$ cho sai số chuẩn $0.00011$ ứng với kỳ vọng $1.012362$. Một giá trị trung bình đo được lệch quá ba sai số chuẩn cho thấy có lỗi trong mã nguồn.
:::

::: solution exr:rvgn-planes-2d
Với $d = 2$, phần 2 của @thm:rvgn-lcg-lattice cho ít hơn $(2m)^{1/2}$ đường thẳng. Vì $2m = 2^{32} - 2 < 2^{32}$, số này nhỏ hơn $2^{16} = 65536$.

Với $a = 16807$, vectơ $c = (-16807, 1)$ có $c_1 + c_2 a = 0$ và $\lvert c_1 \rvert + \lvert c_2 \rvert = 16808$. Cho $c \ne 0$ thỏa mãn đồng dư thức. Nếu $c_2 = 0$, thì $m$ chia hết $c_1 \ne 0$, nên $\lvert c_1 \rvert \ge m$. Nếu $\lvert c_2 \rvert \ge 16808$, tổng ít nhất bằng $16808$. Trong trường hợp còn lại, $1 \le \lvert c_2 \rvert \le 16807$, và $c_1 = -16807 c_2 + j m$ với một số nguyên $j$. Ở đây $16807 \lvert c_2 \rvert \le 16807^2 = 282\,475\,249 < m/2$. Nếu $j \ne 0$, thì $\lvert c_1 \rvert > m/2$. Nếu $j = 0$, thì $\lvert c_1 \rvert = 16807 \lvert c_2 \rvert \ge 16807$, và tổng ít nhất bằng $16808$. Vậy giá trị nhỏ nhất là $16808$.
:::

::: solution exr:rvgn-ppp-disc
Cho $N$ có cường độ $\Lambda = \rho \lambda$ trên mặt phẳng, và lấy $B = D$, nên $\Lambda(D) = \rho \psi$. Số đếm $N(D)$ có phân phối $\operatorname{Poisson}(\rho \psi)$. Theo @prop:ppp-conditional, khi biết $N(D) = n$, các điểm trong $D$ là $n$ điểm đều độc lập của $D$. Vậy bộ lấy mẫu lấy $n$ từ $\operatorname{Poisson}(\rho \psi)$, chẳng hạn bằng bảng chỉ dẫn của @sec:rvgn-inverse, rồi lấy $n$ điểm đều độc lập của $D$.

Để có các điểm đều, đặt $R = \sqrt U$ và $\Phi = 2\psi V$. Khi đó $\mathbb{P}(R \le r) = r^2$, nên $R$ có mật độ $2r$ trên $(0, 1)$, và $\Phi$ có mật độ $1/(2\psi)$ trên $(0, 2\psi)$. Cặp này có mật độ $r/\psi$. Ánh xạ tọa độ cực của @exr:rvgn-box-muller có định thức Jacobi $r$. Theo phần 2 của @thm:cvar-change-of-variables, điểm $(R \cos \Phi, R \sin \Phi)$ có mật độ $(r/\psi)/r = 1/\psi$ trên $D$, ngoài một tập có độ đo không. Đây là phân phối đều trên $D$.
:::

::: solution exr:rvgn-ziggurat-unique
Kế hoạch: $v$ giảm theo $r$; khi đó mọi $x_i$ tăng theo $r$; nên hàm $G(r) = f(x_1) + v/x_1$ giảm; nó đi từ $+\infty$ đến $0$.

Bước 1. Cho $r < r'$. Vì $f > f(r')$ trên $[r, r')$,
$$ v(r') - v(r) = r' f(r') - r f(r) - \int_r^{r'} f < r (f(r') - f(r)) < 0 . $$
Vậy $v$ liên tục và giảm ngặt. Khi $r \to 0$, $v(r) \to \int_0^\infty f > 0$. Khi $r \to \infty$, $v(r) \to 0$, vì $\frac{r}{2} f(r) \le \int_{r/2}^r f \to 0$.

Bước 2. Đặt $x_{N-1} = r$ và $y_{i-1} = f(x_i) + v/x_i$. Khi $y_{i-1} < 1$, đặt $x_{i-1} = f^{-1}(y_{i-1})$, là một điểm của $(0, x_i)$. Gọi $R$ là tập các $r$ sao cho $y_{N-2}, \dots, y_1$ đều nhỏ hơn $1$, và đặt $G(r) = y_0$ trên $R$. Bằng quy nạp đi xuống, mỗi $x_i$ liên tục và tăng ngặt theo $r$: nếu $x_i$ tăng và $v$ giảm, thì $y_{i-1}$ giảm, và $f^{-1}$ là hàm giảm. Vậy mỗi $y_i$ giảm ngặt, và $G$ liên tục và giảm ngặt trên $R$. Đặc biệt, $r \in R$ và $r' > r$ kéo theo $r' \in R$.

Bước 3. Khi $r \to \infty$, $x_{N-1} \to \infty$, nên $y_{N-2} \to 0$ và $x_{N-2} \to \infty$. Bằng quy nạp, mọi $y_i \to 0$. Vậy $r \in R$ khi $r$ lớn, và $G(r) \to 0$.

Bước 4. Với $N = 2$, $R = (0, \infty)$ và $G(r) = f(r) + v(r)/r \to \infty$ khi $r \to 0$. Với $N \ge 3$, $y_{N-2} = f(r) + v/r \to \infty$ khi $r \to 0$, nên $R = (r_*, \infty)$ hoặc $[r_*, \infty)$ với $r_* > 0$. Tại $r_*$, có một $y_j \ge 1$: nếu không, theo tính liên tục, $R$ sẽ chứa các điểm nhỏ hơn $r_*$. Gọi $j$ là chỉ số lớn nhất như vậy. Từ bên phải, $y_j(r) < 1$ dần đến $y_j(r_*)$, nên $y_j(r_*) = 1$ và $x_j(r) \to 0$. Khi đó $y_{j-1} = f(x_j) + v/x_j \to \infty$. Nếu $j \ge 2$, điều này mâu thuẫn với $y_{j-1} < 1$ trên $R$. Vậy $j = 1$, và $G(r) \to \infty$ khi $r \downarrow r_*$.

Vậy $G$ liên tục và giảm ngặt trên một nửa đường thẳng mở, từ $+\infty$ đến $0$. Có đúng một $r$ cho $G(r) = 1$, và khi đó $x_0 = f^{-1}(1) = 0$.
:::

::: solution exr:rvgn-lean-uniform
Trên giấy: $\sum_{k=0}^{n-1} k \cdot \frac1n = \frac1n \cdot \frac{(n - 1) n}{2} = \frac{n - 1}{2}$.

Trong Lean, viết lại bằng giá trị của phân phối đều tại một điểm của tập, rồi bằng cỡ của `Finset.range n`. Mã đã được biên dịch bằng Lean 4 và Mathlib.

```lean
import Mathlib

open MeasureTheory

example (n : ℕ) {k : ℕ} (hk : k ∈ Finset.range n) :
    Measure.uniformOfFinset (Finset.range n) {k} = (n : ENNReal)⁻¹ := by
  rw [Measure.uniformOfFinset_apply_singleton_of_mem hk, Finset.card_range]
```
:::
