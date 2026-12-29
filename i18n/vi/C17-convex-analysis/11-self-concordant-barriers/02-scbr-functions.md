---
title: "Hàm tự tương hợp"
source: content/C17-convex-analysis/11-self-concordant-barriers/02-scbr-functions.md
source_hash: "14412b41"
translator: agent
reviewed_by: ""
---

Trong C4, một hàm tự tương hợp $\phi$ trên một tập lồi mở $Q \subseteq \mathbb{R}^n$ là một hàm [[convex-function-rn|lồi]] thuộc lớp $C^3$ với $\lvert \psi''' \rvert \le 2 \psi''^{3/2}$ dọc theo mỗi đường thẳng (@def:ipm-self-concordant). Mỗi lần cận này chỉ nói về một hướng. Nó có kiểm soát được đạo hàm bậc ba $D^3 \phi(x)[h_1, h_2, h_3]$ theo ba hướng khác nhau không? Và thước đo của @sec:scbr-opening có giữ mỗi bước ngắn ở bên trong $Q$ không?

Trong chương này $Q \subseteq \mathbb{R}^n$ là một tập lồi mở khác rỗng, và $\phi \colon Q \to \mathbb{R}$ là tự tương hợp. Ta viết $\phi'(x)$ cho gradient, $\phi''(x)$ cho [[hessian-matrix|ma trận Hesse]], và $D^3 \phi(x)[h_1, h_2, h_3]$ cho đạo hàm bậc ba. Với $x \in Q$ và $h \in \mathbb{R}^n$, hàm $\psi(t) = \phi(x + th)$ có $\psi''(0) = \langle \phi''(x) h, h \rangle$ và $\psi'''(0) = D^3 \phi(x)[h, h, h]$.

## Ba hướng

::: lemma lem:scbr-banach (Bổ đề Banach) {lean="none: Mathlib không có bổ đề Banach cho các dạng ba tuyến tính đối xứng"}
Cho $\langle \cdot , \cdot \rangle_B$ là một tích trong trên $\mathbb{R}^n$ với chuẩn $\lVert \cdot \rVert_B$, và cho $T$ là một dạng ba tuyến tính đối xứng trên $\mathbb{R}^n$.

1. Giá trị lớn nhất của $\lvert T[h_1, h_2, h_3] \rvert$ khi $\lVert h_1 \rVert_B = \lVert h_2 \rVert_B = \lVert h_3 \rVert_B = 1$ bằng giá trị lớn nhất của $\lvert T[h, h, h] \rvert$ khi $\lVert h \rVert_B = 1$.
2. Cho $G$ là một dạng song tuyến tính đối xứng [[positive-semidefinite|nửa xác định dương]], cho $c \ge 0$, và giả sử $\lvert T[h, h, h] \rvert \le c \, G[h, h]^{3/2}$ với mọi $h$. Khi đó $\lvert T[h_1, h_2, h_3] \rvert \le c \prod_i G[h_i, h_i]^{1/2}$ với mọi $h_1, h_2, h_3$.
:::

::: proof
Phần 1. Gọi $M_3$ và $M_1$ là hai giá trị lớn nhất; chúng tồn tại vì các mặt cầu đơn vị là compact. Cách chọn $h_1 = h_2 = h_3$ cho $M_1 \le M_3$, và ta chứng minh $M_1 \ge M_3$. Ta có thể giả sử $M_3 > 0$.

Trước hết, một dạng song tuyến tính đối xứng $S$ có $\max \lvert S[u, v] \rvert = \max \lvert S[u, u] \rvert$ trên các vectơ đơn vị. Thật vậy, trong một cơ sở trực chuẩn gồm các vectơ riêng, $S[u, v] = \sum_i \mu_i u_i v_i$, và $\lvert \sum_i \mu_i u_i v_i \rvert \le \max_i \lvert \mu_i \rvert \, \lVert u \rVert_B \lVert v \rVert_B$ theo bất đẳng thức Cauchy-Schwarz. Giá trị $\max_i \lvert \mu_i \rvert$ là $\lvert S[u, u] \rvert$ tại một vectơ riêng.

