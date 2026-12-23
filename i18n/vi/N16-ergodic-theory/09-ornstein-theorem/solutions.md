---
title: "Lời giải"
source: content/N16-ergodic-theory/09-ornstein-theorem/solutions.md
source_hash: "1ff9109d"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:orn-opening
1. Đó là trong phép dịch thứ hai. Từ $ooo$ gồm ký hiệu thường gặp của nó có xác suất $\frac18$. Trong phép dịch thứ nhất mỗi từ có độ dài $3$ có xác suất $\frac1{64}$.
2. Phân phối $(\frac12, \frac14, \frac14)$ có entropy $\frac12 \cdot 1 + \frac12 \cdot 2 = \frac32$ bit.
3. Entropy của chúng là $\log 2$ và $\log 4$, và entropy là một bất biến (@prop:kse-invariant).
:::

::: answer chk:orn-isomorphism
1. Có. Đặt $s(x, y) = (y, x)$. Với $e = \lfloor 2y \rfloor$ ta có $B^{-1}(x, y) = (\frac{x + e}{2}, 2y - e) = sBs(x, y)$. Vậy $s$ là một đẳng cấu từ $B$ đến $B^{-1}$.
2. Với mỗi tập có một tập có độ đo không mà trên đó hệ thức của các tập có thể sai. Một hợp của đếm được tập có độ đo không là một tập có độ đo không. Với mọi tập của $\mathcal{C}$ cùng một lúc, hợp này có thể là toàn bộ không gian.
3. Không. Ánh xạ $\varphi$ này là một ánh xạ nhân tử. Thật vậy, khi cho trước $z_0$, các giá trị $z_i + z_{i+1} \bmod 2$ với $-n \le i < n$ và các giá trị $z_i$ với $-n \le i \le n$ xác định lẫn nhau, nên mọi từ của ảnh có cùng xác suất. Nhưng $z$ và văn bản mà mọi bit đều bị đổi có cùng ảnh. Phép đổi mọi bit bảo toàn độ đo, nên mỗi tập có độ đo $1$ chứa một cặp như vậy. Vậy $\varphi$ không là đơn ánh trên bất kỳ tập nào có độ đo $1$.
:::

