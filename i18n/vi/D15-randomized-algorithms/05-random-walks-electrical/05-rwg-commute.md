---
title: "Thời gian khứ hồi"
source: content/D15-randomized-algorithms/05-random-walks-electrical/05-rwg-commute.md
source_hash: "ece12280"
translator: agent
reviewed_by: ""
---

Bây giờ ta chứng minh điều mà @sec:rwg-opening đã thấy trên $C_4$. Trong mục này, đồ thị $G$ là đơn, như trong @sec:rwg-walks, và mỗi cạnh có điện trở $1$. Vậy $L = D - A$, và $(L\varphi)(x) = d(x)\varphi(x) - \sum_{y \sim x}\varphi(y)$.

::: theorem thm:rwg-commute-time (Thời gian khứ hồi và điện trở) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Với mọi đỉnh $u$ và $v$ của $G$,
$$ C(u, v) = H(u, v) + H(v, u) = 2m\,R(u, v) . $$ {#eq:rwg-commute}
:::

Đẳng thức này là của Chandra, Raghavan, Ruzzo, Smolensky và Tiwari [@chandraetal1996]. Chứng minh có bốn bước.

1. Đưa một dòng điện $d(x)$ vào mỗi đỉnh $x$ và lấy $2m$ ra tại $v$. Các thời gian chạm $H(x, v)$ là các điện thế của dòng điện này.
2. Làm như vậy với $u$ thay cho $v$.
3. Trừ hệ thứ hai khỏi hệ thứ nhất. Kết quả là một dòng điện $2m$ từ $u$ tới $v$.
4. Độ sụt điện thế của nó từ $u$ tới $v$ là $C(u, v)$, nên $R(u, v) = C(u, v)/2m$.

::: proof
Với $u = v$, cả hai vế là $0$. Cho $u \ne v$. Nhân @eq:rwg-first-step với $d(x)$: với $x \ne v$, ta được $(Lh)(x) = d(x)h(x) - \sum_{y \sim x} h(y) = d(x)$. Với mọi hàm $f$, ta có $\sum_x (Lf)(x) = 0$, như trong chứng minh của @lem:rwg-current. Do đó $(Lh)(v) = -\sum_{x \ne v} d(x) = d(v) - 2m$. Vậy $Lh = d - 2m\,\mathbf{1}_v$, trong đó $d$ là vectơ các bậc. Tương tự, $g(x) = H(x, u)$ thỏa mãn $Lg = d - 2m\,\mathbf{1}_u$. Hãy trừ hai phương trình. Vectơ $d$ triệt tiêu, và $L(h - g) = 2m(\mathbf{1}_u - \mathbf{1}_v)$. Đặt $\varphi = (h - g)/2m$. Khi đó $L\varphi = \mathbf{1}_u - \mathbf{1}_v$, nên theo @eq:rwg-node-law, luồng $i(x, y) = \varphi(x) - \varphi(y)$ là một dòng điện đơn vị từ $u$ tới $v$ với điện thế $\varphi$. Theo @def:rwg-effective-resistance,
$$ R(u, v) = \varphi(u) - \varphi(v) = \frac{(H(u, v) - 0) - (0 - H(v, u))}{2m} = \frac{C(u, v)}{2m} , $$
vì $h(u) = H(u, v)$, $g(u) = 0$, $h(v) = 0$ và $g(v) = H(v, u)$.
:::

Điều này giải thích các số $8$ và $5$ của @sec:rwg-opening.

Hàm Green $G_v(u, u)$ là số lần thăm $u$ trung bình trước thời điểm $\tau_v$, trong đó lần thăm tại thời điểm $0$ cũng được tính.

::: proposition prop:rwg-green (Hàm Green) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Cho $u \ne v$, và cho $p = \mathbb{P}_u(\tau_v < \tau_u^+)$ là xác suất để bước ngẫu nhiên từ $u$ tới được $v$ trước khi quay lại $u$. Khi đó $p = 1/(d(u)R(u, v))$ và $G_v(u, u) = 1/p = d(u)R(u, v)$.
:::

::: proof
Đặt $\psi(x) = \mathbb{P}_x(\tau_u < \tau_v)$. Khi đó $\psi(u) = 1$ và $\psi(v) = 0$. Với $x \ne u, v$, một bước đầu cho $\psi(x) = \frac{1}{d(x)}\sum_{y \sim x}\psi(y)$. Vậy luồng $\theta(x, y) = \psi(x) - \psi(y)$ có độ phân kỳ $0$ tại mỗi $x \ne u, v$ theo @eq:rwg-node-law. Một bước đầu từ $u$ cho $\mathbb{P}_u(\tau_u^+ < \tau_v) = \frac{1}{d(u)}\sum_{y \sim u}\psi(y)$, vì $\psi(v) = 0$. Vậy $\operatorname{div}\theta(u) = \sum_{y \sim u}(1 - \psi(y)) = d(u)(1 - \mathbb{P}_u(\tau_u^+ < \tau_v)) = d(u)p$. Tổng của mọi độ phân kỳ là $0$, nên $\operatorname{div}\theta(v) = -d(u)p$. Ở đây $p > 0$, vì bước ngẫu nhiên có thể đi từ $u$ tới $v$ dọc theo một đường đi ngắn nhất, và đường này không quay lại $u$. Vậy $\theta/(d(u)p)$ là dòng điện đơn vị, với điện thế $\psi/(d(u)p)$. Độ sụt của nó là $R(u, v) = (\psi(u) - \psi(v))/(d(u)p) = 1/(d(u)p)$.

Tại mỗi lần thăm $u$ trước $\tau_v$, bước ngẫu nhiên bắt đầu lại từ đầu, theo tính Markov mạnh (@thm:mkv-strong-markov). Nó tới $v$ trước lần thăm tiếp theo với xác suất $p$. Vậy số lần thăm có phân phối hình học, $\mathbb{P}(N \ge j) = (1 - p)^{j-1}$ với $j \ge 1$, và $G_v(u, u) = \mathbb{E}_u N = 1/p$.
:::

## Phương pháp Matthews

Thời gian khứ hồi kiểm soát thời gian phủ từ cả hai phía. Đặt $R_{\max} = \max_{x, y} R(x, y)$ và $h_{\max} = \max_{x \ne y} H(x, y)$. Phần 1 dưới đây dùng một thứ tự ngẫu nhiên của các đỉnh; nó là **cận Matthews** [@matthews1988]. Phần 2 là của Chandra và các cộng sự [@chandraetal1996].

::: theorem thm:rwg-matthews (Các cận Matthews) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Cho $G$ có $n \ge 2$ đỉnh, và cho $u$ là một đỉnh.

1. $t_{\mathrm{cov}}(u) \le h_{\max} H_{n-1}$, trong đó $H_{n-1} = 1 + \frac{1}{2} + \dots + \frac{1}{n-1}$.
2. $m R_{\max} \le t_{\mathrm{cov}}(G) \le 2m R_{\max} H_{n-1}$.
:::

::: proof
Phần 1. Cho $\sigma = (s_1, \dots, s_{n-1})$ là một thứ tự ngẫu nhiên đều của các đỉnh khác $u$, độc lập với bước ngẫu nhiên. Đặt $T_0 = 0$, và gọi $T_k$ là thời điểm đầu tiên mà $s_1, \dots, s_k$ đều đã được thăm. Khi đó $T_{n-1} = \tau_{\mathrm{cov}}$. Gọi $B_k$ là biến cố $s_k$ chưa được thăm cho tới thời điểm $T_{k-1}$.

Cố định một thứ tự $s$, và lấy điều kiện $\sigma = s$. Khi đó mỗi $T_k$ là một thời điểm dừng của bước ngẫu nhiên, và $B_k$ được xác định bởi bước ngẫu nhiên cho tới $T_{k-1}$. Bên ngoài $B_k$, ta có $T_k = T_{k-1}$. Trên $B_k$, thời điểm $T_k$ là lần thăm $s_k$ đầu tiên sau $T_{k-1}$. Theo tính Markov mạnh tại $T_{k-1}$,
$$ \mathbb{E}_u\bigl[T_k - T_{k-1} \bigm| \sigma = s\bigr] = \mathbb{E}_u\bigl[\mathbf{1}_{B_k} H(X_{T_{k-1}}, s_k) \bigm| \sigma = s\bigr] \le h_{\max}\,\mathbb{P}(B_k \mid \sigma = s) . $$
Lấy trung bình theo $s$: $\mathbb{E}_u[T_k - T_{k-1}] \le h_{\max}\mathbb{P}(B_k)$. Bây giờ hãy cố định quỹ đạo của bước ngẫu nhiên, quỹ đạo này thăm mọi đỉnh với xác suất $1$. Biến cố $B_k$ nói rằng $s_k$ là đỉnh cuối cùng trong số $s_1, \dots, s_k$ được thăm lần đầu. Thứ tự $\sigma$ là đều và độc lập với bước ngẫu nhiên, nên mỗi đỉnh trong $s_1, \dots, s_k$ là đỉnh cuối cùng này với cùng một khả năng. Vậy $\mathbb{P}(B_k) = 1/k$. Lấy tổng theo $k$, $t_{\mathrm{cov}}(u) = \sum_{k=1}^{n-1}\mathbb{E}_u[T_k - T_{k-1}] \le h_{\max}H_{n-1}$.

Phần 2. Với mọi $x \ne y$, thời gian phủ từ $x$ ít nhất là $H(x, y)$, và thời gian phủ từ $y$ ít nhất là $H(y, x)$. Vậy theo @thm:rwg-commute-time, $t_{\mathrm{cov}}(G) \ge \max(H(x, y), H(y, x)) \ge \frac{1}{2}C(x, y) = mR(x, y)$. Hãy lấy $R(x, y)$ lớn nhất. Với cận trên, $h_{\max} \le \max_{x \ne y} C(x, y) = 2mR_{\max}$, rồi áp dụng phần 1.
:::

Trên $K_n$, ta có $h_{\max} = n - 1$, nên phần 1 cho đúng giá trị chính xác $(n - 1)H_{n-1}$ của @ex:rwg-complete.

## Đồ thị kẹo mút

Một thời gian chạm có thể lớn đến đâu trên một đồ thị có $n$ đỉnh? @prop:rwg-cover-upper cho $H(u, v) \le 2m(n - 1) < n^3$. Các đồ thị xấu nhất trông giống một cây kẹo mút. Với các số nguyên $k \ge 2$ và $l \ge 1$, **đồ thị kẹo mút** $\operatorname{Lol}(k, l)$ có một clique trên các đỉnh $0, \dots, k - 1$ và một đường đi $k - 1, k, \dots, k + l - 1$. Vậy nó có $n = k + l$ đỉnh và $\binom{k}{2} + l$ cạnh. Clique gặp đường đi tại đỉnh $k - 1$, và $z = k + l - 1$ là đầu xa của đường đi.

Ta dùng một cầu $ab$, tức là một cạnh mà khi bỏ nó đi thì $G$ tách thành hai phần. Gọi $A$ là phần chứa $a$, có $m_A$ cạnh. Khi đó
$$ H(a, b) = 2m_A + 1 . $$ {#eq:rwg-cut-edge}
Để thấy điều này, hãy thêm cạnh $ab$ vào phần $A$; ta được một đồ thị $G_A$ trong đó $b$ là một lá. Trước khi tới $b$, bước ngẫu nhiên trên $G$ từ $a$ ở lại trong $A$, và ở đó nó di chuyển như bước ngẫu nhiên trên $G_A$. Trong $G_A$, thời gian quay lại trung bình của $b$ là $2(m_A + 1)$ theo @prop:rwg-stationary, và nó gồm một bước tới $a$ cộng với $H(a, b)$.

::: example ex:rwg-lollipop (Đồ thị kẹo mút có $9$ đỉnh)
Xét $\operatorname{Lol}(6, 3)$ của @fig:rwg-lollipop, với clique $0, \dots, 5$ và đường đi $5, 6, 7, 8$. Hãy bắt đầu ở đỉnh $0$ của clique và nhắm tới đầu xa $z = 8$. Trước hết bước ngẫu nhiên tới chỗ nối $5$; bên trong $K_6$, việc này mất trung bình $5$ bước, vì mỗi bước chạm $5$ với xác suất $\frac{1}{5}$. Sau đó nó đi qua các cầu $56$, $67$ và $78$. Theo @eq:rwg-cut-edge với $m_A = 15$, $16$ và $17$, các cầu này mất $31$, $33$ và $35$ bước. Vậy $H(0, 8) = 5 + 31 + 33 + 35 = 104$. Đường về thì nhanh: $H(8, 0) = 16$. Để kiểm tra, $m = 18$ và $R(0, 8) = 3 + \frac{1}{3}$, theo quy tắc mắc nối tiếp và @ex:rwg-complete-resistance, nên $C(0, 8) = 2 \cdot 18 \cdot \frac{10}{3} = 120 = 104 + 16$.
:::

::: figure fig:rwg-lollipop {fig=d15-rwg-lollipop width=0.75}
Đồ thị kẹo mút $\operatorname{Lol}(6, 3)$: clique $K_6$ trên $0, \dots, 5$ và đường đi $5, 6, 7, 8$. Người đi bộ bắt đầu ở $0$. Mỗi cạnh của đường đi mang thời gian trung bình để đi qua nó từ trái sang phải, là $31$, $33$ và $35$; thời gian trung bình từ $0$ tới $8$ là $104$.
:::

Tổng quát, cùng phép đếm đó cho, khi bắt đầu ở một đỉnh của clique khác $k - 1$,
$$ H(0, z) = (k - 1) + \sum_{j=0}^{l-1}(k(k - 1) + 2j + 1) = (k - 1) + l\,k(k - 1) + l^2 . $$ {#eq:rwg-lollipop}
Từ chỗ nối $k - 1$ thì không có số hạng đầu tiên $k - 1$. Với $n = 9$, $15$ và $30$, các đồ thị kẹo mút tốt nhất là $\operatorname{Lol}(6, 3)$, $\operatorname{Lol}(10, 5)$ và $\operatorname{Lol}(20, 10)$, với các thời gian chạm $104$, $484$ và $3919$. Với $k$ gần $2n/3$, số hạng chính $lk^2$ gần bằng $4n^3/27$.

Brightwell và Winkler chứng minh rằng thời gian chạm lớn nhất trong mọi đồ thị liên thông có $n$ đỉnh đạt được ở một đồ thị kẹo mút mà clique của nó có $\lfloor (2n + 1)/3 \rfloor$ đỉnh [@brightwellwinkler1990]. Các chương trình của chúng tôi kiểm tra điều này với $n \le 8$ trên mọi đồ thị liên thông (@exr:rwg-max-hitting), và trên mọi đồ thị kẹo mút với $n \le 30$.

::: check chk:rwg-commute

1. Hãy dùng @thm:rwg-commute-time và @ex:rwg-network để tìm thời gian khứ hồi giữa $0$ và $4$ trong mạng đó.
:::
