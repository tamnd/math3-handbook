---
title: Lời giải
source: content/P4-stochastic-processes/02-countable-chains/solutions.md
source_hash: "d1d1107b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cmc-opening
1. Trong $530$ ngày mưa có ngày kế tiếp, có $265$ ngày được tiếp nối bởi một ngày mưa, tức một tỉ lệ $\frac12$. Tỉ lệ này lớn hơn nhiều so với tỉ lệ $0.1979$ của các ngày mưa trong tất cả các ngày, nên các ngày không độc lập.
2. Một đợt khô kéo dài hơn $14$ ngày khi $14$ ngày sau ngày đầu tiên của nó đều khô. Điều này có xác suất $(1 - a)^{14} = (1879/2148)^{14} \approx 0.1536$.
3. Tại $0$, $\pi(0)(1 - p) + \pi(1)(1 - p) = 0.6 \big(\frac13 + \frac29\big) = \frac13 = \pi(0)$. Tại $1$, $\pi(0) p + \pi(2)(1 - p) = 0.4 \cdot \frac13 + 0.6 \cdot \frac{4}{27} = \frac{2}{15} + \frac{4}{45} = \frac29 = \pi(1)$.
:::

::: answer chk:cmc-hitting
1. Biến cố $\{\tau_x^+ = n\} = \{X_1 \ne x, \ldots, X_{n-1} \ne x, X_n = x\}$ thuộc $\mathcal{F}_n$. Lần thăm đầu tiên đến $x$ tại một thời điểm $n \ge 1$ bằng $1$ cộng với lần thăm đầu tiên đến $x$ của quỹ đạo $(X_{k+1})_{k \ge 0} = (X_k \circ \theta_1)_k$ tại một thời điểm $n \ge 0$.
2. Xuất phát từ một ngày mưa, $\tau_0 > n$ nghĩa là các ngày từ $0$ đến $n$ đều mưa, nên $\mathbb{P}_1(\tau_0 > n) = (1 - b)^n = 2^{-n}$. Khi đó $\mathbb{E}_1[\tau_0] = \sum_{n \ge 0} 2^{-n} = 2$.
3. Lớp $\{1, 2\}$ là đóng, và nó hồi quy, vì xích luân phiên giữa $1$ và $2$. Lớp $\{0\}$ không đóng, vì $P(0, 1) > 0$. Nó là tạm thời: $\mathbb{P}_0(\tau_0^+ < \infty) = \frac12$.
:::

::: answer chk:cmc-excursions
1. Một chuyến đi từ $0$ có độ dài $1$ khi ngày kế tiếp khô, với xác suất $1 - a$. Nếu không, nó kết thúc sau một đợt mưa, nên độ dài $k \ge 2$ của nó có xác suất $a (1 - b)^{k-2} b$. Kỳ vọng là $1 + a/b = 1 + 2a = 1343/1074$, tức là $1/\pi(0)$.
2. Có. Một đợt khô là một chuỗi các chuyến đi độ dài $1$ từ trạng thái khô, khép lại bằng một chuyến đi dài hơn. Các đợt được ngăn cách bởi các đợt mưa, và theo @prop:cmc-excursions-iid áp dụng tại trạng thái $0$, các độ dài là i.i.d. và có phân phối hình học với kỳ vọng $1/a$.
3. Các chuyến đi chỉ được định nghĩa khi các lần quay lại $\tau_x^{(k)}$ hữu hạn. Với một $x$ tạm thời, một lần quay lại thất bại với xác suất dương, và khi đó quỹ đạo chỉ có hữu hạn chuyến đi.
:::

::: answer chk:cmc-invariant
1. Phương trình $\lambda P = \lambda$ có dạng $a \lambda(0) = b \lambda(1)$. Vậy các độ đo bất biến là $c \, (b, a)$, hay $c \, (1074, 269)$, với $c > 0$.
2. Theo @thm:cmc-invariant-measure và tính hồi quy của bước ngẫu nhiên, mỗi độ đo bất biến là một bội của $\mu_0$, tức độ đo đếm. Khối lượng của nó vô hạn, nên không bội nào là một xác suất.
3. Tại $0$, @eq:cmc-invariant có dạng $\lambda(0) = 0$, vì không trạng thái nào dẫn tới $0$. Tại $k \ge 1$ nó có dạng $\lambda(k) = \lambda(k - 1)$. Vậy $\lambda = 0$, mà đây không phải là một độ đo bất biến.
:::

