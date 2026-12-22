---
title: Lời giải
source: content/P4-stochastic-processes/06-chains-queues/solutions.md
source_hash: "beea79e0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ctq-opening
1. Hai nhân viên. Về dài hạn, mọi cuộc gọi đều được phục vụ, nên mỗi giờ có $120$ phút công việc được thực hiện, bất kể số nhân viên là bao nhiêu.
2. Phân phối $\operatorname{Exp}(2\mu)$ với $\mu = 20$ một giờ, nên trung bình là $1.5$ phút.
3. Tốc độ từ $k$ đến $k - 1$ trở thành $\mu \min(k, 4)$. Cường độ đến không đổi.
:::

::: answer chk:ctq-construction
1. Ta có $P_t(x, x) = 1$, và $P_t(x, y) = 0$ với $y \ne x$.
2. Với mọi $t > 0$. Một số quỹ đạo của xích nhảy có $R < \infty$, và các thời gian mũ độc lập có tổng các trung bình hữu hạn thì có tổng nhỏ hơn $t$ với một xác suất dương.
3. $1 - e^{-0.2} \approx 0.181$.
:::

::: answer chk:ctq-explosion
1. Xích thứ nhất bùng nổ, vì $\sum n^{-3/2} < \infty$. Xích thứ hai không bùng nổ, vì $\sum 1/(5n + 7) = \infty$.
2. Từ một trạng thái $0$, đi với tốc độ $1$ đến một trạng thái hấp thụ, và với tốc độ $1$ đến trạng thái $1$ của xích sinh thuần túy với các tốc độ $n^2$. Khi đó $\mathbb{P}_0(\zeta < \infty) = \frac12$.
3. Không, theo trường hợp thứ hai của @prop:ctq-nonexplosion.
:::

::: answer chk:ctq-kolmogorov
1. Viết $u_t(x, n)$ cho các phần tử. Phương trình lùi: $\frac{d}{dt} u_t(1, n) = -u_t(1, n) + u_t(2, n)$. Phương trình tiến: $\frac{d}{dt} u_t(1, n) = -n \, u_t(1, n) + (n - 1) u_t(1, n - 1)$.
2. Ta được $\sum_z P_t(x, z) \sum_y q(z, y) = 0$, nên các tổng hàng không đổi và bằng $1$. Điều này sai với mọi xích bùng nổ, nên ở đó không được phép đổi thứ tự các tổng.
:::

::: answer chk:ctq-invariant
1. Ta có $\pi = (\frac34, \frac14)$, vì $\frac34 \cdot 1 = \frac14 \cdot 3$. Hơn nữa $m_1 = 1 + \frac13 = \frac43 = 1/(q(1) \pi(1))$. Xích nhảy luân phiên giữa hai trạng thái, và phân phối dừng của nó là $(\frac12, \frac12)$.
2. Trung bình của $\min(H_0, \zeta)$ hữu hạn, nhưng điều này đúng là vì $\zeta$ hữu hạn. Với một xác suất dương, $H_0 = \infty$.
:::

::: answer chk:ctq-ergodic
1. Xích nhảy xuất phát từ $1$ ở tại $1$ tại các thời điểm chẵn và ở tại $2$ tại các thời điểm lẻ, nên phân phối của nó không hội tụ. Phân phối của $X_t$ tiến tới $(\frac12, \frac12)$.
2. Tính hồi quy dương bao hàm tính hồi quy, và một xích hồi quy không bùng nổ.
:::

::: answer chk:ctq-mmc
1. Ở đây $\rho = \frac12$, nên $1/\pi(0) = 1 + 1 + \frac12 \cdot 2 = 3$ và $C(2, 1) = \frac{1}{2 \cdot \frac12} \cdot \frac13 = \frac13$. Công thức truy hồi cho $B_1 = \frac12$, $B_2 = \frac{1/2}{5/2} = \frac15$, và $C = \frac{1/5}{1 - \frac12 \cdot \frac45} = \frac13$.
2. Cường độ tải là $\frac12$. Với $B_4 = \frac{8/19}{4 + 8/19} = \frac{2}{21}$, ta được $C(4, 2) = \frac{2/21}{1 - 19/42} = \frac{4}{23} \approx 0.174$. Thời gian chờ trung bình là $\frac{4}{23} \cdot 1.5 \approx 0.26$ phút.
:::

