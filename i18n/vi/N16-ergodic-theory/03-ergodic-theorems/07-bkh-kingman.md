---
title: "Các dãy dưới cộng tính"
source: content/N16-ergodic-theory/03-ergodic-theorems/07-bkh-kingman.md
source_hash: "8637b4b7"
translator: agent
reviewed_by: ""
---

Lôgarit của chuẩn của một tích các ma trận nhiều nhất là tổng các lôgarit của các chuẩn. Nhiều đại lượng dọc theo một quỹ đạo thuộc loại này, và chúng cũng có trung bình.

## Bổ đề Fekete

::: definition def:bkh-subadditive (Dãy dưới cộng tính)
Một **dãy dưới cộng tính** các số là một dãy $a_1, a_2, \dots$ trong $[-\infty, \infty)$ có $a_{m+n} \le a_m + a_n$ với mọi $m, n \ge 1$. Một dãy dưới cộng tính các hàm trên một hệ là một dãy các hàm đo được $g_1, g_2, \dots : X \to [-\infty, \infty)$ có
$$ g_{m+n} \le g_m + g_n \circ T^m \quad \text{hầu khắp nơi, với mọi } m, n \ge 1 . $$ {#eq:bkh-subadditive}
:::

Nếu $g_n = S_n f$, thì @eq:bkh-subadditive đúng với dấu bằng theo @eq:bkh-cocycle.

::: lemma lem:bkh-fekete (Bổ đề Fekete)
Nếu $(a_n)$ dưới cộng tính, thì $\frac{a_n}{n}$ dần tới $\inf_{k \ge 1} \frac{a_k}{k}$, là một số hoặc $-\infty$.
:::

::: proof
Cho $k \ge 1$. Viết $n = qk + r$ với $1 \le r \le k$. Khi đó $a_n \le q a_k + a_r$. Trước hết giả sử mọi $a_r$ đều hữu hạn. Khi $n \to \infty$ ta có $\frac qn \to \frac1k$, và $a_r$ chỉ nhận $k$ giá trị. Vậy $\limsup_n \frac{a_n}{n} \le \frac{a_k}{k}$ với mỗi $k$, và do đó $\limsup_n \frac{a_n}{n} \le \inf_k \frac{a_k}{k} \le \liminf_n \frac{a_n}{n}$. Nếu $a_j = -\infty$ với một $j$ nào đó, thì $a_n \le a_j + a_{n-j} = -\infty$ với mọi $n > j$, và cả hai vế là $-\infty$.
:::

## Định lý Kingman

::: theorem thm:bkh-kingman (Định lý ergodic dưới cộng tính)
Cho $(g_n)$ là một dãy dưới cộng tính các hàm trên một hệ, và cho $g_1^+ = \max(g_1, 0)$ khả tích. Khi đó có một hàm $g : X \to [-\infty, \infty)$ với $g \circ T = g$ và $g^+ \in L^1(\mu)$ sao cho
$$ \frac{g_n}{n} \to g \quad \text{hầu khắp nơi} , \qquad \int g \, d\mu = \lim_{n \to \infty} \frac1n \int g_n \, d\mu = \inf_{n \ge 1} \frac1n \int g_n \, d\mu . $$ {#eq:bkh-kingman}
Giá trị chung $\gamma$ trong @eq:bkh-kingman có thể là $-\infty$. Nếu $\gamma > -\infty$, thì ta cũng có $\frac{g_n}{n} \to g$ trong $L^1$. Nếu hệ là ergodic, thì $g = \gamma$ hầu khắp nơi.
:::

Đây là **định lý ergodic dưới cộng tính** của Kingman. Chứng minh theo Steele [@steele1989]. Ý tưởng là cắt một quỹ đạo dài thành các mảnh mà trên đó $g_l$ nhỏ gần bằng mức giới hạn dưới của nó cho phép.

::: proof
*Đưa về trường hợp $g_n \le 0$.* Theo @eq:bkh-subadditive $g_n \le S_n g_1 \le S_n g_1^+$. Vậy $g_n^+$ khả tích, và các số $a_n = \int g_n \, d\mu$ trong $[-\infty, \infty)$ dưới cộng tính. Theo @lem:bkh-fekete $\frac{a_n}{n} \to \gamma = \inf_n \frac{a_n}{n}$. Đặt $g_n' = g_n - S_n g_1^+$. Dãy này dưới cộng tính, và $g_n' \le 0$ hầu khắp nơi. Sau khi thay đổi trên một tập không, ta có $g_n' \le 0$ khắp nơi. Theo @thm:bkh-birkhoff $\frac1n S_n g_1^+$ hội tụ hầu khắp nơi và trong $L^1$ tới một hàm bất biến khả tích có tích phân $\int g_1^+ \, d\mu$. Vậy từ định lý đối với $(g_n')$ suy ra định lý đối với $(g_n)$. Từ đây trở đi cho $g_n \le 0$ với mọi $n$.

*Giới hạn dưới là bất biến.* Cho $g = \liminf_n \frac{g_n}{n} \in [-\infty, 0]$. Từ $g_{n+1} \le g_1 + g_n \circ T$ ta được $g \le g \circ T$ hầu khắp nơi, vì $g_1 \le 0$. Với mỗi số hữu tỉ $r$, tập $\{ g > r \}$ nằm trong $T^{-1} \{ g > r \}$, sai khác một tập không. Cả hai có cùng độ đo, nên chúng trùng nhau sai khác một tập không, và $g \circ T = g$ hầu khắp nơi. Như trong chứng minh của @lem:bkh-invariant, ta có thể đổi $g$ trên một tập không sao cho $g \circ T = g$ khắp nơi.

*Giới hạn trên.* Cố định $\varepsilon > 0$ và $K > 0$, và đặt $\bar g = \max(g, -K)$. Với $L \ge 1$ đặt
$$ B = B_L = \big\{ x : g_l(x) > l \, (\bar g(x) + \varepsilon) \ \text{ với } 1 \le l \le L \big\} . $$
Các tập $B_L$ giảm theo $L$. Giao của chúng là một tập không, vì $\bar g + \varepsilon > \liminf_l \frac{g_l}{l}$ hầu khắp nơi.

Các điểm $x$ mà có một $T^kx$ vi phạm một trong các bất đẳng thức @eq:bkh-subadditive tạo thành một tập không. Với $x$ bên ngoài tập này và $n > L$ ta cắt $\{0, 1, \dots, n - 1\}$ thành các khối, từ trái sang phải. Giả sử mọi số nhỏ hơn $k$ đều đã dùng. Nếu $k \le n - L$ và $T^kx \notin B$, thì có một $l \le L$ với $g_l(T^kx) \le l \, (\bar g(x) + \varepsilon)$, vì $\bar g(T^kx) = \bar g(x)$. Ta lấy khối $\{k, \dots, k + l - 1\}$ và gọi nó là khối tốt. Trong mọi trường hợp khác ta lấy riêng số $k$. Theo @eq:bkh-subadditive $g_n(x)$ nhiều nhất là tổng các giá trị $g_l(T^kx)$ trên các khối. Các số riêng lẻ đóng góp $g_1(T^kx) \le 0$. Gọi $q$ là tổng độ dài của các khối tốt. Khi đó
$$ g_n(x) \le q \, (\bar g(x) + \varepsilon) \le q \, \bar g(x) + n \varepsilon , \qquad q \ge n - L - S_n 1_B(x) , $$
bởi vì mỗi số riêng lẻ lớn hơn $n - L$ hoặc là một thời điểm có $T^kx \in B$. Vì $-K \le \bar g \le 0$, ta được
$$ g_n(x) \le \big( n - L - S_n 1_B(x) \big) \, \bar g(x) + n \varepsilon \le n \, \bar g(x) + K L + K \, S_n 1_B(x) + n \varepsilon . $$
Chia cho $n$. Theo @thm:bkh-birkhoff, với hầu mọi $x$,
$$ \limsup_{n \to \infty} \frac{g_n(x)}{n} \le \bar g(x) + K \, \mathbb{E}[1_{B_L} \mid \mathcal{I}](x) + \varepsilon . $$
Khi $L \to \infty$ các kỳ vọng có điều kiện giảm, và các tích phân $\mu(B_L)$ của chúng dần tới $0$. Vậy chúng dần tới $0$ hầu khắp nơi. Sau đó cho $\varepsilon \to 0$ và $K \to \infty$ dọc theo các dãy. Điều này cho $\limsup_n \frac{g_n}{n} \le g$ hầu khắp nơi, và giới hạn tồn tại.

*Tích phân.* Theo bổ đề Fatou cho các hàm $-\frac{g_n}{n} \ge 0$ ta có $\int g \, d\mu \ge \gamma$. Với chiều kia, cố định $m$ và $K > 0$, và đặt $u = \max(g_m, -K)$. Hàm $u$ này bị chặn, và $g_{nm} \le \sum_{j=0}^{n-1} u \circ T^{jm}$. Ánh xạ $T^m$ bảo toàn $\mu$. Theo @thm:bkh-birkhoff cho $T^m$ các trung bình $\frac1n \sum_{j<n} u \circ T^{jm}$ hội tụ hầu khắp nơi tới một hàm có tích phân $\int u \, d\mu$. Vậy $m \int g \, d\mu \le \int \max(g_m, -K) \, d\mu$. Cho $K \to \infty$. Theo định lý hội tụ đơn điệu $m \int g \, d\mu \le a_m$ với mỗi $m$, nên $\int g \, d\mu \le \gamma$.

*Sự hội tụ trong $L^1$.* Cho $\gamma > -\infty$. Đặt $u_n = -\frac{g_n}{n} \ge 0$ và $u = -g$. Khi đó $u_n \to u$ hầu khắp nơi và $\int u_n \, d\mu \to \int u \, d\mu < \infty$. Ta có
$$ \int \lvert u_n - u \rvert \, d\mu = \int (u_n - u) \, d\mu + 2 \int (u - u_n)^+ \, d\mu , $$
trong đó cả hai số hạng đều hữu hạn. Số hạng thứ hai dần tới $0$ theo định lý hội tụ bị trội, vì $0 \le (u - u_n)^+ \le u$.

*Trường hợp ergodic.* Trong một hệ ergodic, hàm bất biến $g$ là hằng hầu khắp nơi. Hằng số đó là $\int g \, d\mu = \gamma$, kể cả khi $\gamma = -\infty$.
:::

Nếu $g_1$ khả tích và $g_n = S_n g_1$, thì định lý này lại là @thm:bkh-birkhoff.

## Tích các ma trận ngẫu nhiên

Cho $M : X \to \mathbb{R}^{d \times d}$ đo được. Dọc theo quỹ đạo của $x$ ta nhân các ma trận, mỗi ma trận mới nhân từ bên trái:
$$ M^{(n)}(x) = M(T^{n-1}x) \cdots M(Tx) \, M(x) . $$ {#eq:bkh-product}
Cho $\lVert \cdot \rVert$ là chuẩn toán tử, $\log 0 = -\infty$ và $\log^+ t = \max(\log t, 0)$.

::: corollary cor:bkh-furstenberg-kesten (Độ tăng của tích các ma trận)
Cho $\log^+ \lVert M \rVert$ khả tích. Khi đó giới hạn
$$ \lambda(x) = \lim_{n \to \infty} \frac1n \log \lVert M^{(n)}(x) \rVert \in [-\infty, \infty) $$ {#eq:bkh-exponent}
tồn tại với hầu mọi $x$, và $\lambda \circ T = \lambda$ hầu khắp nơi. Nếu hệ là ergodic, thì $\lambda$ là hằng hầu khắp nơi, và
$$ \lambda = \inf_{n \ge 1} \frac1n \int \log \lVert M^{(n)} \rVert \, d\mu . $$ {#eq:bkh-exponent-inf}
:::

::: proof
Đặt $g_n = \log \lVert M^{(n)} \rVert$. Theo @eq:bkh-product $M^{(m+n)}(x) = M^{(n)}(T^m x) \, M^{(m)}(x)$. Chuẩn toán tử của một tích nhiều nhất là tích các chuẩn, nên @eq:bkh-subadditive đúng. Hàm $g_1^+ = \log^+ \lVert M \rVert$ khả tích. Áp dụng @thm:bkh-kingman.
:::

Hằng số $\lambda$ của một hệ ergodic là **số mũ Lyapunov lớn nhất** của tích. Một chuẩn khác làm $\log \lVert M^{(n)} \rVert$ thay đổi nhiều nhất một hằng số, nên $\lambda$ là như nhau cho mỗi chuẩn. Trong một hệ không ergodic, $\lambda(x)$ có thể phụ thuộc vào $x$, như trong @ex:bkh-two-parts. Furstenberg và Kesten chứng minh định lý này năm 1960 [@furstenbergkesten1960], trước khi định lý Kingman được biết đến [@kingman1968]. Với các ma trận độc lập có cùng một phân phối, hệ là phép dịch của @cor:bkh-strong-law với các ma trận thay cho các số, và nó là ergodic.

::: example ex:bkh-fibonacci (Các số Fibonacci ngẫu nhiên)
Cho $x_{n+1} = x_n \pm x_{n-1}$ với một lần tung đồng xu cân đối cho mỗi dấu. Khi đó
$$ \begin{pmatrix} x_{n+1} \\ x_n \end{pmatrix} = \begin{pmatrix} 1 & \pm 1 \\ 1 & 0 \end{pmatrix} \begin{pmatrix} x_n \\ x_{n-1} \end{pmatrix} . $$
Mọi ma trận $M^{(n)}$ có định thức $\pm 1$, nên $\lVert M^{(n)} \rVert \ge 1$ và $\lambda \ge 0$. Theo @eq:bkh-exponent-inf mỗi $n$ cho một cận trên của $\lambda$, là một trung bình trên $2^n$ tích. Các cận với $n = 1, 5, 10, 20$ là $0.4812$, $0.2380$, $0.1880$ và $0.1587$. Viswanath [@viswanath2000] tính được $e^\lambda = 1.13198824\ldots$ với một cận cho mọi sai số. Vậy $\lambda = 0.1239755\ldots$, và các cận tiến chậm tới nó. @fig:bkh-kingman cho thấy năm tích ngẫu nhiên.
:::

::: figure fig:bkh-kingman {fig=n16-bkh-kingman width=0.95}
Các số $\frac1n \log \lVert M^{(n)} \rVert$ của năm tích ngẫu nhiên của các ma trận trong @ex:bkh-fibonacci, với $n$ trên thang lôgarit. Đường nét đứt là $\lambda = 0.12397\ldots$.
:::

Các vectơ $M^{(n)}(x) v$ tăng thế nào với một $v$ cố định? Đó là câu hỏi của định lý Oseledets, định lý tìm ra mọi số mũ của tích. Quyển dự kiến N42 về lý thuyết ergodic trơn chứng minh định lý này.

::: check chk:bkh-kingman
1. Cho $a_n = \sqrt n$. Dãy này có dưới cộng tính không? Giới hạn của $\frac{a_n}{n}$ là gì?
2. Hãy đưa ra một hệ và một dãy dưới cộng tính có $g_1 = 0$ và $\frac{g_n}{n} \to -\infty$ hầu khắp nơi.
3. Cho mọi $M(x)$ là cùng một ma trận $A$. Khi đó $\lambda$ là gì?
:::