::: answer chk:orn-meshalkin
1. Chỉ có $y_7$. Bit ở vị trí $4$ chuyển tới ngoặc bạn $7$, và $y_7$ đổi từ $01$ thành $11$.
2. Ngoặc bạn ở $i + 1$ nếu dấu ngoặc tiếp theo là một ngoặc đóng, với xác suất $\frac12$. Nó ở $i + 3$ khi và chỉ khi ba kiểu tiếp theo là mở, đóng, đóng, với xác suất $\frac18$.
3. Khi đó hai ký hiệu $y_j$ và $y_{j'}$ sẽ dùng chung một bit. Chúng sẽ không độc lập, và phân phối ảnh sẽ không là một phân phối tích.
:::

::: answer chk:orn-codes
1. Có, với cửa sổ $3$ và $f(x_{-3}, \dots, x_3) = x_3$. Ánh xạ ngược là $x_i \mapsto x_{i-3}$, cũng với cửa sổ $3$.
2. Khoảng cách này là $\frac12(\frac14 + 0 + \frac14) = \frac14$.
3. Gọi $\delta$ là khoảng cách này. Theo @prop:orn-dbar-entropy với $k = 2$ ta có $\log 2 - 0 \le H(\delta, 1 - \delta)$. Vế phải nhỏ hơn $\log 2$ với $\delta \ne \frac12$. Vậy $\delta = \frac12$.
:::

::: answer chk:orn-joinings
1. Tập này có một phần tử, là khối lượng điểm tại điểm duy nhất của $X \times Y$.
2. Đó là tích $\mu \times \mu$, và các độ đo $\lambda_{T^k}$ trên các đồ thị của $T^k$ với $k \ge 0$. Chúng khác nhau: nếu $\lambda_{T^k} = \lambda_{T^l}$ với $k < l$, thì $T^l = T^k$ hầu khắp nơi, và do đó $T^{l-k} = \mathrm{id}$ hầu khắp nơi, vì $T^k$ bảo toàn $\mu$. Vì không có nguyên tử, có một tập $E$ có độ đo nằm thực sự giữa $0$ và $\frac{1}{l-k}$. Hợp của các $T^{-j}E$ với $0 \le j < l - k$ là bất biến và có độ đo nằm thực sự giữa $0$ và $1$, nên $T$ không ergodic.
3. Các cặp $(x_i, y_i)$ độc lập với phân phối $(0.45, 0.45, 0.05, 0.05)$. Vậy entropy là $1 + H(0.9, 0.1) = 1.469$ bit.
:::

::: answer chk:orn-sinai
1. Với mọi $r$ trong $(0, 1)$. Entropy $H(r, 1 - r)$ không quá $\log 2$, và phân hoạch theo $x_0$ có entropy $\log 2$, nên phần 1 áp dụng được.
2. Với các bảng chữ cái hữu hạn, có hữu hạn từ $(x_{-n}, \dots, x_n, y_0)$. Vậy tập $\{ y_0 \ne f(x_{-n}, \dots, x_n) \}$ là một hợp hữu hạn các tập trụ, nên nó vừa mở vừa đóng. Tính compact của $J$ trong Bước 3 cũng cần các bảng chữ cái hữu hạn.
3. Chỉ có phép dịch với một ký hiệu, vì một nhân tử có entropy không quá $0$.
:::

::: answer chk:orn-ornstein
1. Có. Bình phương của phép dịch của $(\frac12, \frac12)$ là phép dịch của các cặp bit, theo @exr:orn-square. Điều này không cần đến định lý Ornstein.
2. Phép đổi chỗ hai tọa độ là một phép đồng phôi giao hoán với phép dịch. Nó biến một phép nối của $\mu$ và $\nu$ thành một phép nối của $\nu$ và $\mu$, và biến các tập bất biến thành các tập bất biến.
3. Không. Ánh xạ $z_i + z_{i+1} \bmod 2$ của @chk:orn-isomorphism là hai-một, và cả hai phía là phép dịch của $(\frac12, \frac12)$. Nếu nhân tử là một phép dịch Bernoulli, định lý nói rằng một ánh xạ khác nào đó là một đẳng cấu.
:::

::: answer chk:orn-k
1. Không. Nó không trộn (@thm:wmx-mixing-examples), nên @thm:orn-k-mixing loại trừ nó.
2. Đó là tập các cặp $(z, t)$ với $t$ nằm trong một cung có độ dài $\frac12$. Phân hoạch theo tập này chỉ thấy phép quay, và phép quay có entropy $0$.
3. Tính chất thứ ba. Ở đây $T^{-n}\mathcal{B} = \mathcal{B}$ với mọi $n$, vì $T$ khả nghịch, và giao là $\mathcal{B}$.
:::

::: answer chk:orn-computing
1. Ký hiệu $y_j$ chỉ phụ thuộc vào $x_j$ và vào các dấu ngoặc ở trước vị trí $j$. Trên đường về, bit của một ngoặc mở nằm ở ngoặc bạn của nó, và ngoặc bạn đến sau. Vậy đường về đọc từ phải sang trái.
2. Với $n = 1$ các khối là các ký hiệu đơn lẻ. Phép ghép cặp rẻ nhất có $\mathbb{P}(x_0 \ne y_0) = d_{TV}$, theo chứng minh của @prop:orn-dbar-iid.
3. Khi đó các phân phối của mọi khối trùng nhau, nên hai quá trình là một.
:::

## Lời giải

::: solution exr:orn-two-three
Entropy phân biệt chúng: $\log 2$ và $\log 3$. Tính ergodic, tính trộn và lớp của toán tử $U_T$ sai khác các ánh xạ unita thì không phân biệt được. Cả hai có phổ Lebesgue đếm được theo @thm:kpm-lebesgue.
:::

::: solution exr:orn-six
Chẳng hạn $(\frac12, \frac14, \frac1{16}, \frac1{16}, \frac1{16}, \frac1{16})$. Tính bằng bit, entropy là $\frac12 \cdot 1 + \frac14 \cdot 2 + 4 \cdot \frac1{16} \cdot 4 = 2$.
:::

::: solution exr:orn-spectral
Cho $\varphi : X' \to Y'$ là một đẳng cấu và $Wf = f \circ \varphi$ với $f \in L^2(\nu)$. Vì $\varphi_*\mu = \nu$, toán tử $W$ bảo toàn chuẩn. Nó là toàn ánh, vì $g \in L^2(\mu)$ là ảnh của $g \circ \varphi^{-1}$. Vậy $W$ là unita. Cuối cùng, $W U_S f = f \circ S \circ \varphi = f \circ \varphi \circ T = U_T W f$.
:::

::: solution exr:orn-six-brackets
Các cặp là $(2, 3)$, $(4, 5)$ và $(1, 6)$. Vậy $y = o \; o \; 01 \; o \; 00 \; 11$. Đường về: ngoặc đóng ở vị trí $6$ có các bit $11$. Bit riêng của nó là bit thứ hai, và ngoặc bạn $1$ của nó nhận bit thứ nhất. Theo cùng cách đó, $01$ cho bit $0$ tới vị trí $2$ và bit $1$ tới vị trí $3$, còn $00$ cho $0$ tới các vị trí $4$ và $5$. Đó là văn bản $(1 \; (0 \; )1 \; (0 \; )0 \; )1$.
:::

::: solution exr:orn-product
Cho $p$ là một phân phối trên $A$ và $q$ là một phân phối trên $B$. Ánh xạ $((x_i), (y_i)) \mapsto ((x_i, y_i))$ từ $A^{\mathbb{Z}} \times B^{\mathbb{Z}}$ đến $(A \times B)^{\mathbb{Z}}$ là một song ánh. Nó đo được theo cả hai chiều, vì mỗi ký hiệu ở một phía là một hàm của một ký hiệu của mỗi văn bản ở phía kia. Nó giao hoán với các phép dịch. Một tập trụ với các cặp $(a_i, b_i)$ ở các vị trí $i \in F$ có độ đo $\prod_{i \in F} p(a_i)q(b_i)$ ở cả hai phía. Vậy các độ đo trùng nhau. Với hai đồng xu cân đối, phân phối là $(\frac14, \frac14, \frac14, \frac14)$.
:::

::: solution exr:orn-square
Cho $q = p^n$ là phân phối tích trên $A^n$. Ánh xạ $\varphi(x)_i = (x_{in}, x_{in+1}, \dots, x_{in+n-1})$ là một song ánh từ $A^{\mathbb{Z}}$ đến $(A^n)^{\mathbb{Z}}$, đo được theo cả hai chiều. Các khối ứng với các $i$ khác nhau dùng các vị trí khác nhau, nên chúng độc lập, mỗi khối có phân phối $q$. Ta có $\varphi(\sigma^n x)_i = \varphi(x)_{i+1}$. Vậy $\varphi$ là một đẳng cấu đến phép dịch của $p^n$. Entropy của nó là $H(p^n) = nH(p)$, phù hợp với phần 1 của @prop:kse-rules.
:::

::: solution exr:orn-triangle
Cho $\lambda_1$ là một phép nối tốt nhất của $\mu$ và $\nu$, và $\lambda_2$ là một phép nối tốt nhất của $\nu$ và $\rho$. Đặt $K = A^{\mathbb{Z}}$. Ta mã hóa các văn bản thành các số thực. Cho $A = \{0, \dots, k - 1\}$, và cho $i_1, i_2, \dots$ là một danh sách mọi vị trí trong $\mathbb{Z}$. Số $\sum_{j \ge 1} x_{i_j}(k + 1)^{-j}$ có các chữ số $x_{i_1}, x_{i_2}, \dots$ trong cơ số $k + 1$. Chữ số $k$ không bao giờ xuất hiện, nên các văn bản khác nhau cho các số khác nhau. Ánh xạ này liên tục, nên nó là một phép đồng phôi từ $K$ đến một tập compact trong $\mathbb{R}$. Do đó @thm:cexp-regular-exists cho các phân phối có điều kiện chính quy: $\kappa_1(y, dx)$ của $x$ khi biết $y$ cho $\lambda_1$, và $\kappa_2(y, dz)$ của $z$ khi biết $y$ cho $\lambda_2$.

Gọi $\tau$ là độ đo xác suất trên $K^3$ với
$$ \int f \, d\tau = \int_K \int_K \int_K f(x, y, z) \, \kappa_1(y, dx) \, \kappa_2(y, dz) \, \nu(dy) . $$
Theo @thm:cexp-disintegration, dưới $\tau$ cặp $(x, y)$ có phân phối $\lambda_1$, và $(y, z)$ có phân phối $\lambda_2$.

Gọi $S$ là phép dịch trên cả ba văn bản, và đặt $\tau_n = \frac1n \sum_{k<n} S^k_*\tau$. Vì $\lambda_1$ và $\lambda_2$ bất biến, các cặp $(x, y)$ và $(y, z)$ có các phân phối $\lambda_1$ và $\lambda_2$ dưới mỗi $\tau_n$. Theo tính compact, một dãy con hội tụ yếu tới một độ đo $\bar\tau$. Độ đo này có cùng các phân phối của các cặp. Nó bất biến, vì $\tau_n$ và $S_*\tau_n$ khác nhau không quá $\frac2n$ trên mỗi tập. Vậy phân phối của $(x, z)$ dưới $\bar\tau$ là một trong các độ đo trong định nghĩa của $\bar d(\mu, \rho)$, và
$$ \bar d(\mu, \rho) \le \bar\tau \{ x_0 \ne z_0 \} \le \bar\tau \{ x_0 \ne y_0 \} + \bar\tau \{ y_0 \ne z_0 \} = \bar d(\mu, \nu) + \bar d(\nu, \rho) . $$
:::

::: solution exr:orn-inverse
Đọc đoạn này từ phải sang trái với một ngăn xếp rỗng. Tại một ngoặc đóng $(b, b')$, viết $)b'$ và đặt $b$ lên ngăn xếp. Tại một ký hiệu $o$, lấy bit $b$ ở đỉnh ra khỏi ngăn xếp và viết $(b$. Nếu ngăn xếp rỗng, viết một ngoặc mở với một bit chưa biết.

Ngăn xếp giữ các bit thứ nhất của những ngoặc đóng đã được đọc mà vẫn còn thiếu ngoặc bạn, với ngoặc ở bên trái nhất nằm trên đỉnh. Ngoặc bạn của ngoặc mở ở $i$ là ngoặc đóng đầu tiên ở bên phải $i$ mà không dấu ngoặc nào ở giữa dùng đến. Đó là ngoặc nằm trên đỉnh ngăn xếp. Vậy quy tắc này đúng. Các bit chưa biết là các bit của những ngoặc mở có ngoặc bạn nằm sau đoạn này. Các bit của mọi ngoặc đóng đều đã biết. Hàm `Decode` của gói làm điều này.
:::

::: solution exr:orn-graph
Với $B \in \mathcal{B}$ và $C \in \mathcal{C}$, các tập $B \times C$ và $(B \cap \varphi^{-1}C) \times Y$ khác nhau một tập có $\lambda$-độ đo không, vì $y = \varphi(x)$ hầu chắc chắn. Vậy
$$ \lambda(B \times C) = \lambda((B \cap \varphi^{-1}C) \times Y) = \mu(B \cap \varphi^{-1}C) = \lambda_\varphi(B \times C) . $$
Các hình chữ nhật tạo thành một π-hệ sinh ra σ-đại số tích, nên $\lambda = \lambda_\varphi$ theo @thm:salg-uniqueness. Với $B = X$ ta được $\nu(C) = \mu(\varphi^{-1}C)$.

Vì $\lambda$ bất biến, cặp $(Tx, Sy)$ cũng có phân phối $\lambda$. Vậy $Sy = \varphi(Tx)$ hầu chắc chắn. Ta cũng có $Sy = S\varphi(x)$ hầu chắc chắn. Do đó $\varphi(Tx) = S\varphi(x)$ với $\mu$-hầu mọi $x$. Trên một không gian chuẩn điều này đủ cho một ánh xạ nhân tử, theo đoạn văn sau @def:mps-factor.

Nếu ta còn có $x = \psi(y)$, thì $\psi(\varphi(x)) = x$ với hầu mọi $x$. Vậy $\varphi$ là đơn ánh trên một tập có độ đo $1$. Theo đoạn văn sau @def:orn-isomorphism nó là một đẳng cấu trên một tập có độ đo $1$, và ánh xạ ngược của nó bằng $\psi$ hầu khắp nơi.
:::

::: solution exr:orn-one-sided
Cho $P = p^{\mathbb{N}}$ và $Q = q^{\mathbb{N}}$ là các độ đo trên các văn bản một phía. Giả sử $\varphi : X' \to Y'$ là một đẳng cấu với ánh xạ ngược $\psi$. Gọi $N$ là phần bù của $X'$. Một văn bản $x$ có bốn nghịch ảnh $ax$ với $a \in A$. Tập các $x$ với $ax \in N$ có độ đo $P(N \cap [a]) / p(a) = 0$. Vậy với hầu mọi $x$, điểm $x$ và bốn nghịch ảnh của nó nằm trong $X'$. Tương tự, với $Q$-hầu mọi $y$, điểm $y$ và năm nghịch ảnh của nó nằm trong $Y'$. Vì $\varphi_*P = Q$, có một $x$ sao cho điều thứ nhất đúng với $x$ và điều thứ hai đúng với $y = \varphi(x)$.

Nếu $\sigma x' = x$, thì $\sigma\varphi(x') = \varphi(x) = y$. Vậy $\varphi$ đưa các nghịch ảnh của $x$ vào các nghịch ảnh của $y$. Tương tự, $\psi$ đưa các nghịch ảnh của $y$ vào các nghịch ảnh của $x$, vì $\psi\sigma = \sigma\psi$ trên $Y'$. Hai ánh xạ này là ngược của nhau. Vậy một tập có bốn phần tử có một song ánh đến một tập có năm phần tử, mâu thuẫn.
:::

::: solution exr:orn-algebra
*Nếu $\Phi$ là toàn ánh.* Cho $B_1, B_2, \dots$ sinh ra $\mathcal{B}$ và tách các điểm của $X$. Với mỗi $i$ có một $C_i \in \mathcal{C}$ với $\Phi[C_i] = [B_i]$, nên $B_i \mathbin{\triangle} \varphi^{-1}C_i$ là một tập $N_i$ có độ đo không. Đặt $N = \bigcup_i N_i$. Cho $x, x' \notin N$ với $\varphi(x) = \varphi(x')$. Khi đó $x \in B_i$ khi và chỉ khi $\varphi(x) \in C_i$, và điều tương tự đúng với $x'$. Vậy $x$ và $x'$ nằm trong cùng các tập $B_i$, và $x = x'$. Do đó $\varphi$ là đơn ánh ở ngoài $N$. Theo đoạn văn sau @def:orn-isomorphism có một tập có độ đo $1$ mà trên đó nó là một đẳng cấu.

*Nếu $\varphi$ là một đẳng cấu.* Cho $\varphi : X' \to Y'$ có một ánh xạ ngược đo được, và đặt $\Phi[C] = [\varphi^{-1}C]$. Ánh xạ này tôn trọng các phép toán và độ đo, và $\varphi^{-1}S^{-1}C$ và $T^{-1}\varphi^{-1}C$ trùng nhau sai khác một tập có độ đo không. Với $B \in \mathcal{B}$ tập $C = \varphi(B \cap X')$ là nghịch ảnh của $B \cap X'$ qua ánh xạ đo được $\varphi^{-1} : Y' \to X'$. Vậy $C \in \mathcal{C}$, và $\varphi^{-1}C = B \cap X'$. Do đó $\Phi[C] = [B]$, và $\Phi$ là toàn ánh.
:::

::: solution exr:orn-rotations
Đặt $\theta(t) = (2t, 3t)$ từ đường tròn $\mathbb{T}$ đến $\mathbb{T}^2$, và đặt $\lambda = \theta_*m$. Ta có $\theta(t + \gamma) = \theta(t) + (2\gamma, 3\gamma)$. Vậy $\theta$ là một ánh xạ nhân tử từ phép quay theo $\gamma$ đến $\mathbb{T}^2$ với $\lambda$ và tích của hai phép quay. Các ánh xạ $t \mapsto 2t$ và $t \mapsto 3t$ bảo toàn $m$, nên $\lambda$ là một phép nối. Một nhân tử của một hệ ergodic là ergodic, và do đó $\lambda$ là ergodic.

Phép nối này không là tích: tích phân của $e^{2\pi i(3u - 2v)}$ là $1$ với $\lambda$, vì $3 \cdot 2t = 2 \cdot 3t$, và là $0$ với tích. Nó không nằm trên đồ thị của một hàm theo $u$. Các điểm $t$ và $t + \frac12$ cho cùng $u = 2t$ và hai giá trị khác nhau $v = 3t$ và $3t + \frac12$. Nếu $v = \varphi(u)$ đúng với hầu mọi $t$, thì với hầu mọi $t$ nó đúng với $t$ và $t + \frac12$ cùng một lúc, mâu thuẫn. Với đồ thị của một hàm theo $v$, hãy dùng $t$ và $t + \frac13$ theo cùng cách đó.
:::

::: solution exr:orn-positive
Trước hết, $T$ ergodic. Nếu $E$ bất biến, thì với $\xi = \{E, E^c\}$ mọi phân hoạch mịn chung $\xi_0^{n-1}$ là $\xi$, nên $h_\mu(T, \xi) = 0$. Do đó $H(\xi) = 0$ và $\mu(E)$ là $0$ hoặc $1$.

Giả sử $T$ không trộn yếu. Theo @thm:wmx-eigenfunctions có một hàm riêng $f$ không là hằng, với $f \circ T = cf$. Vì $T$ bảo toàn $\mu$, ta có $\lvert c \rvert = 1$. Hàm $\lvert f \rvert$ bất biến, nên nó là hằng, và ta có thể lấy $\lvert f \rvert = 1$. Đặt $\nu = f_*\mu$, một độ đo trên đường tròn đơn vị, và độ đo này bất biến dưới $R(w) = cw$. Vậy $f$ là một ánh xạ nhân tử đến hệ của $R$ và $\nu$.

Nhân tử này có entropy $0$. Nếu $c$ không là một căn của đơn vị, $R$ là một phép quay vô tỉ. Nó chỉ có một độ đo xác suất bất biến, là độ đo đều, nên entropy bằng $0$ theo @ex:kse-rotation. Nếu $c^k = 1$, thì $f^k$ bất biến, nên nó là hằng và $f$ có không quá $k$ giá trị. Khi đó $R$ hoán vị hữu hạn điểm, và entropy bằng $0$ theo @exr:kse-permutation.

Vì $f$ không là hằng, có một cung $D$ với $0 < \nu(D) < 1$. Phân hoạch $\xi$ thành $f^{-1}D$ và phần bù của nó có $H(\xi) > 0$. Nhưng $h_\mu(T, \xi) = h_\nu(R, \{D, D^c\}) = 0$. Điều này mâu thuẫn với giả thiết.

Với khẳng định cuối, cho $\varphi$ là một ánh xạ nhân tử đến $(Y, \nu, S)$ và $\eta$ là một phân hoạch hữu hạn của $Y$ với $H(\eta) > 0$. Phân hoạch $\varphi^{-1}\eta$ có cùng các độ đo của các ô, và các phân hoạch mịn chung cũng vậy. Vậy $h_\nu(S, \eta) = h_\mu(T, \varphi^{-1}\eta) > 0$.
:::

::: solution exr:orn-two-coins
Viết các ký hiệu của phép dịch thứ hai thành các cặp bit $(a, b)$. Ánh xạ cho các bit thứ nhất là một ánh xạ nhân tử đến phép dịch của $(\frac12, \frac12)$. Chiều kia không thể có, vì một nhân tử của phép dịch của $(\frac12, \frac12)$ có entropy không quá $\log 2 < \log 4$ (@prop:kse-invariant).

Với $k \in \mathbb{Z}$ đặt $\varphi_k(a, b)_i = a_i + b_{i+k} \bmod 2$. Ánh xạ này giao hoán với phép dịch. Khi cho trước văn bản $b$, ảnh là văn bản $a$ với một số bit bị đổi theo một quy tắc cố định, nên nó là một dãy các bit độc lập và cân đối. Vậy $\varphi_k$ là một ánh xạ nhân tử đến phép dịch của $(\frac12, \frac12)$. Cho $k \ne l$. Ta chứng minh rằng $\varphi_k(a, b)$ và $\varphi_l(a, b)$ độc lập. Các bit $a_i + b_{i+k}$ và $a_i + b_{i+l}$ với $\lvert i \rvert \le n$ là các tổng của các bit độc lập và cân đối. Không có tập khác rỗng nào của chúng có tổng bằng $0$ trong mọi trường hợp. Thật vậy, cho $i$ chạy qua các vị trí mà tại đó ít nhất một trong hai bit thuộc tập này. Tổng không được chứa một bit $a_i$ nào, nên cả hai bit thuộc tập này với mỗi $i$ như vậy. Khi đó tổng là tổng của các $b_{i+k} + b_{i+l}$. Với $i$ lớn nhất như vậy, bit $b_{i + \max(k, l)}$ chỉ xuất hiện một lần, nên tổng không là hằng. Do đó mỗi tổng khác rỗng của các bit này là cân đối. Vậy mọi đặc trưng của phân phối trên hữu hạn bit này đều bằng $0$, trừ đặc trưng tầm thường. Vậy phân phối này là phân phối đều, và các bit độc lập. Nếu các σ-đại số ứng với $k$ và $l$ là một, sai khác các tập có độ đo không, thì mỗi tập của chúng độc lập với chính nó. Khi đó mỗi tập như vậy có độ đo $0$ hoặc $1$. Điều này sai với tập mà trên đó ảnh có bit $0$ ở vị trí $0$.
:::

::: solution exr:orn-k-order
Ta dùng quy nạp theo $k$. Với $k = 1$ không có gì để chứng minh, và ta đọc “trộn bậc $1$” như một mệnh đề đúng. Cho khẳng định đúng với $k - 1$, và cho $A_1, \dots, A_k \in \mathcal{B}$ và $\varepsilon > 0$. Theo @lem:indep-approximation có một $m$ và các tập $A'_2, \dots, A'_k \in T^m\mathcal{K}$ với $\mu(A_i \mathbin{\triangle} A'_i) < \varepsilon$. Nếu ta thay mỗi $A_i$ bằng $A'_i$, cả hai vế của khẳng định thay đổi không quá $k\varepsilon$. Vậy ta có thể cho $A_i \in T^m\mathcal{K}$ với $i \ge 2$.

Cho $n_2 < n_3 < \dots < n_k$ với $n_2 \ge m$, và đặt $C = T^{-n_2}A_2 \cap \dots \cap T^{-n_k}A_k$. Vì $T^{-1}\mathcal{K} \subseteq \mathcal{K}$, mỗi tập trong các tập này nằm trong $T^{m - n_2}\mathcal{K} = \mathcal{G}_{n_2 - m}$, và $C$ cũng vậy. Như trong @eq:orn-k-bound,
$$ \lvert \mu(A_1 \cap C) - \mu(A_1)\mu(C) \rvert \le \lVert \mathbb{E}[1_{A_1} \mid \mathcal{G}_{n_2 - m}] - \mu(A_1) \rVert_1 , $$
và số này dần tới $0$ khi $n_2 \to \infty$. Vì $T$ bảo toàn $\mu$, ta có $\mu(C) = \mu(A_2 \cap T^{-(n_3 - n_2)}A_3 \cap \dots \cap T^{-(n_k - n_2)}A_k)$. Các khoảng hở của các thời điểm này là các khoảng hở của các thời điểm ban đầu, nên theo quy nạp $\mu(C) \to \mu(A_2) \cdots \mu(A_k)$. Điều này cho khẳng định.
:::

::: solution exr:orn-roots
Nếu $H(p) = 0$, không gian chỉ có một điểm, và $R = \sigma$. Cho $H(p) > 0$ và cho $A$ có $k$ ký hiệu. Các phân phối $(1 - s)\delta + s \cdot \text{đều}$ trên $k$ ký hiệu có các entropy đi liên tục từ $0$ đến $\log k \ge H(p)$. Vậy có một phân phối $r$ với các xác suất dương và $H(r) = \frac1n H(p)$.

Gọi $X$ là không gian các văn bản của $r$. Theo @exr:orn-square hệ $(X, r^{\mathbb{Z}}, \sigma^n)$ đẳng cấu với phép dịch của $r^n$, và phép dịch này có entropy $H(p)$. Theo @thm:orn-ornstein có một đẳng cấu $\varphi : X' \to Y'$ từ $(X, r^{\mathbb{Z}}, \sigma^n)$ đến phép dịch của $p$. Đặt $X'' = \bigcap_{j \in \mathbb{Z}} \sigma^{-j}X'$. Tập này có độ đo $1$, và $\sigma X'' = X''$. Trên $Y'' = \varphi(X'')$, cũng là một tập có độ đo $1$, đặt $R = \varphi \circ \sigma \circ \varphi^{-1}$. Đó là một song ánh của $Y''$, đo được theo cả hai chiều, và nó bảo toàn $p^{\mathbb{Z}}$. Ta có $R^n = \varphi \circ \sigma^n \circ \varphi^{-1} = \sigma$ trên $Y''$.
:::

::: solution exr:orn-finitary
*Phần 1.* Nếu dấu ngoặc ở $0$ là mở, thì $y_0 = o$ biết được từ $x_0$. Vậy $W = 0$. Nếu nó là một ngoặc đóng có ngoặc bạn $i < 0$, thì các kiểu ở $i, \dots, 0$ cho thấy ngoặc bạn, và các bit ở $i$ và $0$ cho $y_0$. Với một cửa sổ nhỏ hơn, bit thứ nhất của $y_0$ không được xác định, vì nó cân đối khi biết cửa sổ. Vậy $W = \lvert i \rvert$. Theo @lem:orn-open ta có $\mathbb{P}(W > n) = \frac12 u_n$ với $n \ge 1$. Với ánh xạ ngược, $x_0$ biết được từ $y_0$ tại một ngoặc đóng, còn tại một ngoặc mở ta cần ngoặc bạn ở $j > 0$. Vậy $W = j$, với cùng phân phối. Trung bình là $\sum_{n \ge 0} \mathbb{P}(W > n)$. Vì $u_n$ vào khoảng $\sqrt{2/(\pi n)}$, tổng này là vô hạn.

*Phần 2.* Ta nói rằng một từ $w$ ở các vị trí $\lvert i \rvert \le n$ *quyết định* giá trị $b$ cho $\varphi$ nếu $\varphi(x')_0 = b$ với hầu mọi $x'$ cho thấy $w$. Vậy $\varphi$ là finitary khi và chỉ khi hầu mọi $x$ cho thấy một từ quyết định. Cho $\varphi$ đi từ $A^{\mathbb{Z}}$ đến $B^{\mathbb{Z}}$ và $\psi$ đi từ $B^{\mathbb{Z}}$ đến $C^{\mathbb{Z}}$, cả hai là finitary. Với hầu mọi $x$, văn bản $y = \varphi(x)$ cho thấy một từ $w$ ở các vị trí $\lvert i \rvert \le n$ quyết định một giá trị $c$ cho $\psi$. Với mỗi $i$ trong các vị trí này, văn bản $\sigma^i x$ cho thấy một từ quyết định $y_i$. Tất cả các từ này nằm trong một cửa sổ hữu hạn $\lvert i \rvert \le N$ của $x$. Cho $x'$ trùng với $x$ trên cửa sổ này. Với hầu mọi $x'$ như vậy, văn bản $\varphi(x')$ cho thấy $w$. Tập các văn bản cho thấy $w$ mà $\psi$ không cho $c$ ở $0$ là một tập có độ đo không theo $\varphi_*\mu$. Vậy $\psi(\varphi(x'))_0 = c$ với hầu mọi $x'$ như vậy. Do đó $\psi \circ \varphi$ là finitary. Với một tích $\varphi_1 \times \varphi_2$, hãy lấy cửa sổ lớn hơn trong hai cửa sổ.

*Phần 3.* Lấy tích của mã Meshalkin với chính nó. Theo @exr:orn-product nó đi từ phép dịch của phân phối đều trên $4 \cdot 4 = 16$ ký hiệu đến phép dịch của $q \times q$ với $q = (\frac12, \frac18, \frac18, \frac18, \frac18)$. Phân phối này có $25$ ký hiệu: một ký hiệu có xác suất $\frac14$, tám ký hiệu có xác suất $\frac1{16}$, và mười sáu ký hiệu có xác suất $\frac1{64}$. Theo phần 2 ánh xạ này và ánh xạ ngược của nó là finitary.
:::

::: solution exr:orn-million
Hàm kiểm thử `TestFrequencies` của gói làm điều này với hạt giống cố định $1$. Trong $998526$ từ trên tổng số $999998$ từ có độ dài $3$, mọi bit đều đã biết. Hiệu lớn nhất giữa một tần suất và xác suất của nó là $0.00036$. Từ $ooo$ có tần suất $0.12479$, và xác suất của nó là $0.125$.

Đây có phải là một độ lớn bình thường không? Hai từ $ooo$ gối lên nhau ở khoảng cách $1$ với xác suất $\frac1{16}$, và ở khoảng cách $2$ với xác suất $\frac1{32}$. Vậy phương sai của số các từ này vào khoảng $\frac18 \cdot \frac78 + 2(\frac1{16} - \frac1{64}) + 2(\frac1{32} - \frac1{64}) = \frac{15}{64}$ cho mỗi vị trí. Với $10^6$ vị trí, tần suất có độ lệch chuẩn $\sqrt{15/64} \cdot 10^{-3}$, khoảng $0.00048$. Hiệu $0.00021$ nhỏ hơn một nửa của số này.
:::

::: solution exr:orn-trans
```lean
import Mathlib.Dynamics.Ergodic.MeasurePreserving

open MeasureTheory

/-- Two maps that preserve the measures, are inverse to each other almost
everywhere and commute with the systems `T` and `S` almost everywhere. -/
def IsoSystems {X Y : Type*} [MeasurableSpace X] [MeasurableSpace Y]
    (μ : Measure X) (T : X → X) (ν : Measure Y) (S : Y → Y) : Prop :=
  ∃ (f : X → Y) (g : Y → X), MeasurePreserving f μ ν ∧ MeasurePreserving g ν μ ∧
    (∀ᵐ x ∂μ, g (f x) = x) ∧ (∀ᵐ y ∂ν, f (g y) = y) ∧ ∀ᵐ x ∂μ, f (T x) = S (f x)

theorem IsoSystems.trans {X Y Z : Type*} [MeasurableSpace X]
    [MeasurableSpace Y] [MeasurableSpace Z] {μ : Measure X} {ν : Measure Y}
    {ρ : Measure Z} {T : X → X} {S : Y → Y} {R : Z → Z}
    (h₁ : IsoSystems μ T ν S) (h₂ : IsoSystems ν S ρ R) : IsoSystems μ T ρ R := by
  obtain ⟨f, g, hf, hg, hgf, hfg, hT⟩ := h₁
  obtain ⟨f', g', hf', hg', hgf', hfg', hS⟩ := h₂
  refine ⟨f' ∘ f, g ∘ g', hf'.comp hf, hg.comp hg', ?_, ?_, ?_⟩
  · filter_upwards [hgf, hf.quasiMeasurePreserving.ae hgf'] with x h h'
    simp [h', h]
  · filter_upwards [hfg', hg'.quasiMeasurePreserving.ae hfg] with z h h'
    simp [h', h]
  · filter_upwards [hT, hf.quasiMeasurePreserving.ae hS] with x h h'
    simp [h, h']
```

Mã đã được kiểm tra bằng Lean 4.36.0 và Mathlib. Nếu $f, g$ thuộc về đẳng cấu thứ nhất và $f', g'$ thuộc về đẳng cấu thứ hai, thì các ánh xạ mới là $f' \circ f$ và $g \circ g'$. Một hệ thức đúng với hầu mọi $y$ thì đúng tại $y = f(x)$ với hầu mọi $x$, vì $f$ bảo toàn các độ đo.
:::