::: answer chk:cmc-positive
1. Với $p = 0.25$, ta có $\pi(k) = (1 - r) r^k$ với $r = p/(1 - p) = \frac13$, nên $\pi(0) = \frac23$ và $m_0 = 1/\pi(0) = 1.5$. Kết quả này khớp với @eq:cmc-reflected-m0: $(1 - p)/(1 - 2p) = 0.75/0.5$.
2. Ở đây $w_k = p^k / q^k$, và $\sum_k w_k < \infty$ khi và chỉ khi $p < q$.
3. Ta có $\mathbb{P}_0(\tau_0^+ > 200) = u_{100} \le 1/\sqrt{201} \approx 0.0705$.
:::

::: answer chk:cmc-ergodic
1. Lấy $f = \mathbf{1}_{\{3, 4, \ldots\}}$. Giới hạn là $\pi(f) = \sum_{k \ge 3} \frac13 (\frac23)^k = (\frac23)^3 = \frac{8}{27}$.
2. Xích tối giản, và $\pi = (\frac12, \frac12)$. Định lý nói rằng tỉ lệ thời gian ở $0$ tiến tới $\frac12$, điều này hiển nhiên vì quỹ đạo luân phiên. Nhưng $P^n(0, 0)$ bằng $1$ với $n$ chẵn và bằng $0$ với $n$ lẻ, nên nó không hội tụ.
3. Ta có $\pi(f) = \frac13 \sum_k (\frac43)^k = \infty$, nên $f$ không $\pi$-khả tích, và định lý không áp dụng cho $f$. Định lý áp dụng cho $f \wedge M$ với mỗi $M$, nên giới hạn dưới của các trung bình của $f$ ít nhất bằng $\pi(f \wedge M)$, mà đại lượng này tiến tới $\infty$. Các trung bình tiến tới $\infty$.
:::

::: answer chk:cmc-convergence
1. Ta có $P^n(0, 1) - \pi(1) = -\lambda^n \pi(1)$ với $\lambda = 1 - a - b \approx 0.3748$. Bất đẳng thức $\lambda^n \pi(1) < 10^{-3}$ lần đầu đúng tại $n = 6$.
2. Tính không tuần hoàn làm cho xích tích tối giản (@lem:cmc-product-chain). Tính hồi quy dương cho phân phối dừng $\pi$ và phân phối $\pi \otimes \pi$ của xích tích, nên xích tích hồi quy và thời điểm ghép cặp hữu hạn.
3. Ta có $4 \in C_2$ và $0 \in C_0$, nên $P^{3n+1}(0, 4) = 0$ với mỗi $n$. Xuất phát từ $C_0$, xích ở trong $C_2$ tại các thời điểm $3n + 2$, và @eq:cmc-cyclic cho $P^{3n+2}(0, 4) \to 3 \pi(4) = 3 \cdot \frac{8}{42} = \frac47$.
:::

## Bài tập

::: solution exr:cmc-rain-spells-law
1. Từ ngày mưa đầu tiên, theo tính Markov, đợt mưa tiếp tục mỗi ngày với xác suất $1 - b$. Vậy độ dài $L$ có $\mathbb{P}(L = k) = (1 - b)^{k-1} b = 2^{-k}$ với $k \ge 1$, và $\mathbb{E}[L] = 1/b = 2$. Bản ghi cho $1.97$.
2. Độ dài có phân phối hình học với tham số $a$, và kỳ vọng là $1/a = 2148/269 \approx 7.985$. Bản ghi cho $7.17$. Bản ghi chỉ đếm các đợt bắt đầu và kết thúc bên trong một mùa đông, và một đợt dài dễ bị cuối mùa đông cắt ngang hơn. Vậy các đợt trọn vẹn của bản ghi bị lệch về phía các đợt ngắn (@exr:cmc-winters-compute).
3. Ta có $\mathbb{P}(L \ge 44) = (1 - a)^{43} \approx 0.0032$. Trong $241$ đợt, số đợt kỳ vọng vào khoảng $0.76$, nên một đợt $44$ ngày không có gì đáng ngạc nhiên.
:::

