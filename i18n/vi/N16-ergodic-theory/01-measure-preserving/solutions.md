---
title: "Lời giải"
source: content/N16-ergodic-theory/01-measure-preserving/solutions.md
source_hash: "a75c4f71"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mps-opening
1. Quỹ đạo của $\frac17$ là $\frac17, \frac27, \frac47, \frac17, \dots$ với chu kỳ $3$. Quỹ đạo của $\frac{1}{12}$ là $\frac{1}{12}, \frac16, \frac13, \frac23, \frac13, \dots$, nên nó có chu kỳ $2$ từ điểm thứ ba trở đi.
2. Sau đúng $k$ bước. Sau $n < k$ bước điểm là $(2^n a \bmod 2^k)/2^k$, và $2^n a$ không chia hết cho $2^k$.
3. Tập $T^{-1}J = [\frac18, \frac14) \cup [\frac58, \frac34)$ có độ dài $\frac14$, độ dài của $J$. Ảnh $TJ = [\frac12, 1)$ có độ dài $\frac12$.
:::

::: answer chk:mps-systems
1. Các hoán vị. Nếu $T$ bảo toàn độ đo, mỗi điểm $j$ có $\mu(T^{-1}\{j\}) = \frac1n$, nên nó có đúng một nghịch ảnh.
2. Họ $\{\emptyset\}$ là một π-hệ và sinh ra $\{\emptyset, Y\}$. Cho $\mu(X) = 1$ và $\nu(Y) = 2$. Với mọi ánh xạ $T$ điều kiện đúng trên họ này, vì $\mu(\emptyset) = \nu(\emptyset)$, nhưng $\mu(T^{-1}Y) \ne \nu(Y)$.
3. Tập các điểm ghé thăm $A$ là $\bigcup_{n \ge 0} T^{-n}A$. Mỗi $T^{-n}A$ có độ đo $\mu(A) = 0$, nên hợp là một tập không.
:::

::: answer chk:mps-torus
1. Một điểm của xuyến là một lớp các vectơ $x + k$ với $k \in \mathbb{Z}^d$. Lớp của $A(x + k) = Ax + Ak$ không phụ thuộc vào $k$ khi và chỉ khi $Ak$ là một vectơ nguyên với mọi vectơ nguyên $k$. Các cột của $A$ là các vectơ $Ak$ như vậy.
2. Ánh xạ là đồng nhất nếu $Ax - x$ là một vectơ nguyên với mọi $x$. Hàm này của $x$ liên tục, nên nó là hằng và bằng giá trị $0$ của nó tại $x = 0$. Vậy $A$ là ma trận đơn vị. Tương tự, ánh xạ là hằng chỉ khi $A = 0$.
3. Ánh xạ con mèo bảo toàn $m$, nên tích phân là $\int \cos(2 \pi (3x + 5y)) \, dm = 0$.
:::

::: answer chk:mps-shifts
1. Đây là xác suất để $x_1 = 0$, nên nó là $(pP)_0 = 0.9$. Nhưng $\mu_{p,P}[0] = 1$, và phép dịch không bảo toàn độ đo.
2. Ma trận đơn vị: mọi vectơ xác suất đều là dừng.
3. Hầu chắc chắn $x = 000\dots$, nên $h_*\mu$ là khối lượng điểm tại $0$. Ánh xạ nhân đôi bảo toàn nó, vì $T0 = 0$. Điều này cũng suy ra từ $h \circ \sigma = T \circ h$.
:::

::: answer chk:mps-density
1. Với ánh xạ nhân đôi $\mathcal{L}1(y) = \frac12 + \frac12 = 1$. Với $x \mapsto x^2$ nghịch ảnh duy nhất là $\sqrt y$, nên $\mathcal{L}1(y) = \frac{1}{2 \sqrt y}$.
2. Trong tổng cho $\mathcal{L}((f \circ T) g)(y)$ mỗi nghịch ảnh $x$ của $y$ có $f(Tx) = f(y)$, và thừa số này đi ra ngoài tổng.
3. Nó nói rằng mọi ánh xạ đều bảo toàn độ đo không. Một nghiệm chỉ có ích nếu tích phân của nó dương. Nếu tích phân cũng hữu hạn, ta chia cho nó và được một hệ.
:::