::: answer chk:ctq-networks
1. Ta có $\pi = (\frac13, \frac13, \frac13)$. Các tốc độ đảo thời gian là $\hat q(2, 1) = \hat q(3, 2) = \hat q(1, 3) = 1$.
2. Ta có $\rho = \frac34 < 1$, nên các lần rời đi là một quá trình Poisson cường độ $3$, và xác suất là $e^{-3} \approx 0.050$.
3. Các phương trình lưu lượng không đổi, nên $\lambda_2 = 10$ bằng $c_2 \mu_2$. Giả thiết $\lambda_2 < c_2 \mu_2$ không thỏa mãn, và phân phối hình học tại trạm $2$ không tồn tại.
:::

## Bài tập

::: solution exr:ctq-mm2-matrix
1. Ta liệt kê các phần tử khác $0$. Trong $Q$, hàng $0$ có $-\lambda, \lambda$ tại các trạng thái $0, 1$. Hàng $1$ có $\mu, -(\lambda + \mu), \lambda$ tại $0, 1, 2$. Hàng $k = 2, 3$ có $2\mu, -(\lambda + 2\mu), \lambda$ tại $k - 1, k, k + 1$. Trong ma trận nhảy, hàng $0$ có $1$ tại trạng thái $1$. Hàng $1$ có $\frac{\mu}{\lambda + \mu}$ tại $0$ và $\frac{\lambda}{\lambda + \mu}$ tại $2$. Hàng $k = 2, 3$ có $\frac{2\mu}{\lambda + 2\mu}$ tại $k - 1$ và $\frac{\lambda}{\lambda + 2\mu}$ tại $k + 1$.
2. Theo @eq:ctq-mmc-law với $a = 2\rho$, ta có $\pi(k) = 2 \pi(0) \rho^k$ với $k \ge 1$. Tổng bằng $\pi(0) \big(1 + \frac{2\rho}{1 - \rho}\big) = \pi(0) \frac{1 + \rho}{1 - \rho}$, nên $\pi(0) = \frac{1 - \rho}{1 + \rho}$.
:::

::: solution exr:ctq-mean-holding
1. Ta có $q(k) = \frac23 + \frac13 \min(k, 3)$ mỗi phút. Vậy các thời gian lưu trung bình là $1.5$, $1$ và $0.75$ phút ở các trạng thái $0$, $1$ và $2$, và $0.6$ phút ở mỗi trạng thái $k \ge 3$.
2. Theo tính không nhớ, bốn phút vừa qua không có ảnh hưởng gì. Thời gian trung bình là $0.75$ phút, và xích đi lên với xác suất $\frac{2/3}{4/3} = \frac12$.
3. Mỗi lần đến là một bước nhảy lên, với cường độ $40$ một giờ. Về dài hạn, các bước nhảy xuống xảy ra thường xuyên như vậy, nên có $80$ bước nhảy mỗi giờ. Tổng $\sum_k \pi(k) q(k) = \frac43$ mỗi phút cũng cho kết quả này.
:::