Giả sử $T[h_1, h_2, h_3] = M_3$ tại các vectơ đơn vị. Áp dụng bước đầu cho $S = T[\cdot , \cdot , h_3]$. Ta được một vectơ đơn vị $a$ với $\lvert T[a, a, h_3] \rvert \ge M_3$, nên $T[a, a, b] = M_3$ với $b = \pm h_3$. Dạng tuyến tính $v \mapsto T[a, a, v]$ có giá trị không quá $M_3$ trên mặt cầu đơn vị và có giá trị $M_3$ tại $b$. Theo trường hợp dấu bằng của bất đẳng thức Cauchy-Schwarz,
$$ T[a, a, v] = M_3 \langle b, v \rangle_B \quad \text{với mọi } v . $$ {#eq:scbr-banach-1}
Tương tự, $v \mapsto T[a, b, v]$ đạt giá trị lớn nhất $M_3$ tại $v = a$, nên $T[a, b, v] = M_3 \langle a, v \rangle_B$ với mọi $v$.

Nếu $b = \pm a$ thì $\lvert T[a, a, a] \rvert = M_3$, và ta chứng minh xong. Trong trường hợp còn lại, $b = \cos\theta \, a + \sin\theta \, e$ với một vectơ đơn vị $e \perp a$ và $\theta \in (0, \pi)$. Theo @eq:scbr-banach-1, $T[a, a, a] = M_3 \cos\theta$ và $T[a, a, e] = M_3 \sin\theta$. Đẳng thức thứ hai tại $v = e$ cho $0 = T[a, b, e] = M_3 \sin\theta \cos\theta + \sin\theta \, T[a, e, e]$, nên $T[a, e, e] = -M_3 \cos\theta$. Đặt $T[e, e, e] = \kappa M_3$. Với $u = \cos\psi \, a + \sin\psi \, e$, ta khai triển và dùng $\cos 3\psi = \cos^3\psi - 3 \cos\psi \sin^2\psi$ và $\sin 3\psi = 3 \cos^2\psi \sin\psi - \sin^3\psi$:
$$ \frac{T[u, u, u]}{M_3} = \cos\theta \cos 3\psi + \sin\theta \sin 3\psi + k \sin^3\psi = \cos(3\psi - \theta) + k \sin^3\psi , $$
với $k = \sin\theta + \kappa$. Đặt $\psi_j = (\theta + 2\pi j)/3$ với $j = 0, 1, 2$. Khi đó $\cos(3\psi_j - \theta) = 1$, và $\sum_j \sin\psi_j = 0$. Vậy có một $j$ với $k \sin\psi_j \ge 0$, do đó $k \sin^3 \psi_j \ge 0$. Với $j$ này, vectơ đơn vị $u$ có $T[u, u, u] \ge M_3$. Vậy $M_1 \ge M_3$.

Phần 2. Gọi $N$ là hạt nhân của $G$. Với $n \in N$ và mọi $h$, ta có $G[h + tn, h + tn] = G[h, h]$, nên đa thức bậc ba
$$ T[h + tn, h + tn, h + tn] = T[h, h, h] + 3t \, T[h, h, n] + 3t^2 \, T[h, n, n] + t^3 \, T[n, n, n] $$
bị chặn theo $t$. Các hệ số của $t$, $t^2$ và $t^3$ trong đa thức này bằng không. Vậy $T[h, h, n] = 0$ với mọi $h$. Vì $4 T[h, h', n] = T[h + h', h + h', n] - T[h - h', h - h', n]$, ta cũng có $T[h, h', n] = 0$. Gọi $P$ là phép chiếu trực giao lên $N^\perp$. Khi đó $T[h_1, h_2, h_3] = T[P h_1, P h_2, P h_3]$ và $G[h, h] = G[P h, P h]$. Trên $N^\perp$ dạng $G$ là một tích trong, và phần 1 cho cận cần tìm.
:::

Với $\phi$ tự tương hợp, lấy $G = \phi''(x)$, $T = D^3 \phi(x)$ và $c = 2$. Khi đó
$$ \lvert D^3 \phi(x)[h_1, h_2, h_3] \rvert \le 2 \lVert h_1 \rVert_x \lVert h_2 \rVert_x \lVert h_3 \rVert_x . $$ {#eq:scbr-three}
Bất đẳng thức này dùng chuẩn địa phương của định nghĩa sau.

::: definition def:scbr-local-norm (Chuẩn địa phương) {lean="none: Mathlib không có chuẩn địa phương của một hàm lồi"}
Cho $\phi$ tự tương hợp trên $Q$ và $x \in Q$. **Chuẩn địa phương** của $h \in \mathbb{R}^n$ tại $x$ là $\lVert h \rVert_x = \langle \phi''(x) h, h \rangle^{1/2}$.
:::

Nó là một nửa chuẩn, và là một chuẩn khi $\phi''(x)$ xác định dương. Khi đó ta nói $\phi$ *không suy biến* tại $x$.

::: definition def:scbr-dikin (Ellipsoid Dikin) {lean="none: Mathlib không có ellipsoid Dikin"}
Với $x \in Q$ và $r > 0$, tập $W(x, r) = \{ y \in \mathbb{R}^n : \lVert y - x \rVert_x < r \}$ là **ellipsoid Dikin** bán kính $r$ tại $x$. Ta viết $W(x) = W(x, 1)$.
:::

## Điều kiện tại biên

Hàm $-\log x$ trên $(0, 1)$ là tự tương hợp. Tại $x = 0.9$ khoảng Dikin của nó là $(0, 1.8)$, và khoảng này vượt ra ngoài $(0, 1)$. Hàm vẫn bị chặn gần $1$, nên không có gì báo cho thước đo biết vách ở đó. Ta loại trừ trường hợp này.

Ta gọi $\phi$ là *đóng* nếu [[epigraph|trên đồ thị]] $\{ (x, s) : x \in Q, \ s \ge \phi(x) \}$ của nó đóng trong $\mathbb{R}^{n+1}$. Điều này đúng khi và chỉ khi $\phi(x_k) \to \infty$ với mọi dãy trong $Q$ tiến tới một điểm của biên $\partial Q$. Thật vậy, giả sử trên đồ thị đóng và $x_k \to \bar x \in \partial Q$. Nếu $\phi(x_k) \le C$ với vô số $k$ thì $(\bar x, C)$ thuộc trên đồ thị, nên $\bar x \in Q$. Điều này sai, vì $Q$ mở. Ngược lại, giả sử $(x_k, s_k)$ thuộc trên đồ thị và tiến tới $(\bar x, \bar s)$. Khi đó $\phi(x_k) \le s_k$ bị chặn, nên $\bar x \notin \partial Q$ và $\bar x \in Q$. Theo tính liên tục, $\phi(\bar x) \le \bar s$. Khi đó thác triển của $\phi$ bằng $+\infty$ bên ngoài $Q$ là một hàm lồi đóng theo nghĩa của Chương 2.

Đặt $\omega(r) = r - \log(1 + r)$ với $r \ge 0$, và $\omega_*(r) = -r - \log(1 - r)$ với $0 \le r < 1$. Cả hai đều $\ge 0$, và cả hai đều bằng $r^2/2 + O(r^3)$ gần $0$.

::: theorem thm:scbr-dikin (Các ellipsoid Dikin) {lean="none: Mathlib không có các hàm tự tương hợp"}
Cho $\phi$ đóng và tự tương hợp trên $Q$, cho $x \in Q$, và với $y \in \mathbb{R}^n$ đặt $r = \lVert y - x \rVert_x$.

1. $W(x) \subseteq Q$.
2. Nếu $r < 1$ thì $(1 - r)^2 \phi''(x) \preceq \phi''(y) \preceq (1 - r)^{-2} \phi''(x)$.
3. Nếu $y \in Q$ thì $\phi(y) \ge \phi(x) + \langle \phi'(x), y - x \rangle + \omega(r)$ và $\langle \phi'(y) - \phi'(x), y - x \rangle \ge r^2/(1 + r)$.
4. Nếu $r < 1$ thì $\phi(y) \le \phi(x) + \langle \phi'(x), y - x \rangle + \omega_*(r)$.
:::

::: proof
Đặt $h = y - x$, đặt $I = \{ t : x + th \in Q \}$, một khoảng mở quanh $0$, và đặt $\psi(t) = \lVert h \rVert_{x + th}^2$ với $t \in I$. Khi đó $\psi'(t) = D^3 \phi(x + th)[h, h, h]$, nên $\lvert \psi' \rvert \le 2 \psi^{3/2}$.

*Bước 1: $\psi$ hoặc bằng không khắp nơi, hoặc không triệt tiêu ở đâu cả.* Giả sử $\psi(t_1) > 0$ và $\psi(t_0) = 0$, với $t_0 < t_1$ là không điểm lớn nhất nằm dưới $t_1$. Trên $(t_0, t_1]$, hàm $u = \psi^{-1/2}$ có $u' = -\frac12 \psi' \psi^{-3/2}$, nên $\lvert u' \rvert \le 1$. Khi đó $u$ bị chặn trên $(t_0, t_1]$, nhưng $u(t) \to \infty$ khi $t \to t_0$. Trường hợp $t_0 > t_1$ cũng vậy.

*Bước 2: phần 1.* Nếu $\psi = 0$ trên $I$ thì $\phi(x + th) = \phi(x) + t \langle \phi'(x), h \rangle$ trên $I$. Hàm này bị chặn trên các phần bị chặn của $I$. Một đầu mút hữu hạn của $I$ sẽ là một điểm biên của $Q$ mà tại đó $\phi$ vẫn bị chặn, và tính đóng cấm điều này. Vậy $I = \mathbb{R}$. Trong trường hợp còn lại, $u = \psi^{-1/2}$ có $\lvert u' \rvert \le 1$ trên $I$ và $u(0) = 1/r$. Vậy với $t \in I$ và $t \ge 0$,
$$ \frac{r^2}{(1 + tr)^2} \le \psi(t) , \qquad \text{và} \qquad \psi(t) \le \frac{r^2}{(1 - tr)^2} \ \text{ nếu } tr < 1 . $$ {#eq:scbr-psi}
Giả sử $r < 1$. Trên $I \cap [0, 1]$ cận này cho $\psi \le r^2/(1 - r)^2$, nên $\phi(x + th) = \phi(x) + t \langle \phi'(x), h \rangle + \int_0^t (t - s) \psi(s) \, ds$ bị chặn ở đó. Nếu $I$ kết thúc tại một điểm $T \le 1$ thì $x + Th \in \partial Q$, và tính đóng sẽ bị vi phạm. Vậy $1 \in I$ và $y \in Q$.

*Bước 3: phần 2.* Cố định $v$, và đặt $g(t) = \lVert v \rVert_{x + th}^2$ với $t \in [0, 1]$. Theo @eq:scbr-three và @eq:scbr-psi,
$$ \lvert g'(t) \rvert = \lvert D^3 \phi(x + th)[h, v, v] \rvert \le 2 \sqrt{\psi(t)} \, g(t) \le \frac{2r}{1 - tr} \, g(t) . $$
Đặt $\Lambda(t) = -2 \log(1 - tr)$, nên $\Lambda' = 2r/(1 - tr)$. Khi đó $(g e^{-\Lambda})' \le 0$ và $(g e^{\Lambda})' \ge 0$. Do đó $g(1) \le e^{\Lambda(1)} g(0) = (1 - r)^{-2} g(0)$ và $g(1) \ge (1 - r)^2 g(0)$.

*Bước 4: phần 3 và phần 4.* Công thức Taylor với phần dư dạng tích phân cho
$$ \phi(y) - \phi(x) - \langle \phi'(x), h \rangle = \int_0^1 (1 - t) \psi(t) \, dt , \qquad \langle \phi'(y) - \phi'(x), h \rangle = \int_0^1 \psi(t) \, dt . $$
Nếu $r = 0$ thì $\psi = 0$ và mọi khẳng định đều đúng. Giả sử $r > 0$. Với $y \in Q$, cận dưới của @eq:scbr-psi và phép đổi biến $s = tr$ cho
$$ \int_0^1 (1 - t) \frac{r^2}{(1 + tr)^2} \, dt = \int_0^r \frac{r - s}{(1 + s)^2} \, ds = \int_0^r \Big( \frac{1 + r}{(1 + s)^2} - \frac{1}{1 + s} \Big) ds = \omega(r) , $$
và $\int_0^1 r^2 (1 + tr)^{-2} \, dt = r - r/(1 + r) = r^2/(1 + r)$. Với $r < 1$, cận trên cho
$$ \int_0^r \frac{r - s}{(1 - s)^2} \, ds = \int_0^r \Big( \frac{1}{1 - s} - \frac{1 - r}{(1 - s)^2} \Big) ds = -\log(1 - r) - r = \omega_*(r) . $$
:::

Chứng minh chỉ dùng đường thẳng đi qua $x$ và $y$. Các cận dưới trong phần 3 đúng với mọi $y \in Q$, kể cả khi $y$ ở rất xa bên ngoài $W(x)$.

::: example ex:scbr-triangle (Các elip Dikin trong một tam giác)
Cho $Q$ là tam giác $x_1 > 0$, $x_2 > 0$, $x_1 + x_2 < 1$, và $\phi(x) = -\log x_1 - \log x_2 - \log(1 - x_1 - x_2)$. Hàm này tự tương hợp theo @prop:ipm-self-concordant-calculus, và đóng: tại mỗi điểm biên có một số hạng tiến tới $\infty$, còn các số hạng khác bị chặn dưới trên tập bị chặn $Q$. Với $s = 1 - x_1 - x_2$,
$$ \phi''(x) = \begin{bmatrix} x_1^{-2} + s^{-2} & s^{-2} \\ s^{-2} & x_2^{-2} + s^{-2} \end{bmatrix} . $$
Tại trọng tâm $x = (\frac13, \frac13)$ ma trận này là $\begin{bmatrix} 18 & 9 \\ 9 & 18 \end{bmatrix}$, với các trị riêng $27$ và $9$ ứng với $(1, 1)$ và $(1, -1)$. Vậy $W(x)$ có các bán trục $1/\sqrt{27} \approx 0.19$ theo $(1, 1)/\sqrt2$ và $1/3$ theo $(1, -1)/\sqrt2$. Theo hướng của một vectơ đơn vị $a$, elip vươn tới $\langle \phi''(x)^{-1} a, a \rangle^{1/2}$. Về phía mỗi cạnh góc vuông, số này là $\sqrt{18/243} \approx 0.27$, và về phía cạnh thứ ba nó là $1/\sqrt{27}$. Khoảng cách đến các cạnh là $\frac13$, $\frac13$ và $\frac{1}{3\sqrt2} \approx 0.24$, nên elip nằm gọn trong tam giác. Tại $x = (0.1, 0.1)$ ta có $s = 0.8$ và các trị riêng $100 + 2/0.64 = 103.125$ và $100$. Elip gần như là một hình tròn bán kính $0.1$. Nó vươn tới $0.0992$ về phía mỗi cạnh góc vuông, nên nó không chạm cạnh góc vuông nào. @fig:scbr-dikin vẽ các elip này và elip tại một điểm thứ ba.
:::

::: figure fig:scbr-dikin {fig=c17-scbr-dikin width=0.6}
Các elip Dikin $W(x)$ của [[logarithmic-barrier|hàm chắn lôgarit]] của một tam giác tại ba điểm. Mỗi elip nằm bên trong tam giác, và mỗi elip co lại theo các hướng đi về phía một cạnh ở gần.
:::

::: example ex:scbr-not-closed (Một hàm không đóng)
Với $\phi(x) = -\log x$ trên $Q = (0, 1)$, hàm là tự tương hợp, nhưng $\phi(x) \to 0$ khi $x \to 1$. Tại $x = 0.9$ ta có $W(x) = (0, 1.8) \not\subseteq Q$. Vậy phần 1 của @thm:scbr-dikin sai khi thiếu tính đóng. Các phần từ 2 đến 4 vẫn đúng với $y \in Q$, vì chúng chỉ nói về $\phi$ trên $(0, \infty)$.
:::

::: check chk:scbr-functions
1. Tìm khoảng Dikin của $\phi(x) = -\log x - \log(1 - x)$ tại $x = \frac12$.
2. Với $\phi = -\log x$, tính $\omega(r)$ với $r = \lVert y - x \rVert_x$ khi $x = 1$, $y = 3$, và so sánh $\phi(3)$ với cận dưới của phần 3.
3. Vì sao một hàm bậc hai lồi $\frac12 \langle A x, x \rangle$ trên $\mathbb{R}^n$ là đóng, và $W(x)$ của nó là gì?
:::
