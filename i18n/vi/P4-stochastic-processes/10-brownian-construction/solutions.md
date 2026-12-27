---
title: Lời giải
source: content/P4-stochastic-processes/10-brownian-construction/solutions.md
source_hash: "d3c4d4ff"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bmc-opening
1. Nó bằng $2^{-8} \approx 0.0039$. Bước lớn nhất $0.0179$ lớn gấp khoảng $4.6$ lần, tức cỡ $\sqrt{2 \ln 65536} \approx 4.7$.
2. Không. Trên một đoạn thẳng, các số gia trên hai nửa của bước thì bằng nhau, chứ không độc lập. Tại các thời điểm lưới, quỹ đạo nối lại có phân phối đồng thời đúng.
3. Biến cố thứ nhất là giao đếm được của các biến cố $\{B_q = 0\}$. Một biến cố của σ-đại số tích được quyết định bởi các giá trị tại đếm được thời điểm (@thm:kext-countable-coordinates). Nếu biến cố thứ hai là một biến cố như vậy, thì hàm hằng không, khi bị thay đổi tại một thời điểm khác, vẫn thuộc về nó, nhưng thực ra nó không thuộc.
:::

::: answer chk:bmc-modifications
1. Tập hợp nơi $X_t \ne Y_t$ với một $t \in T$ nào đó là hợp đếm được của các tập có độ đo không, nên nó là một tập có độ đo không.
2. Chúng có cùng các phân phối hữu hạn chiều, vì $-Z$ có phân phối của $Z$. Quá trình $Y$ không là bản sửa đổi của $X$, vì $\mathbb{P}(tZ = -tZ) = \mathbb{P}(Z = 0) = 0$ với $t \ne 0$.
3. Không. Tại thời điểm $\frac13$, hai quá trình khác nhau với xác suất $\frac12$.
:::

::: answer chk:bmc-chentsov
1. Ở đây $\alpha = 6$ và $\beta = 1$, nên ta được các bậc dưới $\frac16$.
2. Điều kiện $\gamma < \beta/\alpha$ làm cho tổng ở Bước 1 hữu hạn, và một $\gamma > 0$ như vậy chỉ tồn tại khi $\beta > 0$.
3. Về phía $s$, chuỗi đi từ $\frac{8}{64}$ đến $\frac{12}{64}$, $\frac{14}{64}$ và $\frac{15}{64}$, với một bước tại mỗi mức $4$, $5$ và $6$. Về phía $t$, chuỗi đi từ $\frac{16}{64}$ đến $\frac{20}{64}$ tại mức $4$, đứng yên tại mức $5$, và đi đến $\frac{21}{64}$ tại mức $6$.
:::

::: answer chk:bmc-existence
1. Nó bằng $15 \lvert t - s \rvert^3$. Vậy $\alpha = 6$ và $\beta = 2$, và các bậc là những bậc dưới $\frac13$.
2. Mômen $2m$ cho các bậc dưới $\frac12 - \frac1{2m}$. Số này lớn hơn $0.45$ khi $m > 10$, nên mômen bậc $22$ là đủ.
3. Định lý làm việc với mỗi lần một $\alpha$ hữu hạn, và hằng số $(2m - 1)!!$ tăng không bị chặn. Mỗi $m$ có tập có độ đo không riêng của nó, và chỉ có đếm được các tập như vậy.
:::

::: answer chk:bmc-sharp
1. Mỗi bước không quá $L \, 2^{-3n/4}$. Vậy tổng không quá $2^n L^2 2^{-3n/2} = L^2 2^{-n/2}$.
2. Một hàm khả vi liên tục trên $[a, b]$ thì Lipschitz trên đó, nên nó có bậc $1 > \frac12$.
3. Theo tính độc lập, xác suất để cả $2^n$ cận đều đúng là tích $q^{2^n}$.
:::

::: answer chk:bmc-wiener-series
1. Cận trên đúng của số hạng thứ $k$ là $\sqrt2 \, \lvert \xi_k \rvert / (k \pi)$. Theo luật mạnh số lớn, trung bình của $\lvert \xi_k \rvert$ trên $2^n \le k < 2^{n+1}$ hội tụ hầu chắc chắn về $\mathbb{E} \lvert \xi_1 \rvert > 0$. Vậy các tổng theo khối của những cận trên đúng này không tiến về $0$, và chuỗi các cận trên đúng phân kỳ.
2. Mọi hàm sin đều triệt tiêu tại $t = 1$, nên phương sai bằng $1$ với mọi $n$. Phương sai này đến từ $\xi_0 t$.
3. Ta có $\frac14 + 2 \sum_{k \text{ lẻ}} \frac{1}{k^2 \pi^2} = \frac12$, nên $\sum_{k \text{ lẻ}} \frac{1}{k^2} = \frac{\pi^2}{8}$.
:::