::: answer chk:mps-constructions
1. Cho $\varphi : X' \to Y$ và $\psi : Y' \to Z$ là các ánh xạ nhân tử, và đặt $X'' = \{ x \in X' : \varphi(x) \in Y' \}$. Khi đó $\mu(X'') = \nu(Y') = 1$. Nếu $x \in X''$, thì $Tx \in X'$ và $\varphi(Tx) = S\varphi(x) \in SY' \subseteq Y'$, nên $Tx \in X''$. Trên $X''$ ánh xạ $\psi \circ \varphi$ giao hoán với các ánh xạ của các hệ, và nó đưa $\mu$ tới độ đo của $Z$.
2. Đó là chính hệ đó, sai khác các tập không. Cho $T$ là một song ánh của $X'$ với $\mu(X') = 1$. Hầu mọi lịch sử có mọi tọa độ trong $X'$, và khi đó $x_i = T^{-i}x_0$. Vậy $\varphi$ là đơn ánh trên một tập có độ đo toàn phần, và ánh xạ ngược của nó là $x \mapsto (x, T^{-1}x, T^{-2}x, \dots)$.
3. Phép dịch Bernoulli hai phía của $p$. Một lịch sử là một dãy $x^{(0)}, x^{(1)}, \dots$ các điểm của $\Sigma_k$ với $\sigma x^{(i+1)} = x^{(i)}$. Mỗi bước thêm một ký hiệu ở bên trái. Vậy các lịch sử là các dãy hai phía, và $x^{(i)}$ là phần bắt đầu tại vị trí $-i$. Dưới độ đo hai phía, $x^{(i)}$ có phân phối $\mu_p$, nên phần 1 của @thm:mps-natural-extension cho thấy các độ đo trùng nhau.
:::

::: answer chk:mps-koopman
1. Ta có $\mathcal{L}e_n(y) = \frac12 \left( e^{\pi i n y} + e^{\pi i n (y + 1)} \right) = \frac{1 + (-1)^n}{2} e^{\pi i n y}$. Đây là $e_{n/2}$ với $n$ chẵn, và là $0$ với $n$ lẻ.
2. Ta có $(fg)(Tx) = f(Tx) g(Tx)$. Toán tử $-U_T$ đưa hằng số $1$ tới $-1$, nhưng mọi toán tử Koopman đưa hằng số $1$ tới chính nó. Vậy nó không phải là một toán tử Koopman.
3. Phép dịch hai phía khả nghịch, nên $U_\sigma$ là unita. Phép dịch một phía được xét trên một không gian chuẩn, và nó không khả nghịch nếu có hai số $p_j$ dương. Khi đó $U_\sigma$ không unita, theo @prop:mps-koopman.
:::

::: answer chk:mps-ergodic
1. Các hoán vị chỉ gồm một chu trình duy nhất. Mỗi chu trình của một hoán vị là một tập bất biến.
2. Có. Cho $f \in L^2(0, 1)$ bất biến. Mở rộng chẵn của nó lên $[-1, 1]$ có một chuỗi Fourier, nên $f(x) = \sum_{n \ge 0} a_n \cos(\pi n x)$ trong $L^2$. Với ánh xạ lều $T$ ta có $\cos(\pi n T x) = \cos(2 \pi n x)$ trên cả hai nửa, vì $\cos(\pi n (2 - 2x)) = \cos(2 \pi n x)$. Vậy $f \circ T = \sum_n a_n \cos(2 \pi n x)$, và $a_{2n} = a_n$. Như trong @prop:mps-doubling, $a_n = 0$ với $n \ge 1$, và $f$ là hằng.
3. Tập $A$ các dãy bằng $0$ từ một vị trí nào đó trở đi là bất biến. Hầu mọi dãy là $000\dots$ hoặc $111\dots$, mỗi dãy có xác suất $\frac12$. Vậy $A$ có độ đo $\frac12$.
:::

::: answer chk:mps-computing
1. Các tử số là $1, 2, 4, 8, 16, 9, 18, 13, 3, 6, 12$, rồi lại $1$. Chu kỳ là $11$.
2. Các ô $I_1$ và $I_3$ được biến lên $[0, \frac12)$, còn $I_2$ và $I_4$ lên $[\frac12, 1)$. Vậy hàng thứ nhất và hàng thứ ba là $(\frac12, \frac12, 0, 0)$, còn hàng thứ hai và hàng thứ tư là $(0, 0, \frac12, \frac12)$. Mỗi cột có tổng bằng $1$, nên $(\frac14, \frac14, \frac14, \frac14)$ là phân phối dừng.
3. Chương trình tính $2a$ với $a < q$ trong $64$ bit. Số này phải nhỏ hơn $2^{64}$.
:::

## Lời giải

::: solution exr:mps-square
Không: $T^{-1}[0, \frac14] = [0, \frac12]$ có độ đo $\frac12$, nhưng $m[0, \frac14] = \frac14$. Các điểm $0$ và $1$ là các điểm bất động. Vậy $T$ bảo toàn các khối lượng điểm $\delta_0$ và $\delta_1$, vì $\delta_0(T^{-1}A) = 1$ khi và chỉ khi $T0 = 0 \in A$, và tương tự với $1$.
:::

::: solution exr:mps-tent
Cho $0 \le a < b \le 1$. Trên $[0, \frac12]$ ánh xạ là $2x$, và trên $[\frac12, 1]$ nó là $2 - 2x$. Vậy $T^{-1}[a, b)$ là hợp của $[\frac a2, \frac b2)$ và $(1 - \frac b2, 1 - \frac a2]$, và các khoảng này không có điểm chung. Độ đo của hợp là $2 \cdot \frac{b - a}{2} = b - a$. Các khoảng $[a, b)$ và $\emptyset$ tạo thành một π-hệ sinh ra các tập Borel của $[0, 1]$, và @prop:mps-pi-system áp dụng được.
:::

