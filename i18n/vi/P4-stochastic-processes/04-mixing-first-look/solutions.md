---
title: Lời giải
source: content/P4-stochastic-processes/04-mixing-first-look/solutions.md
source_hash: "43611984"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mixt-opening
1. Chín lần xáo, với khoảng cách $0.085$.
2. Biến cố “bạn thắng” có các xác suất dưới hai phân phối chênh nhau nhiều nhất $0.167$. Vậy cơ hội thắng nằm giữa $0.333$ và $0.667$.
3. Cho $B$ là tập các thứ tự có thể xảy ra sau một lần xáo. Bộ bài đã xáo nằm trong $B$ với xác suất 1, còn một bộ bài có phân phối đều nằm trong tập đó với xác suất không quá $2^{52}/52! < 10^{-51}$.
:::

::: answer chk:mixt-distance
1. Ta có $\bar d(100) \le 0.2$, nên $d(300) \le d(100) \, \bar d(100)^2 \le 0.004$.
2. Mỗi hàng là $\pi$, vì với một phân phối $\mu$, $\mu P$ bằng hàng này. Vậy $d(1) = 0$. Vì $d(0) = 1 - \min_x \pi(x)$, thời gian trộn bằng 1 khi $\varepsilon$ nhỏ hơn giá trị này, và bằng 0 trong trường hợp còn lại.
3. Với một điểm xuất phát có phân phối $\mu$, phân phối của $X_t$ là trung bình $\sum_x \mu(x) P^t(x, \cdot)$. Với mỗi biến cố, hiệu của nó với $\pi$ là một trung bình của các hiệu không vượt quá $d(t)$.
:::

::: answer chk:mixt-coupling
1. Định lý dùng $T_{x, y}$, nên việc gặp nhau tại một thời điểm ngẫu nhiên nào đó trước $t$ là chưa đủ. Nhưng chứng minh chỉ cần $\mathbb{P}(X_t \ne Y_t)$ nhỏ tại đúng thời điểm $t$ của cận.
2. Chỉ cần chọn đến $m$ tọa độ đó, nên cận là $m (1 - \frac1n)^t$.
3. Ta có $100 \log 100 + 100 \log 100 \approx 921.03$, nên $922$ bước là đủ.
:::

::: answer chk:mixt-sst
1. Không. Tại thời điểm này, $B$ chắc chắn nằm trên cùng, còn dưới phân phối đều thì chỉ với xác suất $\frac1n$.
2. Ta có $P^t(x, y) \ge (1 - \varepsilon) \pi(y)$ với mỗi $y$. Nhân với $f(y) \ge 0$ rồi lấy tổng theo $y$.
3. Ta có $P^m(x, y) = \pi(y)$ với mọi $x, y$, nên mỗi hàng của $P^m$ là $\pi$, và $d(m) = 0$.
:::

::: answer chk:mixt-riffle
1. Ta cần $2^t \ge 132600$. Vì $2^{17} = 131072$, giá trị cần tìm là $t = 18$.
2. Hai dãy: $1, 2$ và $3, 4, 5$. Lá 3 đứng trước lá 2.
3. Bộ bài đảo ngược có 52 dãy đi lên, và $k$ lần xáo cho nhiều nhất $2^k$ dãy. Vậy $2^k \ge 52$ và $k \ge 6$.
:::

::: answer chk:mixt-spectral
1. Trị riêng thứ hai là $-0.8$. Vậy $\gamma = 1.8$ và $\gamma_* = 0.2$.
2. Chúng là $\frac12 (1 + \lambda_j)$, với cùng các hàm riêng.
3. Ta có $t_{\mathrm{rel}} = 100$. Cận dưới là $99 \log 2 \approx 68.6$, và cận trên là $\lceil 100 \log 4000 \rceil = 830$.
:::

