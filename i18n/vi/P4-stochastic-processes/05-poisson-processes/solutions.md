---
title: Lời giải
source: content/P4-stochastic-processes/05-poisson-processes/solutions.md
source_hash: "910df358"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ppp-opening
1. Đặt $U_i = \mathbf{1}\{X_i \in A\}$ và $V_i = \mathbf{1}\{X_i \in B\}$. Với $i \ne j$, $U_i$ và $V_j$ độc lập. Với $i = j$, ta có $U_i V_i = 0$, nên $\operatorname{Cov}(U_i, V_i) = -pq$. Hiệp phương sai của các tổng là $-npq$.
2. Trung bình là $m = 1.2694$. Xác suất cần tìm là $1 - e^{-m}(1 + m) = 1 - 0.2810 \cdot 2.2694 = 0.362$.
3. Một kilômét vuông chứa bốn ô vuông, nên trung bình là $4 \cdot 0.9323 = 3.73$.
:::

::: answer chk:ppp-point-processes
1. Ta có $L_N(t \mathbf{1}_A) = \mathbb{E}[e^{-t N(A)}]$. Khi $t \to \infty$, $e^{-tN(A)}$ tiến tới $\mathbf{1}\{N(A) = 0\}$ và không vượt quá $1$. Định lý hội tụ bị trội cho khẳng định cần chứng minh.
2. Các điểm độc lập, nên $L_N(f) = \prod_{i=1}^{n} \mathbb{E}[e^{-f(X_i)}] = \big(\int e^{-f} \, d\mu\big)^n$.
3. Với một tập Borel $A$, $\Lambda(A) = \sum_n \mathbb{P}(U + n \in A) = \sum_n \int_n^{n+1} \mathbf{1}_A(x) \, dx$, tức là độ đo Lebesgue của $A$. Hai số đếm đều bằng $\mathbf{1}\{U < \frac12\}$, nên chúng bằng nhau và không độc lập.
:::

::: answer chk:ppp-poisson
1. Hai tập rời nhau: hình vuông bắt đầu tại $x = 2$. Các trung bình là $2\pi$ và $2$, nên xác suất là $e^{-2\pi} \cdot 2 e^{-2} = 0.00051$.
2. Theo @prop:ppp-conditional, ba điểm độc lập và phân phối đều trên hình vuông, nên xác suất là $(\frac12)^3 = \frac18$.
3. Mọi điểm đều nằm tại $0$, và số điểm có phân phối $\operatorname{Poisson}(3)$. Phần 3 không còn đúng, vì $\Lambda(\{0\}) = 3 > 0$. Các điểm trùng nhau khi có ít nhất hai điểm.
:::

::: answer chk:ppp-mapping
1. Hình cầu bán kính $r$ có khối lượng $\frac43 \pi \lambda r^3$, nên mật độ là $4 \pi \lambda r^2$.
2. Các điểm được giữ lại có cường độ $e^{-x} \, dx$, với tổng khối lượng $1$. Vậy số điểm có phân phối $\operatorname{Poisson}(1)$.
3. Có. Độ đo ảnh gán cho mỗi số nguyên khối lượng $\lambda$ và là σ-hữu hạn, nên @thm:ppp-mapping áp dụng được. Nó có nguyên tử, và các điểm không phân biệt: mỗi số nguyên chứa một số điểm có phân phối $\operatorname{Poisson}(\lambda)$.
:::

::: answer chk:ppp-campbell
1. Các cặp $(X_i, Y_i)$ tạo thành một quá trình điểm Poisson với cường độ $\lambda \, dx \otimes \nu$. Với $f(x, y) = y h(t - x)$, trung bình là $\lambda \int y \, \nu(dy) \int h$ và phương sai là $\lambda \int y^2 \, \nu(dy) \int h^2$, khi các tích phân này hội tụ tuyệt đối.
2. Với $a > 0$ và $x \ge 1$, ta có $x^{-a} \le 1$, nên $\min(x^{-a}, 1) = x^{-a}$, và $\int_1^\infty x^{-a} \, dx$ hữu hạn khi và chỉ khi $a > 1$. Với $a > 1$, tổng hữu hạn hầu chắc chắn với trung bình $1/(a - 1)$. Với $a \le 1$, nó vô hạn hầu chắc chắn, theo phần 3.
3. Không. Tổng có $n$ số hạng độc lập, nên phương sai của nó là $n \big(\int f^2 \, d\mu - (\int f \, d\mu)^2\big)$. Với $\Lambda = n\mu$, phần 2 sẽ cho $n \int f^2 \, d\mu$.
:::