::: answer chk:bmc-dimensions
1. Đại lượng thứ nhất là $\langle u, B_t \rangle$ với một vectơ đơn vị $u$, nên phân phối của nó là $N(0, t)$. Đại lượng thứ hai có phân phối $N(0, 5t)$.
2. Với $w(t) = t$, mỗi cực đại bằng $n \ge 1$, nên $\rho = \sum_n 2^{-n} = 1$. Với $w = \frac12$, khoảng cách bằng $\frac12$.
3. Có. Theo tính liên tục, nó là giao của các biến cố $\{w(q) \ge 0\}$ trên các số hữu tỉ $q \in [0, 1]$. Và nó đóng đối với $\rho$, vì giới hạn đều trên $[0, 1]$ bảo toàn bất đẳng thức.
:::

::: answer chk:bmc-fields
1. Mômen $2m$ cho số mũ $m$, và ta cần $m > 3$. Vậy $m = 4$, tức mômen bậc tám.
2. Ta có $\operatorname{Var} X_{(1/2, 1/2)} = \frac12 \cdot \frac12 = \frac14$. Hiệp phương sai bằng $\min(\frac12, 1) \cdot \min(1, \frac12) = \frac14$.
3. Các tọa độ $s_i$ và $t_i$ chênh nhau không quá $r < 2^{-m}$. Hai số cách nhau như vậy, khi làm tròn xuống bội của $2^{-m}$, cho cùng một bội hoặc hai bội kề nhau.
:::

## Bài tập

::: solution exr:bmc-moments
1. Đặt $\sigma^2 = \lvert t - s \rvert$ và gọi $m_k$ là các mômen. Hệ số của $u^4$ trong $e^{-\sigma^2 u^2 / 2}$ là $\frac{\sigma^4}{8}$, và nó bằng $\frac{i^4 m_4}{4!}$. Vậy $m_4 = 3 \sigma^4$. Hệ số của $u^6$ là $-\frac{\sigma^6}{48} = \frac{i^6 m_6}{6!}$, nên $m_6 = 15 \sigma^6$.
2. Ta có $\mathbb{E} \lvert Z \rvert^3 = \frac{2}{\sqrt{2\pi}} \int_0^\infty z^3 e^{-z^2/2} \, dz = \frac{4}{\sqrt{2\pi}} = 2 \sqrt{2/\pi}$, và số gia có cùng phân phối với $\lvert t - s \rvert^{1/2} Z$.
3. Ta có $\mathbb{E} \lvert B_t - B_s \rvert^\alpha = c_\alpha \lvert t - s \rvert^{\alpha/2}$ với $c_\alpha = \mathbb{E} \lvert Z \rvert^\alpha < \infty$. Đây là @eq:bmc-moment với $\beta = \frac\alpha2 - 1$, một số dương khi $\alpha > 2$. Các bậc là những bậc dưới $\beta/\alpha = \frac12 - \frac1\alpha$.
:::