::: answer chk:mixt-conductance
1. Phân phối dừng là đều, và mỗi tập $\{0\}$ và $\{1\}$ có $\Phi = a$. Vậy $\Phi_* = a$.
2. Ta có $\Phi(A) = 10^{-6}/0.3$, nên $t_{\mathrm{mix}}(\frac14) \ge \frac{0.3}{4 \cdot 10^{-6}} = 75000$.
3. Bất đẳng thức Cheeger và hệ quả @eq:mixt-cheeger-mixing của nó. Hệ quả này còn cần xích lười. Định nghĩa của $\Phi_*$ và cận theo chỗ thắt cổ chai không cần tính khả nghịch.
:::

## Bài tập

::: solution exr:mixt-three-values
Các hiệu $\mu - \nu$ là $\frac16, 0, -\frac16$. Vậy $d_{TV}(\mu, \nu) = \frac16$, đạt tại $B = \{1\}$. Cho $(X, Y)$ nhận các giá trị $(1, 1)$, $(2, 2)$, $(3, 3)$ và $(1, 3)$ với các xác suất $\frac13, \frac13, \frac16, \frac16$. Khi đó $X$ có phân phối $\mu$, $Y$ có phân phối đều, và $\mathbb{P}(X \ne Y) = \frac16$.
:::

::: solution exr:mixt-lazy-weight
1. Ngoài đường chéo, $P_\delta$ bằng $(1 - \delta) P$, nên các trạng thái được nối bởi các đường đi như cũ. Đường chéo ít nhất bằng $\delta > 0$, nên xích không tuần hoàn. Và $\pi P_\delta = \delta \pi + (1 - \delta) \pi = \pi$.
2. Mỗi bước đổi trạng thái với xác suất $1 - \delta$. Cho $u_t$ là xác suất ở tại điểm xuất phát tại thời điểm $t$. Khi đó $u_{t + 1} - \frac12 = (2 \delta - 1)(u_t - \frac12)$, nên $d(t) = |u_t - \frac12| = \frac12 |2 \delta - 1|^t$. Với $\delta = \frac12$, xích có phân phối dừng sau một bước.
:::

::: solution exr:mixt-two-states
Phân phối dừng là $\pi(0) = \frac{b}{a + b}$ và $\pi(1) = \frac{a}{a + b}$. Với $\lambda = 1 - a - b$, quy nạp cho $P^t(0, 1) = \pi(1)(1 - \lambda^t)$ và $P^t(1, 0) = \pi(0)(1 - \lambda^t)$. Trên hai trạng thái, khoảng cách là hiệu tại một trạng thái. Vậy
$$ d(t) = \frac{\max(a, b)}{a + b} |\lambda|^t , \qquad \bar d(t) = |P^t(0, 1) - P^t(1, 1)| = |\lambda|^t . $$
Nếu $0 < |\lambda| < 1$ thì $d$ giảm ngặt. Nó là hằng chỉ khi $a = b = 1$, lúc đó xích có chu kỳ 2. Với $\lambda = 0$, nó bằng $0$ kể từ thời điểm 1 trở đi.
:::

::: solution exr:mixt-not-submultiplicative
1. Theo @prop:mixt-submultiplicative, $d(2t) \le d(t) \, \bar d(t) \le 2 d(t)^2$.
2. Với $a = b$, ta có $d(t) = \frac12 |\lambda|^t$, nên $2 d(t)^2 = \frac12 |\lambda|^{2t} = d(2t)$. Với $a = b$ và $\lambda \ne 0$, giá trị này lớn hơn $d(t)^2$.
:::

::: solution exr:mixt-biased-cube
Đặt $\pi(x) = \prod_i p^{x_i} (1 - p)^{1 - x_i}$. Nếu $y$ là $x$ với giá trị thứ $i$ đổi từ $0$ thành $1$ thì $\pi(x) \frac pn = \pi(y) \frac{1 - p}{n}$, vì các thừa số khác trùng nhau. Vậy $\pi$ thỏa mãn điều kiện khả nghịch, và nó là phân phối dừng. Xích tối giản, và nó có thể đứng yên tại mỗi trạng thái.

