---
title: Thời điểm đạt phân phối dừng mạnh
source: content/P4-stochastic-processes/04-mixing-first-look/04-mixt-sst.md
source_hash: "406cc371"
translator: agent
reviewed_by: ""
---

Tại thời điểm $\tau$ trong @fig:mixt-hypercube, mỗi bit của trạng thái đã được thay bằng một bit cân đối. Vậy trạng thái không chỉ gần phân phối đều mà có đúng phân phối đều, bất kể điểm xuất phát là gì và giá trị của $\tau$ là bao nhiêu. Một thời điểm như vậy còn tốt hơn một phép ghép cặp.

Để dùng các lựa chọn ngẫu nhiên mà quỹ đạo $(X_t)$ không thể hiện ra, ta cho xích sống cùng một [[filtration|bộ lọc]] $(\mathcal{F}_t)$. Quá trình $(X_t)$ là một xích đối với $(\mathcal{F}_t)$ nếu $X_t$ là $\mathcal{F}_t$-đo được và
$$ \mathbb{P}(X_{t + 1} = y \mid \mathcal{F}_t) = P(X_t, y) \quad \text{hầu chắc chắn, với mọi } t \text{ và } y . $$ {#eq:mixt-filtration}
Trên siêu lập phương, $\mathcal{F}_t$ chứa các tọa độ và các bit của $t$ bước đầu.

::: definition def:mixt-sst (Thời điểm đạt phân phối dừng mạnh)
Cho $(X_t)$ là một xích đối với $(\mathcal{F}_t)$ xuất phát từ $x$. Một [[stopping-time|thời điểm dừng]] $\tau$ đối với $(\mathcal{F}_t)$ là một **thời điểm đạt phân phối dừng mạnh** (chữ “mạnh” thuộc về thời điểm chứ không thuộc về phân phối: giá trị của $\tau$ độc lập với trạng thái $X_\tau$) nếu $\mathbb{P}_x(\tau < \infty) = 1$ và
$$ \mathbb{P}_x(\tau = t, \, X_t = y) = \mathbb{P}_x(\tau = t) \, \pi(y) \qquad \text{với mọi } t \ge 0 \text{ và } y \in S . $$ {#eq:mixt-sst}
:::

::: lean def:mixt-sst
:::

Điều kiện này nói hai điều: trạng thái $X_\tau$ có phân phối $\pi$, và nó độc lập với $\tau$. Cả hai đều cần thiết. Cận nhận được có dạng mạnh hơn so với cận cho ghép cặp, với một khoảng cách mới.

::: definition def:mixt-separation (Khoảng cách tách)
**Khoảng cách tách** của xích tại thời điểm $t$ là
$$ s(t) = \max_{x, y \in S} \Big( 1 - \frac{P^t(x, y)}{\pi(y)} \Big) . $$
:::

::: lean def:mixt-separation
:::

Vậy $s(t) \le \varepsilon$ có nghĩa là $P^t(x, y) \ge (1 - \varepsilon) \pi(y)$ với mọi $x$ và $y$. Không trạng thái nào nhận ít hơn nhiều so với phần của nó. Khoảng cách tách là một thước đo khắt khe hơn biến phân toàn phần: nếu một trạng thái không thể tới được trong $t$ bước thì $s(t) = 1$, dù $d(t)$ có thể nhỏ.

::: theorem thm:mixt-sst-bound (Cận theo thời điểm đạt phân phối dừng mạnh) {lean="none: thư viện này chưa phát biểu cận qua các thời điểm dừng mạnh"}
Giả sử với mỗi điểm xuất phát $x$ có một thời điểm đạt phân phối dừng mạnh $\tau_x$. Khi đó với mỗi $t \ge 0$
$$ d(t) \le s(t) \le \max_{x \in S} \mathbb{P}_x(\tau_x > t) . $$
:::

::: proof
*Bất đẳng thức thứ hai.* Cho $\tau = \tau_x$. Trước hết ta chứng tỏ rằng trạng thái vẫn có phân phối dừng sau $\tau$, tức là với $r \le t$
$$ \mathbb{P}_x(\tau = r, \, X_t = y) = \mathbb{P}_x(\tau = r) \, \pi(y) . $$ {#eq:mixt-after-tau}
Biến cố $\{\tau = r, X_r = z\}$ thuộc $\mathcal{F}_r$. Vậy theo @eq:mixt-filtration, dùng $t - r$ lần, vế trái bằng $\sum_z \mathbb{P}_x(\tau = r, X_r = z) P^{t - r}(z, y)$. Theo @eq:mixt-sst, đại lượng này bằng $\mathbb{P}_x(\tau = r) \sum_z \pi(z) P^{t - r}(z, y) = \mathbb{P}_x(\tau = r) \, \pi(y)$. Lấy tổng @eq:mixt-after-tau theo $r \le t$:
$$ P^t(x, y) \ge \mathbb{P}_x(\tau \le t, \, X_t = y) = \mathbb{P}_x(\tau \le t) \, \pi(y) . $$ {#eq:mixt-sst-lower}
Chia cho $\pi(y)$. Khi đó $1 - P^t(x, y)/\pi(y) \le \mathbb{P}_x(\tau > t)$.

*Bất đẳng thức thứ nhất.* Theo @eq:mixt-tv,
$$ d_{TV}(P^t(x, \cdot), \pi) = \sum_y \pi(y) \Big( 1 - \frac{P^t(x, y)}{\pi(y)} \Big)^+ \le s(t) , $$
vì $s(t) \ge 0$: các số $P^t(x, y)$ và $\pi(y)$ có cùng tổng theo $y$, nên có một tỉ số không vượt quá 1.
:::

::: example ex:mixt-cube-sst (Lại là siêu lập phương)
Cho $\tau$ là thời điểm mà mọi tọa độ của bước đi lười trên $\{0, 1\}^n$ đều đã được chọn. Khi biết mọi lựa chọn tọa độ, $\tau$ được xác định, và các bit cuối cùng đặt vào $n$ vị trí là độc lập và cân đối. Vậy khi biết $\tau$, trạng thái tại $\tau$ có phân phối đều. Đây chính là @eq:mixt-sst, và @thm:mixt-sst-bound cho $s(t) \le n(1 - \frac1n)^t$. Cận của @prop:mixt-hypercube cũng đúng cho khoảng cách tách.
:::

::: pitfall pit:mixt-hitting-top (Một trạng thái có phân phối đều là chưa đủ)
Trên chu trình, cho $U$ là một trạng thái có phân phối đều, được rút tại thời điểm $0$ và độc lập với bước đi, và cho $\tau$ là thời điểm đầu tiên với $X_\tau = U$. Khi đó $X_\tau = U$ có phân phối đều. Nhưng $\tau$ không phải là một thời điểm đạt phân phối dừng mạnh: khi biết $\tau = 0$, trạng thái chính là điểm xuất phát. Nói chung, phải kiểm tra @eq:mixt-sst với mỗi giá trị của $\tau$.
:::

## Từ trên xuống ngẫu nhiên

Lấy lá bài trên cùng của một bộ $n$ lá và đặt nó trở lại vào một trong $n$ vị trí, chọn đều, kể cả vị trí trên cùng. Phép xáo từ trên xuống ngẫu nhiên này là một xích trên $n!$ thứ tự. Mỗi thứ tự đều tới được, và mỗi thứ tự đứng yên với xác suất $\frac1n$, nên xích tối giản và không tuần hoàn. Ma trận cũng có tổng mỗi cột bằng 1: một thứ tự có thể đến từ đúng $n$ thứ tự, mỗi thứ tự ứng với một vị trí của lá bài được di chuyển cuối cùng. Vậy phân phối đều là dừng.

::: proposition prop:mixt-top-to-random (Phép xáo từ trên xuống ngẫu nhiên) {lean="none: chứng minh cần cận thời gian trộn theo một thời điểm đạt phân phối dừng mạnh, mà Lean chưa có"}
Cho $B$ là lá bài ban đầu nằm dưới đáy, và cho $\tau$ là thời điểm một bước sau lần đầu tiên $B$ nằm trên cùng. Khi đó $\tau$ là một thời điểm đạt phân phối dừng mạnh, có phân phối của thời gian người sưu tầm phiếu với $n$ loại. Do đó
$$ d(t) \le s(t) \le n \Big( 1 - \frac1n \Big)^t \le n e^{-t/n} \qquad \text{và} \qquad t_{\mathrm{mix}}(\varepsilon) \le \Big\lceil n \log n + n \log \frac1\varepsilon \Big\rceil . $$
Với $n \ge 4$ ta còn có $t_{\mathrm{mix}}(\frac14) > n \log n - 2.4 \, n$.
:::

::: proof
Hướng chứng minh: chứng tỏ rằng tại mỗi thời điểm, các lá bài nằm dưới $B$ có thứ tự đều, khi biết lịch sử vị trí của $B$. Với cận dưới, ta xét bốn lá bài cuối.

*Một thời điểm đạt phân phối dừng mạnh.* Cho $K_t$ là số lá bài nằm dưới $B$ tại thời điểm $t$, cho đến thời điểm $B$ nằm trên cùng. Khi đó $K_0 = 0$, và $K$ tăng thêm 1 hoặc đứng yên. Ta khẳng định điều sau với mỗi $t$ trước $\tau$. Khi biết $K_0, \ldots, K_t$ và biết các lá bài nằm trên $B$ theo thứ tự của chúng, mọi $K_t!$ thứ tự của các lá bài dưới $B$ đều có khả năng như nhau. Điều này đúng tại $t = 0$. Trong một bước, lá bài trên cùng được đặt ở trên hoặc ở dưới $B$. Nếu nó được đặt ở trên thì không có gì thay đổi bên dưới $B$. Nếu nó được đặt ở dưới, với $K_t = k$, thì nó chiếm mỗi vị trí trong $k + 1$ vị trí dưới $B$ với cùng một xác suất. Điều này không phụ thuộc vào thứ tự của $k$ lá bài kia. Vậy $(k + 1)!$ thứ tự có khả năng như nhau.

Khi $B$ nằm trên cùng thì $K = n - 1$, và $n - 1$ lá bài còn lại có thứ tự đều, khi biết thời điểm. Ở bước tiếp theo, $B$ được đặt vào một vị trí chọn đều, độc lập với quá khứ. Vậy tại thời điểm $\tau$, mọi $n!$ thứ tự có khả năng như nhau, khi biết $\tau$. Đây chính là @eq:mixt-sst, với bộ lọc của chính xích.

*Phân phối của $\tau$.* Khi có $k$ lá bài dưới $B$ và $k \le n - 2$, lá bài trên cùng đi xuống dưới $B$ với xác suất $\frac{k + 1}{n}$. Vậy $\tau$ là tổng của các thời gian hình học độc lập với các xác suất thành công $\frac1n, \frac2n, \ldots, \frac{n - 1}{n}$, và bước cuối cộng thêm 1, tức một thời gian hình học với xác suất $\frac nn$. Một người sưu tầm đã có $n - j$ trong $n$ loại phải chờ một thời gian hình học với xác suất $\frac jn$ để có một loại mới. Vậy $\tau$ có phân phối của thời gian người sưu tầm, và cận đuôi trong chứng minh của @prop:mixt-hypercube áp dụng được.

*Cận dưới.* Cho $C$ là lá bài ban đầu đứng thứ tư tính từ dưới lên, và cho $\sigma$ là thời điểm đầu tiên $C$ nằm trên cùng. Cho đến $\sigma$, bốn lá bài cuối của bộ bài ban đầu chưa bị tay di chuyển, nên chúng vẫn giữ thứ tự tương đối ban đầu. Dưới phân phối đều, biến cố này có xác suất $\frac{1}{4!}$. Vậy $d(t) \ge \mathbb{P}(\sigma \ge t) - \frac{1}{24}$. Như trên, $\sigma$ là tổng của các thời gian hình học độc lập với các xác suất $\frac jn$ với $j = 4, \ldots, n - 1$. Trung bình và phương sai của nó thỏa mãn
$$ \mathbb{E}[\sigma] = \sum_{j = 4}^{n - 1} \frac nj \ge n \log \frac n4 , \qquad \operatorname{Var}(\sigma) \le \sum_{j \ge 4} \frac{n^2}{j^2} \le \frac{n^2}{3} . $$
Cho $t \le n \log n - 2.4 n$. Vì $\log 4 < 1.4$ nên trung bình của $\sigma$ lớn hơn $t + n$. Theo bất đẳng thức Chebyshev, $\mathbb{P}(\sigma < t) \le \frac13$. Vậy $d(t) \ge 1 - \frac13 - \frac1{24} = \frac58 > \frac14$.
:::

Vậy phép xáo cần khoảng $n \log n$ bước, sai khác một lượng bậc $n$ (@fig:mixt-top-to-random). Với $n = 52$, các cận là $80 < t_{\mathrm{mix}}(\frac14) \le 278$. @exr:mixt-random-to-top tìm khoảng cách chính xác, và cùng với nó là giá trị chính xác 179. Một người chơi di chuyển mỗi lần một lá bài cần 179 lần di chuyển để đưa khoảng cách xuống $\frac14$ hoặc thấp hơn, còn phép xáo kiểu riffle cần 8 lần xáo.

::: figure fig:mixt-top-to-random {fig=p4-mixt-top-to-random width=1.0}
Một phép xáo từ trên xuống ngẫu nhiên mô phỏng với 8 lá bài. Các cột là các thời điểm, với đỉnh bộ bài ở trên cùng. Lá bài 8, màu xanh đậm, ban đầu nằm dưới đáy. Các lá bài dưới nó, màu xanh nhạt, có thứ tự đều tại mỗi thời điểm. Lá bài 8 nằm trên cùng tại thời điểm 22, nên $\tau = 23$.
:::

::: check chk:mixt-sst
1. Thời điểm đầu tiên $B$ nằm trên cùng có thỏa mãn @eq:mixt-sst không?
2. Cho $s(t) \le \varepsilon$. Hãy chứng tỏ rằng $\mathbb{E}_x[f(X_t)] \ge (1 - \varepsilon) \pi(f)$ với mỗi hàm $f \ge 0$, trong đó $\pi(f) = \sum_y \pi(y) f(y)$.
3. Một thời điểm hằng $\tau = m$ là một thời điểm đạt phân phối dừng mạnh với mỗi điểm xuất phát. Điều này nói gì về $P^m$?
:::