::: solution exr:ctq-yule-geometric
Viết $z = e^{-t}$ và $p_t(n) = z (1 - z)^{n-1}$, nên $\frac{dz}{dt} = -z$ và $\frac{d}{dt} p_t(n) = z (1 - z)^{n-2} (nz - 1)$. Phương trình tiến đòi hỏi $-n p_t(n) + (n - 1) p_t(n - 1) = z (1 - z)^{n-2} \big( -n(1 - z) + n - 1 \big)$, và đại lượng này bằng đúng như vậy. Tại $t = 0$, ta có $p_0(n) = \mathbf{1}\{n = 1\}$. Các $p_t(n)$ không âm và có tổng bằng $1$, và quá trình Yule không bùng nổ. Lập luận của @prop:ctq-uniqueness cho hàng $1$ của phương trình tiến cho thấy $p_t(n)$ chính là xác suất cần tìm. Một phân phối hình học với tham số $z$ có trung bình $1/z$, nên $\mathbb{E}[N_t] = e^t$.
:::

::: solution exr:ctq-nonexplosion
1. Ta có $\zeta = \sum_n E_n / q(Y_{n-1}) \ge \frac1M \sum_n E_n$. Các $E_n$ là i.i.d. với trung bình $1$, nên $\frac1n \sum_{k \le n} E_k \to 1$ và tổng bằng vô cùng hầu chắc chắn.
2. Gọi $n_1 < n_2 < \cdots$ là các chỉ số với $Y_{n-1} = x$, và có vô hạn chỉ số như vậy. Chúng chỉ phụ thuộc vào xích nhảy, nên $E_{n_1}, E_{n_2}, \ldots$ lại là i.i.d. với phân phối $\operatorname{Exp}(1)$. Vậy $\zeta \ge \frac{1}{q(x)} \sum_i E_{n_i} = \infty$. Nếu $q(x) = 0$, thì $\zeta = \infty$ ngay lập tức.
3. Theo tiêu chuẩn tích phân, $\sum_n \frac{1}{n (\ln(n + 1))^\beta}$ hữu hạn khi và chỉ khi $\beta > 1$. Vậy xích bùng nổ khi và chỉ khi $\beta > 1$.
:::

::: solution exr:ctq-uniformization
1. Ta có $Q = \begin{pmatrix} -2 & 2 \\ 1 & -1 \end{pmatrix}$ và $K = \begin{pmatrix} \frac13 & \frac23 \\ \frac13 & \frac23 \end{pmatrix}$. Cả hai hàng đều là $\pi = (\frac13, \frac23)$, nên $K^n = K$ với $n \ge 1$. Vậy $P_t = e^{-3t} I + (1 - e^{-3t}) K$.
2. Đặt $d_t = P_t(1, 1) - P_t(2, 1)$. Phương trình lùi cho $\frac{d}{dt} P_t(1, 1) = -2 d_t$ và $\frac{d}{dt} P_t(2, 1) = d_t$, nên $d_t = e^{-3t}$. Khi đó $P_t(1, 1) = 1 - 2 \int_0^t e^{-3s} \, ds = \frac13 + \frac23 e^{-3t}$, như ở phần 1.
:::

::: solution exr:ctq-mmc-loss
1. Đây là một xích sinh tử trên $\{0, \ldots, c\}$ với $\lambda_k = \lambda$ khi $k < c$ và $\mu_k = k \mu$. Trên một tập hữu hạn không có sự bùng nổ, và $\pi(k) = \frac{a^k / k!}{G_c}$ với $G_c = \sum_{j \le c} a^j / j!$, theo P3, @prop:mkv-birth-death-stationary. Không cần điều kiện nào cho $a$.
2. Mọi cuộc gọi tạo thành một quá trình Poisson, nên về dài hạn chúng đến với cường độ $\lambda$. Theo @thm:ctq-ergodic, các cuộc gọi được nhận đến với cường độ $\sum_{k < c} \pi(k) \lambda = (1 - \pi(c)) \lambda$. Vậy tỉ lệ bị mất tiến tới $\pi(c) = b_c = B_c$, theo phần 3 trong chứng minh của @prop:ctq-erlang-c.
3. Ta có $B_3 = \frac{4}{19} \approx 0.211$, so với $C(3, 2) = \frac49$. Những người gọi bỏ đi không tạo thành hàng chờ.
:::