Cho $\tau$ là thời điểm đầu tiên mà mọi tọa độ đều đã được chọn. Khi biết mọi lần chọn, các giá trị cuối cùng được đặt vào $n$ vị trí là độc lập với phân phối $(1 - p, p)$, nên khi biết $\tau$, trạng thái tại $\tau$ có phân phối $\pi$. Đây là một thời điểm đạt phân phối dừng mạnh, và đuôi của nó giống như trong @prop:mixt-hypercube.

Xích đứng yên tại trạng thái $(1, \ldots, 1)$ với xác suất $p$ và tại $(0, \ldots, 0)$ với xác suất $1 - p$. Vậy nó chỉ lười khi $p = \frac12$.
:::

::: solution exr:mixt-odd-cycle
Các hàm $e_k$ trong chứng minh của @prop:mixt-eigenvalues cho các trị riêng $\cos \frac{2 \pi k}{n}$. Trị riêng lớn thứ hai là $\cos \frac{2 \pi}{n}$, nên $\gamma = 1 - \cos \frac{2 \pi}{n}$. Với $k = \frac{n \pm 1}{2}$, trị riêng là $\cos(\pi \pm \frac \pi n) = -\cos \frac \pi n$. Trị riêng này có giá trị tuyệt đối lớn nhất, vì $\cos \frac \pi n > \cos \frac{2 \pi}{n}$, và không có góc $\frac{2 \pi k}{n}$ nào gần $\pi$ hơn. Vậy $\gamma_* = 1 - \cos \frac \pi n$.

Với $n = 21$, bước ngẫu nhiên luôn di chuyển có $t_{\mathrm{rel}} \approx 89.5$, còn bước đi lười có $t_{\mathrm{rel}} = \frac{2}{1 - \cos(2 \pi/21)} \approx 45.0$. Bước đi lười tốt hơn, dù nó chỉ di chuyển bằng một nửa số lần. Bước ngẫu nhiên kia phải quên tính chẵn lẻ của thời gian, và trên một chu trình lẻ, nó chỉ làm được điều này bằng cách đi vòng quanh.
:::

::: solution exr:mixt-tree
Cây có $n - 1$ cạnh, nên tổng các bậc bằng $2(n - 1)$. Cho $A$ là tập gồm một con của gốc và các đỉnh bên dưới nó. Tập này có $\frac{n - 1}{2}$ đỉnh và $\frac{n - 3}{2}$ cạnh bên trong, và có một cạnh dẫn ra ngoài. Vậy tổng các bậc của nó bằng $n - 3 + 1 = n - 2$, và $\pi(A) = \frac{n - 2}{2(n - 1)} < \frac12$. Với bước đi lười, cạnh này có luồng $\frac{1}{2 \cdot 2(n - 1)}$. Do đó $\Phi(A) = \frac{1}{2(n - 2)}$, và @prop:mixt-bottleneck cho khẳng định.

Hai đỉnh bất kỳ cách nhau không quá $2 \log_2 n$. Cây có các đường đi ngắn, nhưng bước ngẫu nhiên hiếm khi đi theo chúng, vì tại mỗi đỉnh trong, hai trong ba cạnh dẫn xuống dưới. Với $n = 31$, cận bằng $14.5$, còn một chương trình tìm được thời gian trộn bằng 69.
:::

::: solution exr:mixt-cliques
Mỗi clique có $\binom n2$ cạnh, nên tính cả cạnh nối giữa chúng, tổng các bậc trong một clique bằng $D = n(n - 1) + 1 = n^2 - n + 1$. Tổng toàn bộ là $2D$. Với bước đi lười, $\Phi(A) = \frac{c}{2 v}$, trong đó $c$ là số cạnh rời khỏi $A$ và $v$ là tổng các bậc trong $A$. Ở đây $v \le D$.

Nếu $A$ là một trong hai clique thì $c = 1$ và $v = D$, nên $\Phi(A) = \frac{1}{2D}$. Với mỗi $A$ khác có $0 < \pi(A) \le \frac12$, có một clique có $j$ đỉnh trong $A$ với $1 \le j \le n - 1$. Vậy $c \ge j(n - j) \ge n - 1 \ge 1$, và lại có $\Phi(A) \ge \frac{1}{2D}$.
:::

