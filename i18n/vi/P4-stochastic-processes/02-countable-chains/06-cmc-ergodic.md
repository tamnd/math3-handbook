---
title: Định lý ergodic
source: content/P4-stochastic-processes/02-countable-chains/06-cmc-ergodic.md
source_hash: "225a49c5"
translator: agent
reviewed_by: ""
---

P1 đã phát biểu định lý ergodic cho các xích hữu hạn và phác thảo chứng minh của nó (@thm:markov-ergodic). Các chuyến đi cho chứng minh đầy đủ trên một tập đếm được. Mỗi chuyến đi từ một trạng thái cố định góp vào tổng một số hạng độc lập, và luật mạnh làm nốt phần còn lại. Với một phân phối $\pi$ trên $S$ và một hàm $f : S \to \mathbb{R}$ với $\sum_y \pi(y) |f(y)| < \infty$, ta viết $\pi(f) = \sum_y \pi(y) f(y)$.

::: theorem thm:cmc-ergodic (Định lý ergodic cho xích Markov) {lean="none: định lý ergodic cho xích cần lý thuyết hồi quy, mà Mathlib không có"}
Cho $P$ tối giản và hồi quy dương, với phân phối dừng $\pi$. Cho $f : S \to \mathbb{R}$ thỏa mãn $\sum_y \pi(y) |f(y)| < \infty$. Khi đó với mỗi phân phối ban đầu $\mu$,
$$ \frac1n \sum_{k=0}^{n-1} f(X_k) \to \pi(f) \quad \mathbb{P}_\mu\text{-hầu chắc chắn} . $$ {#eq:cmc-ergodic}
:::

::: proof
Trước hết cho $f \ge 0$, và cho $\mu = \delta_x$ với một trạng thái cố định $x$. Đặt
$$ Y_k = \sum_{j = \tau_x^{(k-1)}}^{\tau_x^{(k)} - 1} f(X_j) $$
là tổng của $f$ trên chuyến đi thứ $k$ từ $x$. Nó là một hàm của $E_k$, nên theo @prop:cmc-excursions-iid các $Y_k$ là i.i.d. dưới $\mathbb{P}_x$. Tổng $Y_1$ tính $f(y)$ một lần cho mỗi lần thăm $y$ trong chuyến đi đầu tiên, nên $\mathbb{E}_x[Y_1] = \sum_y \mu_x(y) f(y)$ theo @eq:cmc-excursion-measure. Theo @thm:cmc-invariant-measure và @eq:cmc-kac, $\mu_x = m_x \pi$, nên $\mathbb{E}_x[Y_1] = m_x \pi(f) < \infty$. Theo luật mạnh cho các biến i.i.d. có kỳ vọng hữu hạn (@prop:slaw-iid-truncation), $(Y_1 + \cdots + Y_k)/k \to m_x \pi(f)$ hầu chắc chắn.

Cho $N = V_x(n)$ là số lần thăm $x$ trước thời điểm $n$. Các thời điểm $0, \ldots, n - 1$ chứa $N - 1$ chuyến đi đầu tiên và nằm trong $N$ chuyến đi đầu tiên. Vì $f \ge 0$,
$$ \sum_{k=1}^{N-1} Y_k \le \sum_{j=0}^{n-1} f(X_j) \le \sum_{k=1}^{N} Y_k . $$
Theo @eq:cmc-visit-fraction, $N / n \to 1/m_x$, và nói riêng $N \to \infty$. Viết vế trái chia cho $n$ thành $\frac{N - 1}{n}$ nhân với trung bình của $Y_1, \ldots, Y_{N-1}$. Đại lượng này tiến đến $\frac{1}{m_x} \, m_x \pi(f) = \pi(f)$, và vế phải cũng vậy. Với một $f$ tổng quát, áp dụng điều này cho $f^+$ và $f^-$, hai hàm có kỳ vọng hữu hạn dưới $\pi$, rồi trừ cho nhau.

Bây giờ cho $A$ là biến cố các trung bình của $f$ tiến đến $\pi(f)$, và cho $y \in S$. Dưới $\mathbb{P}_y$, thời điểm chạm $T = \tau_x$ hữu hạn hầu chắc chắn, theo @prop:cmc-recurrent-closed. Với $n > T$,
$$ \frac1n \sum_{k=0}^{n-1} f(X_k) = \frac1n \sum_{k=0}^{T - 1} f(X_k) + \frac{n - T}{n} \cdot \frac{1}{n - T} \sum_{j=0}^{n - T - 1} f(X_{T + j}) . $$
Số hạng thứ nhất là một tổng hữu hạn chia cho $n$, nên nó tiến đến $0$, và $(n - T)/n \to 1$. Vậy $\mathbf{1}_A = \mathbf{1}_A \circ \theta_T$ trên $\{T < \infty\}$. Vì $X_T = x$, tính Markov mạnh (@thm:mkv-strong-markov) cho $\mathbb{P}_y(A) = \mathbb{P}_x(A) = 1$. Cuối cùng $\mathbb{P}_\mu(A) = \sum_y \mu(y) \mathbb{P}_y(A) = 1$.
:::

Đây là **định lý ergodic cho xích Markov**. Chứng minh không dùng chu kỳ, nên định lý cũng đúng cho các xích tuần hoàn. Nếu $f \ge 0$ và $\pi(f) = \infty$ thì cùng phép kẹp đó, cùng với @prop:slaw-infinite-mean, chứng tỏ rằng các trung bình tiến ra $\infty$. Với $f = \mathbf{1}_{\{y\}}$, định lý nói rằng tỉ lệ thời gian $V_y(n)/n$ ở tại $y$ tiến đến $\pi(y)$ từ mọi điểm xuất phát. Điều này mở rộng @eq:cmc-visit-fraction, vốn cần xuất phát tại $y$. Vì $0 \le V_y(n)/n \le 1$, định lý hội tụ bị trội khi đó cho
$$ \frac1n \sum_{k=0}^{n-1} P^k(x, y) \to \pi(y) \quad \text{với mọi } x, y \in S . $$ {#eq:cmc-cesaro}

::: example ex:cmc-rain-ergodic (Xích mưa dự đoán gì)
Với xích mưa @eq:cmc-rain-chain, @thm:cmc-ergodic với $f = \mathbf{1}_{\{1\}}$ nói rằng tỉ lệ ngày mưa tiến đến $\pi(1) = 269/1343 \approx 0.2003$, dù xuất phát từ một ngày mưa hay một ngày khô. Trong $10^6$ ngày mô phỏng của @ex:cmc-rain-spells, tỉ lệ này là $0.1998$. Bản ghi có $536$ ngày mưa trong số $2708$ ngày, một tỉ lệ $0.1979$. Định lý nói về mô hình, còn bản ghi không phải là một quỹ đạo của mô hình. Bản ghi gồm $30$ mùa đông, mỗi mùa khoảng $90$ ngày, và mỗi mùa có điểm xuất phát riêng. Sự khớp giữa $0.1979$ và $0.2003$ cũng không kiểm định được mô hình, vì $a$ và $b$ được khớp với chính các ngày đó. Độ dài của các đợt mới kiểm định mô hình (@exr:cmc-winters-compute). Cùng định lý đó cho các hàm của hai trạng thái liên tiếp biện minh cho các ước lượng $a$ và $b$ của @sec:cmc-opening (@exr:cmc-pairs).
:::

Với bước ngẫu nhiên phản xạ với $p = 0.4$ và $f(x) = x$, kỳ vọng theo $\pi(k) = \frac13 (\frac23)^k$ là $\pi(f) = \sum_k k \, \pi(k) = 2$. @fig:cmc-ergodic vẽ các trung bình chạy của năm quỹ đạo từ các điểm xuất phát khác nhau. Quỹ đạo $10^6$ bước từ $0$ trong phần mở đầu của chương này có trung bình $1.980$.

::: figure fig:cmc-ergodic {fig=p4-cmc-ergodic width=1.0}
Các trung bình chạy $\frac1n (X_0 + \cdots + X_{n-1})$ của bước ngẫu nhiên phản xạ với $p = 0.4$, từ các trạng thái $0$, $0$, $10$, $20$ và $40$, từ hạt giống numpy $8$, trên thang lôgarit theo $n$. Tại $n = 10^5$, cả năm trung bình đều cách $\pi(f) = 2$ không quá $0.15$. Tại $n = 1000$, quỹ đạo từ $40$ vẫn có trung bình lớn hơn $3$.
:::

::: pitfall pit:cmc-slow-start (Giới hạn không phụ thuộc vào điểm xuất phát, nhưng tốc độ thì có)
Từ $40$, bước ngẫu nhiên phản xạ với $p = 0.4$ cần trung bình $40/(1 - 2p) = 200$ bước để đến $0$, theo đẳng thức Wald, và kỳ vọng của tổng các $X_k$ trên các bước này là $4500$. Theo phân tích bước đầu, tổng trung bình xuất phát từ $h$ là $(5h^2 + 25h)/2$. Chia cho $n$, mảnh đầu tiên này tiến đến $0$, như chứng minh cho thấy. Nhưng tại $n = 1000$, nó vẫn cộng thêm trung bình $4.5$ vào trung bình chạy, so với giới hạn $2$. Vì lý do này, các mô phỏng dài thường bỏ đi phần đầu của mỗi quỹ đạo. Định lý không nói gì về độ lớn của số hạng này tại một $n$ cho trước.
:::

Một xích không hồi quy dương thì không có phân phối dừng, và tỉ lệ thời gian nó ở tại mỗi trạng thái nhỏ dần đến triệt tiêu.

::: proposition prop:cmc-null-fraction (Các xích không hồi quy dương) {lean="none: chứng minh dựa vào định lý ergodic cho xích Markov, mà Lean chưa có"}
Cho $P$ tối giản và không hồi quy dương. Với mỗi phân phối ban đầu $\mu$ và mỗi trạng thái $y$, ta có $V_y(n)/n \to 0$ $\mathbb{P}_\mu$-hầu chắc chắn. Vậy với mỗi tập hữu hạn $F \subseteq S$, tỉ lệ các thời điểm $k < n$ với $X_k \in F$ tiến đến $0$.
:::

::: proof
Giả sử xích là tạm thời. Theo @prop:markov-returns-geometric, số lần thăm $y$ hữu hạn $\mathbb{P}_y$-hầu chắc chắn. Dưới $\mathbb{P}_\mu$, phần quỹ đạo sau lần thăm $y$ đầu tiên là một xích xuất phát từ $y$, theo tính Markov mạnh tại $\tau_y$. Vậy số lần thăm hữu hạn $\mathbb{P}_\mu$-hầu chắc chắn, và $V_y(n)$ bị chặn. Giả sử xích là hồi quy không. Khi đó $V_y(n)/n \to 1/m_y = 0$ $\mathbb{P}_y$-hầu chắc chắn, theo @eq:cmc-visit-fraction. Phần cuối của chứng minh của @thm:cmc-ergodic, với $x = y$ và $f = \mathbf{1}_{\{y\}}$, chuyển kết quả này sang $\mathbb{P}_\mu$. Với tập hữu hạn $F$, cộng các tỉ lệ với $y \in F$.
:::

Vậy với mọi xích tối giản và mọi điểm xuất phát, $V_y(n)/n \to 1/m_y$, với $1/\infty = 0$. Một trạng thái tạm thời có $m_y = \infty$, vì $\tau_y^+ = \infty$ với một xác suất dương. Bước ngẫu nhiên đơn giản trên $\mathbb{Z}$ với hạt giống $4$ ở tại $0$ trong một tỉ lệ $0.0003$ của $10^6$ bước. Bước ngẫu nhiên này là hồi quy không, và $P^{2n}(0, 0) \approx 1/\sqrt{\pi n}$ dự đoán một tỉ lệ cỡ $10^{-3}$.

::: check chk:cmc-ergodic
1. Với bước ngẫu nhiên phản xạ với $p = 0.4$, hãy tìm giới hạn của tỉ lệ các thời điểm $k < n$ với $X_k \ge 3$.
2. Xích trên $\{0, 1\}$ với $P(0, 1) = P(1, 0) = 1$ có chu kỳ $2$. @thm:cmc-ergodic nói gì về xích này, và $P^n(0, 0)$ có hội tụ không?
3. Với bước ngẫu nhiên phản xạ với $p = 0.4$ và $f(x) = 2^x$, @thm:cmc-ergodic có áp dụng được không? Các trung bình làm gì?
:::