::: answer chk:ppp-nonhomogeneous
1. Ta có $m(t) = 3t^2$, nên $m(\frac12) = \frac34$ và xác suất là $e^{-3/4} = 0.472$. Khi biết có một khách hàng, thời điểm đến có mật độ $\lambda(t)/m(1) = 2t$ trên $[0, 1]$.
2. Gọi $Y_1 < Y_2 < \cdots$ là các tổng của các khoảng cách $\operatorname{Exp}(1)$ độc lập. Lấy $T_i = \sqrt{Y_i / 3}$, nghiệm của $m(T_i) = Y_i$, chừng nào $T_i \le 1$.
3. Với $c$ trước thảm họa đầu tiên $x_1$, ta có $n_1 = 0$, và số hạng đầu của @eq:ppp-profile bằng $0$. Để thảm họa đầu tiên được tính trước thời điểm thay đổi, $c$ phải ít nhất bằng $x_1$, mà $x_1 - a = 0.20$ năm không nhỏ, vì thảm họa đầu tiên xảy ra vào giữa tháng Ba năm $1851$.
:::

::: answer chk:ppp-levy
1. Tích của các hàm ở phần 2 của @prop:ppp-compound là
$$ \exp\big(t(\lambda_1 \varphi_1(u) + \lambda_2 \varphi_2(u) - \lambda_1 - \lambda_2)\big) = \exp\big(t \lambda (\varphi(u) - 1)\big) , $$
với $\lambda = \lambda_1 + \lambda_2$ và $\varphi = (\lambda_1 \varphi_1 + \lambda_2 \varphi_2)/\lambda$. Vậy cường độ là $\lambda$, và phân phối bước nhảy là hỗn hợp $(\lambda_1 \rho_1 + \lambda_2 \rho_2)/\lambda$.
2. Ta có $\mathbb{E}[e^{iuX_t}] = e^{3iut} e^{-4u^2 t/2}$, nên bộ ba là $(3, 4, 0)$.
3. Xác suất là $1$. Với $c < \lambda\mu$, ta có $S_n/n \to \mu - c/\lambda > 0$ hầu chắc chắn, nên $S_n \to \infty$ và vượt qua $u$. Với $c = \lambda\mu$ và các khoản bồi thường mũ, ta so sánh với một cường độ phí bảo hiểm $c' > c$. Thặng dư với $c'$ lớn hơn, nên xác suất phá sản với $c$ ít nhất là $\frac{\lambda\mu}{c'} e^{-R'u}$ với $R' = \frac1\mu - \frac{\lambda}{c'}$. Khi $c' \downarrow c$, đại lượng này tiến tới $1$.
:::

::: answer chk:ppp-link-p2
1. Không có tham số nào được ước lượng, nên số bậc tự do là $6 - 1 = 5$.
2. Trung bình của $\chi^2(29)$ là $29$, và một giá trị từ $5$ trở xuống có xác suất nhỏ hơn $0.001$ rất nhiều. Các số đếm theo năm sẽ quá đều đặn so với các điểm độc lập. Kiểm định thông thường, vốn bác bỏ khi giá trị lớn, không thấy được điều này.
3. Mỗi năm có cùng một trung bình, và các số đếm của các năm khác nhau vẫn là các biến Poisson độc lập. Vậy các số đếm theo năm có cùng phân phối như với một cường độ hằng.
:::

::: solution exr:ppp-clarke-three
Một ô vuông có $3$ lần trúng với xác suất $p = e^{-0.9323} \, 0.9323^3 / 6 = 0.05316$. Số kỳ vọng là $576p = 30.62$. Số ô này có phân phối $\operatorname{Bin}(576, p)$, nên độ lệch chuẩn của nó là $\sqrt{576 \, p(1 - p)} = 5.38$. Số quan sát được nằm trên trung bình $4.38/5.38 = 0.81$ độ lệch chuẩn.
:::

::: solution exr:ppp-quake-month
Trung bình cho một tháng là $15.2/12 = 1.267$, nên xác suất là $e^{-1.267} = 0.282$. Với $90$ ngày, trung bình là $15.2 \cdot 90/365.25 = 3.745$, và xác suất là $e^{-3.745} = 0.0236$. Các khoảng cách có phân phối mũ với trung bình $365.25/15.2 = 24.0$ ngày.
:::