::: solution exr:mixt-depth
Phân phối mục tiêu đối xứng qua $15$, nên $\pi(A) = \frac12(1 - \pi(15)) < \frac12$ với $A = \{0, \ldots, 14\}$. Quy tắc Metropolis cho $\pi(14) P(14, 15) = \frac12 \min(\pi(14), \pi(15)) = \frac12 \pi(15)$. Ngoài ra $\pi(A) \ge \pi(7) = e^\beta \pi(15)$. Vậy $\Phi(A) \le \frac12 e^{-\beta}$, và @prop:mixt-bottleneck cho $t_{\mathrm{mix}}(\frac14) \ge \frac12 e^\beta$. Với $\beta = 6$, giá trị này là $201.7$. Cận $607.5$ của ví dụ dùng giá trị chính xác của $\pi(A)$.
:::

::: solution exr:mixt-eulerian
Số dãy đi lên bằng 1 cộng với số chỗ ngắt, trong đó một chỗ ngắt là một số $i$ sao cho lá $i + 1$ đứng trên lá $i$. Mỗi bộ $n$ lá bài đến từ đúng một cặp gồm một bộ $n - 1$ lá và một số $c$ của lá dưới đáy.

Đặt $c$ xuống dưới đáy. Cặp $c - 1, c$ không phải chỗ ngắt, vì $c$ ở cuối cùng. Cặp $c, c + 1$ là một chỗ ngắt, nếu $c \le n - 1$. Với $2 \le c \le n - 1$, các cặp này thay thế cặp $c - 1, c$ của bộ bài cũ. Vậy số chỗ ngắt không đổi nếu $c = n$ hoặc nếu $c - 1$ là một chỗ ngắt của bộ bài cũ. Trong trường hợp còn lại, nó tăng thêm một.

Một bộ bài cũ có $r$ dãy đi lên thì có $r - 1$ chỗ ngắt. Vậy số dãy không đổi với $r$ giá trị của $c$ và tăng lên với $n - r$ giá trị còn lại. Một bộ bài mới có $r$ dãy đi lên đến từ một bộ cũ có $r$ dãy theo $r$ cách, hoặc từ một bộ cũ có $r - 1$ dãy theo $n - (r - 1)$ cách.
:::

::: solution exr:mixt-torus
Cho cả hai bước ngẫu nhiên chọn cùng một tọa độ. Nếu chúng trùng nhau ở tọa độ đó thì chúng cùng di chuyển ở đó. Nếu không, một trong hai di chuyển, như trong phép ghép cặp của @prop:mixt-cycle. Mỗi bước ngẫu nhiên, xét riêng, là bước ngẫu nhiên của bài tập, và một tọa độ đã trùng nhau thì tiếp tục trùng nhau.

Xét một tọa độ tại một thời điểm bất kỳ. Trung bình nó cần không quá $\frac{n^2}{4}$ lần được chọn cho đến khi hai bước ngẫu nhiên trùng nhau ở tọa độ đó. Thời gian giữa các lần chọn nó độc lập với các bước di chuyển và có trung bình $m$. Vậy thời gian trung bình không quá $\frac{m n^2}{4}$. Theo bất đẳng thức Markov, xác suất để việc này cần hơn $L = \lceil m n^2/2 \rceil$ bước không quá $\frac12$. Điều này đúng từ mọi cặp trạng thái, nên theo tính Markov, xác suất để tọa độ đó vẫn khác nhau sau $j$ khối gồm $L$ bước không quá $2^{-j}$. Theo cận hợp, xác suất để có một tọa độ khác nhau không quá $m \, 2^{-j}$. Với $j = \lceil \log_2 (4m) \rceil$, giá trị này không quá $\frac14$, và @thm:mixt-coupling-bound áp dụng được.
:::

