---
title: "Trung bình và bình phương"
source: content/D7-extremal-combinatorics/10-flag-algebras/04-flga-averaging.md
source_hash: "378af959"
translator: agent
reviewed_by: ""
---

## Quên các đỉnh gốc

Trong @sec:flga-opening, ta đã lấy giá trị trung bình của một số $x_v$ theo mọi đỉnh $v$. Bây giờ ta lấy giá trị trung bình theo mọi cách chọn $k$ đỉnh gốc. Một cờ đã quên các đỉnh gốc là một đồ thị, nhưng ta phải giữ lại xác suất tìm thấy các đỉnh gốc ở đúng vị trí.

::: definition def:flga-average (Trung bình của một cờ)
Cho $\sigma$ là một kiểu cỡ $k$ và $F = (M, \theta)$ là một cờ kiểu $\sigma$. Gọi $q_\sigma(F)$ là xác suất để với một đơn ánh ngẫu nhiên $\eta \colon [k] \to V(M)$, cặp $(M, \eta)$ là một cờ kiểu $\sigma$ đẳng cấu với $F$. *Trung bình* của $F$ là phần tử $[\![ F ]\!]_\sigma = q_\sigma(F) \, M$ của $\mathcal{A}^\emptyset$. Với các tổ hợp $f = \sum_F a_F F$, ta đặt $[\![ f ]\!]_\sigma = \sum_F a_F [\![ F ]\!]_\sigma$.
:::

Ta viết $[\![ f ]\!]$ nếu kiểu đã rõ. @fig:flga-averaging cho thấy một ví dụ.

::: figure fig:flga-averaging {fig=d7-flga-averaging width=0.95}
Trung bình của cờ $\alpha_4$. Đồ thị của cờ này là đường đi có hai cạnh. Một đỉnh gốc ngẫu nhiên là một trong ba đỉnh của đường đi. Hai trong ba cách chọn, là hai đầu mút của đường đi, cho một cờ đẳng cấu với $\alpha_4$. Đỉnh ở giữa cho $\alpha_3$. Do đó hệ số là $\frac23$, và $[\![ \alpha_4 ]\!]$ bằng $\frac23$ lần đường đi.
:::

::: example ex:flga-average-table (Sáu cờ có một đỉnh gốc)
Gọi $D_i$ là đồ thị trên ba đỉnh có $i$ cạnh. Cùng cách đếm đó cho cả sáu cờ của @ex:flga-one-root cho ta

| $F$ | $\alpha_0$ | $\alpha_1$ | $\alpha_2$ | $\alpha_3$ | $\alpha_4$ | $\alpha_5$ |
|---|---|---|---|---|---|---|
| $[\![ F ]\!]$ | $D_0$ | $\frac23 D_1$ | $\frac13 D_1$ | $\frac13 D_2$ | $\frac23 D_2$ | $D_3$ |

Ngoài ra, trung bình $[\![ e ]\!]$ là đồ thị $K_2$, với hệ số 1. Ta viết $\rho$ cho $K_2$ khi xem $K_2$ như một phần tử của $\mathcal{A}^\emptyset$, vì $\varphi(K_2)$ là mật độ cạnh.
:::