::: solution exr:ppp-sum
Tổng bắt đầu tại $0$, và các quỹ đạo của nó tăng và liên tục bên phải. Với $t_0 < t_1 < \cdots < t_k$, $2k$ số gia của hai quá trình là độc lập, nên các tổng theo từng cặp là độc lập. Tổng trên $(s, t]$ có phân phối $\operatorname{Poisson}((\lambda + \lambda')(t - s))$ theo @lem:ppp-poisson-sum. Đây chính là định nghĩa với cường độ $\lambda + \lambda'$. Với $0 \le k \le n$,
$$ \mathbb{P}(N_1 = k \mid N_1 + N'_1 = n) = \frac{e^{-\lambda} \lambda^k / k! \cdot e^{-\lambda'} \lambda'^{\,n-k} / (n - k)!}{e^{-\lambda - \lambda'} (\lambda + \lambda')^n / n!} = \binom{n}{k} \Big(\frac{\lambda}{\lambda + \lambda'}\Big)^k \Big(\frac{\lambda'}{\lambda + \lambda'}\Big)^{n-k} . $$
Vậy phân phối cần tìm là $\operatorname{Bin}(n, \lambda/(\lambda + \lambda'))$.
:::

::: solution exr:ppp-conditional
1. Khi biết $\kappa$, mỗi điểm cho thừa số $1 - x$ với xác suất $p$ và $1 - y$ với xác suất $q$, một cách độc lập. Trung bình của một thừa số là $1 - px - qy$. Vậy trung bình có điều kiện của tích là $(1 - px - qy)^\kappa$.
2. Với $y = 0$ và với $x = 0$, phần 1 cho $\mathbb{E}[(1-x)^{N(A)}] = H(px)$ và $\mathbb{E}[(1-y)^{N(A^c)}] = H(qy)$. Theo tính độc lập, $H(px + qy) = H(px) H(qy)$ với $x, y \in [0, 1]$. Đặt $u = px$ và $v = qy$.

   Hàm $H$ giảm và dương trên $[0, 1)$, và liên tục trên $[0, 1]$ với $H(0) = 1$, vì $\kappa$ hữu hạn. Đặt $s = \min(p, q)$. Với $u, v \in [0, s]$ ta có $H(u + v) = H(u)H(v)$. Vậy $H(jx) = H(x)^j$ khi $jx \le s$, và $H(rs) = H(s)^r$ với $r \in [0, 1]$ hữu tỉ, trước hết với $r = 1/n$ rồi với $r = j/n$. Theo tính liên tục, $H(u) = e^{-cu}$ trên $[0, s]$ với $c = -\ln H(s)/s \ge 0$. Phương trình với $v \le s$ mở rộng điều này từng bước một. Giả sử $H(u) = e^{-cu}$ trên $[0, w]$ và $x \in [w, w + s]$ với $x \le 1$; ta viết $x = u + v$ với $u \le p$, $v \le q$ và $u, v \le w$. Điều này làm được khi $x \le \min(p, w) + \min(q, w)$. Tại $w = s$, vế phải là $2s$. Nếu $s < w$, vế phải là $w + s$ khi $w \le \max(p, q)$, và là $1$ sau đó. Vậy $H(x) = e^{-cx}$ trên $[0, 1]$.

   Do đó $\mathbb{E}[z^\kappa] = H(1 - z) = e^{-c(1 - z)} = \sum_k e^{-c} \frac{c^k}{k!} z^k$ với $z \in [0, 1]$. Các hệ số của một chuỗi lũy thừa là duy nhất, nên $\kappa \sim \operatorname{Poisson}(c)$.
:::

::: solution exr:ppp-thinning
Trước hết giả sử $0 < m = \Lambda(S) < \infty$ và đặt $\mu = \Lambda/m$. Quá trình có $\kappa \sim \operatorname{Poisson}(m)$ điểm $X_i$, độc lập với phân phối $\mu$ và độc lập với $\kappa$. Khi đã biết các điểm, các đồng xu độc lập, và $\mathbb{P}(\varepsilon_i = 1 \mid X_i) = p(X_i)$. Vậy các cặp $(X_i, \varepsilon_i)$ độc lập, chúng không phụ thuộc vào $\kappa$, và
$$ \mathbb{P}(X_i \in A, \varepsilon_i = 1) = \int_A p \, d\mu = \frac{\Lambda_1(A)}{m} , \qquad \mathbb{P}(X_i \in A, \varepsilon_i = 0) = \frac{\Lambda_0(A)}{m} . $$
Một số $\operatorname{Poisson}(m)$ các điểm độc lập có cùng phân phối $\hat\mu$ trên $S \times \{0, 1\}$ là một quá trình điểm Poisson với cường độ $m \hat\mu$, theo Bước 1 của @thm:ppp-existence. Ở đây $m\hat\mu$ là $\Lambda_1$ trên $S \times \{1\}$ và $\Lambda_0$ trên $S \times \{0\}$. Các điểm được giữ lại là các điểm của nó trong $S \times \{1\}$, và các điểm còn lại là các điểm trong $S \times \{0\}$. Theo phần 1 của @prop:ppp-restriction, hai quá trình này độc lập và là quá trình Poisson, với các cường độ $\Lambda_1$ và $\Lambda_0$.

Với $\Lambda$ σ-hữu hạn, quá trình là tổng của các quá trình độc lập trên các mảnh $B_1, B_2, \ldots$ có khối lượng hữu hạn. Phần đầu cho các cặp quá trình độc lập ứng với các mảnh. Tất cả các quá trình này gộp lại là độc lập. Phần 2 của @prop:ppp-restriction, áp dụng cho các điểm được giữ lại và cho các điểm còn lại, cho các cường độ $\sum_j \Lambda_1(\cdot \cap B_j) = \Lambda_1$ và $\Lambda_0$. Hai tổng dùng các nhóm quá trình độc lập rời nhau, nên chúng độc lập.
:::

::: solution exr:ppp-polar
1. Theo tọa độ cực, ánh xạ $x \mapsto (\lvert x \rvert, \text{góc của } x)$ đưa độ đo Lebesgue bỏ đi gốc tọa độ thành $r \, dr \, d\theta$ trên $(0, \infty) \times [0, 2\pi)$. Theo @thm:ppp-mapping, các cặp $(R_i, \Theta_i)$ tạo thành một quá trình điểm Poisson với cường độ
$$ \lambda r \, dr \, d\theta = (2\pi\lambda r \, dr) \otimes \frac{d\theta}{2\pi} . $$
Đây cũng là cường độ của một quá trình Poisson của các khoảng cách với cường độ $2\pi\lambda r \, dr$ và các dấu đều độc lập, theo @thm:ppp-marking. Theo phần 2 của @thm:ppp-existence, hai quá trình có cùng phân phối.
2. Các giá trị $\lambda\pi R_k^2$ là các thời điểm đến của một quá trình Poisson cường độ $1$ (@ex:ppp-distances). Vậy ta cộng dồn các khoảng cách $\operatorname{Exp}(1)$ độc lập để được $Y_1 < Y_2 < \cdots$. Đặt $R_k = \sqrt{Y_k/(\lambda\pi)}$, gán cho mỗi điểm một góc đều độc lập, và dừng khi $R_k$ vượt quá bán kính của hình tròn.
3. Ta có $\mathbb{P}(R > r) = e^{-ar^3}$ với $a = \frac43\pi\lambda$. Trung bình là
$$ \int_0^\infty e^{-ar^3} \, dr = \frac{1}{3} a^{-1/3} \int_0^\infty s^{-2/3} e^{-s} \, ds = \frac13 \Gamma\big(\tfrac13\big) a^{-1/3} = \Gamma\big(\tfrac43\big) \Big(\frac{3}{4\pi\lambda}\Big)^{1/3} \approx 0.554 \, \lambda^{-1/3} . $$
:::

::: solution exr:ppp-time-change
Hàm $m$ liên tục và tăng, với $m(0) = 0$. Với $0 < y < m(\infty)$, tập $\{t : m(t) \ge y\}$ đóng và khác rỗng, nên giá trị nhỏ nhất $g(y)$ của nó tồn tại. Hơn nữa $g(y) \le t$ khi và chỉ khi $y \le m(t)$.

Gọi $Y_1 < Y_2 < \cdots$ là các thời điểm đến của $(M_t)$. Theo @ex:ppp-line và @prop:ppp-restriction, các thời điểm nằm trong $(0, m(\infty))$ tạo thành một quá trình điểm Poisson với cường độ là độ đo Lebesgue. Ảnh của độ đo này qua $g$ gán cho $[0, t]$ khối lượng của $\{y < m(\infty) : y \le m(t)\}$, tức là $m(t)$. Các tập $[0, t]$ tạo thành một π-hệ và có khối lượng hữu hạn, nên ảnh là $\lambda(s) \, ds$, theo N6, @prop:salg-sigma-finite-uniqueness. Theo @thm:ppp-mapping, các điểm $g(Y_i)$ tạo thành một quá trình điểm Poisson với cường độ $\lambda(s) \, ds$.

Số các $i$ với $Y_i < m(\infty)$ và $g(Y_i) \le t$ bằng số các $i$ với $Y_i \le m(t)$ và $Y_i < m(\infty)$. Biến cố có một $Y_i$ bằng $m(\infty)$ có xác suất $0$. Ngoài biến cố này, số đó bằng $M_{m(t)}$, đồng thời với mọi $t$.

Với điểm đầu tiên, $\mathbb{P}(T_1 > t) = \mathbb{P}(N_t = 0) = e^{-m(t)}$. Nếu $m(\infty) < \infty$ thì không có điểm nào với xác suất $e^{-m(\infty)}$. Tại những chỗ $\lambda$ liên tục, $T_1$ có mật độ $\lambda(t) e^{-m(t)}$.
:::

::: solution exr:ppp-compound-sum
1. Các cặp $(T_i, \xi_i)$ tạo thành một quá trình điểm Poisson với cường độ $\lambda \, dx \otimes \rho$, và $X_s = \sum_i f_s(T_i, \xi_i)$ với $f_s(x, y) = y \mathbf{1}\{x \le s\}$. Các hàm này khả tích và bình phương khả tích. Phần 2 của @thm:ppp-campbell cho
$$ \operatorname{Cov}(X_s, X_t) = \int_0^\infty \int y^2 \, \mathbf{1}\{x \le s\} \mathbf{1}\{x \le t\} \, \rho(dy) \, \lambda \, dx = \lambda \min(s, t) \, \mathbb{E}[\xi_1^2] . $$
2. Gọi $\mu$ và $v$ là trung bình và phương sai của $\xi_1$. Khi biết $N_t = n$, tổng có trung bình $n\mu$ và phương sai $nv$. Vậy $\mathbb{E}[X_t] = \mu \, \mathbb{E}[N_t] = \lambda t \mu$, và
$$ \operatorname{Var}(X_t) = \mathbb{E}[N_t v] + \operatorname{Var}(N_t \mu) = \lambda t v + \lambda t \mu^2 = \lambda t \, \mathbb{E}[\xi_1^2] . $$
3. Với $\lambda = 1$ mỗi tháng và $\mathbb{E}[\xi_1^2] = 2$, tổng của $12$ tháng có trung bình $12$ và phương sai $24$, nên độ lệch chuẩn là $4.90$. Hệ số tương quan là $6 \cdot 2 / \sqrt{12 \cdot 24} = \sqrt{1/2} = 0.707$.
:::

::: solution exr:ppp-largest
Các cặp $(T_i, \xi_i)$ tạo thành một quá trình điểm Poisson với cường độ $\lambda \, dx \otimes \rho$. Khoản bồi thường lớn nhất không vượt quá $y$ khi không có cặp nào nằm trong $[0, t] \times (y, \infty)$. Tập này có khối lượng $\lambda t(1 - F(y))$, và một biến $\operatorname{Poisson}(a)$ bằng $0$ với xác suất $e^{-a}$. (Khi không có khoản bồi thường nào, khoản bồi thường lớn nhất được tính là $0$.)

Với $\lambda = 1$, $t = 12$ và $1 - F(y) = e^{-y}$, trung vị là nghiệm của $12 e^{-y} = \ln 2$. Vậy $y = \ln(12/\ln 2) = 2.85$. Một khoản bồi thường lớn hơn $5$ xuất hiện trong một năm với xác suất $1 - \exp(-12e^{-5}) = 0.078$.
:::

::: solution exr:ppp-gamma
1. Theo @eq:ppp-campbell-chf, $\varphi_t(u) = e^{t\psi(u)}$ với $\psi(u) = \int_0^\infty (e^{iuy} - 1) y^{-1} e^{-y} \, dy$. Đạo hàm theo $u$ của hàm dưới dấu tích phân là $i e^{iuy} e^{-y}$, có giá trị tuyệt đối $e^{-y}$ khả tích. Vậy ta có thể lấy đạo hàm dưới dấu tích phân, và
$$ \psi'(u) = \int_0^\infty i e^{-(1 - iu)y} \, dy = \frac{i}{1 - iu} . $$
Do đó $\varphi_t' = t\psi'\varphi_t = \frac{it}{1 - iu} \varphi_t$, và $\varphi_t(0) = 1$.
2. Đặt $\chi(u) = \frac{1}{\Gamma(t)} \int_0^\infty e^{iux} x^{t-1} e^{-x} \, dx$. Một lần nữa ta có thể lấy đạo hàm dưới dấu tích phân. Tích phân từng phần cho
$$ \chi'(u) = \frac{i}{\Gamma(t)} \int_0^\infty x^t e^{-(1 - iu)x} \, dx = \frac{i}{\Gamma(t)} \cdot \frac{t}{1 - iu} \int_0^\infty x^{t-1} e^{-(1 - iu)x} \, dx = \frac{it}{1 - iu} \chi(u) , $$
vì $x^t e^{-(1 - iu)x}$ bằng $0$ tại $0$ và tiến tới $0$ tại $\infty$. Ngoài ra $\chi(0) = 1$. Hàm $\varphi_t = e^{t\psi}$ không có không điểm, và
$$ \Big(\frac{\chi}{\varphi_t}\Big)' = \frac{\chi'\varphi_t - \chi\varphi_t'}{\varphi_t^2} = 0 . $$
Vậy $\chi = \varphi_t$, và $X_t \sim \operatorname{Gamma}(t, 1)$ theo @thm:chf-uniqueness. Với $t = 1$, đây là $\operatorname{Exp}(1)$.
:::

::: solution exr:ppp-coal-year
Ta đếm số thảm họa trước mỗi năm $y$, và tính $\ell(y)$ từ @eq:ppp-profile với $a = 1851$ và $b = 1963$. Hàm log hợp lý của cường độ hằng có cùng số hạng $-n$, nên mức tăng là $\ell(y) - 191 \ln(191/112) + 191$. Năm tốt nhất là $1892$, với $127$ thảm họa trước đó và $64$ thảm họa từ năm đó trở đi. Các cường độ là $127/41 = 3.098$ và $64/71 = 0.901$ mỗi năm, và mức tăng là $34.99$. Phép khớp với thời điểm thay đổi tự do tốt hơn một chút, với thời điểm thay đổi vào tháng Ba năm $1890$ và mức tăng $36.56$. Thời điểm tự do có thể tận dụng điểm kết thúc của một chuỗi thảm họa sát nhau.

Mức tăng cách mức tốt nhất không quá $2$ với mỗi năm từ $1887$ đến $1894$. Vậy dữ liệu chỉ định vị được thời điểm thay đổi trong phạm vi vài năm. Điều này phù hợp với độ lệch chuẩn $2.0$ năm trong @ex:ppp-coal.
:::

::: solution exr:ppp-existence
Cho $B_1, B_2, \ldots$ là các tập Borel rời nhau có hợp là $\mathbb{R}$ và có các khối lượng $m_j = \Lambda(B_j) < \infty$. Ta bỏ đi các tập có $m_j = 0$, và đặt $M_0 = 0$ và $M_j = m_1 + \cdots + m_j$. Các khoảng $[M_{j-1}, M_j)$ cắt $[0, \Lambda(\mathbb{R}))$ thành các mảnh. Gọi $F_j$ là hàm phân phối của xác suất $\mu_j = \Lambda(\cdot \cap B_j)/m_j$, với hàm phân vị $F_j^{-1}$ trên $(0, 1)$. Đặt
$$ g(x) = F_j^{-1}\Big(\frac{x - M_{j-1}}{m_j}\Big) , \qquad M_{j-1} < x < M_j , $$
và $g = 0$ tại các điểm $M_{j-1}$. Hàm này đo được. Nếu $x$ phân phối đều trên $(M_{j-1}, M_j)$ thì $(x - M_{j-1})/m_j$ phân phối đều trên $(0, 1)$, và $g(x)$ có phân phối $\mu_j$ theo phép biến đổi phân vị. Vậy ảnh của độ đo Lebesgue trên $(M_{j-1}, M_j)$ là $m_j \mu_j = \Lambda(\cdot \cap B_j)$. Các điểm $M_{j-1}$ có độ đo Lebesgue $0$. Lấy tổng theo $j$, ta được ảnh của độ đo Lebesgue trên $[0, \Lambda(\mathbb{R}))$ qua $g$ là $\Lambda$.

Cho $N$ là một quá trình Poisson thuần nhất cường độ $1$ trên $[0, \infty)$, được P3 dựng từ các khoảng cách mũ (@ex:ppp-line). Phép thu hẹp của nó vào $[0, \Lambda(\mathbb{R}))$ là quá trình Poisson theo @prop:ppp-restriction. Vì $\Lambda$ là σ-hữu hạn, @thm:ppp-mapping nói rằng các điểm $g(T_i)$ tạo thành một quá trình điểm Poisson trên $\mathbb{R}$ với cường độ $\Lambda$.
:::

::: solution exr:ppp-lines
1. Khoảng cách từ $\ell(p, \theta)$ tới gốc tọa độ là $\lvert p \rvert$. Đường thẳng cắt hình tròn đóng khi $\lvert p \rvert \le r$. Tập các cặp này có khối lượng $\lambda \cdot 2r \cdot \pi$, nên số đường thẳng có phân phối $\operatorname{Poisson}(2\pi\lambda r)$.
2. Đặt $e_\theta = (\cos\theta, \sin\theta)$. Phép tịnh tiến theo $w \in \mathbb{R}^2$ đưa $\{x \cdot e_\theta = p\}$ thành $\{x \cdot e_\theta = p + w \cdot e_\theta\}$. Vậy trên các cặp, nó là ánh xạ $(p, \theta) \mapsto (p + w \cdot e_\theta, \theta)$. Với $\theta$ cố định, ánh xạ này tịnh tiến $p$, nên bảo toàn độ đo Lebesgue. Theo định lý Tonelli, ánh xạ bảo toàn $\lambda \, dp \, d\theta$. Vậy theo @thm:ppp-mapping, các đường thẳng mới tạo thành một quá trình điểm Poisson với cùng cường độ, và theo phần 2 của @thm:ppp-existence, chúng có cùng phân phối.
3. Theo phần 2, ta có thể giả sử đoạn thẳng có hai đầu mút $0$ và $L e_\alpha$. Đường thẳng $\ell(p, \theta)$ cắt nó khi $p$ nằm giữa $0$ và $L \cos(\theta - \alpha)$. Khối lượng của các cặp này là
$$ \lambda \int_0^\pi L \, \lvert \cos(\theta - \alpha) \rvert \, d\theta = 2 \lambda L , $$
vì $\lvert \cos \rvert$ có chu kỳ $\pi$ và tích phân trên một chu kỳ bằng $2$. Vậy số đường thẳng có phân phối $\operatorname{Poisson}(2\lambda L)$.
:::

::: solution exr:ppp-size-bias
1. Cả hai vế tuyến tính theo $g$ và tương thích với các giới hạn tăng. Các hình chữ nhật $A \times \{n\}$ cùng với $\emptyset$ tạo thành một π-hệ, nên theo lập luận lớp đơn điệu, chỉ cần xét $g(x, k) = \mathbf{1}_A(x) \mathbf{1}\{k = n\}$. Ta cắt $A$ thành $A \setminus B$ và $A \cap B$.

   Giả sử $A \cap B = \emptyset$. Khi đó $N(A)$ và $N(B)$ độc lập, nên $\mathbb{E}[N(A) \mathbf{1}\{N(B) = n\}] = \Lambda(A) \, \mathbb{P}(N(B) = n)$. Đây chính là vế phải, vì $\mathbf{1}_B(x) = 0$ trên $A$.

   Giả sử $A \subseteq B$. Với $\Lambda(B) = 0$, cả hai vế đều bằng $0$. Trong trường hợp còn lại, khi biết $N(B) = n$, $N(A)$ có trung bình $n \Lambda(A)/\Lambda(B)$ theo @prop:ppp-conditional. Với $n \ge 1$, vế trái là
$$ n \, \frac{\Lambda(A)}{\Lambda(B)} \, e^{-\Lambda(B)} \frac{\Lambda(B)^n}{n!} = \Lambda(A) \, e^{-\Lambda(B)} \frac{\Lambda(B)^{n-1}}{(n-1)!} = \Lambda(A) \, \mathbb{P}(N(B) + 1 = n) , $$
   chính là vế phải. Với $n = 0$, cả hai vế đều bằng $0$.
2. Lấy $S = B$ và $g(x, n) = n$. Phần 1 cho $\mathbb{E}[N(B)^2] = \Lambda(B)(\Lambda(B) + 1)$. Với $\Lambda(B) = \lambda$, tỉ số $\mathbb{E}[N(B)^2]/\mathbb{E}[N(B)]$ là $1 + \lambda = 1.932$. Bản thân điểm được chọn cộng thêm $1$ vào số đếm của ô vuông chứa nó.

   Trong bảng, các lớp từ $1$ đến $4$ có $211 + 186 + 105 + 28 = 530$ lần trúng, nên ô vuông cuối cùng có $537 - 530 = 7$ lần trúng. Trung bình của số đếm lấy theo các lần trúng là $(211 + 4 \cdot 93 + 9 \cdot 35 + 16 \cdot 7 + 49)/537 = 1059/537 = 1.972$, gần với $1.932$. Trung bình lấy theo các ô vuông là $0.932$.
:::

::: solution exr:ppp-lundberg
1. Đặt $h(r) = \lambda(\mathbb{E}[e^{r\xi_1}] - 1) - cr$ trên khoảng các $r \ge 0$ mà tại đó nó hữu hạn. Vì $\xi_1 > 0$, hàm $r \mapsto e^{r\xi_1}$ lồi ngặt, và $h$ cũng vậy. Ta có $h(0) = 0$. Các thương $(e^{r\xi_1} - 1)/r$ giảm về $\xi_1$ khi $r \downarrow 0$, nên theo định lý hội tụ bị trội, $h(r)/r \to \lambda\mu - c < 0$, và $h < 0$ ở gần $0$. Một hàm lồi ngặt với $h(0) = 0$ có nhiều nhất một không điểm khác.
2. Như trong @prop:ppp-ruin, đặt $S_n = \sum_{i \le n} (\xi_i - cG_i)$. Khi đó
$$ \mathbb{E}\big[e^{R(\xi_1 - cG_1)}\big] = \mathbb{E}[e^{R\xi_1}] \, \frac{\lambda}{\lambda + cR} = 1 , $$
theo phương trình xác định $R$. Vậy $e^{RS_n}$ là một martingale với trung bình $1$. Gọi $\tau$ là $n$ đầu tiên có $S_n > u$. Theo @prop:mart-stopped,
$$ 1 = \mathbb{E}[e^{RS_{\tau \wedge n}}] \ge \mathbb{E}[e^{RS_\tau} \mathbf{1}\{\tau \le n\}] \ge e^{Ru} \, \mathbb{P}(\tau \le n) . $$
Cho $n \to \infty$, ta được $\mathbb{P}(\tau < \infty) \le e^{-Ru}$.
3. Phương trình là $e^R - 1 = 1.25R$, với nghiệm $R = 0.4308$. Với $u = 5$, cận là $e^{-2.154} = 0.116$. Với các khoản bồi thường mũ có cùng trung bình, xác suất phá sản là $0.294$. Vậy ở đây, với cùng một trung bình, các khoản bồi thường có số tiền biến động mang rủi ro lớn hơn.
:::

::: solution exr:ppp-kingman
1. Bước 1 cần các biến độc lập với các phân phối cho trước. Tích của các không gian xác suất cho các biến như vậy trên mọi không gian đo được, với đếm được thừa số, nên không cần tôpô. Phép tính của bước này chỉ dùng các số đếm. Bước 2 dùng @lem:ppp-poisson-sum và các tổng đếm được, nên cũng đúng. Với Bước 3, “phân phối” phải được hiểu là các phân phối đồng thời của các số đếm, và khi đó bước từ 2 suy ra 1 trong @prop:ppp-law là đủ. Bước 4 dùng các hình cầu và tính khả li, nên không chuyển sang được.
2. Hai điểm thuộc hai mảnh $B_j$ khác nhau thì khác nhau. Trong một mảnh, các điểm độc lập với phân phối $\mu$, và $\mu(\{x\}) = 0$. Đường chéo $D$ thuộc σ-đại số tích, nên theo định lý Tonelli, với $i \ne k$,
$$ \mathbb{P}(X_i = X_k) = (\mu \otimes \mu)(D) = \int \mu(\{x\}) \, \mu(dx) = 0 . $$
Có đếm được cặp, nên các điểm phân biệt hầu chắc chắn.
3. Giả sử $D \in \mathcal{S} \otimes \mathcal{S}$. Mỗi tập của một σ-đại số sinh bởi một họ đều nằm trong σ-đại số sinh bởi đếm được phần tử của họ đó. Vậy $D$ thuộc σ-đại số sinh bởi các hình chữ nhật $A_i \times A_k$ với đếm được tập $A_1, A_2, \ldots \in \mathcal{S}$. Với mỗi $i$, một trong hai tập $A_i$ và $A_i^c$ là đếm được. Hợp của các tập đếm được này là đếm được, nên có hai điểm $x \ne y$ nằm ngoài nó. Khi đó với mỗi $i$, hai điểm $x$ và $y$ cùng thuộc $A_i$ hoặc cùng thuộc $A_i^c$. Các tập $C$ với $(x, x) \in C \iff (x, y) \in C$ tạo thành một σ-đại số chứa mọi hình chữ nhật này. Vậy nó chứa $D$. Nhưng $(x, x) \in D$ và $(x, y) \notin D$, mâu thuẫn.
:::

::: solution exr:ppp-horse-kicks
1. Tổng số là $65 + 44 + 9 + 4 = 122$ người chết, nên trung bình là $0.61$. Các số kỳ vọng $200 \, e^{-0.61} \, 0.61^k/k!$ với $k = 0, \ldots, 3$ là $108.67$, $66.29$, $20.22$ và $4.11$, và $0.71$ với lớp từ $4$ trở lên. Chúng gần với dữ liệu, nhưng trung bình đã được khớp từ chính dữ liệu đó.
2. Gọi $J$ là quân đoàn được chọn ngẫu nhiên, và gọi $Z$ là số đếm, có phân phối $\operatorname{Poisson}(r_J)$ khi biết $J$. Khi đó $\mathbb{E}[Z^2 \mid J] = r_J + r_J^2$. Vậy
$$ \operatorname{Var}(Z) = \mathbb{E}[r_J] + \mathbb{E}[r_J^2] - \mathbb{E}[r_J]^2 = \mathbb{E}[Z] + \operatorname{Var}(r_J) . $$
3. Tổng các bình phương là $65 + 88 + 27 + 16 = 196$, nên phương sai mẫu là $(196 - 200 \cdot 0.61^2)/199 = 0.611$. Ước lượng của $\operatorname{Var}(r_J)$ là $0.611 - 0.61 = 0.001$. Điều này không chứng tỏ rằng các cường độ bằng nhau. Với $n$ số đếm $\operatorname{Poisson}(m)$ độc lập, hiệu của phương sai mẫu và trung bình mẫu có sai số chuẩn khoảng $m\sqrt{2/n}$, ở đây là $0.061$. Vậy dữ liệu không loại trừ một phương sai của các cường độ bằng $0.12$, tức là một độ lệch chuẩn $0.35$ mỗi năm, hơn một nửa cường độ trung bình.
4. Theo @prop:ppp-restriction hoặc @lem:ppp-poisson-sum, tổng của quân đoàn $j$ trong $20$ năm có phân phối $\operatorname{Poisson}(20 r_j)$, nếu các năm của nó độc lập. Các tổng này giữ lại sự khác biệt giữa các quân đoàn, mà bảng gộp chung đã trộn lẫn. Nếu mọi cường độ bằng nhau thì khi biết tổng chung, các tổng của các quân đoàn có phân phối đa thức với các xác suất bằng nhau, theo @prop:ppp-conditional. Vậy một độ phân tán lớn của các số này là bằng chứng cho các cường độ không bằng nhau. Trung bình của một tổng là khoảng $12$, nên sai số tương đối của một tổng là khoảng $1/\sqrt{12} \approx 0.29$, nhỏ hơn sai số tương đối của một năm riêng lẻ.
:::

::: solution exr:ppp-lean-sum
Với các biến độc lập, phân phối của tổng là tích chập của các phân phối, đó là `ProbabilityTheory.IndepFun.map_add_eq_map_conv_map₀`. Sau đó viết lại hai phân phối, và dùng kết quả về tích chập.

```lean
open MeasureTheory ProbabilityTheory

example {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} [IsProbabilityMeasure P]
    {X Y : Ω → ℕ} (a b : NNReal) (hX : Measurable X) (hY : Measurable Y)
    (hXY : IndepFun X Y P) (ha : P.map X = poissonMeasure a)
    (hb : P.map Y = poissonMeasure b) :
    P.map (X + Y) = poissonMeasure (a + b) := by
  rw [hXY.map_add_eq_map_conv_map₀ hX.aemeasurable hY.aemeasurable, ha, hb,
    poissonMeasure_conv_poissonMeasure]
```

Mathlib cũng có phát biểu dùng `HasLaw`, dưới tên `ProbabilityTheory.IndepFun.hasLaw_add_poissonMeasure`.
:::