::: solution exr:ctq-erlang-c
1. Ta có $B_1 = \frac{\rho}{1 + \rho}$, nên $C(1, \rho) = \frac{\rho/(1 + \rho)}{1 - \rho/(1 + \rho)} = \rho$. Với hai người phục vụ và $a = 2\rho$, @exr:ctq-mm2-matrix cho $\pi(0) = \frac{1 - \rho}{1 + \rho}$, nên $C(2, 2\rho) = \frac{(2\rho)^2}{2(1 - \rho)} \cdot \frac{1 - \rho}{1 + \rho} = \frac{2\rho^2}{1 + \rho}$.
2. Với các hàng chờ riêng, người gọi phải chờ với xác suất $\rho$, và $\frac{2\rho}{1 + \rho} < 1$. Thời gian chờ trung bình là $\frac{\rho}{\mu - \lambda}$ với các hàng chờ riêng, và $\frac{2\rho^2/(1 + \rho)}{2\mu - 2\lambda}$ với một hàng chờ chung. Tỉ số là $\frac{\rho}{1 + \rho} < \frac12$.
:::

::: solution exr:ctq-series
Gọi $X^1$ và $X^2$ là số khách ở hai trạm, và gọi $D$ là quá trình đếm các lần rời đi khỏi trạm thứ nhất. Theo @thm:ctq-burke, $D$ là một quá trình Poisson cường độ $\lambda$, và $(D_s)_{s \le t}$ độc lập với $X^1_t$. Số $X^2_t$ là một hàm của $X^2_0$, các lần phục vụ tại trạm $2$ và $(D_s)_{s \le t}$. Hai đại lượng đầu độc lập với toàn bộ hàng đợi thứ nhất, nên $X^2_t$ độc lập với $X^1_t$. Hàng đợi thứ hai có các lần đến Poisson độc lập với trạng thái xuất phát và các lần phục vụ của nó, nên nó là một hàng đợi M/M/$c_2$ dừng.

Hai quá trình không độc lập với nhau. Mỗi lần rời đi khỏi trạm $1$ là một lần đến trạm $2$ tại cùng thời điểm đó.
:::

::: solution exr:ctq-explosion-drift
1. Nếu $q(x) > 0$, thì @eq:ctq-drift-condition chia cho $q(x)$ cho $\sum_y \Pi(x, y) V(y) \le \big(1 + \frac{c}{q(x)}\big) V(x) = \frac{q(x) + c}{q(x)} V(x)$. Vậy kỳ vọng có điều kiện của $V(Y_{n+1}) \frac{q(Y_n)}{q(Y_n) + c}$ khi biết quá khứ không vượt quá $V(Y_n)$. Nếu $q(Y_n) = 0$, thừa số bằng $0$, và $M_{n+1}$ cũng vậy. Nhân với tích cho đến $n - 1$, là đại lượng đã biết tại thời điểm $n$.
2. Theo $1 + u \le e^u$, ta có $\prod_k \big(1 + \frac{c}{q(Y_k)}\big)^{-1} \ge e^{-cR} > 0$. Martingale trên $M_n \ge 0$ hội tụ hầu chắc chắn tới một giới hạn hữu hạn (P3, @prop:mconv-supermartingale), nên nó bị chặn dọc theo hầu hết mọi quỹ đạo. Vậy $V(Y_n) \le e^{cR} M_n$ cũng bị chặn.
3. Trên $\{R < \infty\}$, hầu hết mọi quỹ đạo của xích nhảy nằm trong một tập $\{V \le K\}$, là tập hữu hạn. Ở đó $q$ bị chặn, nên $R = \infty$. Mâu thuẫn này cho thấy $R = \infty$ hầu chắc chắn. Theo @thm:ctq-explosion, xích không bùng nổ.
4. Lấy $V(k) = k + 1$. Khi đó $\sum_y q(k, y) V(y) = \lambda_k - \mu_k \le c V(k)$, trong đó $\mu_0 = 0$.
:::

