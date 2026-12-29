---
title: "Cây khung ngẫu nhiên từ các bước ngẫu nhiên"
source: content/D15-randomized-algorithms/05-random-walks-electrical/07-rwg-aldous-broder.md
source_hash: "01f4f0b6"
translator: agent
reviewed_by: ""
---

Một [[spanning-tree|cây khung]] của $G$ là một tập $n - 1$ cạnh nối mọi đỉnh lại với nhau. Gọi $\tau(G)$ là số cây khung. Định lý ma trận-cây của D3, Chương 10 tính số này (@thm:gmx-matrix-tree): $\tau(G)$ là một phần bù đại số bất kỳ của ma trận Laplace. Một cây khung phân phối đều là một cây khung ngẫu nhiên có xác suất $1/\tau(G)$ trên mỗi cây. Định thức đếm các cây, nhưng nó không rút ra một cây. Một bước ngẫu nhiên rút được một cây.

**Thuật toán Aldous-Broder** có một quy tắc. Chạy bước ngẫu nhiên từ một đỉnh $u$ cho tới khi nó đã thăm mọi đỉnh. Với mỗi đỉnh $y \ne u$, giữ lại cạnh mà bước ngẫu nhiên đã theo để vào $y$ lần đầu tiên.

Các cạnh được giữ lại tạo thành một cây khung. Mỗi $y \ne u$ có một cạnh được giữ lại, nối nó với một đỉnh mà bước ngẫu nhiên đã thấy trước $y$. Vậy khi ta theo các cạnh được giữ lại từ $y$, các thời điểm thăm đầu tiên giảm dần, và ta tới $u$ sau nhiều nhất $n - 1$ bước. Như vậy $n - 1$ cạnh được giữ lại nối mọi đỉnh, và chúng tạo thành một cây. Số bước là thời gian để phủ đồ thị từ $u$, nên thời gian trung bình là $t_{\mathrm{cov}}(u) \le 2m(n - 1)$ theo @prop:rwg-cover-upper.

Việc mỗi cây có cùng khả năng thì không rõ ràng. Thuật toán là của Aldous [@aldous1990] và của Broder [@broder1989]. Chứng minh dưới đây, dùng một bước ngẫu nhiên trên các cây có gốc chạy ngược thời gian, theo Lyons và Peres [@lyonsperes2016].

Một cây có gốc $(T, r)$ gồm một cây khung $T$ và một đỉnh $r$, là gốc. Ta định hướng mỗi cạnh của $T$ về phía $r$. Vậy mỗi đỉnh $y \ne r$ có một cạnh ra, tới cha của nó, và $r$ không có cạnh ra nào. Cho $x_0, x_1, x_2, \dots$ là một hành trình trong $G$ thăm mọi đỉnh. Cây vào lần đầu $F(x_0, x_1, \dots)$ của nó là cây có gốc $x_0$ trong đó mỗi $y \ne x_0$ có cạnh ra $y \to x_{t-1}$, với $t$ là thời điểm đầu tiên mà $x_t = y$. Cây Aldous-Broder là cây vào lần đầu của bước ngẫu nhiên từ $u$, bỏ đi hướng của các cạnh.