::: solution exr:cmc-walk-transient
Một đường đi từ $0$ đến $0$ trong $2n$ bước có $n$ bước lên và $n$ bước xuống, nên $P^{2n}(0, 0) = \binom{2n}{n} p^n q^n$, và $P^{2n+1}(0, 0) = 0$. Vì $\binom{2n}{n} \le \sum_k \binom{2n}{k} = 4^n$, đại lượng này không vượt quá $(4pq)^n$. Ngoài ra $4pq = 1 - (p - q)^2 < 1$, nên $\sum_n P^n(0, 0) \le \sum_n (4pq)^n < \infty$, và $0$ là tạm thời theo P1, @thm:recurrence-criterion. Xích tối giản, nên mỗi trạng thái đều tạm thời. Tổng chính xác là $\sum_n \binom{2n}{n} (pq)^n = (1 - 4pq)^{-1/2} = 1/\lvert p - q \rvert$, theo chuỗi trong chứng minh của @prop:cmc-srw-null. Với $p = 0.6$, bước ngẫu nhiên thăm $0$ trung bình $5$ lần, và nó quay lại với xác suất $1 - \frac15 = 0.8$.
:::

::: solution exr:cmc-two-step
Theo tính Markov tại thời điểm $2n$, ta có $\mathbb{P}(X_{2n+2} = y \mid \mathcal{F}_{2n}) = P^2(X_{2n}, y)$. Điều này vẫn đúng khi lấy điều kiện theo $\sigma$-đại số nhỏ hơn của $Y_0, \ldots, Y_n$, nên $Y$ là một xích Markov với ma trận $P^2$. Từ @eq:cmc-rain-chain,
$$ P^2(0, 1) = (1 - a) a + a (1 - b) = a (2 - a - b) \approx 0.1722 , \qquad P^2(1, 1) = b a + (1 - b)^2 \approx 0.3126 . $$
Từ $\pi P = \pi$ ta được $\pi P^2 = \pi P = \pi$. Xích $Y$ tối giản, vì $P^2(0, 1) > 0$ và $P^2(1, 0) > 0$, nên phân phối dừng của nó là duy nhất.
:::

::: solution exr:cmc-finite-recurrent
1. Cho $X_0 = x$. Quỹ đạo đi vô hạn bước trên tập hữu hạn $S$, nên có một trạng thái $y$ với $\sum_n \mathbf{1}_{\{X_n = y\}} = \infty$ với xác suất dương. Nếu mọi trạng thái đều tạm thời, thì theo P1, @prop:markov-returns-geometric và tính Markov mạnh, mỗi trạng thái chỉ được thăm hữu hạn lần hầu chắc chắn. Vậy có một trạng thái hồi quy.
2. Một lớp đóng $C$ là không gian trạng thái của xích thu hẹp trên $C$, và đây là một xích trên một tập hữu hạn. Theo phần 1, xích này có một trạng thái hồi quy, và theo P1, @prop:markov-recurrence-class, mỗi trạng thái của $C$ đều hồi quy.
3. Theo P1, @thm:stationary-exists-unique, một xích tối giản trên $S$ có một phân phối dừng. Theo @thm:cmc-positive-recurrence, mỗi trạng thái là hồi quy dương.
:::

::: solution exr:cmc-reflected-walk
1. Cho $\xi_1, \xi_2, \ldots$ là các bước $\pm 1$, i.i.d. với $\mathbb{P}(\xi_k = 1) = p$. Đặt $S_n = \xi_1 + \cdots + \xi_n$ và $X_{n+1} = \max(X_n + \xi_{n+1}, 0)$ với $X_0 = 0$. Khi đó $X$ là bước ngẫu nhiên phản xạ. Bằng quy nạp, $X_n \ge S_n$: nếu $X_n \ge S_n$ thì $X_{n+1} \ge X_n + \xi_{n+1} \ge S_{n+1}$. Theo luật mạnh, $S_n / n \to p - q > 0$, nên $X_n \to \infty$ hầu chắc chắn và $0$ chỉ được thăm hữu hạn lần. Bước ngẫu nhiên là tạm thời.
2. Cho $x \ge 1$. Khi đó $g(x \pm 1) = g(x) \pm 1$, và với $x \le -2$ thì $g(x \pm 1) = g(x) \mp 1$. Trong cả hai trường hợp, $g(S_{n+1}) = g(S_n) \pm 1$, mỗi khả năng với xác suất $\frac12$. Tại $x = 0$ và $x = -1$, ta có $g(x) = 0$, và giá trị tiếp theo của $g$ là $0$ hoặc $1$, mỗi giá trị với xác suất $\frac12$. Các xác suất này chỉ phụ thuộc vào $g(S_n)$, và chúng là các xác suất của @eq:cmc-reflected-walk với $p = \frac12$. Vậy $g(S_n)$ là bước ngẫu nhiên phản xạ.
3. Bước ngẫu nhiên $S$ thăm $0$ vô hạn lần (P1, @thm:polya-recurrence), và khi đó $g(S_n) = 0$. Vậy bước ngẫu nhiên phản xạ là hồi quy. Độ đo đếm $\lambda = 1$ thỏa mãn @eq:cmc-invariant: tại $0$ nó có dạng $\frac12 + \frac12 = 1$, và tại $y \ge 1$ nó có dạng $\frac12 + \frac12 = 1$. Theo @thm:cmc-invariant-measure, $\mu_0 = \lambda$, nên $m_0 = \sum_y \mu_0(y) = \infty$, và bước ngẫu nhiên là hồi quy không.
:::