::: solution exr:ctq-explosion-law
1. Thời điểm $\zeta$ là tổng của các biến độc lập $S_n \sim \operatorname{Exp}(n^2)$ với các trung bình $n^{-2}$ và các phương sai $n^{-4}$. Vậy $\mathbb{E}[\zeta] = \pi^2/6$ và $\operatorname{Var}(\zeta) = \pi^4/90 \approx 1.082$.
2. Trung bình của $e^{-s S_n}$ là $\frac{n^2}{n^2 + s}$, và tích suy ra từ tính độc lập và định lý hội tụ bị trội. Với $s = 1/t$, ta có $\mathbb{P}(\zeta \le t) \le e \, \mathbb{E}[e^{-\zeta/t}] \le e \prod_{n \le m} \frac{n^2 t}{n^2 t + 1} \le e \, (m!)^2 \, t^m$ với mọi $m$.
:::

::: solution exr:ctq-yule-limit
1. Cho $n$ quá trình Yule độc lập chạy từ $1$. Khi tổng của chúng bằng $k$, đồng hồ đầu tiên trong $k$ đồng hồ độc lập có phân phối $\operatorname{Exp}(1)$ reo sau một khoảng thời gian có phân phối $\operatorname{Exp}(k)$. Khi đó tổng tăng thêm $1$. Vậy đó là xích sinh thuần túy xuất phát từ $n$. Theo @exr:ctq-yule-geometric, trung bình của nó tại thời điểm $h$ là $n e^h$. Theo tính Markov, $\mathbb{E}[N_{(k+1)h} \mid \mathcal{F}_{kh}] = e^h N_{kh}$, nên $(M_k)$ là một martingale.
2. Martingale $M_k \ge 0$ hội tụ hầu chắc chắn (P3, @thm:mconv-doob). Với $h = 1/m$, các thời điểm $kh$ chứa các số nguyên, nên giới hạn là giới hạn $W$ dọc theo các số nguyên. Với $kh \le t \le (k + 1)h$, vì $N$ đơn điệu, ta có $e^{-h} M_k \le e^{-t} N_t \le e^h M_{k+1}$. Vậy giới hạn dưới và giới hạn trên của $e^{-t} N_t$ nằm trong $[e^{-h} W, e^h W]$. Điều này đúng với mọi $h = 1/m$, nên $e^{-t} N_t \to W$.
3. Với $w \ge 0$, $\mathbb{P}(N_t > w e^t) = (1 - e^{-t})^{n}$ với $n = \lfloor w e^t \rfloor$. Đại lượng này tiến tới $e^{-w}$. Vậy $e^{-t} N_t$ hội tụ theo phân phối tới $\operatorname{Exp}(1)$, và $W$ có phân phối này.
:::

::: solution exr:ctq-backward-many
1. Theo @eq:ctq-row-sum, $g_t(x) = 1 - \sum_y P_t(x, y)$, và $g_0 = 0$ vì $\zeta > 0$. Bước nhảy đầu tiên cho @eq:ctq-first-jump với $g_t(x)$ và $g_{t-s}(z)$ thay cho $P_t(x, y)$ và $P_{t-s}(z, y)$, và không có số hạng đầu tiên. Theo @lem:ctq-markov, $1 - g_{t+h}(x) = \sum_z P_h(x, z) (1 - g_t(z))$. Như trong chứng minh của @eq:ctq-continuity, $|g_{t+h}(x) - g_t(x)| \le 1 - e^{-q(x) h}$, nên $g$ liên tục theo $t$. Bây giờ Bước 2 trong chứng minh của @thm:ctq-backward áp dụng được nguyên văn.
2. Phương trình là tuyến tính, và nó chỉ tác động lên $x$. Vậy $g_t(x) \nu(y)$ thỏa mãn nó với giá trị ban đầu $0$, và $u$ thỏa mãn nó với giá trị ban đầu $I$. Các tổng hàng bằng $1 - g_t(x) + g_t(x) = 1$.
3. Nếu $Q$ không bùng nổ, @prop:ctq-uniqueness cho một nghiệm duy nhất. Nếu $Q$ bùng nổ, thì $g_t(x) > 0$ với một $x$ và một $t$ nào đó, nên $P$ và $u$ là hai nghiệm khác nhau.
:::