::: solution exr:bmc-rational-shift
1. Ta có $\mathbb{P}(B'_t \ne B_t) = \mathbb{P}(V \in t - \mathbb{Q}) = 0$, vì $t - \mathbb{Q}$ đếm được và $V$ có mật độ.
2. Cho $t \ge 0$. Gần $t$ có các thời điểm $p_n \to t$ với $p_n - V$ hữu tỉ và các thời điểm $q_n \to t$ với $q_n - V$ vô tỉ. Khi đó $B'_{p_n} = B_{p_n} + 1 \to B_t + 1$ và $B'_{q_n} = B_{q_n} \to B_t$. Vậy $B'$ không có giới hạn tại $t$.
:::

::: solution exr:bmc-planar-angle
1. Ta có $\operatorname{Cov}(W^1_s, W^1_t) = (\cos^2 \theta + \sin^2 \theta) \min(s, t) = \min(s, t)$, và tương tự cho $W^2$. Hơn nữa $\operatorname{Cov}(W^1_s, W^2_t) = (\cos \theta \sin \theta - \sin \theta \cos \theta) \min(s, t) = 0$. Các giá trị của $W$ tại hữu hạn thời điểm là hàm tuyến tính của một vectơ Gauss, nên chúng có phân phối Gauss, và hai nhóm độc lập như trong chứng minh của @prop:bmc-rotation. Với hầu hết mọi $\omega$, các quỹ đạo liên tục.
2. Ta có $\operatorname{Cov}(W^1_s, B^1_t) = \cos \theta \, \min(s, t)$. Mọi biến này có phân phối Gauss đồng thời, nên tính độc lập đúng khi và chỉ khi $\cos \theta = 0$. Khi đó $W^1$ là $-B^2$ hoặc $B^2$.
3. Theo @ex:bmc-direction, xác suất đó bằng $1 - e^{-1/2} \approx 0.393$.
:::

::: solution exr:bmc-small-index
1. Mômen $2m$ có số mũ $2mH = 0.2 m$. Số mũ này lớn hơn $1$ khi $m \ge 6$, nên mômen bậc mười hai là mômen đầu tiên. Khi đó $\beta = 0.2$ và $\alpha = 12$, và các bậc là những bậc dưới $\frac1{60}$.
2. Ta cần $H - \frac1{2m} > 0.05$, tức $m > 10$. Vậy mômen bậc $22$ là mômen đầu tiên.
3. Bây giờ ta cần $0.2 m > 2$, nên $m = 11$ và đó là mômen bậc $22$. Khi đó $\beta = 0.2$, và các bậc là những bậc dưới $\frac{0.2}{22} = \frac1{110}$. Các mômen cao hơn cho mọi bậc dưới $0.1$.
:::

::: solution exr:bmc-left-limits
1. Với $t > 0$ và $0 < h < t$, ta có $\mathbb{P}(N_t \ne N_{t-}) \le \mathbb{P}(N_t - N_{t-h} \ge 1) = 1 - e^{-h}$, và cho $h \downarrow 0$ ta được $0$. Tại $t = 0$, hai giá trị bằng nhau. Trên mỗi quỹ đạo, thời điểm nhảy đầu tiên là một $t$ với $N_t \ne N_{t-}$. Vậy biến cố mọi giá trị đều trùng nhau là rỗng.
2. Lấy một biến cố có xác suất $1$ mà trên đó $X_0 = Y_0$, $X_q = Y_q$ với mọi số hữu tỉ $q > 0$, và cả hai quỹ đạo liên tục trái trên $(0, \infty)$. Với $t > 0$, lấy các số hữu tỉ $q_n \uparrow t$ với $0 < q_n < t$ rồi chuyển qua giới hạn. Thời điểm $0$ không có thời điểm nào ở bên trái, nên tại đó ta dùng trực tiếp $\mathbb{P}(X_0 = Y_0) = 1$.
:::

::: solution exr:bmc-scaling
1. Quá trình $W_t = T^{-1/2} B_{Tt}$ là một chuyển động Brown (@thm:brown-invariance). Với $s = T s'$ và $t = T t'$, thương bằng $T^{1/2 - \gamma} \lvert W_{t'} - W_{s'} \rvert / \lvert t' - s' \rvert^\gamma$. Theo tính liên tục, có thể lấy các cận trên đúng trên các cặp hữu tỉ $s', t'$, nên phân phối của chúng chỉ phụ thuộc vào các phân phối hữu hạn chiều. Do đó $L_T$ có phân phối của $T^{1/2 - \gamma} L_1$.
2. Nếu $B$ có bậc $\gamma$ trên $[0, \infty)$ với hằng số $c$, thì $L_T \le c$ với mọi $T$. Vì $L_1 \ge \lvert B_1 \rvert$, ta có
$$ \mathbb{P}(L_T \le c) = \mathbb{P}(L_1 \le c \, T^{\gamma - 1/2}) \le \mathbb{P}(\lvert B_1 \rvert \le c \, T^{\gamma - 1/2}) \to 0 \quad (T \to \infty) . $$
Vậy biến cố này có xác suất $0$ với mỗi $c = 1, 2, \ldots$, và hợp của chúng cũng vậy.
:::

::: solution exr:bmc-linear-image
1. Các số gia của $B$ trên các khoảng rời nhau thì độc lập, và $A$ tác động lên từng số gia. Ma trận hiệp phương sai của $A(B_t - B_s)$ là $(t - s) A A^{\mathsf T}$. Nếu $A A^{\mathsf T}$ là ma trận đơn vị, thì chứng minh của @prop:bmc-rotation áp dụng được, vì nó chỉ dùng $Q Q^{\mathsf T} = I$. Ngược lại, một chuyển động Brown $k$ chiều có ma trận hiệp phương sai $I$ tại thời điểm $1$. Vậy điều kiện là $A A^{\mathsf T} = I$, nghĩa là các hàng của $A$ trực chuẩn.
2. Cho $d = 2$, $X = B^1$ và $Y = \rho B^1 + \sqrt{1 - \rho^2} \, B^2$. Khi đó $Y = \langle u, B \rangle$ với một vectơ đơn vị $u$, nên nó là một chuyển động Brown, và $\operatorname{Cov}(X_s, Y_t) = \rho \min(s, t)$.
3. Cho $\lvert x \rvert = \lvert y \rvert$. Có một ma trận trực giao $Q$ với $Qx = y$. Khi đó $\lvert x + B_t \rvert = \lvert Qx + Q B_t \rvert = \lvert y + Q B_t \rvert$ với mọi $t$, và $QB$ có phân phối của $B$.
:::

::: solution exr:bmc-path-functions
1. Nếu $\rho(v, w) < \varepsilon/2$ với $\varepsilon < 1$, thì số hạng đầu của tổng cho $\max_{[0, 1]} \lvert v - w \rvert < \varepsilon$. Khi đó $\lvert m(v) - m(w) \rvert < \varepsilon$.
2. Cho $w(0) = 0 < a$. Theo định lý giá trị trung gian, $T_a(w) \le t$ đúng khi và chỉ khi $\max_{[0, t]} w \ge a$. Cực đại này là cận trên đúng trên các thời điểm hữu tỉ trong $[0, t]$, nên nó $\mathcal{C}$-đo được. Với khẳng định thứ hai, cho $w(t) = a \min(t, 1)$ và $w_k = (1 - \frac1k) w$. Khi đó $w_k \to w$ đều và $T_a(w) = 1$, nhưng $T_a(w_k) = \infty$ với mọi $k$.
3. Tập $H_\gamma$ là hợp theo $L = 1, 2, \ldots$ của các tập gồm những $w$ với $\lvert w(t) - w(s) \rvert \le L \lvert t - s \rvert^\gamma$ với mọi $s, t \in [0, 1]$. Mỗi tập đó đóng, vì giới hạn bảo toàn từng bất đẳng thức. Vậy $H_\gamma \in \mathcal{C}$. Theo @cor:bmc-holder, @prop:bmc-half và @prop:bmc-not-holder, $\mathbb{W}(H_\gamma)$ bằng $1$ khi $\gamma < \frac12$ và bằng $0$ khi $\gamma \ge \frac12$.
:::

::: solution exr:bmc-sheet-boxes
1. Hiệp phương sai của $X_s$ và $X_t$ là $\int \mathbf{1}_{R_s} \mathbf{1}_{R_t}$. Cùng một tổ hợp các hàm chỉ thị như trong $\Delta$ cho hàm chỉ thị của hộp $S = (x, x'] \times (y, y']$. Hiệp phương sai là song tuyến tính, nên với hai hộp ta có $\operatorname{Cov}(\Delta, \Delta') = \int \mathbf{1}_S \mathbf{1}_{S'} = \lvert S \cap S' \rvert$. Khi $S = S'$, đây là diện tích. Với các hộp không có điểm trong chung, nó bằng $0$. Hữu hạn biến $\Delta$ có phân phối Gauss đồng thời với trung bình $0$, nên các biến không tương quan thì độc lập (@prop:lind-uncorrelated-independent).
2. Cả hai quá trình đều là quá trình Gauss với trung bình $0$ và có quỹ đạo liên tục. Các hiệp phương sai là $\min(u, v)^2$ và $\min(u^2, v^2)$, và chúng bằng nhau. Vậy các phân phối hữu hạn chiều trùng nhau.
:::

::: solution exr:bmc-coefficients
1. Hàm dưới dấu tích phân liên tục theo $t$, nên trên mọi quỹ đạo, mỗi $\xi_k$ là giới hạn của các tổng Riemann của nó. Các tổng này và $B_1$ tuyến tính theo các giá trị của $B$. Vậy với mỗi $n$, vectơ $(\xi_0, \ldots, \xi_n)$ là giới hạn của các vectơ Gauss quy tâm, nên nó là vectơ Gauss. Theo Fubini, với $\operatorname{Cov}(B_s - s B_1, B_t - t B_1) = \min(s, t) - st$ và tích phân trong chứng minh của @lem:bmc-sine-covariance,
$$ \mathbb{E}[\xi_j \xi_k] = 2 j k \pi^2 \int_0^1 \sin(j \pi s) \, \frac{\sin(k \pi s)}{k^2 \pi^2} \, ds = \begin{cases} 1 & j = k , \\ 0 & j \ne k , \end{cases} \qquad j, k \ge 1 . $$
Biến $B_1$ có phương sai $1$, và $\operatorname{Cov}(B_1, B_t - t B_1) = t - t = 0$, nên $\mathbb{E}[\xi_0 \xi_k] = 0$. Một vectơ Gauss có các tọa độ không tương quan thì có các tọa độ độc lập.
2. Theo @thm:bmc-wiener-series, chuỗi hội tụ đều hầu chắc chắn, chẳng hạn về $W$. Khi đó $f(t) = (B_t - t B_1) - (W_t - t \xi_0)$ liên tục với $f(0) = f(1) = 0$. Chuỗi hội tụ đều có thể được lấy tích phân từng số hạng. Vậy $\int_0^1 (W_t - t \xi_0) \sin(k \pi t) \, dt = \frac{\sqrt2 \, \xi_k}{k \pi} \cdot \frac12 = \frac{\xi_k}{\sqrt2 \, k \pi}$, và đây cũng là $\int_0^1 (B_t - t B_1) \sin(k \pi t) \, dt$. Theo @lem:bmc-sine-complete, $f = 0$, và $B = W$ vì $\xi_0 = B_1$.
:::

::: solution exr:bmc-holder-moments
1. Đặt $K = \sup_n 2^{n\gamma} M_n$ với $N = 1$. Một cận trên đúng không vượt quá tổng, nên @eq:bmc-max-step cho
$$ \mathbb{E}[K^\alpha] \le \sum_{n \ge 0} 2^{n \alpha \gamma} \, \mathbb{E}[M_n^\alpha] \le C \sum_{n \ge 0} 2^{-n(\beta - \alpha\gamma)} = \frac{C}{1 - 2^{-(\beta - \alpha\gamma)}} . $$
Theo @eq:bmc-chain, $\lvert X_t - X_s \rvert \le \frac{2^{1 + \gamma} K}{1 - 2^{-\gamma}} \lvert t - s \rvert^\gamma$ với các số nhị phân $s, t \in [0, 1]$ có $\lvert t - s \rvert < 1$. Theo tính liên tục, bất đẳng thức này đúng hầu chắc chắn cho $\tilde X$ và mọi $s, t \in [0, 1]$. Vậy $L \le \frac{2^{1 + \gamma}}{1 - 2^{-\gamma}} K$ hầu chắc chắn, và $A = \big(\frac{2^{1+\gamma}}{1 - 2^{-\gamma}}\big)^\alpha \, \frac{1}{1 - 2^{-(\beta - \alpha\gamma)}}$ thỏa mãn. Đại lượng $L$ là một biến ngẫu nhiên, vì theo tính liên tục nó là cận trên đúng trên các cặp hữu tỉ.
2. Chọn $m$ với $2m \ge p$ và $\gamma < \frac12 - \frac1{2m}$, rồi dùng $\alpha = 2m$, $\beta = m - 1$. Hầu hết mọi quỹ đạo của $B$ liên tục, nên $B$ không phân biệt được với $\tilde B$ và hầu chắc chắn có cùng $L$. Vậy $\mathbb{E}[L^{2m}] < \infty$, và do đó $\mathbb{E}[L^p] < \infty$. Cuối cùng $\lvert B_t \rvert = \lvert B_t - B_0 \rvert \le L t^\gamma \le L$ trên $[0, 1]$.
:::

::: solution exr:bmc-fbm-rough
1. Số gia có phân phối của $h^H Z$ với $Z \sim N(0, 1)$. Vậy xác suất bằng $\mathbb{P}(\lvert Z \rvert \le L h^{\gamma - H}) \le \frac{2}{\sqrt{2\pi}} L h^{\gamma - H} \to 0$.
2. Với số hữu tỉ $a \ge 0$, số hữu tỉ $\gamma' > H$ và các số nguyên $L, j \ge 1$, gọi $E$ là biến cố $\lvert X_{a+h} - X_a \rvert \le L h^{\gamma'}$ với mọi $h \in (0, \frac1j]$. Theo phần 1, $\mathbb{P}(E) = 0$, và chỉ có đếm được các biến cố như vậy. Giả sử một quỹ đạo có bậc $\gamma > H$ trên một khoảng $[a', b']$ với $a' < b'$. Chọn một số hữu tỉ $a \in [a', b')$ và một số hữu tỉ $\gamma' \in (H, \gamma)$. Với $h \le 1$ ta có $h^\gamma \le h^{\gamma'}$, nên quỹ đạo nằm trong một trong các biến cố $E$. Với $H = \frac12$, điều này chứng minh lại @prop:bmc-not-holder, không cần biến phân bậc hai và không cần các số gia độc lập.
3. Ta có $\mathbb{E}[Q_n] = 2^n \cdot 2^{-2nH} = 2^{n(1 - 2H)}$. Đại lượng này tiến tới $\infty$ khi $H < \frac12$, bằng $1$ khi $H = \frac12$, và tiến về $0$ khi $H > \frac12$. Vậy khi $H > \frac12$, tổng các bình phương không thể cho thấy các quỹ đạo gồ ghề.
:::

