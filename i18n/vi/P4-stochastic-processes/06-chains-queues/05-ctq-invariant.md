---
title: Tính hồi quy và các phân phối bất biến
source: content/P4-stochastic-processes/06-chains-queues/05-ctq-invariant.md
source_hash: "79eeae55"
translator: agent
reviewed_by: ""
---

Xích nhảy quyết định xích có quay lại một trạng thái hay không. Một phân phối dừng còn phụ thuộc vào cả các đồng hồ. Trong mục này $Q$ tối giản, nghĩa là $\Pi$ tối giản. Nếu $S$ có ít nhất hai trạng thái, thì $q(x) > 0$ với mọi $x$. Ta giả sử điều này, vì một xích trên một trạng thái không bao giờ di chuyển.

## Tính hồi quy {#sec:ctq-recurrence}

Một trạng thái $x$ là hồi quy đối với xích tối tiểu nếu tập các thời điểm $\{t : X_t = x\}$ không bị chặn hầu chắc chắn dưới $\mathbb{P}_x$. Trạng thái đó là tạm thời nếu tập này bị chặn hầu chắc chắn.

::: proposition prop:ctq-recurrence (Tính hồi quy qua xích nhảy) {lean="none: chứng minh dựa vào lý thuyết hồi quy cho xích và tính Markov của xích tối tiểu, mà Lean chưa có"}
Mỗi trạng thái hoặc hồi quy hoặc tạm thời, và nó có cùng loại đối với xích tối tiểu và đối với xích nhảy. Mọi trạng thái đều có cùng loại. Với mọi $x$,
$$ \int_0^\infty P_t(x, x) \, dt = \frac{1}{q(x)} \sum_{n=0}^{\infty} \Pi^n(x, x) , $$ {#eq:ctq-green}
và $x$ hồi quy khi và chỉ khi đại lượng này bằng vô cùng. Một xích hồi quy không bùng nổ. Hơn nữa $P_t(x, y) > 0$ với mọi $x, y \in S$ và mọi $t > 0$.
:::

::: proof
Cho $x$ hồi quy đối với xích nhảy. Theo @prop:ctq-nonexplosion, xích xuất phát từ $x$ không bùng nổ, nên $J_n \to \infty$. Xích nhảy ở tại $x$ với vô hạn giá trị $n$, nên $X$ ở tại $x$ tại những thời điểm lớn tùy ý. Cho $x$ tạm thời đối với xích nhảy. Khi đó $Y_n = x$ chỉ với hữu hạn giá trị $n$. Lần thăm cuối cùng kết thúc tại một thời điểm nhảy hữu hạn, nên tập các thời điểm bị chặn. Xích nhảy tối giản, nên mọi trạng thái của nó có cùng loại (@prop:markov-recurrence-class). Vế trái của @eq:ctq-green là tổng thời gian trung bình ở tại $x$. Mỗi lần xích nhảy thăm $x$ thêm vào một thời gian lưu có trung bình $1/q(x)$, và điều này cho vế phải. Theo @thm:recurrence-criterion, tổng bằng vô cùng khi và chỉ khi $x$ hồi quy. Cuối cùng, cho $x = y_0, y_1, \ldots, y_n = y$ là một đường đi với các tốc độ dương. Khi đó @eq:ctq-path-weight dương với mỗi $t > 0$, và $P_t(x, y)$ không nhỏ hơn số này.
:::

## Thời gian quay lại trung bình {#sec:ctq-return}

Đặt $H_x = \inf \{t \ge J_1 : X_t = x\}$ là thời điểm quay lại đầu tiên về $x$, với $H_x = \infty$ nếu không có lần quay lại nào, và đặt $m_x = \mathbb{E}_x[H_x]$. Một trạng thái hồi quy là hồi quy dương nếu $m_x < \infty$, và hồi quy không nếu $m_x = \infty$. Ở đây $m_x$ bao gồm cả các thời gian lưu.

Phương trình $\pi Q = 0$ cho một phân phối $\pi$ có nghĩa là với mỗi $y$, dòng chảy vào $y$ bằng dòng chảy ra:
$$ \sum_{x \ne y} \pi(x) q(x, y) = \pi(y) q(y) . $$ {#eq:ctq-balance}
Viết theo $\nu(x) = \pi(x) q(x)$, phương trình này là $\nu \Pi = \nu$. Vậy $\pi Q = 0$ đúng khi và chỉ khi $\nu$ là một độ đo bất biến của xích nhảy. Độ đo $\nu$ đếm các bước nhảy, còn $\pi$ gán cho mỗi lần thăm trọng số bằng độ dài trung bình $1/q(x)$ của nó.

::: theorem thm:ctq-invariant (Các phân phối bất biến và tính hồi quy dương) {lean="none: chứng minh dựa vào tính Markov của xích tối tiểu, mà Lean chưa có"}
Cho $Q$ tối giản và không bùng nổ. Các khẳng định sau tương đương.

1. Có một trạng thái hồi quy dương.
2. Mọi trạng thái đều hồi quy dương.
3. Có một phân phối $\pi$ trên $S$ với $\pi Q = 0$.

Trong trường hợp này $\pi$ là duy nhất, $\pi P_t = \pi$ với mọi $t \ge 0$, và
$$ \pi(x) = \frac{1}{q(x) \, m_x} \quad \text{với mỗi } x \in S . $$ {#eq:ctq-kac}
:::

::: proof
Với $x \in S$, gọi $\mu_x(y)$ là số lần trung bình xích nhảy thăm $y$ trước lần quay lại đầu tiên về $x$, trong đó thời điểm $0$ được tính (@eq:cmc-excursion-measure). Với xích nhảy cho trước, mỗi lần thăm $y$ kéo dài một thời gian trung bình $1/q(y)$. Vậy
$$ \lambda_x(y) = \mu_x(y) / q(y) , \qquad \sum_y \lambda_x(y) = \mathbb{E}_x[\min(H_x, \zeta)] , $$ {#eq:ctq-occupation}
trong đó $\lambda_x(y)$ là thời gian trung bình mà xích xuất phát từ $x$ ở tại $y$ trước $\min(H_x, \zeta)$.

(1 suy ra 3.) Cho $x$ hồi quy dương. Khi đó xích nhảy hồi quy, và $\mu_x$ là một độ đo bất biến với $\mu_x(x) = 1$, theo @thm:cmc-invariant-measure. Vậy $\lambda_x Q = 0$. Tổng khối lượng của $\lambda_x$ là $m_x < \infty$. Vậy $\pi = \lambda_x / m_x$ là một phân phối với $\pi Q = 0$ và $\pi(x) = 1/(q(x) m_x)$.

(3 suy ra 2, và tính duy nhất.) Cho $\pi$ là một phân phối với $\pi Q = 0$, và đặt $\nu(y) = \pi(y) q(y)$, nên $\nu \Pi = \nu$. Nếu $\nu(x) > 0$ và $\Pi(x, y) > 0$, thì $\nu(y) > 0$. Vậy $\nu > 0$ khắp nơi, vì $\Pi$ tối giản. Cố định $x$, và gọi $\tau$ là thời điểm quay lại đầu tiên của xích nhảy về $x$. Ta khẳng định rằng với mỗi $n \ge 1$ và $y \ne x$,
$$ \nu(y) \ge \nu(x) \sum_{k=1}^{n} \mathbb{P}_x(Y_k = y, k < \tau) . $$
Với $n = 1$, đây là $\nu(y) \ge \nu(x) \Pi(x, y)$. Nếu nó đúng với $n$, ta thế nó vào $\nu(y) = \nu(x) \Pi(x, y) + \sum_{z \ne x} \nu(z) \Pi(z, y)$, và khẳng định cho $n + 1$ suy ra từ tính Markov. Vậy $\nu \ge \nu(x) \mu_x$. Chia cho $q(y)$ và lấy tổng theo $y$: $\mathbb{E}_x[\min(H_x, \zeta)] \le \frac{1}{\nu(x)} \sum_y \pi(y) = \frac{1}{\pi(x) q(x)} < \infty$. Vậy $\min(H_x, \zeta) < \infty$ hầu chắc chắn. Ở đây ta dùng việc $Q$ không bùng nổ: $\zeta = \infty$, nên $H_x < \infty$ hầu chắc chắn, và $m_x < \infty$. Do đó $x$ hồi quy dương. Xích nhảy hồi quy, nên $\nu = \nu(x) \mu_x$ theo @thm:cmc-invariant-measure. Khi đó $\pi$ là một bội của $\lambda_x$, và vì là một phân phối, nó bằng $\lambda_x / m_x$. Điều này chứng minh tính duy nhất và @eq:ctq-kac. Hiển nhiên 2 suy ra 1.

($\pi P_t = \pi$.) Cố định $x$ và viết $H = H_x$. Biến cố $\{s < H\}$ thuộc $\mathcal{F}_s$, nên theo @lem:ctq-markov
$$ (\lambda_x P_t)(y) = \int_0^\infty \mathbb{P}_x(s < H, X_{s+t} = y) \, ds = \mathbb{E}_x \int_t^{H + t} \mathbf{1}\{X_s = y\} \, ds . $$
So sánh tích phân này với tích phân từ $0$ đến $H$, có trung bình $\lambda_x(y)$. Ta mất phần từ $0$ đến $t$ và được thêm phần từ $H$ đến $H + t$. Sau $H$, xích bắt đầu lại từ $x$, nên hai phần có cùng trung bình hữu hạn. Vậy $\lambda_x P_t = \lambda_x$.
:::

Một phân phối $\pi$ với $\pi P_t = \pi$ với mọi $t$ là một [[stationary-distribution|phân phối dừng]]: một xích với $X_0 \sim \pi$ có phân phối $\pi$ tại mọi thời điểm. Với tổng đài hỗ trợ, Mục 6.7 tìm ra $\pi(0) = \frac19$, và @eq:ctq-kac cho $m_0 = 9 / \lambda = 13.5$ phút. Vậy trung bình cứ $13.5$ phút tổng đài lại trở nên trống một lần.

Chứng minh chỉ dùng tính không bùng nổ cho bước từ 3 đến 2. Ở đó nó là cần thiết.

::: example ex:ctq-false-law (Một phân phối với πQ = 0 cho một xích bùng nổ)
Cho $S = \{0, 1, 2, \ldots\}$ với các tốc độ sinh $\lambda_k = 2 \cdot 4^k$ với $k \ge 0$ và các tốc độ chết $\mu_k = 4^k$ với $k \ge 1$. Phân phối $\pi(k) = 2^{-(k+1)}$ thỏa mãn $\pi(k) \lambda_k = 2^k = \pi(k+1) \mu_{k+1}$. Vậy $\pi Q = 0$ (@prop:mkv-birth-death-stationary). Nhưng từ mỗi $k \ge 1$, xích nhảy đi lên với xác suất $\frac23$. Nó nằm trên một bước ngẫu nhiên có bước trung bình $\frac13$, nên theo luật mạnh số lớn, $Y_n \ge n/4$ với mọi $n$ đủ lớn. Do đó nó tạm thời, và $R = \sum_n 1/q(Y_n) < \infty$ vì $q(k) \ge 4^k$. Xích bùng nổ hầu chắc chắn, và không có trạng thái nào hồi quy.

Phân phối $\pi$ không phải là phân phối dừng. Tổng của $\pi P_t$ là $\mathbb{P}_\pi(\zeta > t)$, và nó tiến tới $0$ khi $t \to \infty$.
:::

::: pitfall pit:ctq-invariant (Giải πQ = 0, rồi kiểm tra sự bùng nổ)
Một nghiệm đã chuẩn hóa của $\pi Q = 0$ không chứng minh được gì về dài hạn cho đến khi sự bùng nổ bị loại trừ. Các tốc độ bị chặn hoặc một xích nhảy hồi quy là đủ. Điều kiện @eq:ctq-drift-condition cũng đủ, nếu $\{V \le K\}$ hữu hạn với mỗi $K$.
:::

::: check chk:ctq-invariant
1. Một xích trên hai trạng thái có các tốc độ $q(1, 2) = 1$ và $q(2, 1) = 3$. Hãy tìm $\pi$, $m_1$ và phân phối dừng của xích nhảy.
2. Trong @ex:ctq-false-law, chứng minh rằng 3 suy ra 2 hỏng ở chỗ nào?
:::