::: solution exr:cmc-ehrenfest
1. Xích tối giản trên $\{0, \ldots, N\}$, nên nó hồi quy dương (@exr:cmc-finite-recurrent), và @eq:cmc-kac cho $m_N = 2^N$ và $m_{N/2} = 2^N / \binom{N}{N/2}$.
2. Với $N = 10$, ta có $m_{10} = 1024$ và $m_5 = 1024/252 \approx 4.06$. Các mô phỏng cho $1023.0$ và $4.06$.
3. Khoảng thời gian $2^{100}$ giây vào cỡ $4 \cdot 10^{22}$ năm. Một xích xuất phát với tất cả các quả bóng trong một bình sẽ quay lại đó, nhưng không phải trong một khoảng thời gian mà ta có thể quan sát được.
:::

::: solution exr:cmc-dry-counter
1. Vì $X_0 = 1$, mỗi thời điểm đều có một ngày mưa gần nhất tại hoặc trước nó. Biến $Z_n$ là một hàm của $X_0, \ldots, X_n$, và $Z_n = 0$ khi và chỉ khi $X_n = 1$. Vậy $Z_{n+1} = 0$ nếu $X_{n+1} = 1$, và $Z_{n+1} = Z_n + 1$ trong trường hợp ngược lại. Với quá khứ đã cho, biến cố $X_{n+1} = 1$ có xác suất $1 - b$ khi $Z_n = 0$ và $a$ khi $Z_n \ge 1$. Điều này cho ma trận đã nêu.
2. Các phương trình $\pi(k) = (1 - a) \pi(k - 1)$ với $k \ge 2$ và $\pi(1) = b \, \pi(0)$ cho $\pi(k) = \pi(0) \, b (1 - a)^{k-1}$ với $k \ge 1$. Khi đó phương trình tại $0$ là $\pi(0) = (1 - b) \pi(0) + a \sum_{k \ge 1} \pi(k) = (1 - b) \pi(0) + b \, \pi(0)$, và nó đúng. Khối lượng là $\pi(0) (1 + b/a) = 1$, nên $\pi(0) = a/(a + b) = 269/1343$, tức xác suất dừng của một ngày mưa.
3. Ta có $\sum_k k \, \pi(k) = \pi(0) \, b \sum_{k \ge 1} k (1 - a)^{k-1} = \pi(0) \, b / a^2 \approx 6.39$ ngày.
:::

::: solution exr:cmc-all-invariant
Phương trình @eq:cmc-invariant có dạng $\lambda(y) = p \lambda(y - 1) + q \lambda(y + 1)$ với mỗi $y \in \mathbb{Z}$. Đây là một hệ thức truy hồi tuyến tính cấp hai, nên các nghiệm của nó lập thành một không gian hai chiều. Các nghiệm của $q t^2 - t + p = 0$ là $1$ và $p/q$, nên các nghiệm của hệ thức là $\alpha + \beta (p/q)^y$. Nếu $\alpha < 0$ và $p < q$, thì $(p/q)^y \to 0$ khi $y \to \infty$ và nghiệm âm với $y$ lớn. Trường hợp $p > q$ cũng vậy, với $y \to -\infty$. Vậy $\alpha \ge 0$, và tương tự $\beta \ge 0$. Với $p = \frac12$, hai nghiệm trùng nhau, các nghiệm của hệ thức là $\alpha + \beta y$, và chỉ các hằng số là không âm, đúng như @thm:cmc-invariant-measure khẳng định cho một xích hồi quy.
:::