::: solution exr:mixt-separation
1. Ma trận $R(x, y) = \frac{P(x, y) - c \, \pi(y)}{1 - c}$ có các phần tử không âm và tổng mỗi hàng bằng 1. Trước mỗi bước, tung một đồng xu ra mặt ngửa với xác suất $c$. Nếu ra mặt ngửa, rút trạng thái tiếp theo từ $\pi$, còn nếu ra mặt sấp, rút từ $R(x, \cdot)$. Khi đó trạng thái tiếp theo có phân phối $c \pi + (1 - c) R(x, \cdot) = P(x, \cdot)$, nên đây chính là xích, với bộ lọc của các đồng xu và các trạng thái. Cho $\tau$ là thời điểm ngay sau bước có mặt ngửa đầu tiên. Khi biết $\tau = t$, trạng thái $X_t$ là một lần rút mới từ $\pi$. Và $\mathbb{P}_x(\tau > t) = (1 - c)^t$.

2. Do tính khả nghịch, $P^t(z, y)/\pi(y) = P^t(y, z)/\pi(z)$. Vậy với $u(z) = P^t(x, z)$ và $v(z) = P^t(y, z)$,
$$ \frac{P^{2t}(x, y)}{\pi(y)} = \sum_z \frac{u(z) v(z)}{\pi(z)} = \sum_z \pi(z) \Big( \frac{\sqrt{u(z) v(z)}}{\pi(z)} \Big)^2 \ge \Big( \sum_z \sqrt{u(z) v(z)} \Big)^2 , $$
theo bất đẳng thức Cauchy-Schwarz với $\sum_z \pi(z) = 1$. Vì $\sqrt{uv} \ge \min(u, v)$ và $\sum_z \min(u, v) = \sum_z (u - (u - v)^+) = 1 - d_{TV}(u, v) \ge 1 - \bar d(t)$, tỉ số này ít nhất là $(1 - \bar d(t))^2$. Vậy với các xích khả nghịch, khoảng cách tách trở nên nhỏ ngay sau khi khoảng cách biến phân toàn phần nhỏ.
:::

::: solution exr:mixt-random-to-top
1. Sau $t$ bước, $m$ lá đã được chọn nằm trên cùng, lá được chọn sau cùng ở trên nhất. Các $n - m$ lá còn lại theo sau, theo thứ tự tăng dần. Liệt kê các lá đã được chọn theo thứ tự của lần chọn cuối cùng của chúng. Một hoán vị tên của các lá bài không làm thay đổi phân phối của các lần chọn. Vậy khi biết $M = m$, danh sách này có phân phối đều trong số $\frac{n!}{(n - m)!}$ danh sách gồm $m$ lá khác nhau. Vậy $\sigma$ có xác suất có điều kiện $\frac{(n - m)!}{n!}$ nếu $n - m$ lá cuối của nó tăng dần, nghĩa là $n - m \le \ell(\sigma)$, và bằng $0$ trong trường hợp còn lại. Lấy tổng theo $m$.

2. Với $\ell \le n$, $\ell$ lá cuối của một thứ tự có phân phối đều tăng dần với xác suất $\frac{1}{\ell!}$. Vậy $\ell(\sigma) = \ell$ đúng với tỉ lệ $\frac{1}{\ell!} - \frac{1}{(\ell + 1)!}$ của mọi thứ tự nếu $\ell < n$, và với tỉ lệ $\frac{1}{n!}$ nếu $\ell = n$. Tổng $\frac12 \sum_\sigma |\frac{1}{n!} q_{\ell(\sigma)} - \frac{1}{n!}|$ chính là công thức. Đó là khoảng cách cho phép xáo ngược, và theo @lem:mixt-inverse, cũng là khoảng cách cho phép xáo từ trên xuống ngẫu nhiên. Phân phối của $M$ được tính từng bước: từ $m$ lá khác nhau, lần chọn tiếp theo cho một lá mới với xác suất $1 - \frac mn$.
:::

