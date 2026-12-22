---
title: Bài tập
source: content/P4-stochastic-processes/06-chains-queues/exercises.md
source_hash: "23421c7d"
translator: agent
reviewed_by: ""
---

::: exercise exr:ctq-mm2-matrix {level=1}
Hai người phục vụ, mỗi người với tốc độ $\mu$, phục vụ các khách hàng đến với cường độ $\lambda$.

1. Hãy viết bốn hàng đầu tiên của ma trận Q của hàng đợi M/M/2, và bốn hàng đầu tiên của ma trận nhảy của nó.
2. Hãy tìm phân phối dừng khi $\rho = \lambda/(2\mu) < 1$, chỉ theo $\rho$.
:::

::: exercise exr:ctq-mean-holding {level=1}
Với tổng đài hỗ trợ của Mục 6.1, hãy tính thời gian theo phút.

1. Hãy tìm thời gian lưu trung bình ở mỗi trạng thái $k$.
2. Số người gọi đã bằng $2$ trong bốn phút vừa qua. Thời gian trung bình cho đến khi nó thay đổi là bao nhiêu, và với xác suất nào nó tăng lên?
3. Về dài hạn, mỗi giờ xích thực hiện bao nhiêu bước nhảy? Hãy dùng $\pi(0) = \frac19$ và $\pi(1) = \pi(2) = \frac29$.
:::

::: exercise exr:ctq-yule-geometric {level=1}
Cho $N$ là quá trình Yule tốc độ $1$ xuất phát từ $1$. Hãy dùng phương trình tiến để chứng minh rằng $\mathbb{P}(N_t = n) = e^{-t} (1 - e^{-t})^{n-1}$ với $n \ge 1$. Hãy giải thích vì sao việc kiểm tra phương trình là một chứng minh. Hãy tìm $\mathbb{E}[N_t]$.
:::

::: exercise exr:ctq-nonexplosion {level=2}
Hãy chứng minh trực tiếp @prop:ctq-nonexplosion, và thử các giới hạn của nó.

1. Cho $q(y) \le M$ với mọi $y$. Hãy chứng minh $\zeta = \infty$ hầu chắc chắn, chỉ dùng luật mạnh số lớn cho các đồng hồ $E_n = q(Y_{n-1}) S_n$.
2. Cho $x$ hồi quy đối với xích nhảy. Hãy chứng minh $\zeta = \infty$ theo cùng cách.
3. Với những $\beta \ge 0$ nào thì xích sinh thuần túy với các tốc độ $b_n = n (\ln (n + 1))^\beta$ bùng nổ?
:::

::: exercise exr:ctq-uniformization {level=2}
Cho $S = \{1, 2\}$ với $q(1, 2) = 2$ và $q(2, 1) = 1$.

1. Hãy tính $K = I + Q/3$ và các lũy thừa của nó, và tìm $P_t$ từ @eq:ctq-uniformization.
2. Hãy tìm $P_t$ từ phương trình lùi, và so sánh.
:::

::: exercise exr:ctq-mmc-loss {level=2}
Một tổng đài với $c$ nhân viên không có hàng chờ: một người gọi gặp lúc mọi nhân viên đều bận sẽ bỏ đi. Các cuộc gọi đến theo một quá trình Poisson cường độ $\lambda$, và mỗi lần phục vụ có tốc độ $\mu$. Đặt $a = \lambda/\mu$.

1. Hãy tìm phân phối dừng của số nhân viên đang bận, với mỗi $a > 0$.
2. Hãy chứng minh rằng tỉ lệ người gọi bị mất tiến tới số $B_c$ của @prop:ctq-erlang-c.
3. Hãy tính tỉ lệ này với $c = 3$ và $a = 2$. Hãy giải thích vì sao nó nhỏ hơn $C(3, 2)$.
:::

::: exercise exr:ctq-erlang-c {level=2}
Hai nhân viên, mỗi người nhận các cuộc gọi riêng của mình với cường độ $\lambda$ và phục vụ với tốc độ $\mu$, trong đó $\rho = \lambda/\mu < 1$. Họ cân nhắc dùng một hàng chờ chung.

1. Hãy kiểm tra rằng $C(1, \rho) = \rho$, và tìm $C(2, 2\rho)$.
2. Hãy chứng minh rằng với một hàng chờ chung, người gọi phải chờ với xác suất nhỏ hơn. Hãy chứng minh thêm rằng thời gian chờ trung bình nhỏ hơn một nửa thời gian chờ trung bình khi dùng các hàng chờ riêng.
:::