::: solution exr:cmc-lazy
1. Chu kỳ của $x$ là ước của mọi $n$ với $P^n(x, x) > 0$, và $n = 1$ là một trong số đó. Theo P1, @prop:markov-period-class, mọi trạng thái đều có chu kỳ $1$.
2. Ta có $Q(x, y) \ge \frac12 P(x, y)$ với $x \ne y$, nên mỗi đường đi của $P$ là một đường đi của $Q$, và $Q$ tối giản. Vì $Q(x, x) \ge \frac12$, nên theo phần 1, $Q$ không tuần hoàn. Cuối cùng $\pi Q = \frac12 \pi + \frac12 \pi P$, và đại lượng này bằng $\pi$ khi và chỉ khi $\pi P = \pi$.
3. Xích $Q$ tối giản và không tuần hoàn với phân phối dừng $\pi$, nên theo @thm:cmc-positive-recurrence nó hồi quy dương, và @thm:cmc-convergence cho $Q^n(x, y) \to \pi(y)$.
:::

::: solution exr:cmc-descent
1. Quy tắc @eq:cmc-reflected-walk chỉ khác bước ngẫu nhiên trên $\mathbb{Z}$ tại $0$. Trước $\tau_0$ bước ngẫu nhiên không ở tại $0$, nên hai bước ngẫu nhiên với cùng các bước trùng nhau cho đến thời điểm $\tau_0$.
2. Đặt $S_n = k + \xi_1 + \cdots + \xi_n$ với bước trung bình $p - q < 0$, và đặt $T = \min\{n : S_n = 0\}$. Đẳng thức Wald tại thời điểm bị chặn $T \wedge n$ cho $\mathbb{E}[S_{T \wedge n}] = k + (p - q) \, \mathbb{E}[T \wedge n]$. Vì $S_{T \wedge n} \ge 0$, ta có $\mathbb{E}[T \wedge n] \le k/(q - p)$, và $\mathbb{E}[T] < \infty$ theo hội tụ đơn điệu. Giờ đẳng thức Wald tại $T$ cho $0 = k + (p - q) \mathbb{E}[T]$, nên $\mathbb{E}_k[\tau_0] = k/(q - p) = k/(1 - 2p)$.
3. Từ $0$, bước ngẫu nhiên đứng yên với xác suất $1 - p$, và đi tới $1$ với xác suất $p$. Vậy $m_0 = (1 - p) \cdot 1 + p \, (1 + \mathbb{E}_1[\tau_0])$, tức là @eq:cmc-reflected-m0. Với $p = 0.4$ và $k = 40$, ta có $40/(1 - 0.8) = 200$.
:::

::: solution exr:cmc-pairs
1. Xích $Y$ đi từ $(x, y)$ đến $(y, z)$ với xác suất $P(y, z)$, và xác suất này chỉ phụ thuộc vào $Y_k$. Để đi từ $(x, y)$ đến $(u, v)$ trong $S_2$, ta lấy một đường đi của $P$ từ $y$ đến $u$, rồi bước từ $u$ đến $v$. Vậy $Y$ tối giản. Ngoài ra $\sum_x \pi(x) P(x, y) P(y, z) = \pi(y) P(y, z)$, nên $\pi_2$ là dừng.
2. Theo @thm:cmc-positive-recurrence, xích $Y$ hồi quy dương. Áp dụng @thm:cmc-ergodic cho $Y$ và hàm bị chặn $g$, ta được giới hạn $\pi_2(g)$, từ mọi phân phối ban đầu của $Y_0 = (X_0, X_1)$.
3. Lấy $g = \mathbf{1}_{\{(x, y)\}}$ và $g = \mathbf{1}_{\{x\} \times S}$. Khi đó $N_n(x, y)/n \to \pi(x) P(x, y)$ và $N_n(x)/n \to \pi(x) > 0$, và tỉ số tiến tới $P(x, y)$. Ước lượng $a = 269/2148$ chính là $N(0, 1)/N(0)$ của bản ghi. Nếu các ngày là một quỹ đạo dài của xích, ước lượng này sẽ tiến tới giá trị thật $P(0, 1)$ khi bản ghi dài ra.
4. Ta có $\pi_2(0, 0) = \pi(0) (1 - a) = \frac{1074}{1343} \cdot \frac{1879}{2148} \approx 0.6996$, và bản ghi cho $1879/2678 \approx 0.7016$. Hai số gần nhau do cách xây dựng: $a$ và $b$ được khớp với chính các cặp này, nên phép so sánh không kiểm định mô hình. Một phép kiểm định cần một đại lượng mà phép khớp không cố định, chẳng hạn như độ dài các đợt trong @exr:cmc-winters-compute.
:::