::: solution exr:mps-words
Ta có $\mu[00] = \frac56 \cdot \frac{9}{10} = \frac34$, $\mu[01] = \frac56 \cdot \frac1{10} = \frac1{12}$, $\mu[10] = \frac16 \cdot \frac12 = \frac1{12}$ và $\mu[11] = \frac1{12}$. Tổng là $1$. Ta có $\mu[00] + \mu[01] = \mu[0]$ và $\mu[00] + \mu[10] = \mu(\sigma^{-1}[0]) = \mu[0]$, nên $\mu[01] = \mu[10]$. Điều này đúng với mọi phép dịch Markov có hai trạng thái.
:::

::: solution exr:mps-kernel
Ta cần $3x + y$ và $x + y$ là các số nguyên với $x, y \in [0, 1)$. Hiệu $2x$ là một số nguyên, nên $x = 0$ hoặc $x = \frac12$. Vì $x + y$ là một số nguyên, $y = 0$ hoặc $y = \frac12$ tương ứng trong hai trường hợp này. Hai điểm là $(0, 0)$ và $(\frac12, \frac12)$, và cả hai đi tới $0$. Số $2$ là định thức $3 \cdot 1 - 1 \cdot 1$.
:::

::: solution exr:mps-increase
Hàm $g = \arctan f$ bị chặn, và $g \circ T \ge g$ hầu khắp nơi, vì $\arctan$ tăng. Theo @prop:mps-integral, $\int (g \circ T - g) \, d\mu = 0$. Một hàm $\ge 0$ có tích phân $0$ thì bằng $0$ hầu khắp nơi. Vậy $\arctan f(Tx) = \arctan f(x)$ với hầu mọi $x$, và $\arctan$ là đơn ánh.
:::

::: solution exr:mps-factor-ergodic
Cho $\varphi : X' \to Y$ là một ánh xạ nhân tử và $S^{-1}A = A$ trong $Y$. Đặt $C = \varphi^{-1}(A) \subseteq X'$, nên $\mu(C) = \nu(A)$. Với $x \in X'$ ta có $Tx \in X'$, và $Tx \in C$ đúng khi và chỉ khi $S\varphi(x) = \varphi(Tx) \in A$, tức là khi và chỉ khi $\varphi(x) \in A$, tức là khi và chỉ khi $x \in C$. Vậy $C \mathbin{\triangle} T^{-1}C$ nằm trong tập không $X \setminus X'$. Theo dạng 2 của @thm:mps-ergodic-forms, $\nu(A) = \mu(C)$ là $0$ hoặc $1$.

Một mở rộng của một hệ ergodic không nhất thiết là ergodic. Hệ chỉ gồm một điểm là ergodic, và nó là một nhân tử của mọi hệ.
:::

::: solution exr:mps-square-not-ergodic
Cho $X = \{0, 1\}$ với độ đo $\frac12$ cho mỗi điểm, và cho $T$ đổi chỗ hai điểm. Các tập bất biến duy nhất của $T$ là $\emptyset$ và $X$, nên $T$ là ergodic. Nhưng $T^2$ là ánh xạ đồng nhất, và $\{0\}$ bất biến dưới nó với độ đo $\frac12$.
:::