::: solution exr:mixt-l2
1. Theo bất đẳng thức Cauchy-Schwarz với các trọng số $\pi$,
$$ 4 \, d_{TV}(P^t(x, \cdot), \pi)^2 = \Big( \sum_y \pi(y) \Big| \frac{P^t(x, y)}{\pi(y)} - 1 \Big| \Big)^2 \le \sum_y \pi(y) \Big( \frac{P^t(x, y)}{\pi(y)} - 1 \Big)^2 . $$
Theo @eq:mixt-expansion, hàm $y \mapsto \frac{P^t(x, y)}{\pi(y)} - 1$ có các hệ số $\lambda_j^t f_j(x)$ với $j \ge 2$ trong cơ sở trực chuẩn. Vậy vế phải bằng $\sum_{j \ge 2} \lambda_j^{2t} f_j(x)^2$.

2. Ở đây các hàm riêng là các $\chi_A$, với $\chi_A^2 = 1$. Vậy
$$ 4 \, d(t)^2 \le \sum_{k = 1}^n \binom nk \Big( 1 - \frac kn \Big)^{2t} \le \sum_{k = 1}^n \binom nk e^{-2tk/n} = (1 + e^{-2t/n})^n - 1 \le \exp(n e^{-2t/n}) - 1 . $$
Khi $t \ge \frac12 n \log n + \frac34 n$, ta có $n e^{-2t/n} \le e^{-3/2}$, và $\frac12 \sqrt{\exp(e^{-3/2}) - 1} < 0.25$. Điều này cho $t_{\mathrm{mix}}(\frac14) \le 45$ khi $n = 20$ và $306$ khi $n = 100$, trong khi phép ghép cặp cho $88$ và $600$. Số hạng chính $\frac12 n \log n$ bằng một nửa số hạng chính của phép ghép cặp, và các giá trị chính xác $39$ và $275$ gần với nó.
:::

::: solution exr:mixt-test-function
1. Cả $\mathcal{E}(f)$ lẫn phương sai $\pi(f^2) - \pi(f)^2$ đều không đổi khi ta trừ đi một hằng số. Vậy ta có thể lấy $\pi(f) = 0$, và khi đó khẳng định chính là @eq:mixt-gap-minimum.

2. Với $n$ chẵn, mỗi bước di chuyển làm $f$ thay đổi đúng 1, kể cả tại $0$ và tại $\frac n2$. Xích di chuyển với xác suất $\frac12$, nên $\mathcal{E}(f) = \frac14$. Tiếp theo, $\pi(f) = \frac n4$ và
$$ \pi(f^2) = \frac1n \Big( 2 \sum_{k = 1}^{n/2 - 1} k^2 + \frac{n^2}{4} \Big) = \frac{(n - 1)(n - 2)}{12} + \frac n4 = \frac{n^2 + 2}{12} . $$
Phương sai là $\frac{n^2 + 2}{12} - \frac{n^2}{16} = \frac{n^2 + 8}{48}$, và tỉ số là $\frac{12}{n^2 + 8}$. Với $n = 20$, giá trị này là $0.0294$, khe thật là $0.0245$, và $2 \Phi_* = 0.1$. Ở đây một hàm thử có độ dốc thoải thắng một hàm chỉ thị.
:::

::: solution exr:mixt-bayer-diaconis
1. Đọc các bit của một lá bài như một số trong hệ cơ số 2, với bit cuối là chữ số đầu tiên. Đây là một song ánh từ $\{0, 1\}^k$ đến $\{0, \ldots, a - 1\}$, nên các số này độc lập và có phân phối đều. Theo bước đầu tiên trong chứng minh của @prop:mixt-riffle-sst, bộ bài được sắp xếp theo các số này, và các lá có số bằng nhau giữ thứ tự của chúng.

2. Cho $\sigma$ có các lá $\sigma_1, \ldots, \sigma_n$ từ trên xuống dưới, và cho $s_i$ là số của lá $\sigma_i$. Kết quả là $\sigma$ khi và chỉ khi $s_1 \le s_2 \le \cdots \le s_n$, với $s_i < s_{i + 1}$ tại $e$ vị trí có $\sigma_i > \sigma_{i + 1}$, vì các lá có số bằng nhau đứng theo thứ tự tăng dần. Cho $t_i$ là $s_i$ cộng với số vị trí $j < i$ tại đó đẳng thức được phép. Khi đó $t_1 < \cdots < t_n$ là một danh sách tăng ngặt bất kỳ trong $\{0, \ldots, a - 1 + (n - 1 - e)\}$. Có $\binom{a + n - 1 - e}{n}$ danh sách như vậy.