::: solution exr:cmc-birth-death-recurrence
1. Ta có $\varphi(k + 1) - \varphi(k) = \rho_k$ và $p_k \rho_k = q_k \rho_{k-1}$. Vậy $P\varphi(k) - \varphi(k) = p_k \rho_k - q_k \rho_{k-1} = 0$.
2. Đặt $T = \tau_0 \wedge \tau_n$. Xích rời khỏi tập hữu hạn $\{1, \ldots, n - 1\}$ hầu chắc chắn, vì mỗi trạng thái của tập này dẫn ra ngoài nó với xác suất dương, nên $T < \infty$. Theo phần 1, $M_m = \varphi(X_{m \wedge T})$ là một martingale bị chặn theo $\mathbb{P}_k$, nên $\mathbb{E}_k[M_m] = \varphi(k)$. Cho $m \to \infty$, ta được $\varphi(k) = \varphi(n) \, \mathbb{P}_k(\tau_n < \tau_0)$, vì $\varphi(0) = 0$.
3. Mỗi bước, xích di chuyển nhiều nhất $1$, nên $\tau_n \ge n - 1$ theo $\mathbb{P}_1$, và $\mathbb{P}_1(\tau_0 < \infty) = \lim_n \mathbb{P}_1(\tau_0 < \tau_n) = 1 - \lim_n 1/\varphi(n)$. Đại lượng này bằng $1$ khi và chỉ khi $\varphi(n) = \sum_{j < n} \rho_j \to \infty$. Cuối cùng $\mathbb{P}_0(\tau_0^+ < \infty) = 1 - p_0 + p_0 \, \mathbb{P}_1(\tau_0 < \infty)$, và đại lượng này bằng $1$ dưới cùng điều kiện đó.
4. Với bước ngẫu nhiên phản xạ, $\rho_j = (q/p)^j$, và $\sum_j \rho_j = \infty$ khi và chỉ khi $p \le \frac12$. Điều này khớp với @sec:cmc-positive và @exr:cmc-reflected-walk.
:::

::: solution exr:cmc-product-walks
1. Cặp đi từ $(x, y)$ đến $(x \pm 1, y \pm 1)$, và do tính độc lập, bốn cách chọn dấu đều có xác suất $\frac14$. Điều này chỉ phụ thuộc vào cặp hiện tại. Hai bước ngẫu nhiên ở tại $0$ tại thời điểm $2n$ một cách độc lập, nên xác suất là $u_n^2$.
2. Theo @eq:cmc-srw-tail, $u_n^2 \ge \frac{1}{4n}$, và $\sum_n \frac{1}{4n} = \infty$. Theo P1, @thm:recurrence-criterion, trạng thái $(0, 0)$ là hồi quy.
3. Giờ xác suất quay lại tại thời điểm $2n$ là $u_n^3 \le (2n + 1)^{-3/2}$, và tổng hữu hạn. Vậy trạng thái $(0, 0, 0)$ là tạm thời, và lớp của nó cũng vậy.
4. Mỗi bước thay đổi $x + y$ một lượng $-2$, $0$ hoặc $2$, nên $x + y$ luôn chẵn. Các bước $(1, 1)$ và $(1, -1)$ cùng các bước ngược dấu của chúng đến được mọi điểm có $x + y$ chẵn. Lớp của $(0, 0)$ là $\{(x, y) : x + y \text{ chẵn}\}$, và lớp của $(1, 0)$ là phần còn lại.
5. Cho $C$ là lớp của $(0, 0)$. Xích cặp trên $C$ tối giản theo phần 4, và hồi quy theo phần 2, vì $\sum_n u_n^2 = \infty$. Mỗi điểm của $C$ có bốn điểm lân cận $(x \pm 1, y \pm 1)$ trong $C$, và mỗi điểm lân cận bước tới nó với xác suất $\frac14$. Vậy độ đo đếm trên $C$ là bất biến. Theo @thm:cmc-invariant-measure, mỗi độ đo bất biến là một bội của nó, nên không độ đo nào có khối lượng toàn phần $1$. Xích không có phân phối dừng, và theo @thm:cmc-positive-recurrence nó là hồi quy không. Hai bản sao độc lập của nó xuất phát từ $(0, 0)$ là bốn bước ngẫu nhiên đơn giản độc lập. Xích tích của chúng ở tại điểm xuất phát tại thời điểm $2n$ với xác suất $u_n^4 \le (2n + 1)^{-2}$, và $\sum_n (2n + 1)^{-2} < \infty$. Theo P1, @thm:recurrence-criterion, điểm xuất phát là tạm thời, và lớp của xích tích chứa nó cũng vậy.
:::