Hãy so sánh $F(x_0, x_1, \dots)$ với cây $T' = F(x_1, x_2, \dots)$ của hành trình bắt đầu muộn hơn một bước. Một đỉnh $y \notin \{x_0, x_1\}$ được thăm lần đầu tại cùng một chỗ trong cả hai hành trình, với cùng đỉnh đứng trước nó, nên nó có cùng cạnh ra. Trong $T'$, đỉnh $x_1$ là gốc, còn trong $F(x_0, x_1, \dots)$ nó có cạnh ra $x_1 \to x_0$. Trong $F(x_0, x_1, \dots)$, đỉnh $x_0$ là gốc, còn trong $T'$ nó có một cạnh ra. Vậy
$$ F(x_0, x_1, \dots) = T' + (x_1 \to x_0) - (\text{cạnh ra của } x_0 \text{ trong } T') . $$ {#eq:rwg-tree-shift}
Điều này cho một xích Markov trên các cây có gốc. Từ trạng thái $(T', y)$, hãy chọn ngẫu nhiên đều một đỉnh kề $x$ của $y$, rồi đi tới trạng thái $(T, x)$, trong đó $T = T' + (y \to x) - (\text{cạnh ra của } x \text{ trong } T')$. Gọi ma trận chuyển của nó là $Q$. Cây $T$ là một cây khung có gốc $x$. Quả vậy, sau khi bỏ cạnh ra của $x$, $x$ là gốc của cây con của riêng nó, và $y$ không nằm trong cây con này, nên cạnh mới $y \to x$ không tạo thành chu trình.

::: theorem thm:rwg-aldous-broder (Aldous và Broder) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Cho $G$ là một đồ thị đơn hữu hạn liên thông có $n \ge 2$ đỉnh, và cho $u$ là một đỉnh. Mỗi cây khung của $G$ là đầu ra của thuật toán Aldous-Broder từ $u$ với xác suất $1/\tau(G)$.
:::

::: proof
*Một phân phối dừng.* Đặt $\nu(T, r) = d(r)/(2m\tau(G))$. Các số này có tổng bằng $1$, vì $\sum_r d(r) = 2m$. Cố định một trạng thái $(T, x)$, và tìm các trạng thái $(T', y)$ mà từ đó $Q$ đi tới nó. Theo quy tắc, $y \to x$ là một cạnh của $T$, và $T' = T - (y \to x) + (x \to w)$, trong đó $w$ là một đỉnh kề của $x$. Để $T'$ là một cây, $w$ phải nằm trong phần của $T - (y \to x)$ chứa $y$, tức là trong nhánh của $y$ bên dưới $x$. Ngược lại, mỗi cặp như vậy cho một trạng thái đứng trước. Vì $x$ là gốc của $T$, mỗi đỉnh kề $w$ của $x$ nằm trong đúng một nhánh bên dưới $x$, và nhánh này xác định $y$. Vậy $(T, x)$ có đúng $d(x)$ trạng thái đứng trước $(T'_w, y_w)$, mỗi đỉnh kề $w$ của $x$ cho một trạng thái. Bước từ $(T'_w, y_w)$ có xác suất $1/d(y_w)$. Vậy $(\nu Q)(T, x) = \sum_{w \sim x} d(y_w)/(2m\tau(G)d(y_w)) = d(x)/(2m\tau(G)) = \nu(T, x)$.

*$Q$ là tối giản.* Cho $(T, y)$ và $(T^*, x)$ là hai trạng thái. Hành trình khép kín quanh $T^*$ trong chứng minh của @prop:rwg-cover-upper bắt đầu ở $x$, thăm mọi đỉnh, và vào mỗi đỉnh $z \ne x$ lần đầu từ cha của đỉnh đó trong $T^*$. Vậy $T^*$ là cây vào lần đầu của hành trình này, và tương tự, $(T, y) = F(y, z_1, z_2, \dots)$ với hành trình khép kín $y, z_1, z_2, \dots$ quanh $T$. Hãy kéo dài hành trình quanh $T^*$ bằng một đường đi trong $G$ tới một đỉnh kề của $y$, và gọi kết quả là $w_0 = x, w_1, \dots, w_M$. Hãy chạy $Q$ từ $(T, y)$ với các đỉnh kề $w_M, w_{M-1}, \dots, w_0$, điều này có xác suất dương. Theo @eq:rwg-tree-shift, đọc từ phải sang trái, trạng thái sau $M + 1$ bước này là cây vào lần đầu của hành trình $w_0, \dots, w_M, y, z_1, z_2, \dots$, có gốc $w_0 = x$. Cây này là $T^*$, vì $w_0, \dots, w_M$ đã thăm mọi đỉnh. Vậy $Q$ là tối giản, và $\nu$ là phân phối dừng duy nhất của nó theo @thm:stationary-exists-unique.

*Một phân phối dừng thứ hai.* Cho $X_0, X_1, \dots$ là bước ngẫu nhiên với $X_0$ được rút từ $\pi(x) = d(x)/2m$, là phân phối dừng theo @prop:rwg-stationary. Bước ngẫu nhiên thăm mọi đỉnh với xác suất $1$, vì thời gian phủ của nó hữu hạn. Đặt $F_t = F(X_t, X_{t+1}, \dots)$. Phân phối của $(X_t, X_{t+1}, \dots)$ không phụ thuộc vào $t$, nên phân phối $\mu$ của $(F_t, X_t)$ không phụ thuộc vào $t$. Theo @eq:rwg-tree-shift, $(F_t, X_t)$ là kết quả của một bước theo quy tắc trên từ $(F_{t+1}, X_{t+1})$ với đỉnh kề $X_t$. Khi biết $X_{t+1} = y$ và toàn bộ tương lai $X_{t+2}, X_{t+3}, \dots$, thì vì quá khứ và tương lai độc lập, với $x \sim y$ ta được $\mathbb{P}(X_t = x \mid X_{t+1} = y, X_{t+2}, \dots) = \pi(x)P(x, y)/\pi(y) = 1/d(y)$. Vậy đỉnh kề này là đều, và nó độc lập với $F_{t+1}$ khi biết $X_{t+1}$. Do đó $\mu = \mu Q$, và $\mu = \nu$.

*Kết thúc.* Ta có $\mathbb{P}(F_0 = T, X_0 = u) = d(u)/(2m\tau(G))$ với mọi cây khung $T$, và $\mathbb{P}(X_0 = u) = d(u)/2m$. Chia hai vế: $\mathbb{P}(F_0 = T \mid X_0 = u) = 1/\tau(G)$. Khi biết $X_0 = u$, bước ngẫu nhiên là bước ngẫu nhiên từ $u$, và $F_0$ là cây Aldous-Broder của nó với các cạnh được định hướng.
:::

Nhược điểm của thuật toán là thời gian của nó: trên đồ thị kẹo mút, thời gian phủ có cấp $n^3$.

::: check chk:rwg-aldous-broder

1. Hành trình $0, 1, 0, 3, 2$ trên $C_4$ đã phủ đồ thị. Thuật toán trả về cây nào?
:::