::: solution exr:bmc-series-speed
1. Cho $\gamma < \delta < \frac12$. Ở Bước 2, ta dùng mức $2^{-n\delta}$. Vì $\sigma \le 2^{-n/2}/2$, mức này ít nhất bằng $2 \cdot 2^{n(1/2 - \delta)}$ lần độ lệch chuẩn, nên với mức này, xác suất trong @eq:bmc-block-tail không quá $2^n (4^n + 1) \exp(-2 \cdot 2^{n(1 - 2\delta)})$. Tổng theo $n$ hữu hạn. Theo bất đẳng thức Markov, $\mathbb{P}(4^{-n} R_n \ge 2^{-n\delta}) \le \sqrt2 \cdot 2^{-n(1 - \delta)}$, cũng với tổng hữu hạn. Vậy hầu chắc chắn $\lVert P_{n,m} \rVert \le 2 \cdot 2^{-n\delta}$ với mọi $n$ đủ lớn và mọi $m$ của khối $n$. Cho $2^n \le m < 2^{n+1}$. Khi đó
$$ \lVert B - S_m \rVert \le \lVert P_{n, 2^{n+1} - 1} \rVert + \lVert P_{n,m} \rVert + \sum_{j > n} \lVert P_{j, 2^{j+1} - 1} \rVert \le c \, 2^{-n\delta} \le c \, 2^\delta m^{-\delta} , $$
với một hằng số $c$ chỉ phụ thuộc vào $\delta$. Số này không quá $m^{-\gamma}$ khi $m$ đủ lớn.
2. Biến $B_{1/2} - S_m(\frac12)$ có phân phối chuẩn với trung bình $0$ và phương sai
$$ v_m = 2 \sum_{k > m, \, k \text{ lẻ}} \frac{1}{k^2 \pi^2} \ge \frac{1}{\pi^2} \int_{m+2}^\infty \frac{dx}{x^2} = \frac{1}{\pi^2 (m + 2)} , $$
vì số lẻ $k > m$ đầu tiên không quá $m + 2$ và $\frac{2}{k^2} \ge \int_k^{k+2} x^{-2} \, dx$. Vậy biến cố $A_m = \{\lVert B - S_m \rVert \le m^{-\gamma}\}$ có $\mathbb{P}(A_m) \le \mathbb{P}(\lvert Z \rvert \le m^{-\gamma} v_m^{-1/2}) \to 0$, vì $\gamma > \frac12$. Xác suất để $A_m$ đúng với mọi $m$ đủ lớn không quá $\liminf_m \mathbb{P}(A_m) = 0$.
:::