::: solution exr:cmc-ratio-limit
1. Cho $W_j(y)$ là số lần thăm $y$ trong chuyến đi $E_j$. Theo @prop:cmc-excursions-iid, các $W_j(y)$ là i.i.d. với kỳ vọng $\mu_x(y) < \infty$, nên theo luật mạnh, $\frac1k \sum_{j \le k} W_j(y) \to \mu_x(y)$. Với $\tau_x^{(k-1)} < n \le \tau_x^{(k)}$, ta có $V_x(n) = k$ và
$$ \sum_{j < k} W_j(y) \le V_y(n) \le \sum_{j \le k} W_j(y) . $$
Chia cho $k$ và cho $n \to \infty$, để $k \to \infty$.
2. Theo phần viết sau @prop:cmc-transient-invariant, $\mu_0(y) = 1$ với mỗi $y$. Bước ngẫu nhiên là hồi quy không, nên $V_y(n)/n \to 0$ theo @prop:cmc-null-fraction.
3. Cho $M > 0$. Vì $\sum_y \mu_x(y) = m_x = \infty$, có một tập hữu hạn $F$ với $\sum_{y \in F} \mu_x(y) > M$. Vì $n \ge \sum_{y \in F} V_y(n)$, ta có
$$ \frac{V_x(n)}{n} \le \frac{V_x(n)}{\sum_{y \in F} V_y(n)} \to \frac{1}{\sum_{y \in F} \mu_x(y)} < \frac1M . $$
Vậy giới hạn trên của $V_x(n)/n$ bằng $0$.
:::

::: solution exr:cmc-doeblin1938
Một dạng của lập luận ghép cặp trên một tập hữu hạn như sau. Ta chạy độc lập hai bản sao của xích, $X$ từ $x$ và $Y$ từ $\pi$, cho đến thời điểm $T$ mà lần đầu chúng ở cùng một trạng thái. Từ đó trở đi, ta cho chúng di chuyển cùng nhau. Bản sao thứ hai vẫn có phân phối $\mathbb{P}_\pi$, nên nó có phân phối $\pi$ tại mỗi thời điểm, và hai bản sao trùng nhau sau $T$. Như trong chứng minh của @thm:cmc-convergence, ta có $d_{TV}(P^n(x, \cdot), \pi) \le \mathbb{P}(T > n)$. Gọi $\delta$ là phần tử nhỏ nhất của $P^m$, và nó dương vì tập là hữu hạn. Cố định một trạng thái $z$. Từ mỗi cặp trạng thái $(u, v)$, hai bản sao độc lập cùng ở tại $z$ tại thời điểm $m$ với xác suất ít nhất $\delta^2 = \varepsilon$. Do đó chúng gặp nhau trong vòng $m$ bước với xác suất ít nhất bằng chừng ấy. Theo tính Markov của cặp tại các thời điểm $m, 2m, \ldots$, xác suất để chúng không gặp nhau trong $km$ bước không vượt quá $(1 - \varepsilon)^k$. Vậy $\mathbb{P}(T > n) \le (1 - \varepsilon)^{\lfloor n/m \rfloor}$, và sự hội tụ có tốc độ hình học. Phần tử nhỏ nhất $\delta$ dương vì tập là hữu hạn, và đây là bước cần không gian trạng thái hữu hạn. Chứng minh của @thm:cmc-convergence thay bước này bằng tính hồi quy của xích tích, điều này cho một thời điểm gặp nhau hữu hạn nhưng không cho tốc độ.
:::

