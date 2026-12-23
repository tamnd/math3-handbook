---
title: Định lý ergodic trong thời gian liên tục
source: content/P4-stochastic-processes/06-chains-queues/06-ctq-ergodic.md
source_hash: "e8b63c1d"
translator: agent
reviewed_by: ""
---

P3 đã thấy phân phối dừng của hàng đợi M/M/1 dưới dạng các tỉ lệ thời gian trong một mô phỏng dài, và để lại chứng minh cho tập này. Định lý dưới đây cho kết quả đó với mọi xích hồi quy dương, cùng với tần suất của mỗi loại bước nhảy.

Với một tập $A$ gồm các cặp $(x, y)$ với $x \ne y$, gọi $N_T(A)$ là số bước nhảy cho đến $T$ đi từ một $x$ nào đó đến một $y$ nào đó với $(x, y) \in A$. Gọi $d_{TV}$ là [[total-variation-distance|khoảng cách biến phân toàn phần]].

::: theorem thm:ctq-ergodic (Định lý ergodic trong thời gian liên tục) {lean="none: chứng minh dựa vào định lý ergodic cho xích Markov, mà Lean chưa có"}
Cho $Q$ tối giản, và cho xích hồi quy dương với phân phối dừng $\pi$. Khi đó với mỗi phân phối ban đầu $\mu$, các khẳng định sau đúng.

1. Nếu $\sum_x \pi(x) |f(x)| < \infty$, thì $\frac1T \int_0^T f(X_s) \, ds \to \sum_x \pi(x) f(x)$ hầu chắc chắn khi $T \to \infty$. Nói riêng, tỉ lệ thời gian ở tại $x$ tiến tới $\pi(x)$.
2. Nếu $r(A) = \sum_{(x, y) \in A} \pi(x) q(x, y) < \infty$, thì $N_T(A) / T \to r(A)$ hầu chắc chắn.
3. $d_{TV}(\mu P_t, \pi) \to 0$ khi $t \to \infty$. Nói riêng $P_t(x, y) \to \pi(y)$ với mọi $x, y$.
:::

::: proof
Cố định một trạng thái $z$, và gọi $H^0 < H^1 < H^2 < \cdots$ là các thời điểm liên tiếp mà xích đi vào $z$, với $H^0 = 0$ nếu $X_0 = z$. Xích nhảy tối giản và hồi quy, nên nó đến được $z$ hầu chắc chắn (@prop:cmc-recurrent-closed), và xích không bùng nổ. Vậy mọi $H^k$ đều hữu hạn. Nhờ việc khởi động lại tại các thời điểm nhảy, các mảnh quỹ đạo giữa $H^{k-1}$ và $H^k$, với $k \ge 1$, là i.i.d. với phân phối của quỹ đạo xuất phát từ $z$ cho đến $H_z$. Mảnh đầu tiên cho đến $H^0$ hữu hạn, và nó không làm thay đổi giới hạn nào dưới đây. Luật mạnh số lớn cho các biến i.i.d. có trung bình hữu hạn (@prop:slaw-iid-truncation) cho $H^k / k \to m_z$.

(1) Chỉ cần xét $f \ge 0$. Tích phân của $f(X_s)$ trên một mảnh có trung bình $\sum_x \lambda_z(x) f(x) = m_z \sum_x \pi(x) f(x)$, theo @eq:ctq-occupation và $\lambda_z = m_z \pi$. Theo luật mạnh số lớn, tích phân cho đến $H^k$ chia cho $k$ tiến tới trung bình này. Với $H^k \le T < H^{k+1}$, tích phân cho đến $T$ nằm giữa các tích phân cho đến $H^k$ và cho đến $H^{k+1}$, và $H^{k+1}/H^k \to 1$. Vậy giới hạn của tỉ số là $m_z \sum_x \pi(x) f(x) / m_z$.

(2) Trong một mảnh, xích nhảy thăm $x$ trung bình $\mu_z(x)$ lần, và mỗi lần nó đi đến $y$ với xác suất $\Pi(x, y)$. Vậy số trung bình các bước nhảy loại $A$ là $\sum_{(x, y) \in A} \mu_z(x) \Pi(x, y)$. Mà $\mu_z(x) = q(x) \lambda_z(x) = m_z \pi(x) q(x)$, nên trung bình này là $m_z r(A)$. Kết thúc như ở (1).