3. Theo phần 2, các lần xáo ngược cho $\sigma$ với xác suất $a^{-n} \binom{a + n - 1 - e}{n}$. Vậy theo chứng minh của @lem:mixt-inverse, $k$ lần xáo kiểu riffle cho hoán vị nghịch đảo $\rho = \sigma^{-1}$ với xác suất này. Trong bộ bài $\rho$, lá $i$ đứng tại vị trí $\sigma_i$. Vậy lá $i + 1$ đứng trên lá $i$ tại đúng $e$ số $i$, và $\rho$ có $r = e + 1$ dãy đi lên. Xác suất là $2^{-nk} \binom{2^k + n - r}{n}$.
:::

::: solution exr:mixt-cheeger-sharp
1. Nếu $\gamma \ge 1$ thì không có gì phải chứng minh. Cho $\gamma < 1$ và $u = \mathcal{E}(g)/\langle g, g \rangle_\pi$. Khi đó $u \le \gamma$ theo @eq:mixt-cheeger-step. Bỏ đi ước lượng cuối, bước 3 của chứng minh cho $\Phi_*^2 \le u(2 - u)$. Hàm $u(2 - u)$ tăng trên $[0, 1]$, nên $\Phi_*^2 \le \gamma(2 - \gamma) = 1 - (1 - \gamma)^2$. Giải ra $\gamma$.

2. Bước đi lười trên chu trình với $n$ chẵn có $\Phi_* = \frac1n$ và $\gamma \le \frac{\pi^2}{n^2}$. Cận đó sẽ cho $c \, n^{-\alpha} \le \pi^2 n^{-2}$ với mọi $n$ chẵn, điều này sai khi $\alpha < 2$ và $n$ lớn.

3. Như trong @exr:mixt-cliques, $\Phi(A) = \frac{c}{2v}$ với $c \ge 1$ vì đồ thị liên thông, và $v \le m$ vì tổng các bậc bằng $2m$. Vậy $\Phi_* \ge \frac{1}{2m}$. Xích lười và khả nghịch với $\pi_{\min} \ge \frac{1}{2m}$. Vậy $t_{\mathrm{mix}}(\frac14) \le \lceil 8m^2 \log(8m) \rceil$, theo @eq:mixt-cheeger-mixing.
:::

::: solution exr:mixt-compute
Hàm `RiffleTV` của @alg:mixt-riffle làm việc này.

1. Với $k \le 10$, xem bảng của Mục 4.1. Sau đó $d(11) \approx 0.022$ và $d(12) \approx 0.011$. Ở các bước cuối, khoảng cách giảm một nửa.
2. Với 32 lá, $d(6) \approx 0.322$ và $d(7) \approx 0.164$, nên cần 7 lần xáo. Với 104 lá, $d(8) \approx 0.454$ và $d(9) \approx 0.237$, nên cần 9 lần.
:::

::: solution exr:mixt-lean-tv
Tính đối xứng là bổ đề `tvDist_comm`. Mệnh đề thứ hai là bất đẳng thức tam giác qua $\pi$, sau đó dùng tính đối xứng cho số hạng thứ hai.

```lean
import Mathlib.MeasureTheory.Measure.TotalVariation.Defs
open MeasureTheory

example {S : Type*} [MeasurableSpace S] (μ ν : Measure S) :
    tvDist μ ν = tvDist ν μ :=
  tvDist_comm μ ν

example {S : Type*} [MeasurableSpace S] (μ ν π : Measure S) [IsProbabilityMeasure π]
    (ε : ℝ) (hμ : tvDist μ π ≤ ε) (hν : tvDist ν π ≤ ε) : tvDist μ ν ≤ 2 * ε := by
  have h := tvDist_triangle μ π ν
  rw [tvDist_comm π ν] at h
  linarith
```
:::