::: solution exr:cmc-kac1947
1. Đặt $b_0 = 1$. Theo tính dừng, $b_n = \mathbb{P}(X_1 \notin A, \ldots, X_n \notin A)$, và
$$ \mathbb{P}(X_0 \in A, \, X_1 \notin A, \ldots, X_n \notin A) = b_n - b_{n+1} \quad (n \ge 0) . $$
Vế trái là $\mathbb{P}(X_0 \in A, \, r > n)$. Lấy tổng theo $n \ge 0$, ta được $\mathbb{E}[r; X_0 \in A] = \sum_{n \ge 0} \mathbb{P}(X_0 \in A, \, r > n) = 1 - \lim_n b_n$. Giới hạn của $b_n$ là xác suất để không $X_n$ nào thuộc $A$, và theo giả thiết xác suất này bằng $0$. Vậy $\mathbb{E}[r; X_0 \in A] = 1$, và ta chia cho $\mathbb{P}(X_0 \in A)$. Chứng minh dùng tính dừng, không dùng tính Markov.
2. Đặt $X_n = \xi$ với mọi $n$, với $\mathbb{P}(\xi = 0) = \mathbb{P}(\xi = 1) = \frac12$. Dãy này dừng, và $\mathbb{P}(X_0 \in A) = \frac12$. Với điều kiện $X_0 = 1$, ta có $r = 1$, nên $\mathbb{E}[r \mid X_0 \in A] = 1 \ne 2$. Các quỹ đạo với $\xi = 0$ không bao giờ thăm $A$, và tổng của phần 1 cho $1 - \lim_n b_n = \frac12$.
3. Cho $P$ tối giản và hồi quy dương, và cho nó xuất phát từ $\pi$. Dãy này dừng, và hầu hết mọi quỹ đạo đều thăm $x$ theo @prop:cmc-recurrent-closed. Với điều kiện $X_0 = x$, dãy là xích xuất phát từ $x$, nên $\mathbb{E}[r \mid X_0 = x] = m_x$, và phần 1 cho $m_x = 1/\pi(x)$, tức là @eq:cmc-kac. Với mô hình Ehrenfest có $N$ quả bóng, ta có $\pi(k) = \binom{N}{k} 2^{-N}$, nên thời gian quay lại trung bình về $k$ là $2^N / \binom{N}{k}$. Nó cực lớn khi $k$ xa $N/2$ và $N$ lớn. Với $k = N/2$, nó có cỡ $\sqrt{N}$: với $N = 10$, ta có $2^{10}/\binom{10}{5} \approx 4.06$, và công thức Stirling cho $\sqrt{\pi N / 2} \approx 3.96$.
:::

::: solution exr:cmc-winters-compute
1. Tập $1000$ trung bình của các đợt khô trọn vẹn có trung bình $7.31$ và độ lệch chuẩn $0.41$.
2. Có một tỉ lệ $0.383$ các bộ có trung bình không vượt quá $7.17$. Bản ghi là một lần rút điển hình từ mô hình.
3. Một đợt chỉ được đếm nếu nó bắt đầu và kết thúc bên trong một mùa đông khoảng $90$ ngày. Một đợt độ dài $\ell$ nằm vừa ở khoảng $90 - \ell$ vị trí, nên các đợt dài bị cắt thường xuyên hơn, và các đợt trọn vẹn bị lệch về các độ dài ngắn. Cũng hiệu ứng này làm cho trung bình của các đợt mưa trọn vẹn là $1.98$, hơi nhỏ hơn $1/b = 2$.
:::

::: solution exr:cmc-lean-reversible
Định lý `Kernel.IsReversible.invariant` cho `κ.Invariant π`, nghĩa là `π.bind κ = π`. Tính bất biến của hạch hợp thành suy ra từ `Kernel.Invariant.comp`. Với tích phân, `Measure.bind_apply` viết `(π.bind κ) s` dưới dạng tích phân của `κ x s` theo `π`.

```lean
import Mathlib.Probability.Kernel.Invariance
open MeasureTheory ProbabilityTheory

example {α : Type*} [MeasurableSpace α] (κ : Kernel α α) [IsMarkovKernel κ] (π : Measure α)
    (h : κ.IsReversible π) : (κ ∘ₖ κ).Invariant π := by
  have hi := h.invariant
  exact hi.comp hi

example {α : Type*} [MeasurableSpace α] (κ : Kernel α α) [IsMarkovKernel κ] (π : Measure α)
    (h : κ.IsReversible π) (s : Set α) (hs : MeasurableSet s) : ∫⁻ x, κ x s ∂π = π s := by
  rw [← Measure.bind_apply hs κ.aemeasurable, h.invariant.def]
```
:::
