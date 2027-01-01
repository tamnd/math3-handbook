---
title: "Mô hình hạt cứng ở hoạt độ thấp"
source: content/D15-randomized-algorithms/09-markov-chain-monte-carlo/05-mcmc-hardcore.md
source_hash: "dc68c747"
translator: agent
reviewed_by: ""
---

Cho $G$ là một đồ thị có $n$ đỉnh và bậc lớn nhất $\Delta \ge 1$, và cho $\Omega$ là tập các tập độc lập của $G$. Động lực học Glauber cho mô hình hạt cứng (@def:mcmc-hardcore) chọn một đỉnh $v$ theo phân phối đều và tung một đồng xu có xác suất ra ngửa là $\lambda/(1 + \lambda)$. Khi ra sấp, $v$ trở thành trống. Khi ra ngửa, $v$ trở thành bị chiếm nếu không láng giềng nào của $v$ bị chiếm, và nếu không thì không có gì thay đổi. Trong cả hai trường hợp, một đỉnh bị chặn vẫn trống, nên đây là xích của @sec:mcmc-rules. Cận dưới đây là Định lý 5.9 của Levin, Peres và Wilmer [@levin2017]. Họ chứng minh nó bằng một phép ghép cặp của mọi điểm xuất phát. Chúng ta chứng minh nó bằng ghép cặp theo đường.

::: proposition prop:mcmc-hardcore-fast (Trộn nhanh ở hoạt độ thấp) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
Nếu $(\Delta - 1) \lambda < 1$, thì động lực học Glauber cho mô hình hạt cứng trên $G$ thỏa mãn
$$
t_{\mathrm{mix}}(\varepsilon)
    \le \Big\lceil \frac{(1 + \lambda) \, n}{1 - (\Delta - 1) \lambda} \,
    \ln \frac{n}{\varepsilon} \Big\rceil .
$$
:::

::: proof
Xích tối giản trên $\Omega$, vì mỗi tập độc lập có thể đi xuống tới $\emptyset$ và đi lên lại, và $\pi$ là phân phối dừng theo @prop:mcmc-glauber-reversible. Chúng ta dùng @thm:mcmc-path-coupling với $S = \Omega$. Cho $H$ nối $I$ và $I \cup \{v\}$ với mỗi $I \in \Omega$ và mỗi đỉnh $v \notin I$ sao cho $I \cup \{v\} \in \Omega$.

Trước hết, $\rho(I, J) = |I \triangle J|$, cỡ của hiệu đối xứng. Mỗi cạnh của $H$ thay đổi hiệu đối xứng một phần tử, nên $\rho(I, J) \ge |I \triangle J|$. Ngược lại, bỏ từng phần tử của $I \setminus J$ một, rồi thêm từng phần tử của $J \setminus I$ một. Mỗi tập trên đường đi là một tập con của $I$ hoặc của $J$, nên nó độc lập. Đường đi này có $|I \triangle J|$ cạnh. Vậy $D \le n$.

Cho $I$ và $J = I \cup \{v\}$ là hai đầu của một cạnh. Cả hai bản sao chọn cùng một đỉnh $w$ và dùng cùng một đồng xu.

1. Nếu $w = v$, thì không láng giềng nào của $v$ bị chiếm trong $I$ hay trong $J$. Cả hai bản sao làm cùng một việc tại $v$, nên chúng trùng nhau. Điều này có xác suất $\frac1n$.
2. Nếu $w$ là một láng giềng của $v$, thì $w$ bị chặn trong $J$ và vẫn trống ở đó. Trong $I$, đỉnh $w$ chỉ có thể trở thành bị chiếm khi ra ngửa, với xác suất $\lambda/(1 + \lambda)$. Khi đó các bản sao khác nhau tại $v$ và $w$, và $\rho = 2$. Nếu không, chúng chỉ khác nhau tại $v$.
3. Trong các trường hợp còn lại, các láng giềng của $w$ có cùng trạng thái trong $I$ và trong $J$. Cả hai bản sao làm cùng một việc tại $w$, và $\rho$ vẫn bằng $1$.

Đỉnh $v$ có nhiều nhất $\Delta$ láng giềng. Vậy
$$
\mathbb{E} \rho(X_1, Y_1) \le 1 - \frac1n + \frac{\Delta}{n}
    \cdot \frac{\lambda}{1 + \lambda}
    = 1 - \frac{1 - (\Delta - 1) \lambda}{(1 + \lambda) \, n} .
$$
Đặt $\alpha = (1 - (\Delta - 1)\lambda)/((1 + \lambda) n)$. Khi đó $0 < \alpha \le 1$, và @thm:mcmc-path-coupling với $D \le n$ cho cận cần chứng minh.
:::

Với $\Delta \ge 2$, điều kiện là $\lambda < 1/(\Delta - 1)$. @sec:mcmc-known so sánh nó với ngưỡng tính duy nhất $\lambda_c(\Delta)$, xấp xỉ $e/(\Delta - 2)$ khi $\Delta$ lớn.

::: example ex:mcmc-hardcore-p3 (Đường đi có ba đỉnh)
Cho $G$ là đường đi $1, 2, 3$ với đỉnh ở giữa là $2$, và $\lambda = \frac12$. Các tập độc lập $\emptyset$, $\{1\}$, $\{2\}$, $\{3\}$, $\{1, 3\}$ có các trọng số $1, \frac12, \frac12, \frac12, \frac14$, nên $Z = \frac{11}{4}$ và $\pi = (\frac{4}{11}, \frac{2}{11}, \frac{2}{11}, \frac{2}{11}, \frac{1}{11})$. Theo thứ tự này, ma trận chuyển là
$$
P = \frac19 \begin{pmatrix}
    6 & 1 & 1 & 1 & 0 \\
    2 & 6 & 0 & 0 & 1 \\
    2 & 0 & 7 & 0 & 0 \\
    2 & 0 & 0 & 6 & 1 \\
    0 & 2 & 0 & 2 & 5
    \end{pmatrix}.
$$
Chẳng hạn, từ $\emptyset$, xích chọn $v$ với xác suất $\frac13$ và ra ngửa với xác suất $\frac13$, nên nó đi tới $\{v\}$ với xác suất $\frac19$. Ở đây $\Delta = 2$ và $\alpha = \frac19$, và cận tại $\varepsilon = \frac14$ là $\lceil 9 \ln 12 \rceil = \lceil 22.364 \rceil = 23$. Chương trình `TestNumbersHardcoreP3` tìm được $d(4) \approx 0.2869$ và $d(5) \approx 0.2357$, nên $t_{\mathrm{mix}}(\frac14) = 5$.
:::

Chương trình `TestHardcoreCoupling` dựng phép ghép cặp của chứng minh thành một phân phối đồng thời chính xác trên mọi đồ thị có nhiều nhất $5$ đỉnh, với $\lambda = 1/\Delta$. Nó kiểm tra các phân phối biên và cận của $\mathbb{E} \rho(X_1, Y_1)$ với mỗi cạnh của $H$. Như với các cách tô màu, bộ lấy mẫu chạy xích trong số bước của cận là một thuật toán Monte Carlo.

::: check chk:mcmc-hardcore

1. Trong trường hợp 2 của chứng minh, tại sao $w$ không thể trở thành bị chiếm trong $J$?
2. @prop:mcmc-hardcore-fast áp dụng cho một chu trình với những $\lambda$ nào?
:::