(3) Chỉ xét xích tại các thời điểm $0, 1, 2, \ldots$. Đây là một xích thời gian rời rạc với ma trận $P_1$, là ma trận ngẫu nhiên vì không có sự bùng nổ. Mọi phần tử của $P_1$ đều dương, theo @prop:ctq-recurrence. Vậy $P_1$ tối giản, và nó không tuần hoàn vì $P_1(x, x) > 0$. Phân phối $\pi$ là phân phối dừng của $P_1$, nên $P_1$ hồi quy dương (@thm:cmc-positive-recurrence). Theo @thm:cmc-convergence, $d_{TV}(\mu P_1^n, \pi) \to 0$. Với $t = n + s$ trong đó $0 \le s < 1$, ta có $\mu P_t = \mu P_1^n P_s$ và $\pi = \pi P_s$. Ma trận $P_s \ge 0$ có các tổng hàng bằng $1$, nên nó không làm tăng $\sum_x |\mu P_1^n(x) - \pi(x)|$, và $d_{TV}(\mu P_t, \pi) \le d_{TV}(\mu P_1^n, \pi)$.
:::

Trong thời gian rời rạc, sự hội tụ cần tính [[aperiodic-chain|không tuần hoàn]]. Ở đây các thời gian lưu là ngẫu nhiên, nên $P_h(x, x) \ge e^{-q(x) h} > 0$ với mỗi $h > 0$, và không có chu kỳ nào tồn tại (@fig:ctq-ergodic). Xích nhảy vẫn có thể có chu kỳ. Với một xích sinh tử, nó luân phiên giữa các trạng thái chẵn và lẻ, nên phân phối của $Y_n$ từ một điểm xuất phát cố định không hội tụ.

::: figure fig:ctq-ergodic {fig=p4-ctq-ergodic width=1.0}
Các tỉ lệ thời gian, cho đến thời điểm $T$ tính bằng phút, mà một quỹ đạo mô phỏng của tổng đài hỗ trợ có $0$, $1$, $3$ và $4$ người gọi. Quỹ đạo dùng hạt giống numpy $1$. Các đường nét đứt là các xác suất dừng $\frac19$, $\frac29$, $\frac{4}{27}$ và $\frac{8}{81}$.
:::

Theo phần 2, phương trình cân bằng @eq:ctq-balance nói rằng các bước nhảy vào $y$ xảy ra thường xuyên như các bước nhảy ra khỏi $y$. Phần 2 cũng cho ta biết một khách hàng vừa đến nhìn thấy những trạng thái nào.

::: example ex:ctq-arrivals-see (Điều mà một khách hàng vừa đến nhìn thấy)
Cho các khách hàng mới đến với cường độ $\lambda$ ở mỗi trạng thái, nghĩa là một lần đến là một bước nhảy $x \to x + 1$ với tốc độ $\lambda$. Theo phần 2, các lần đến xảy ra với cường độ $\sum_x \pi(x) \lambda = \lambda$, và những lần đến gặp hệ thống ở trạng thái $x$ xảy ra với cường độ $\pi(x) \lambda$. Vậy tỉ lệ khách hàng gặp $x$ người khác trong hệ thống tiến tới $\pi(x)$, tức là tỉ lệ thời gian ở tại $x$. Nếu cường độ đến phụ thuộc vào trạng thái, hai tỉ lệ này khác nhau. Chẳng hạn, nếu khách hàng bỏ đi khi hàng chờ đã đầy, thì không khách hàng nào vào hàng lại gặp một hàng chờ đầy.
:::

::: check chk:ctq-ergodic
1. Xích trên $\{1, 2\}$ có các tốc độ $q(1, 2) = q(2, 1) = 1$. Phân phối của xích nhảy xuất phát từ $1$ có hội tụ không? Phân phối của $X_t$ thì sao?
2. Vì sao định lý không liệt kê tính không bùng nổ trong các giả thiết?
:::