::: solution exr:bmc-log-field
1. Ta có $\varphi'(r) = -1 / \big(r (1 + \ln(\sqrt d / r))\big)$. Hàm $r (1 + \ln(\sqrt d / r))$ có đạo hàm $\ln(\sqrt d / r) \ge 0$, nên $\lvert \varphi' \rvert$ giảm. Trên biến cố đó ta có $\lvert t - U \rvert \ge R - h \ge R/2$, và hai bán kính chênh nhau không quá $h$. Theo định lý giá trị trung bình, $\lvert X_t - X_s \rvert \le h \lvert \varphi'(R/2) \rvert = 2h / \big(R (1 + \ln(2 \sqrt d / R))\big)$, và số này không vượt quá cận đã nêu.
2. Cả hai bán kính đều dưới $3h$ và không quá $\sqrt d$, nên chúng không quá $r$. Vì $\varphi$ giảm, cả hai giá trị đều ít nhất là $\varphi(r)$ và nhiều nhất là $\varphi(r')$. Với $y = \ln(\sqrt d / r) \ge 0$,
$$ \varphi(r') - \varphi(r) = \ln \frac{1 + y + \ln(r/r')}{1 + y} \le \ln\big(1 + \ln(r/r')\big) \le \ln(r/r') . $$
3. Gọi $\omega_d$ là diện tích mặt cầu đơn vị. Mật độ của $U$ không quá $1$. Với $v = \ln(\sqrt d / R)$, phần 1 cho
$$ \begin{aligned} \mathbb{E}\big[\lvert X_t - X_s \rvert^d ; \lvert s - U \rvert \ge 2h\big] &\le (2h)^d \int_0^{\sqrt d} \frac{\omega_d R^{d-1} \, dR}{R^d (1 + \ln(\sqrt d / R))^d} \\ &= (2h)^d \omega_d \int_0^\infty \frac{dv}{(1 + v)^d} = \frac{\omega_d (2h)^d}{d - 1} . \end{aligned} $$
Số này hữu hạn vì $d \ge 2$. Theo phần 2, phần còn lại không quá tổng theo hai bán kính của $\omega_d \int_0^r \ln(r/R)^d R^{d-1} \, dR = \omega_d r^d \int_0^1 \ln(1/u)^d u^{d-1} \, du$, và $r \le 3h$. Vậy cận đúng với $\alpha = d$ và $\beta = 0$. Cho $Y$ là một bản sửa đổi của $X$. Hầu chắc chắn $Y_q = X_q$ với mọi $q$ có tọa độ hữu tỉ, và $U$ không là một trong các điểm đó. Khi $q \to U$ dọc theo các điểm này, $Y_q = \varphi(\lvert q - U \rvert) \to \infty$. Vậy $Y$ không bị chặn trên hình lập phương compact, và quỹ đạo của nó không liên tục.
:::

::: solution exr:bmc-chentsov1956
1. Cố định $\gamma \in (0, \beta/\alpha)$, và gọi $L^n$ là hằng số Hölder nhỏ nhất bậc $\gamma$ của $X^n$ trên $[0, 1]$. Các quỹ đạo của $X^n$ liên tục, nên @exr:bmc-holder-moments cho $\mathbb{E}[(L^n)^\alpha] \le AC$ với mọi $n$. Theo bất đẳng thức Markov, có một $R$ với $\mathbb{P}(L^n > R) \le \varepsilon/2$ với mọi $n$. Các phân phối của $X^n_0$ hội tụ yếu trên $\mathbb{R}$, nên chúng chặt, và ta có thể lấy $R$ đủ lớn để $\mathbb{P}(\lvert X^n_0 \rvert > R) \le \varepsilon/2$ với mọi $n$. Gọi $F$ là tập các $f$ với $\lvert f(0) \rvert \le R$ và $\lvert f(t) - f(s) \rvert \le R \lvert t - s \rvert^\gamma$ với mọi $s, t$. Tập này đóng, bị chặn bởi $2R$ và đồng liên tục. Vậy nó compact theo định lý Arzelà-Ascoli (@thm:asc-arzela-ascoli).
2. Theo phần 1, các phân phối $P_n$ của $X^n$ chặt. Vậy mỗi dãy con có một dãy con nữa hội tụ yếu về một phân phối $\nu$ nào đó (@thm:wconv-prokhorov). Phép lấy giá trị tại hữu hạn thời điểm là liên tục trên $C[0, 1]$. Vậy theo @thm:wconv-mapping, phân phối $\nu$ có các phân phối hữu hạn chiều của $X$. Chúng xác định một phân phối trên các tập Borel của $C[0, 1]$, vốn được sinh bởi các tọa độ, theo chứng minh của @prop:bmc-borel-cylinder. Do đó $\nu$ là phân phối của $X$ với mỗi dãy con như vậy. Nếu $\int f \, dP_n$ không hội tụ về $\int f \, d\nu$ với một hàm liên tục bị chặn $f$ nào đó, thì có một dãy con luôn cách xa giới hạn, mâu thuẫn.
3. *Các phân phối hữu hạn chiều.* Cho $S_k = \zeta_1 + \cdots + \zeta_k$ và $0 \le t_1 < \cdots < t_l \le 1$. Biến $X^n_t$ khác $n^{-1/2} S_{\lfloor nt \rfloor}$ không quá $n^{-1/2} \lvert \zeta_{\lfloor nt \rfloor + 1} \rvert$, và đại lượng này hội tụ về $0$ theo xác suất. Các số gia của $S$ trên các khối rời nhau thì độc lập. Theo định lý giới hạn trung tâm (@thm:chf-clt), các số gia giữa $\lfloor n t_{i-1} \rfloor$ và $\lfloor n t_i \rfloor$, chia cho $\sqrt n$, hội tụ về $N(0, t_i - t_{i-1})$. Vậy các phân phối hữu hạn chiều hội tụ về các phân phối hữu hạn chiều của $B$.
*Mômen.* Chú ý rằng $\kappa \ge (\mathbb{E} \zeta_1^2)^2 = 1$. Khai triển lũy thừa, ta được $\mathbb{E}[S_k^4] = k \kappa + 3 k (k - 1) \le 3 \kappa k^2$. Vậy với các thời điểm lưới, $\mathbb{E} \lvert X^n_t - X^n_s \rvert^4 \le 3 \kappa (t - s)^2$. Với $s, t$ trong cùng một khoảng của lưới, $X^n_t - X^n_s = \sqrt n \, (t - s) \zeta_k$, có mômen bậc bốn $n^2 (t - s)^4 \kappa \le \kappa (t - s)^2$. Với $s < t$ tổng quát, ta cắt $[s, t]$ tại thời điểm lưới đầu tiên và cuối cùng trong nó, rồi dùng $(x + y + z)^4 \le 27 (x^4 + y^4 + z^4)$. Ta được $\mathbb{E} \lvert X^n_t - X^n_s \rvert^4 \le 81 \kappa (t - s)^2$. Vậy phần 2 áp dụng được với $\alpha = 4$ và $\beta = 1$.
:::

::: solution exr:bmc-paley1933
1. Lấy $n$ đủ lớn để $(m + 1)/n \le \delta$, và đặt $k = \lceil tn \rceil \le n$. Các thời điểm $\frac kn, \ldots, \frac{k+m}{n}$ nằm trong $[t, t + \frac{m+1}{n}]$. Với $i = 1, \ldots, m$, theo bất đẳng thức tam giác qua $B_t$, ta có $\lvert B_{(k+i)/n} - B_{(k+i-1)/n} \rvert \le 2L \big(\frac{m+1}{n}\big)^\gamma$. Bước đầu tiên bắt đầu tại $\frac kn \in [0, 1]$.
2. Gọi $E_n$ là biến cố tồn tại một chỉ số $k \in \{0, \ldots, n\}$ như vậy. Với $k$ cố định, $m$ bước là độc lập, và mỗi bước có phân phối của $n^{-1/2} Z$. Vậy xác suất ứng với một $k$ là
$$ \mathbb{P}\big(\lvert Z \rvert \le 2L (m+1)^\gamma \, n^{1/2 - \gamma}\big)^m \le \big(c \, n^{1/2 - \gamma}\big)^m , \qquad c = \tfrac{4}{\sqrt{2\pi}} L (m+1)^\gamma . $$
Do đó $\mathbb{P}(E_n) \le (n + 1) \, c^m \, n^{-m(\gamma - 1/2)} \to 0$, vì $m(\gamma - \frac12) > 1$.
3. Cố định $L$ và $\delta$. Một quỹ đạo như ở phần 1 nằm trong $E_n$ với mọi $n$ đủ lớn. Biến cố $E_n$ đúng với mọi $n$ đủ lớn có xác suất không quá $\liminf_n \mathbb{P}(E_n) = 0$, nên các quỹ đạo này nằm trong một tập có độ đo không. Ta lấy hợp theo $L = 1, 2, \ldots$, theo $\delta = 1, \frac12, \frac13, \ldots$ và theo các số hữu tỉ $\gamma > \frac12$. Khi $\lvert s - t \rvert \le 1$, một cận với bậc $\gamma$ cho một cận với mỗi bậc nhỏ hơn, nên mọi số thực $\gamma > \frac12$ đều được bao hàm. Với $t \in [j, j + 1]$, ta áp dụng kết quả cho chuyển động Brown $B_{j + u} - B_j$. Nếu $B$ có đạo hàm tại $t$, thì $\lvert B_s - B_t \rvert \le L \lvert s - t \rvert$ gần $t$ với một $L$ nào đó. Đây là trường hợp $\gamma = 1$ với $m = 3$.
:::

::: solution exr:bmc-compute
1. Với quỹ đạo của hạt giống $4$ từ @alg:bmc-levy, chương trình tìm được:

| $\gamma$ | $n = 4$ | $n = 8$ | $n = 12$ | $n = 16$ | $n = 20$ |
| --- | --- | --- | --- | --- | --- |
| $0.3$ | $1.719$ | $1.719$ | $1.719$ | $1.719$ | $1.719$ |
| $0.4$ | $1.988$ | $1.996$ | $1.996$ | $1.996$ | $1.996$ |
| $0.5$ | $2.623$ | $3.026$ | $4.006$ | $4.337$ | $5.362$ |
| $0.6$ | $3.461$ | $4.921$ | $8.587$ | $13.148$ | $21.448$ |
| $0.7$ | $4.567$ | $8.568$ | $19.702$ | $39.858$ | $85.791$ |

Tại $n = 20$, các hạt giống $5$ và $6$ cho các giá trị $1.554$, $2.050$, $4.984$, $19.936$, $79.743$ và $1.600$, $2.263$, $5.039$, $18.949$, $75.796$.

2. Với $\gamma = 0.3$ và $0.4$, cực đại đạt được tại một lưới thô, với $n \le 8$, và các lưới sau không làm nó thay đổi. Với $\gamma \ge \frac12$, cực đại tăng. Tại $n = 20$ ta có $\sqrt{40 \ln 2} \approx 5.27$, và các giá trị so sánh cho $\gamma = 0.5$, $0.6$ và $0.7$ là $5.27$, $21.1$ và $84.2$. Các giá trị mô phỏng lệch khỏi chúng không quá $11$ phần trăm. Với $\gamma = \frac12$, sự tăng có cấp $\sqrt n$ và khó thấy trong một bảng như vậy.
:::

::: solution exr:bmc-lean
Định lý của Mathlib chỉ đòi hiệp phương sai khi $s \le t$, và khi đó cực tiểu là $s$. Khẳng định thứ hai là một bổ đề của thư viện. Ở đó `nndist s t` là khoảng cách $\lvert s - t \rvert$ dưới dạng một phần tử của `ℝ≥0`, là kiểu mà `gaussianReal` cần cho một phương sai.

```lean
import Mathlib.Probability.BrownianMotion.Basic
open MeasureTheory ProbabilityTheory
open scoped NNReal

variable {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω}

example (X : ℝ≥0 → Ω → ℝ) (hX : IsGaussianProcess X P)
    (hmean : ∀ t, ∫ ω, X t ω ∂P = 0) (hcov : ∀ s t, cov[X s, X t; P] = min s t) :
    IsPreBrownianReal X P := by
  refine hX.isPreBrownianReal_of_covariance hmean fun s t hst => ?_
  rw [hcov, min_eq_left (by exact_mod_cast hst)]

example (X : ℝ≥0 → Ω → ℝ) (hX : IsPreBrownianReal X P) (s t : ℝ≥0) :
    HasLaw (X s - X t) (gaussianReal 0 (nndist s t)) P :=
  hX.hasLaw_sub s t
```
:::