::: exercise exr:ctq-series {level=2}
Khách hàng đến theo một quá trình Poisson cường độ $\lambda$ tại một trạm có $c_1$ người phục vụ với tốc độ $\mu_1$. Sau đó họ đi đến một trạm thứ hai có $c_2$ người phục vụ với tốc độ $\mu_2$. Cho $\lambda < c_i \mu_i$ với $i = 1, 2$. Cho hàng đợi thứ nhất dừng, và cho hàng đợi thứ hai xuất phát với phân phối dừng của nó, độc lập với hàng đợi thứ nhất. Hãy dùng định lý Burke, và không dùng @prop:ctq-jackson, để chứng minh rằng hai số khách hàng tại một thời điểm cố định $t$ độc lập với nhau. Hai quá trình có độc lập với nhau không?
:::

::: exercise exr:ctq-explosion-drift {level=3}
Cho $V \ge 0$ thỏa mãn @eq:ctq-drift-condition với $c > 0$, và cho $\{V \le K\}$ hữu hạn với mỗi $K$.

1. Hãy chứng minh rằng $M_n = V(Y_n) \prod_{k=0}^{n-1} \frac{q(Y_k)}{q(Y_k) + c}$ là một martingale trên không âm đối với xích nhảy xuất phát từ $x$.
2. Cho $R = \sum_k 1/q(Y_k) < \infty$. Hãy chứng minh rằng các tích trong $M_n$ luôn lớn hơn một số dương, và $V(Y_n)$ bị chặn dọc theo hầu hết mọi quỹ đạo như vậy.
3. Hãy kết luận bằng @thm:ctq-explosion.
4. Hãy chứng minh rằng một xích sinh tử với các tốc độ sinh $\lambda_k \le c (k + 1)$ không bùng nổ, bất kể các tốc độ chết là gì.
:::

::: exercise exr:ctq-explosion-law {level=2}
Cho $\zeta$ là thời điểm bùng nổ của xích sinh thuần túy với các tốc độ $n^2$, xuất phát từ $1$.

1. Hãy tìm trung bình và phương sai của $\zeta$.
2. Hãy chứng minh rằng $\mathbb{E}[e^{-s \zeta}] = \prod_{n \ge 1} (1 + s/n^2)^{-1}$ với $s \ge 0$. Từ đó suy ra rằng với $t$ nhỏ, $\mathbb{P}(\zeta \le t)$ nhỏ hơn mọi lũy thừa của $t$.
:::

::: exercise exr:ctq-yule-limit {level=3}
Hãy chứng minh @prop:ctq-yule.

1. Hãy chứng minh rằng xích xuất phát từ $n$ có phân phối của tổng của $n$ quá trình Yule độc lập xuất phát từ $1$. Từ đó suy ra rằng với mỗi $h > 0$, các biến $M_k = e^{-kh} N_{kh}$ tạo thành một martingale.
2. Hãy chứng minh rằng $M_k$ hội tụ hầu chắc chắn, giới hạn không phụ thuộc vào $h$ với $h = 1/m$, và $e^{-t} N_t$ hội tụ khi $t$ chạy qua mọi số thực.
3. Hãy tìm phân phối của giới hạn từ @exr:ctq-yule-geometric.
:::

::: exercise exr:ctq-backward-many {level=3}
Cho $Q$ bùng nổ, và đặt $g_t(x) = \mathbb{P}_x(\zeta \le t)$.

1. Hãy chứng minh rằng $g_0 = 0$ và $\frac{d}{dt} g_t(x) = \sum_y q(x, y) g_t(y)$.
2. Cho $\nu$ là một phân phối bất kỳ trên $S$. Hãy chứng minh rằng $u_t(x, y) = P_t(x, y) + g_t(x) \nu(y)$ là nghiệm của phương trình lùi, với mọi tổng hàng bằng $1$.
3. Từ đó suy ra rằng phương trình lùi có đúng một nghiệm trong các ma trận không âm có tổng hàng không vượt quá $1$ khi và chỉ khi $Q$ không bùng nổ.
:::

::: exercise exr:ctq-invariant {level=3}
Các đồng hồ có thể làm thay đổi loại hồi quy. Hãy dùng các xích sinh tử trên $\{0, 1, 2, \ldots\}$ có xích nhảy đi từ $0$ đến $1$, và từ $k \ge 1$ đi lên với xác suất $p$ và đi xuống với xác suất $1 - p$.

