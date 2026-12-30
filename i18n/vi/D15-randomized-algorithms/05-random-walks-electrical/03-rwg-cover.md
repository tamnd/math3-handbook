---
title: "Thời gian phủ"
source: content/D15-randomized-algorithms/05-random-walks-electrical/03-rwg-cover.md
source_hash: "84928b7a"
translator: agent
reviewed_by: ""
---

Một bước ngẫu nhiên cần bao lâu để thăm mọi đỉnh của một đồ thị?

::: definition def:rwg-cover-time (Thời gian phủ) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
**Thời gian phủ** của bước ngẫu nhiên là $\tau_{\mathrm{cov}} = \min\{t \ge 0 : \{X_0, \dots, X_t\} = V\}$, thời điểm đầu tiên mà mọi đỉnh đều đã được thăm. Trung bình của nó khi bắt đầu từ $u$ là $t_{\mathrm{cov}}(u) = \mathbb{E}_u \tau_{\mathrm{cov}}$, và $t_{\mathrm{cov}}(G) = \max_u t_{\mathrm{cov}}(u)$.
:::

Thời gian phủ ít nhất bằng mỗi thời gian chạm: $t_{\mathrm{cov}}(u) \ge H(u, v)$ với mọi $v$. Nó cũng hữu hạn, theo mệnh đề tiếp theo. Chứng minh của mệnh đề đi vòng quanh một [[spanning-tree|cây khung]], cây này tồn tại vì $G$ liên thông.

::: proposition prop:rwg-cover-upper (Thời gian phủ và một cây khung) {lean="none: planned for Math3/D15/Ch05RandomWalks.lean"}
Với mỗi đỉnh $u$ của $G$, $t_{\mathrm{cov}}(u) \le 2m(n - 1)$.
:::

::: proof
Cho $T$ là một cây khung của $G$. Nó có $n - 1$ cạnh. Trước hết ta chứng tỏ rằng $T$ có một hành trình khép kín $u = v_0, v_1, \dots, v_{2n-2} = u$ dùng mỗi cạnh của $T$ đúng một lần theo mỗi chiều. Ta quy nạp theo số đỉnh của $T$. Một cây có một đỉnh có hành trình $v_0 = u$ độ dài $0$. Một cây có ít nhất hai đỉnh thì có ít nhất hai lá, nên nó có một lá $\ell \ne u$. Gọi $p$ là đỉnh kề của lá đó. Theo giả thiết quy nạp, cây $T - \ell$ có một hành trình như vậy từ $u$. Hành trình này thăm $p$, vì một hành trình đi qua mỗi cạnh thì thăm mỗi đỉnh. Hãy chèn $\ell, p$ ngay sau một lần thăm $p$. Hành trình mới dùng cạnh $p\ell$ một lần theo mỗi chiều, và nó có $2(n - 2) + 2 = 2n - 2$ bước.

Bây giờ cho bước ngẫu nhiên bắt đầu ở $u$. Đặt $S_0 = 0$, và với $i = 1, \dots, 2n - 2$, gọi $S_i$ là thời điểm đầu tiên sau $S_{i-1}$ mà bước ngẫu nhiên ở $v_i$. Mỗi $S_i$ là một thời điểm dừng. Tại thời điểm $S_{2n-2}$, bước ngẫu nhiên đã thăm $v_0, \dots, v_{2n-2}$, tức là mọi đỉnh. Vậy $\tau_{\mathrm{cov}} \le S_{2n-2}$. Theo tính Markov mạnh (@thm:mkv-strong-markov) tại $S_{i-1}$, bước ngẫu nhiên sau $S_{i-1}$ là một bước ngẫu nhiên từ $v_{i-1}$, nên $\mathbb{E}_u[S_i - S_{i-1}] = H(v_{i-1}, v_i)$. Mỗi cạnh $xy$ của cây xuất hiện một lần như một bước từ $x$ tới $y$ và một lần như một bước từ $y$ tới $x$. Theo @prop:rwg-edge-commute,
$$ t_{\mathrm{cov}}(u) \le \sum_{i=1}^{2n-2} H(v_{i-1}, v_i) = \sum_{xy \in T} C(x, y) \le (n - 1) \cdot 2m . $$
:::

::: example ex:rwg-path (Đường đi)
Xét đường đi với các đỉnh $0, 1, \dots, n$, nên nó có $n + 1$ đỉnh. Đặt $h(k) = H(k, n)$. Theo @eq:rwg-first-step, $h(n) = 0$, $h(0) = 1 + h(1)$, và $h(k) = 1 + \frac{1}{2}(h(k - 1) + h(k + 1))$ với $0 < k < n$. Hàm $h(k) = n^2 - k^2$ thỏa mãn các phương trình này. Quả vậy, $(k - 1)^2 + (k + 1)^2 = 2k^2 + 2$, nên vế phải là $1 + n^2 - k^2 - 1$. Ngoài ra $1 + h(1) = 1 + n^2 - 1 = n^2 = h(0)$. Theo @lem:rwg-maximum, nghiệm là duy nhất, nên $H(k, n) = n^2 - k^2$.

Một bước ngẫu nhiên từ $k$ tới $n$ phải đi qua $k + 1$, nên tính Markov mạnh cho $H(k, k + 1) = h(k) - h(k + 1) = 2k + 1$. Thời gian phủ từ một đầu là $H(0, n) = n^2$, bằng một nửa cận $2n^2$ của @prop:rwg-cover-upper.
:::

Trên đồ thị đầy đủ $K_n$, thời gian phủ là một bài toán người sưu tầm phiếu (@prop:coupon-collector). Ta viết $H_k = 1 + \frac{1}{2} + \dots + \frac{1}{k}$ cho các số điều hòa.

::: example ex:rwg-complete (Đồ thị đầy đủ)
Cho $n \ge 2$. Trong khi có đúng $i$ đỉnh đã được thăm, với $1 \le i \le n - 1$, người đi bộ đứng ở một trong các đỉnh đó. Bước tiếp theo đi tới một trong $n - 1$ đỉnh khác, được chọn đều, và $n - i$ đỉnh trong số đó là mới. Vậy, khi biết quá khứ, mỗi bước tìm được một đỉnh mới với xác suất $(n - i)/(n - 1)$. Số bước cho tới khi tìm được một đỉnh mới có phân phối hình học với trung bình $(n - 1)/(n - i)$. Lấy tổng theo $i$: $t_{\mathrm{cov}}(K_n) = \sum_{i=1}^{n-1}(n - 1)/(n - i) = (n - 1)H_{n-1}$. Với $n = 5$, số này là $4 \cdot \frac{25}{12} = \frac{25}{3}$, và với $n = 10$, nó là $\frac{7129}{280} \approx 25.46$.
:::

Chu trình $C_n$ có $m = n$, và thời gian phủ của nó là $n(n - 1)/2$ (@exr:rwg-cycle-cover). Vậy thời gian phủ có thể có cấp $n\ln n$, cấp $n^2$ hoặc, như ta sẽ thấy trong @sec:rwg-commute, cấp $n^3$.

::: check chk:rwg-cover

1. Trong chứng minh của @prop:rwg-cover-upper, hãy viết ra hành trình khép kín cho đồ thị hình sao có tâm $u$ và các lá $a$, $b$ và $c$.
:::