::: solution exr:ctq-invariant
Cho $\nu$ là độ đo bất biến của xích nhảy. Theo định lý và chứng minh của nó, một xích $X$ hồi quy là hồi quy dương khi và chỉ khi $\sum_k \nu(k)/q(k) < \infty$. Trong mọi phần, xích nhảy hồi quy, nên $X$ hồi quy và không bùng nổ. Điều này trả lời phần 3.

1. Phương trình cân bằng $\nu(0) = \frac23 \nu(1)$ và $\frac13 \nu(k) = \frac23 \nu(k + 1)$ cho $\nu(k) = 3 \cdot 2^{-k}$ với $k \ge 1$, với $\nu(0) = 1$. Với $q(k) = 2^{-k}$, tổng của các $\nu(k)/q(k)$ bằng vô cùng, nên $X$ hồi quy không.
2. Bây giờ $\nu(0) = 1$ và $\nu(k) = 2$ với $k \ge 1$. Tổng bằng $1 + \sum_{k \ge 1} \frac{2}{(k + 1)^2} = 1 + 2 \big(\frac{\pi^2}{6} - 1\big) = \frac{\pi^2}{3} - 1$, nên $X$ hồi quy dương. Vì $\nu(0) = 1$, ta có $\nu = \mu_0$, và theo @eq:ctq-occupation, tổng này là $m_0 = \frac{\pi^2}{3} - 1 \approx 2.290$.
:::

::: solution exr:ctq-burke
1. Một lần rời đi trong $(0, h]$ cần một lần đến và sau đó là sự kết thúc của một lần phục vụ. Vậy hai biến độc lập với các phân phối $\operatorname{Exp}(\lambda)$ và $\operatorname{Exp}(\mu)$ có tổng không vượt quá $h$, và cả hai đều không vượt quá $h$. Xác suất này không vượt quá $\lambda h \cdot \mu h$. Với một quá trình Poisson cường độ $\lambda$, xác suất đó là $1 - e^{-\lambda h}$, gần với $\lambda h$ và lớn hơn khi $h$ nhỏ. Hàng đợi không xuất phát với phân phối dừng của nó.
2. Theo phần 1, vế trái không vượt quá $\lambda \mu h^2$. Theo @thm:ctq-burke, vế phải là $1 - e^{-\lambda h}$, và nó lớn hơn khi $h$ nhỏ.
:::

::: solution exr:ctq-feller
1. Sau $\zeta_1$, các khoảng cách $\zeta_{k+1} - \zeta_k$ là i.i.d. với phân phối của thời điểm bùng nổ khi xuất phát từ $1$. Trung bình của chúng là $\pi^2/6 > 0$, nên $\zeta_k \to \infty$ theo luật mạnh số lớn (P3, @prop:slaw-iid-truncation). Vậy $\tilde X_t$ là một trạng thái với mọi $t$.
2. Việc khởi động lại dùng các đồng hồ mới, và các đồng hồ không có trí nhớ, nên $\tilde X$ là một quá trình Markov và $\tilde P_{s+t} = \tilde P_s \tilde P_t$. Sau bước nhảy đầu tiên, $\tilde X$ bắt đầu lại từ trạng thái mới. Vậy $\tilde P$ thỏa mãn @eq:ctq-first-jump, và nó liên tục theo $t$ như trong @eq:ctq-continuity. Khi đó Bước 2 trong chứng minh của @thm:ctq-backward cho phương trình lùi. Các tổng hàng của $\tilde P_t$ bằng $1$, còn các tổng hàng của $P_t$ là $\mathbb{P}_x(\zeta > t) < 1$ với $t > 0$.
3. Không có trạng thái nào có tốc độ dương đi vào $1$. Vậy phương trình tiến cho phần tử $(1, 1)$ sẽ là $\frac{d}{dt} \tilde P_t(1, 1) = -\tilde P_t(1, 1)$, với nghiệm $e^{-t} = P_t(1, 1)$. Nhưng $\tilde P_t(1, 1)$ lớn hơn, vì xích có thể bùng nổ trước $t$ và lại ở tại $1$ vào thời điểm $t$. Phương trình bỏ sót dòng chảy quay về từ vô cùng.
:::