::: solution exr:mps-boole
Với $x \ne 0$ phương trình $x - \frac1x = y$ nói rằng $x^2 - yx - 1 = 0$. Biệt thức $y^2 + 4$ dương, nên có hai nghiệm thực $x, x'$ với $x + x' = y$ và $xx' = -1$. Một nghiệm dương và một nghiệm âm, và $T$ tăng trên $(-\infty, 0)$ và trên $(0, \infty)$ với $T'(x) = 1 + x^{-2} > 0$. Vậy các nghiệm là các hàm $x(y)$, $x'(y)$ lớp $C^1$ có các đạo hàm $\frac{1}{T'(x)}$ và $\frac{1}{T'(x')}$. Đạo hàm của $x(y) + x'(y) = y$ là
$$ \frac{1}{T'(x)} + \frac{1}{T'(x')} = 1 . $$
Điều này nói rằng $\mathcal{L}1 = 1$. Theo @prop:mps-transfer với $\rho = 1$, $T$ bảo toàn $m$.
:::

::: solution exr:mps-translation
Cho $T$ là phép tịnh tiến và $k = (k_1, k_2) \in \mathbb{Z}^2$. Khi đó $e_k \circ T = e^{2 \pi i (k_1 \alpha_1 + k_2 \alpha_2)} e_k$.

Giả sử $1, \alpha_1, \alpha_2$ độc lập trên $\mathbb{Q}$. Với $k \ne 0$ số $k_1 \alpha_1 + k_2 \alpha_2$ không phải là số nguyên, nên thừa số của $e_k$ khác $1$. Cho $f = \sum_k c_k e_k \in L^2$ với $f \circ T = f$. Theo @lem:mps-fourier các sóng là một cơ sở trực chuẩn, nên ta có thể so sánh các hệ số và được $c_k = 0$ với $k \ne 0$. Vậy $f$ là hằng. Với $f$ là hàm chỉ thị của một tập bất biến, điều này cho thấy $T$ là ergodic.

Giả sử chúng phụ thuộc. Sau khi nhân với một mẫu số chung, có các số nguyên $k_0, k_1, k_2$, không phải tất cả bằng $0$, với $k_0 + k_1 \alpha_1 + k_2 \alpha_2 = 0$. Nếu $k_1 = k_2 = 0$, thì cũng có $k_0 = 0$, nên $k \ne 0$. Hàm $e_k$ bất biến và không phải là hằng, và $T$ không ergodic theo dạng 4 của @thm:mps-ergodic-forms.
:::

::: solution exr:mps-det-preimages
Gọi $N(y)$ là số các $x \in \mathbb{T}^d$ với $Tx = y$. Ánh xạ $T$ là một đồng cấu nhóm. Nó là toàn ánh, vì $A$ biến $\mathbb{R}^d$ lên $\mathbb{R}^d$. Vậy tập các nghịch ảnh của $y$ là một tập tịnh tiến của hạt nhân, và $N(y) = N$ không phụ thuộc vào $y$.

Hãy lấy các điểm của xuyến trong hình lập phương $Q = [0, 1)^d$. Với $y \in Q$ các nghiệm $x \in Q$ của $Tx = y$ là các điểm thỏa mãn $Ax = y + k$ với một $k \in \mathbb{Z}^d$ nào đó. Vì $A$ là đơn ánh, $N(y)$ là số các $k$ với $y + k \in AQ$. Do đó
$$ N = \int_Q N(y) \, dy = \sum_{k \in \mathbb{Z}^d} m \big( (AQ - k) \cap Q \big) = \sum_{k \in \mathbb{Z}^d} m \big( AQ \cap (Q + k) \big) = m(AQ) = \lvert \det A \rvert . $$
Bước cuối là @thm:cvar-change-of-variables, dùng cho phần trong của $Q$.
:::

::: solution exr:mps-interval-exchange
Gọi $J_1, J_2, J_3$ là các khoảng, và cho $T$ là một phép tịnh tiến trên mỗi khoảng. Các ảnh $TJ_i$ rời nhau và lấp đầy $[0, 1)$. Với một tập Borel $E$,
$$ m(T^{-1}E) = \sum_i m(J_i \cap T^{-1}E) = \sum_i m(TJ_i \cap E) = m(E) , $$
vì một phép tịnh tiến biến $J_i \cap T^{-1}E$ lên $TJ_i \cap E$.

Hãy đặt các mảnh lại theo thứ tự $J_2, J_1, J_3$. Hai mảnh đầu đổi chỗ cho nhau, và $J_3$ ở yên tại chỗ. Vậy $J_3$ bất biến với độ đo $c$, và $0 < c < 1$. Ánh xạ không ergodic, dù các độ dài là gì. Điều tương tự cũng đúng với thứ tự $J_1, J_3, J_2$.
:::

::: solution exr:mps-extension-ergodic
Hệ là một nhân tử của mở rộng tự nhiên của nó. Vậy nó là ergodic nếu mở rộng là ergodic, theo @exr:mps-factor-ergodic.

Ngược lại, cho hệ là ergodic và cho $E \subseteq \widehat{X}$ với $\widehat{T}^{-1}E = E$. Các σ-đại số $\mathcal{F}_n$ gồm các tập $\{ x_n \in B \}$ tăng theo $n$, vì $x_n = T x_{n+1}$, và cùng nhau chúng sinh ra các tập Borel của $\widehat{X}$. Cho $j \ge 1$. Theo @lem:indep-approximation có $n$ và $B_j \in \mathcal{B}$ sao cho $E$ và $\{ x_n \in B_j \} = \widehat{T}^n \varphi^{-1}(B_j)$ chỉ khác nhau ở một tập có độ đo nhỏ hơn $2^{-j}$. Hãy áp dụng $\widehat{T}^{-n}$, ánh xạ này bảo toàn $\widehat{\mu}$ và biến $E$ lên chính nó. Vậy
$$ \widehat{\mu} \big( E \mathbin{\triangle} \varphi^{-1}(B_j) \big) < 2^{-j} . $$
Theo @prop:mct-borel-cantelli hầu mọi điểm chỉ nằm trong hữu hạn hiệu đối xứng này. Vậy với $B = \bigcap_i \bigcup_{j \ge i} B_j$ các tập $E$ và $\varphi^{-1}(B)$ bằng nhau, sai khác một tập không. Từ $\varphi \circ \widehat{T} = T \circ \varphi$ ta được
$$ \mu(B \mathbin{\triangle} T^{-1}B) = \widehat{\mu} \big( \varphi^{-1}(B) \mathbin{\triangle} \widehat{T}^{-1} \varphi^{-1}(B) \big) = \widehat{\mu}(E \mathbin{\triangle} \widehat{T}^{-1}E) = 0 . $$
Theo dạng 2 của @thm:mps-ergodic-forms, $\widehat{\mu}(E) = \mu(B)$ là $0$ hoặc $1$.
:::

::: solution exr:mps-baker
Cho $T$ là ánh xạ nhân đôi.

*Một song ánh bảo toàn $m$.* Ánh xạ ngược là $(u, v) \mapsto \left( \frac{u + \lfloor 2v \rfloor}{2}, 2v \bmod 1 \right)$. Thật vậy, cho $(u, v) = B(x, y)$ và $e = \lfloor 2x \rfloor \in \{0, 1\}$. Khi đó $2v = y + e$, nên $\lfloor 2v \rfloor = e$ và $2v \bmod 1 = y$, và $u = 2x - e$ cho $x = \frac{u + e}{2}$. Hợp thành theo thứ tự kia được tính theo cùng cách. Trên mỗi nửa $x < \frac12$ và $x \ge \frac12$ ánh xạ $B$ là afin với định thức $2 \cdot \frac12 = 1$. Vậy $m(BE) = m(E)$ với mọi tập Borel $E$, và với $E = B^{-1}C$ ta được $m(B^{-1}C) = m(C)$.

*Một ánh xạ nhân tử.* Tọa độ thứ nhất của $Bw$ là ảnh qua $T$ của tọa độ thứ nhất của $w$. Với $w = B^{-n-1}z$ điều này cho $T \Phi(z)_{n+1} = \Phi(z)_n$. Vậy $\Phi(z)$ là một lịch sử, và $\Phi(Bz) = \widehat{T}\Phi(z)$. Ánh xạ $\Phi$ đo được. Tọa độ thứ nhất của một điểm có phân phối $m$ trên hình vuông có phân phối $m$ trên $[0, 1)$, và $B^{-n}$ bảo toàn $m$. Vậy $\Phi_* m$ cho tập $\{ x_n \in C \}$ độ đo $m(C)$, và theo phần 1 của @thm:mps-natural-extension nó là $\widehat{\mu}$.

*Đơn ánh.* Cho $z = (x, y)$, và cho $\varepsilon_1, \varepsilon_2, \dots$ là các chữ số nhị phân của $y$, với $\varepsilon_1 = \lfloor 2y \rfloor$ và cứ thế tiếp tục. Công thức cho $B^{-1}$ xóa chữ số đầu tiên của tọa độ thứ hai và đặt nó lên trước tọa độ thứ nhất. Vậy các tọa độ $x_n = \Phi(z)_n$ thỏa mãn $x_0 = x$ và $x_n = \frac{x_{n-1} + \varepsilon_n}{2}$, và $\varepsilon_n = \lfloor 2 x_n \rfloor$. Do đó $\Phi(z)$ xác định $x$ và mọi chữ số của $y$.

*Ảnh.* Các chữ số $\lfloor 2y \rfloor, \dots$ của một số $y \in [0, 1)$ không phải đều là $1$ từ một vị trí nào đó trở đi, và mỗi dãy chữ số còn lại ứng với đúng một $y$. Vậy ảnh của $\Phi$ là tập Borel các lịch sử mà với chúng các chữ số $\lfloor 2 x_n \rfloor$ không phải đều là $1$ từ một vị trí nào đó trở đi. Nó có độ đo $\widehat{\mu}(\Phi[0,1)^2) = m([0, 1)^2) = 1$. Ánh xạ ngược, cho bởi $x_0$ và $y = \sum_{n \ge 1} \lfloor 2 x_n \rfloor 2^{-n}$, là đo được.
:::

::: solution exr:mps-piecewise-linear
Đặt $P_{ij} = \frac{m(I_i \cap T^{-1}I_j)}{m(I_i)}$. Nếu $I_j \subseteq T(I_i)$, sai khác hữu hạn điểm, thì $P_{ij} = \frac{\lvert I_j \rvert}{\lvert s_i \rvert \, \lvert I_i \rvert}$, và trong trường hợp ngược lại $P_{ij} = 0$. Ma trận $P$ là ma trận ngẫu nhiên.

Nó có một phân phối dừng. Cho $q$ là một vectơ xác suất bất kỳ và $q_N = \frac1N \sum_{n=0}^{N-1} q P^n$. Khi đó mỗi phần tử của $q_N P - q_N = \frac1N (q P^N - q)$ có giá trị tuyệt đối nhiều nhất $\frac1N$. Các vectơ xác suất tạo thành một tập compact, nên một dãy con của $(q_N)$ dần tới một vectơ xác suất $p$, và $pP = p$.

Đặt $\rho = \frac{p_j}{\lvert I_j \rvert}$ trên $I_j$. Đây là một mật độ. Một điểm $y \in I_j$, bên ngoài một tập hữu hạn, có một nghịch ảnh trong mỗi $I_i$ với $I_j \subseteq T(I_i)$, và không có nghịch ảnh nào trong các khoảng khác. Vậy
$$ \mathcal{L}\rho(y) = \sum_{i \, : \, I_j \subseteq T(I_i)} \frac{p_i}{\lvert I_i \rvert \, \lvert s_i \rvert} = \sum_i \frac{p_i P_{ij}}{\lvert I_j \rvert} = \frac{p_j}{\lvert I_j \rvert} = \rho(y) , $$
và $T$ bảo toàn $\rho \, dm$ theo @prop:mps-transfer. Với ánh xạ vàng đây là phép tính của @ex:mps-golden.
:::

::: solution exr:mps-boole-ergodic
*Các phân phối $\omega_z$.* Gọi $H$ là tập các $z = x + iy$ với $y > 0$. Mật độ của $\omega_z$ là $P_z(t) = - \frac1\pi \operatorname{Im} \frac{1}{z - t}$, và tích phân của nó trên $\mathbb{R}$ là $1$. Với $z \in H$ số $Tz = z - \frac1z$ có phần ảo $y + \frac{y}{\lvert z \rvert^2} > 0$, nên $T$ biến $H$ vào $H$.

*Phân phối của $T$ dưới $\omega_z$ là $\omega_{Tz}$.* Cố định $s \in \mathbb{R}$ và gọi $t_1, t_2$ là các nghiệm thực của $t - \frac1t = s$, nên $t_1 t_2 = -1$. Với $w \in H$,
$$ \begin{gathered} \frac{1}{Tw - s} = \frac{w}{w^2 - sw - 1} = \frac{w}{(w - t_1)(w - t_2)} = \frac{r_1}{w - t_1} + \frac{r_2}{w - t_2} , \\ r_1 = \frac{t_1}{t_1 - t_2} = \frac{t_1}{t_1 + t_1^{-1}} = \frac{1}{1 + t_1^{-2}} . \end{gathered} $$
Vậy $r_1 = \frac{1}{T'(t_1)}$, và tương tự $r_2 = \frac{1}{T'(t_2)}$. Hãy lấy $- \frac1\pi$ lần phần ảo tại $w = z$. Điều này cho $P_{Tz}(s) = \sum_{Tt = s} \frac{P_z(t)}{T'(t)}$. Theo @prop:mps-transfer vế phải là mật độ của $T_*\omega_z$.

*Hàm $u$.* Cho $T^{-1}A = A$ và $u(z) = \omega_z(A)$ với $z \in H$. Khi đó $u(Tz) = \omega_z(T^{-1}A) = u(z)$. Ta chứng minh rằng $u$ là hằng.

Đặt $z_n = T^n z = x_n + i y_n$. Khi đó
$$ x_{n+1} = x_n \Big( 1 - \frac{1}{\lvert z_n \rvert^2} \Big) , \qquad y_{n+1} = y_n \Big( 1 + \frac{1}{\lvert z_n \rvert^2} \Big) . $$
Các số $y_n$ tăng. Giả sử chúng bị chặn. Khi đó $\sum_n \frac{y_n}{\lvert z_n \rvert^2}$ hữu hạn, nên $\lvert z_n \rvert \to \infty$ và $\lvert x_n \rvert \to \infty$. Nhưng $\lvert x_{n+1} \rvert \le \lvert x_n \rvert$ ngay khi $\lvert z_n \rvert \ge 1$, mâu thuẫn. Vậy $y_n \to \infty$, và khi đó $\lvert x_n \rvert$ giảm với $n$ lớn, nên nó bị chặn. Do đó
$$ y_{n+1}^2 - y_n^2 = \frac{2 y_n^2}{\lvert z_n \rvert^2} + \frac{y_n^2}{\lvert z_n \rvert^4} \to 2 , \qquad \text{nên} \qquad \frac{y_n^2}{2n} \to 1 . $$

Gọi $z'_n = x'_n + i y'_n$ là quỹ đạo của một điểm thứ hai $z' \in H$. Phép thế $t = x'_n + y'_n s$ biến $\omega_{z'_n}$ thành $\omega_i$ và biến $\omega_{z_n}$ thành $\omega_{\zeta_n}$ với $\zeta_n = \frac{x_n - x'_n}{y'_n} + i \frac{y_n}{y'_n}$. Theo hai giới hạn trên, $\zeta_n \to i$. Vậy các mật độ $P_{\zeta_n}(s)$ dần tới $P_i(s)$ với mỗi $s$, và với $n$ lớn chúng nhiều nhất là $\frac{C}{1 + s^2}$ với một hằng số $C$. Theo @thm:mct-dominated,
$$ \lvert u(z) - u(z') \rvert = \lvert u(z_n) - u(z'_n) \rvert \le \lVert P_{z_n} - P_{z'_n} \rVert_1 = \lVert P_{\zeta_n} - P_i \rVert_1 \to 0 . $$
Vậy $u$ là một hằng số $c$.

*Trở lại $A$.* Cho $R > 0$ và $f = 1_{A \cap [-R, R]}$. Với $y > 0$ đặt $f_y(x) = \int f(t) P_{x + iy}(t) \, dt = \int f(x + ys) P_i(s) \, ds$. Khi đó
$$ \lVert f_y - f \rVert_1 \le \int \lVert f(\cdot + ys) - f \rVert_1 \, P_i(s) \, ds . $$
Theo @prop:lsp-translation chuẩn trong tích phân dần tới $0$ khi $y \to 0$, và nó nhiều nhất là $2 \lVert f \rVert_1$. Vậy $f_y \to f$ trong $L^1$ theo sự hội tụ bị trội. Với $\lvert x \rvert \le \frac R2$,
$$ \lvert f_y(x) - u(x + iy) \rvert \le \omega_{x + iy} \{ \lvert t \rvert > R \} \le \omega_i \{ \lvert s \rvert > \tfrac{R}{2y} \} \to 0 \qquad (y \to 0) . $$
Nhưng $u(x + iy) = c$. Vậy $1_A = c$ hầu khắp nơi trên $[-\frac R2, \frac R2]$, với mọi $R$. Do đó $c = 0$ và $m(A) = 0$, hoặc $c = 1$ và $m(\mathbb{R} \setminus A) = 0$.
:::

::: solution exr:mps-ulam-converges
Đặt $I_i = (t_{i-1}, t_i)$ và $g = \frac{1}{\lvert T' \rvert}$, nên $g \le \frac1\lambda < \frac12$. Trên mỗi $\overline{I_i}$ hàm $g$ thuộc lớp $C^1$. Gọi $K$ là giá trị lớn nhất của $\lvert g' \rvert$ trên mọi mảnh. Cho $f$ là một hàm trên $(0, 1)$, xác định bên ngoài một tập hữu hạn. Gọi $V(f)$ là cận trên đúng của các tổng $\sum_k \lvert f(u_k) - f(u_{k-1}) \rvert$ trên các dãy hữu hạn $u_0 < u_1 < \dots$ gồm các điểm mà tại đó $f$ xác định. Gọi $V_i(f)$ là số tương tự cho $I_i$.

*Bước 1. Đặt $\alpha = \frac2\lambda < 1$. Có một $\beta$ sao cho $V(\mathcal{L}f) \le \alpha V(f) + \beta \lVert f \rVert_1$ với mọi $f$ có $V(f) < \infty$.* Ta có $\mathcal{L}f = \sum_i h_i$, trong đó $h_i$ là hàm $fg$ được $T$ chuyển từ $I_i$ sang khoảng $T(I_i)$. Bên ngoài $T(I_i)$ hàm này bằng $0$. Ánh xạ $T$ đơn điệu trên $I_i$, nên
$$ V(h_i) \le V_i(fg) + \frac1\lambda \big( \lvert f(t_{i-1}+) \rvert + \lvert f(t_i-) \rvert \big) , $$
trong đó hai số hạng cuối là do các bước nhảy tại các đầu mút của $T(I_i)$. Các giới hạn một phía tồn tại, vì $f$ có biến phân bị chặn. Từ $f(u)g(u) - f(v)g(v) = g(u)(f(u) - f(v)) + f(v)(g(u) - g(v))$ ta được
$$ V_i(fg) \le \frac1\lambda V_i(f) + K \int_{I_i} \lvert f \rvert \, dm , $$
vì các tổng $\sum_k \lvert f(u_{k-1}) \rvert (u_k - u_{k-1})$ dần tới tích phân khi phân hoạch mịn dần. Với mỗi $w \in I_i$ ta có $\lvert f(t_{i-1}+) \rvert + \lvert f(t_i-) \rvert \le V_i(f) + 2 \lvert f(w) \rvert$. Lấy trung bình theo $w$ ta được
$$ \lvert f(t_{i-1}+) \rvert + \lvert f(t_i-) \rvert \le V_i(f) + \frac{2}{\lvert I_i \rvert} \int_{I_i} \lvert f \rvert \, dm . $$
Hãy cộng theo $i$. Khẳng định đúng với $\beta = K + \frac{2}{\lambda \min_i \lvert I_i \rvert}$.

*Bước 2. Trung bình trên các ô.* Gọi $E_n f$ là hàm mà trên mỗi ô có giá trị là trung bình của $f$ trên ô đó. Khi đó $\lVert E_n f \rVert_1 \le \lVert f \rVert_1$. Trên một ô, $\lvert f - E_n f \rvert$ nhiều nhất là biến phân của $f$ trong ô, nên
$$ \lVert E_n f - f \rVert_1 \le \frac1n V(f) . $$
Ta cũng có $V(E_n f) \le V(f)$. Cho $a_1, \dots, a_n$ là các trung bình. Trong tổng $\sum_j \lvert a_j - a_{j-1} \rvert$ ta có thể chỉ giữ lại các vị trí $j_1 < j_2 < \dots$ nơi dãy đổi giữa tăng và giảm, cùng với hai đầu. Tại một vị trí có cực đại địa phương hãy chọn một điểm $u$ của ô với $f(u) \ge a_j$, và tại một cực tiểu địa phương chọn một điểm với $f(u) \le a_j$. Khi đó tổng của $E_n f$ nhiều nhất là tổng của các $\lvert f(u_{j_k}) - f(u_{j_{k-1}}) \rvert$, và tổng này nhiều nhất là $V(f)$.

*Bước 3. Các mật độ $\rho_n$.* Một bước của phương pháp Ulam là $f \mapsto E_n \mathcal{L} f$ trên các hàm là hằng trên các ô. Nó được cho bởi ma trận ngẫu nhiên @eq:mps-ulam. Ma trận này có một phân phối dừng nhờ các trung bình trong lời giải của @exr:mps-piecewise-linear. Vậy $\rho_n$ tồn tại. Nó có biến phân hữu hạn, và theo hai bước đầu
$$ V(\rho_n) = V(E_n \mathcal{L} \rho_n) \le V(\mathcal{L}\rho_n) \le \alpha V(\rho_n) + \beta , \qquad \text{nên} \qquad V(\rho_n) \le M = \frac{\beta}{1 - \alpha} . $$
Khi đó cũng có $V(\mathcal{L}\rho_n) \le \alpha M + \beta = M$. Vì $\int \rho_n \, dm = 1$, ta có $0 \le \rho_n \le 1 + M$.

*Bước 4. Giới hạn.* Hãy lấy các ô nửa mở và ô cuối cùng đóng. Khi đó $\rho_n$ có một giá trị tại mỗi điểm của $[0, 1]$, và biến phân của nó vẫn như cũ. Theo định lý chọn Helly (@exr:bv-helly), mỗi dãy con của $(\rho_n)$ có một dãy con tiếp theo hội tụ tại mỗi điểm tới một hàm $h$. Theo @thm:mct-dominated nó hội tụ trong $L^1$, nên $h \ge 0$ và $\int h \, dm = 1$. Dọc theo dãy con này, với $\lVert \mathcal{L} f \rVert_1 \le \lVert f \rVert_1$ từ @prop:mps-transfer,
$$ \lVert \mathcal{L}h - h \rVert_1 \le \lVert \mathcal{L}(h - \rho_n) \rVert_1 + \lVert \mathcal{L}\rho_n - E_n \mathcal{L}\rho_n \rVert_1 + \lVert \rho_n - h \rVert_1 \le 2 \lVert h - \rho_n \rVert_1 + \frac Mn \to 0 . $$
Vậy $h$ là một mật độ bất biến, và $h = \rho$ hầu khắp nơi, vì chỉ có một mật độ như vậy. Mỗi dãy con của $(\rho_n)$ có một dãy con tiếp theo dần tới $\rho$ trong $L^1$. Vậy toàn bộ dãy dần tới $\rho$.
:::

::: solution exr:mps-beta
Các hàm `Ulam` và `Share` của gói `systems` cho bảng này. Quỹ đạo bắt đầu tại $0.1234$, và nó được tính trong số dấu phẩy động. Phép nhân với $\beta$ gây ra sai số làm tròn ở đây, và quỹ đạo không kết thúc tại $0$.

| $\beta$ | mật độ gần $0$ | mật độ gần $1$ | độ đo của $[0, \frac12)$ | tỉ lệ của quỹ đạo trong $[0, \frac12)$ |
| --- | --- | --- | --- | --- |
| $1.5$ | 1.5510 | 0.5170 | 0.6657 | 0.6659 |
| $1.8$ | 1.2317 | 0.5474 | 0.5979 | 0.5982 |
| $\pi$ | 1.3231 | 0.9019 | 0.5482 | 0.5486 |

Trên đoạn từ $0$ tới $1$, mật độ giảm qua các bước nhảy. Công thức của Parry giải thích các bước nhảy này: $\rho(x)$ tỉ lệ với tổng của các $\beta^{-n}$ trên các $n \ge 0$ với $x < T^n 1$, trong đó $T^0 1 = 1$, $T1 = \beta - \lfloor \beta \rfloor$ và cứ thế tiếp tục [@parry1960]. Vậy nó nhảy tại các điểm của quỹ đạo của $1$. Khoảng cách $L^1$ giữa công thức này và phương pháp Ulam với $1024$ ô nhỏ hơn $0.002$ với cả ba số. Ở đây, việc một quỹ đạo đi theo mật độ chỉ là kết quả tính toán, không phải là chứng minh.
:::

::: solution exr:mps-lean
```lean
import Mathlib.Dynamics.Ergodic.MeasurePreserving

open MeasureTheory

theorem measure_iterate_preimage {X : Type*} [MeasurableSpace X]
    {μ : Measure X} {T : X → X} (hT : MeasurePreserving T μ μ)
    {A : Set X} (hA : MeasurableSet A) (n : ℕ) :
    μ (T^[n] ⁻¹' A) = μ A := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [Function.iterate_succ, Set.preimage_comp,
      hT.measure_preimage (hT.measurable.iterate n hA).nullMeasurableSet, ih]
```

Chứng minh là bằng quy nạp. Tập $T^{-(n+1)}A$ là nghịch ảnh qua $T$ của tập đo được $T^{-n}A$, và $T$ bảo toàn độ đo của tập này. Độ đo $\mu$ không nhất thiết hữu hạn. Đoạn mã đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::