1. Cho $p = \frac13$, để xích nhảy hồi quy dương. Hãy tìm các tốc độ $q(k)$ sao cho $X$ hồi quy không.
2. Cho $p = \frac12$, để xích nhảy hồi quy không. Hãy chứng minh rằng $X$ hồi quy dương với $q(k) = (k + 1)^2$, và tìm $m_0$.
3. Trong phần 2, các tốc độ không bị chặn. Vì sao xích không bùng nổ?
:::

::: exercise exr:ctq-burke {level=3}
1. Một hàng đợi M/M/1 xuất phát từ trạng thái trống. Hãy chứng minh rằng $\mathbb{P}(D_h \ge 1) \le \lambda \mu h^2$. Từ đó suy ra rằng $D$ không phải là một quá trình Poisson cường độ $\lambda$. Giả thiết nào của @thm:ctq-burke không thỏa mãn?
2. Trong hàng đợi M/M/1 dừng với $\rho < 1$, gọi $D'$ là số lần rời đi trong $(t, t + h]$. Hãy chứng minh rằng $\mathbb{P}(D' \ge 1 \mid X_t = 0) < \mathbb{P}(D' \ge 1)$ với $h$ nhỏ.
:::

::: exercise exr:ctq-feller {level=4 source=feller1940}
Xét xích sinh thuần túy trên $\{1, 2, \ldots\}$ với các tốc độ $n^2$. Bây giờ tại thời điểm bùng nổ, ta đưa xích trở lại $1$, và nó bắt đầu lại từ đó với các đồng hồ mới. Ta làm như vậy tại mỗi lần bùng nổ. Gọi $\tilde P_t(x, y)$ là các xác suất chuyển của quá trình mới $\tilde X$.

1. Hãy chứng minh rằng các thời điểm bùng nổ $\zeta_1 < \zeta_2 < \cdots$ của $\tilde X$ tiến tới $\infty$, nên mọi tổng hàng của $\tilde P_t$ đều bằng $1$.
2. Hãy chứng minh rằng $\tilde P$ là nghiệm của phương trình lùi, $\tilde P_{s+t} = \tilde P_s \tilde P_t$, và $\tilde P \ne P$.
3. Hãy chứng minh rằng $\tilde P$ không là nghiệm của phương trình tiến. Hãy xét cột $y = 1$.
:::

::: exercise exr:ctq-jackson {level=4 source=jackson1957}
Cho một mạng Jackson thỏa mãn các giả thiết của @prop:ctq-jackson, và cho nó dừng.

1. Hãy chứng minh rằng xích đảo thời gian là xích của mạng Jackson với các tham số $\hat \alpha_i$, $\hat r_{ij}$, và mạng này là mạng mở.
2. Gọi $D^i_t$ là số khách hàng rời khỏi mạng từ trạm $i$ trong $(0, t]$. Hãy chứng minh rằng $D^1, \ldots, D^N$ là các quá trình Poisson độc lập với các cường độ $\lambda_i r_{i0}$, và các giá trị của chúng cho đến $t$ độc lập với $X_t$.
3. Trong mạng của @ex:ctq-jackson, mọi cường độ từ bên ngoài được nhân với cùng một thừa số $\gamma$. Với những $\gamma$ nào thì @prop:ctq-jackson áp dụng được? Những trạm nào đạt tới giới hạn của chúng đầu tiên?
:::

::: exercise exr:ctq-agents {level=2 compute=true}
Một tổng đài hỗ trợ nhận $100$ cuộc gọi mỗi giờ, và thời gian phục vụ trung bình là $3$ phút. Nhiều nhất $20$ phần trăm người gọi được phép phải chờ.

1. Hãy dùng công thức Erlang để tính số nhân viên nhỏ nhất.
2. Hãy mô phỏng tổng đài với số nhân viên này, và với ít hơn một nhân viên. Hãy so sánh các tỉ lệ người gọi phải chờ với công thức.
:::

::: exercise exr:ctq-lean-semigroup {level=2 lean=true}
Cho $Q$ là một ma trận thực trên một tập chỉ số hữu hạn. Hãy chứng minh trong Lean rằng $e^{(s + t) Q} = e^{sQ} e^{tQ}$ với $s$ và $t$ thực. Hãy dùng `Matrix.exp_add_of_commute`. Chứng minh dùng việc $Q$ là như nhau trong cả hai thừa số ở chỗ nào?
:::