::: solution exr:ctq-jackson
1. Phương trình @eq:ctq-kelly nói rằng $\hat q$ là ma trận Q đảo thời gian của @def:ctq-reversal. Nó có dạng @eq:ctq-jackson-rates với $\hat \alpha$ và $\hat r$. Vì $\lambda_i > 0$, có một đường đi $j_1, \ldots, j_m = i$ với $\alpha_{j_1} > 0$ và các xác suất định tuyến dương. Trong mạng đảo thời gian, một khách hàng có thể đi theo đường này từ $i$ ngược về $j_1$ và rời khỏi mạng tại đó, vì $\hat r_{j_1 0} = \alpha_{j_1}/\lambda_{j_1} > 0$. Vậy mạng này là mạng mở.
2. Ở mỗi trạng thái, các lần đến từ bên ngoài vào trạm $i$ của mạng đảo thời gian có cường độ $\hat \alpha_i = \lambda_i r_{i0}$. Như trong @lem:ctq-arrivals, việc dùng một đồng hồ cho mỗi $i$ cho thấy các lần đến này tạo thành các quá trình Poisson độc lập, và chúng độc lập với $\hat X_0$. Một khách hàng rời khỏi mạng ban đầu từ $i$ tại thời điểm $s$ là một lần đến từ bên ngoài vào $i$ tại thời điểm $T - s$ trong mạng đảo thời gian. Bây giờ lập luận như với @thm:ctq-burke.
3. Nghiệm của các phương trình lưu lượng là $\gamma (40, 10, 8)$. Cường độ tải của một nhân viên là $\frac23 \gamma$, $\frac23 \gamma$ và $\frac12 \gamma$, nên điều kiện là $0 < \gamma < \frac32$. Các trạm $1$ và $2$ đạt tới giới hạn của chúng cùng một lúc.
:::

::: solution exr:ctq-agents
1. Tải đưa đến là $a = 100 \cdot \frac{3}{60} = 5$. Hàm `ErlangC` cho $C(6, 5) \approx 0.5875$, $C(7, 5) \approx 0.3241$ và $C(8, 5) \approx 0.1673$. Vậy tám nhân viên là đủ.
2. Hàm `CallCentre` chạy mỗi tổng đài trong $2 \cdot 10^5$ thời gian phục vụ trung bình, với khoảng một triệu cuộc gọi. Với $c = 8$ và hạt giống $8$, tỉ lệ người gọi phải chờ là $0.1663$, và với $c = 7$ và hạt giống $7$, tỉ lệ này là $0.3241$.
:::

::: solution exr:ctq-lean-semigroup
Hai ma trận $sQ$ và $tQ$ là các bội của cùng một ma trận, nên chúng giao hoán.

```lean
import Mathlib.Analysis.Normed.Algebra.MatrixExponential

example {n : Type*} [Fintype n] [DecidableEq n] (Q : Matrix n n ℝ) (s t : ℝ) :
    NormedSpace.exp ((s + t) • Q) = NormedSpace.exp (s • Q) * NormedSpace.exp (t • Q) := by
  rw [add_smul]
  exact Matrix.exp_add_of_commute _ _ (((Commute.refl Q).smul_left s).smul_right t)
```
:::