Với một đồ thị $G$ và một đơn ánh ngẫu nhiên $\Theta \colon [k] \to V(G)$, trong đó mọi ánh xạ đều đồng khả năng, gọi $X_F$ là số ngẫu nhiên
$$ X_F = p(F; (G, \Theta)) \text{ nếu } (G, \Theta) \text{ là một cờ kiểu } \sigma\text{, và } X_F = 0 \text{ nếu không} . $$ {#eq:flga-random-roots}

::: lemma lem:flga-average (Trung bình của cờ là một giá trị trung bình)
Cho $F = (M, \theta)$ là một cờ kiểu $\sigma$ cỡ $\ell$, và giả sử $G \in \mathcal{G}$ có $n \ge \ell$ đỉnh. Khi đó $\mathbb{E}\, X_F = q_\sigma(F)\, p(M; G)$.
:::

::: proof
Sau khi chọn $\Theta$, chọn một tập ngẫu nhiên $S$ gồm $\ell - k$ đỉnh khác, và đặt $U = S \cup \Theta([k])$. Nếu các đỉnh gốc không sinh ra $\sigma$, thì $(G[U], \Theta)$ không phải là một cờ kiểu $\sigma$. Do đó $\mathbb{E}\, X_F$ là xác suất để $(G[U], \Theta)$ là một cờ đẳng cấu với $F$. Bây giờ xét cùng cách chọn đó theo thứ tự ngược lại. Mọi tập $U$ gồm $\ell$ đỉnh đều đồng khả năng, và với một tập $U$ cho trước, mọi đơn ánh từ $[k]$ vào $U$ đều đồng khả năng. Để có cờ $F$, ta cần $G[U] \cong M$, và biến cố này có xác suất $p(M; G)$. Khi đó $\Theta$ là một ánh xạ tốt với xác suất $q_\sigma(F)$.
:::

::: corollary cor:flga-average-defined (Phép lấy trung bình tương thích với các hệ thức)
Ánh xạ $f \mapsto [\![ f ]\!]_\sigma$ là một ánh xạ tuyến tính được định nghĩa đúng đắn từ $\mathcal{A}^\sigma$ vào $\mathcal{A}^\emptyset$.
:::

::: proof
Ta phải chứng minh rằng phần tử @eq:flga-relations có trung bình bằng 0. Viết $F = (M_0, \theta_0)$, và giả sử $G \in \mathcal{G}$ có $m$ đỉnh. Theo @lem:flga-chain, ta có $X_F = \sum_N p(F; N)\, X_N$ với mọi cách chọn các đỉnh gốc, trong đó $N \in \mathcal{F}^\sigma_m$. (Nếu các đỉnh gốc không sinh ra $\sigma$, cả hai vế đều bằng 0.) Ta lấy giá trị trung bình và dùng @lem:flga-average. Với một cờ $N$ cỡ $m$ có đồ thị $M_N$, mật độ $p(M_N; G)$ bằng 1 nếu $G \cong M_N$ và bằng 0 nếu ngược lại. Do đó
$$ q_\sigma(F)\, p(M_0; G) = \sum_{N :\, M_N \cong G} p(F; N)\, q_\sigma(N) . $$
Nhân với $G$ và cộng lại theo mọi $G \in \mathcal{F}^\emptyset_m$. Vế trái trở thành $q_\sigma(F) M_0$ trong $\mathcal{A}^\emptyset$. Vế phải trở thành $\sum_N p(F; N) [\![ N ]\!]_\sigma$.
:::

::: pitfall pit:flga-average-product (Trung bình không có tính nhân)
Nói chung $[\![ fg ]\!] \ne [\![ f ]\!] \cdot [\![ g ]\!]$: giá trị trung bình của một tích không phải là tích của các giá trị trung bình. Ngoài ra, trung bình của phần tử đơn vị không phải lúc nào cũng bằng 1. Trung bình đó là xác suất để các đỉnh gốc ngẫu nhiên sinh ra $\sigma$ theo đúng thứ tự. Với kiểu có một cạnh, trung bình này là $\rho$. Với kiểu có các đỉnh $1, 2, 3$ và cạnh $12$, trung bình này là $\frac13 D_1$, vì hai trong sáu đơn ánh là tốt.
:::

## Trung bình của một bình phương

Với $h = \sum_M c_M M$ trong $\mathbb{R}\mathcal{F}^\emptyset$ và một đồ thị $G$ có đủ nhiều đỉnh, ta viết $p(h; G) = \sum_M c_M\, p(M; G)$.

::: theorem thm:flga-cauchy-schwarz (Bất đẳng thức Cauchy-Schwarz cho trung bình)
Cho $\sigma$ là một kiểu cỡ $k$.

1. Cho $f = \sum_F a_F F$ là một tổ hợp của các cờ kiểu $\sigma$ có cùng một cỡ $\ell$. Giả sử $m \ge 2\ell - k$, và giả sử $G \in \mathcal{G}$ có $n \ge m$ đỉnh, với $n > k$. Nếu $f^2$ được viết bằng các cờ cỡ $m$ như trong @eq:flga-product, thì
$$ p([\![ f^2 ]\!]_\sigma; G) \ge - \frac{(\ell - k)^2}{n - k} \Bigl( \sum_F \lvert a_F \rvert \Bigr)^2 . $$ {#eq:flga-square-error}
2. Cho $\varphi \colon \mathcal{A}^\emptyset \to \mathbb{R}$ là giới hạn của một dãy đồ thị trong $\mathcal{G}$. Khi đó với mọi $f, g \in \mathcal{A}^\sigma$
$$ \varphi([\![ f^2 ]\!]_\sigma) \ge 0 \qquad \text{và} \qquad \varphi([\![ fg ]\!]_\sigma)^2 \le \varphi([\![ f^2 ]\!]_\sigma)\, \varphi([\![ g^2 ]\!]_\sigma) . $$ {#eq:flga-cauchy-schwarz}
:::

::: proof
Kế hoạch: với mỗi cách chọn các đỉnh gốc trong $G$, số $X = \sum_F a_F X_F$ có bình phương không âm. Ta so sánh $X^2$ với mật độ của $f^2$ bằng bổ đề về tích, rồi lấy giá trị trung bình.

*Phần 1.* Gọi $\Theta$ là một đơn ánh ngẫu nhiên từ $[k]$ vào $V(G)$. Nếu $(G, \Theta)$ là một cờ kiểu $\sigma$, đặt
$$ X = \sum_F a_F\, p(F; (G, \Theta)) , \qquad Y = \sum_{F, F'} a_F a_{F'}\, p(F, F'; (G, \Theta)) . $$
Nếu không, đặt $X = Y = 0$. Theo @lem:flga-product, mỗi số hạng của $X^2$ sai khác số hạng tương ứng của $Y$ không quá $\lvert a_F a_{F'} \rvert \frac{(\ell - k)^2}{n - k}$. Do đó
$$ Y \ge X^2 - \frac{(\ell - k)^2}{n - k} \sum_{F, F'} \lvert a_F a_{F'} \rvert \ge - \frac{(\ell - k)^2}{n - k} \Bigl( \sum_F \lvert a_F \rvert \Bigr)^2 . $$

Còn phải chứng minh rằng $\mathbb{E}\, Y = p([\![ f^2 ]\!]; G)$. Theo @eq:flga-chain-pairs, ta có $Y = \sum_{F, F'} a_F a_{F'} \sum_N p(F, F'; N) X_N$, trong đó $N$ chạy trên $\mathcal{F}^\sigma_m$ và $X_N$ là số trong @eq:flga-random-roots. Các hệ số này chính là các hệ số của $f^2$ trong @eq:flga-product. Theo @lem:flga-average, giá trị trung bình của $X_N$ là $p([\![ N ]\!]; G)$, và khẳng định suy ra từ tính tuyến tính.

*Phần 2.* Theo quy tắc dây chuyền, ta có thể viết $f$ và $g$ bằng các cờ có cùng một cỡ $\ell$. Cho $G_1, G_2, \dots$ là một dãy đồ thị có giới hạn $\varphi$. Áp dụng phần 1 với $G = G_i$ và cho $i \to \infty$, ta được bất đẳng thức thứ nhất, vì vế phải của @eq:flga-square-error tiến tới 0.

Bây giờ áp dụng bất đẳng thức đó cho $f + tg$ với một số thực $t$. Tích và phép lấy trung bình đều tuyến tính, nên
$$ \varphi([\![ f^2 ]\!]) + 2t\, \varphi([\![ fg ]\!]) + t^2 \varphi([\![ g^2 ]\!]) \ge 0 \qquad \text{với mọi } t \in \mathbb{R} . $$
Nếu $\varphi([\![ g^2 ]\!]) > 0$, đặt $t = -\varphi([\![ fg ]\!]) / \varphi([\![ g^2 ]\!])$ và nhân với $\varphi([\![ g^2 ]\!])$. Nếu $\varphi([\![ g^2 ]\!]) = 0$, vế trái là một hàm tuyến tính của $t$ không bao giờ âm, nên $\varphi([\![ fg ]\!]) = 0$.
:::

Với $g = 1_\sigma$ và $\sigma = 1$, ta có $[\![ 1_\sigma ]\!] = 1$. Do đó @eq:flga-cauchy-schwarz trở thành $\varphi([\![ f ]\!])^2 \le \varphi([\![ f^2 ]\!])$. Bình phương của giá trị trung bình không vượt quá giá trị trung bình của bình phương, như trong @sec:flga-opening.

## Định lý Mantel và định lý Goodman, mỗi định lý một dòng

Từ nay, ta viết một bất đẳng thức giữa các phần tử của $\mathcal{A}^\emptyset$, chẳng hạn $f \ge 0$, nếu $\varphi(f) \ge 0$ với mọi giới hạn $\varphi$ của một dãy đồ thị trong lớp. Lấy $\sigma = 1$ và xét bình phương của $\bar e - e = 1_\sigma - 2e$. Theo @eq:flga-edge-products và @ex:flga-average-table, ta có

$$ [\![ (1_\sigma - 2e)^2 ]\!] = [\![ \alpha_0 + \alpha_2 - \alpha_1 - \alpha_4 + \alpha_3 + \alpha_5 ]\!] = D_0 - \tfrac13 D_1 - \tfrac13 D_2 + D_3 . $$ {#eq:flga-one-square}

::: example ex:flga-mantel (Định lý Mantel)
Cho $\mathcal{G}$ là lớp các đồ thị không chứa tam giác, nên không có $D_3$. Ta có $1 = D_0 + D_1 + D_2$ và $\rho = \frac13 D_1 + \frac23 D_2$. So sánh các hệ số của $D_0$, $D_1$ và $D_2$ ở hai vế của
$$ \tfrac12 = \rho + \tfrac12 [\![ (1_\sigma - 2e)^2 ]\!] + \tfrac13 D_1 . $$ {#eq:flga-mantel}
Ở vế phải, các hệ số đó là $\frac12$, rồi $\frac13 - \frac16 + \frac13 = \frac12$, và $\frac23 - \frac16 = \frac12$. Do đó đồng nhất thức này đúng. Theo @thm:flga-cauchy-schwarz, trung bình của bình phương lớn hơn hoặc bằng 0, và ta có $D_1 \ge 0$. Do đó $\rho \le \frac12$. Bất đẳng thức này nói rằng một đồ thị không chứa tam giác có $n$ đỉnh có không quá $(\frac12 + o(1)) \binom n2$ cạnh.

Đồng nhất thức còn cho ta nhiều hơn thế. Nếu một giới hạn có $\rho = \frac12$, thì cả $D_1$ lẫn trung bình của bình phương đều bằng 0. Do đó hầu hết các bậc đều gần $\frac n2$, như trong $K_{n/2, n/2}$.
:::

::: theorem thm:flga-goodman (Goodman)
1. Trong lớp mọi đồ thị, ta có $D_0 + D_3 \ge \frac14$.
2. Giả sử các cạnh của $K_n$, với $n \ge 1$, được tô bằng hai màu. Khi đó có ít nhất là $\frac{1}{24} n (n - 1)(n - 5)$ tam giác đơn sắc.
:::

::: proof
Với phần 1, dùng @eq:flga-one-square và $1 = D_0 + D_1 + D_2 + D_3$. So sánh các hệ số, ta được
$$ D_0 + D_3 - \tfrac14 = \tfrac34 [\![ (1_\sigma - 2e)^2 ]\!] . $$ {#eq:flga-goodman}
Với $D_0$ và $D_3$, cả hai vế đều có hệ số $\frac34$, còn với $D_1$ và $D_2$, cả hai vế đều có hệ số $-\frac14$. Theo @thm:flga-cauchy-schwarz, vế phải lớn hơn hoặc bằng 0.

Với phần 2, gọi $G$ là đồ thị gồm các cạnh có màu thứ nhất, và gọi $d(v)$ là các bậc của $G$. Một tam giác có hai màu có đúng hai đỉnh mà tại đó cả hai màu gặp nhau. Số cặp cạnh khác màu tại $v$ là $d(v)(n - 1 - d(v)) \le \frac14 (n - 1)^2$. Do đó số tam giác đơn sắc là
$$ \binom n3 - \frac12 \sum_v d(v) (n - 1 - d(v)) \ge \binom n3 - \frac{n (n-1)^2}{8} = \frac{n (n-1)(n-5)}{24} . $$ {#eq:flga-goodman-count}
:::

Đây là **định lý Goodman** [@goodman1959]. Cả hai phần đều nói rằng ít nhất khoảng một phần tư số tam giác là đơn sắc. Kết quả này là tốt nhất có thể: trong $K_{t,t}$, ba đỉnh của một tam giác đơn sắc phải nằm trong cùng một phần, nên $D_0 + D_3$ tiến tới $2 \cdot \frac18 = \frac14$. Với $n$ nhỏ, các con số trong phần 2 cần được xử lý cẩn thận hơn: xem @exr:flga-goodman-small.

::: check chk:flga-averaging
1. Tìm $q_\sigma(F)$ cho kiểu có hai đỉnh kề nhau và cờ trong đó đỉnh thứ ba chỉ kề với đỉnh gốc 1.
2. Chứng minh rằng $[\![ 1_\sigma - 2e ]\!] = 1 - 2\rho$ với $\sigma = 1$, và rằng $D_0 - \frac13 D_1 - \frac13 D_2 + D_3 \ge (1 - 2\rho)^2$.
3. Với những đồ thị $G$ nào thì giới hạn của $D_0 + D_3$ bằng $\frac14$: các chu trình $C_n$, các đồ thị $K_{t,2t}$, hay các đồ thị $K_t \cup K_t$?
:::
