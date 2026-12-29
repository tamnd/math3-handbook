---
title: "Sự tập trung ở các bậc thấp"
source: content/D9-boolean-functions/05-testing-and-learning/05-tlrn-concentration.md
source_hash: "dd38cb62"
translator: agent
reviewed_by: ""
---

Một bảng trên $n$ bit có $2^n$ hệ số, và nói chung ta cần tất cả các hệ số đó để xác định hàm. Nhiều hàm đáng quan tâm đặt gần như toàn bộ trọng lượng Fourier của chúng trên các tập có kích thước nhỏ. Với một hàm như vậy, một đa thức bậc thấp là một xấp xỉ tốt, và đa thức đó có ít hệ số. Mục này nêu ba điều kiện kéo theo sự tập trung này. @sec:tlrn-low-degree biến sự tập trung thành một thuật toán.

::: definition def:tlrn-concentration (Sự tập trung phổ) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \mathbb{R}$, cho $\varepsilon \ge 0$, và cho $\mathcal{F}$ là một họ các tập con của $[n]$. Hàm $f$ là *$\varepsilon$-tập trung trên $\mathcal{F}$* nếu

$$ \sum_{S \notin \mathcal{F}} \hat{f}(S)^2 \le \varepsilon . $$

Với một số thực $d \ge 0$, $f$ là *$\varepsilon$-tập trung đến bậc $d$* nếu nó là $\varepsilon$-tập trung trên $\{S : \lvert S \rvert \le d\}$. Ta gọi tính chất này là **sự tập trung phổ** (spectral concentration).
:::

Đặt $g = \sum_{S \in \mathcal{F}} \hat{f}(S) \chi_S$. Theo đẳng thức Parseval, $\mathbb{E}[(f - g)^2] = \sum_{S \notin \mathcal{F}} \hat{f}(S)^2$. Vậy sự tập trung trên $\mathcal{F}$ nói rằng một tổ hợp của các $\chi_S$ với $S \in \mathcal{F}$ gần $f$ theo trung bình bình phương. Mọi $f$ có $\mathbb{E}[f^2] \le 1$ đều là $1$-tập trung trên họ rỗng, và mọi $f$ đều là $0$-tập trung đến bậc $n$. Định nghĩa này đáng quan tâm khi $\varepsilon$ nhỏ và $\mathcal{F}$ có ít phần tử. Họ các tập có kích thước nhiều nhất là $d$ có $\sum_{j \le d} \binom{n}{j} \le (n + 1)^d$ phần tử, với $d \ge 0$ là số nguyên. Thật vậy, $d$ lựa chọn, mỗi lựa chọn là một phần tử của $[n]$ hoặc “không có gì”, cho mọi tập có kích thước nhiều nhất là $d$.

## Ba điều kiện

::: proposition prop:tlrn-influence (Tổng độ ảnh hưởng nhỏ) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \mathbb{R}$ và $\varepsilon > 0$. Khi đó $f$ là $\varepsilon$-tập trung đến bậc $\mathbf{I}[f] / \varepsilon$.
:::

::: proof
Đặt $d = \mathbf{I}[f] / \varepsilon$. Nếu $d = 0$, thì $\mathbf{I}[f] = \sum_S \lvert S \rvert \hat{f}(S)^2 = 0$ theo @prop:infl-fourier, nên $\hat{f}(S) = 0$ với mọi $S \ne \emptyset$, và tổng theo $\lvert S \rvert > 0$ bằng $0$. Nếu $d > 0$, thì mỗi $S$ có $\lvert S \rvert > d$ thỏa $1 < \lvert S \rvert / d$, nên

$$ \sum_{\lvert S \rvert > d} \hat{f}(S)^2 \le \frac{1}{d} \sum_{\lvert S \rvert > d} \lvert S \rvert \hat{f}(S)^2 \le \frac{\mathbf{I}[f]}{d} = \varepsilon . $$
:::

Đây là bất đẳng thức Markov (@thm:markov-inequality) cho kích thước của một tập ngẫu nhiên $S$, được rút với xác suất $\hat{f}(S)^2$, khi $f$ là hàm Boole.

::: proposition prop:tlrn-noise (Độ nhạy với nhiễu nhỏ) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$ và $0 < \delta \le \frac{1}{2}$. Khi đó $f$ là $\varepsilon$-tập trung đến bậc $1/\delta$, với

$$ \varepsilon = \frac{2}{1 - e^{-2}} \operatorname{NS}_\delta[f] \approx 2.3130 \operatorname{NS}_\delta[f] . $$
:::

::: proof
Theo @prop:nstb-stability, phần 2, $\operatorname{NS}_\delta[f] = \frac{1}{2} \sum_k (1 - (1 - 2\delta)^k) W^k[f]$. Mỗi số hạng đều ít nhất là $0$, vì $0 \le 1 - 2\delta < 1$. Với $k \ge 1/\delta$, bất đẳng thức $1 - t \le e^{-t}$ cho $(1 - 2\delta)^k \le e^{-2\delta k} \le e^{-2}$. Chỉ giữ lại các số hạng này:

$$ \operatorname{NS}_\delta[f] \ge \frac{1 - e^{-2}}{2} \sum_{k \ge 1/\delta} W^k[f] . $$

Vậy trọng lượng trên các tập có kích thước ít nhất là $1/\delta$ nhiều nhất là $\varepsilon$. Trọng lượng ở các bậc lớn hơn $1/\delta$ là một phần của trọng lượng đó.
:::

Trong một cận có dạng này, đúng với mọi $\delta$ và $n$, không thể thay hằng số $\frac{2}{1 - e^{-2}}$ bằng một số nhỏ hơn (@exr:tlrn-constant). Hàm chẵn lẻ $\chi_{[k]}$ với $\delta = \frac{1}{k}$ đến gần hằng số đó. Trọng lượng của nó ở kích thước $k$ là $1$, và tỉ số giữa $1$ và độ nhạy với nhiễu của nó là $2.0000$ với $k = 2$, $2.0769$ với $k = 3$, $2.2406$ với $k = 10$, $2.3058$ với $k = 100$ và $2.3123$ với $k = 1000$.

Với một cây quyết định (@def:dsen-tree), *kích thước* của cây là số lá của nó. Không mất tính tổng quát, ta giả sử rằng không đường đi nào hỏi cùng một chỉ số hai lần. Cho $P$ là một đường đi từ gốc tới một lá ở độ sâu $\ell$, với các câu hỏi $i_1, \dots, i_\ell$ và các câu trả lời $b_1, \dots, b_\ell$. Đầu vào $x$ đi theo $P$ khi và chỉ khi $x_{i_j} = b_j$ với mọi $j$, và hàm chỉ thị của điều này là

$$ \mathbf{1}_P(x) = \prod_{j=1}^{\ell} \frac{1 + b_j x_{i_j}}{2} = 2^{-\ell} \sum_{J \subseteq [\ell]} \prod_{j \in J} b_j x_{i_j} . $$ {#eq:tlrn-path}

Các chỉ số là phân biệt, nên đây là một khai triển Fourier: nó có $2^\ell$ hệ số, mỗi hệ số bằng $\pm 2^{-\ell}$, trên các tập có kích thước nhiều nhất là $\ell$. Xác suất để một điểm ngẫu nhiên đều $x$ đi theo $P$ là $\mathbb{E}[\mathbf{1}_P] = 2^{-\ell}$. Một cây có các giá trị lá $v_P$ tính $f = \sum_P v_P \mathbf{1}_P$, vì mỗi $x$ đi theo đúng một đường đi.

::: proposition prop:tlrn-tree (Cây quyết định nhỏ) {lean="none: planned for Math3/D9/Ch05Learning.lean, which is not written yet"}
Cho $f \colon \{-1, 1\}^n \to \{-1, 1\}$ được tính bởi một cây quyết định có kích thước $s$, và cho $0 < \varepsilon \le 1$. Khi đó $f$ là $\varepsilon$-tập trung đến bậc $\log_2 (s / \varepsilon)$.
:::

::: proof
Đặt $d = \lfloor \log_2(s/\varepsilon) \rfloor$. Đây là một số nguyên ít nhất là $0$, vì $s \ge 1 \ge \varepsilon$. Cho $g$ là tổng của $v_P \mathbf{1}_P$ trên các đường đi $P$ có độ sâu nhiều nhất là $d$. Theo @eq:tlrn-path, $\hat{g}(S) = 0$ với $\lvert S \rvert > d$. Trên một đầu vào có đường đi với độ sâu nhiều nhất là $d$, ta có $g(x) = f(x)$. Trên các đầu vào còn lại, $g(x) = 0$, nên $(f - g)(x)^2 = 1$. Các đầu vào đó đi theo một đường đi qua một đỉnh ở độ sâu $d + 1$. Mỗi đỉnh như vậy được tới với xác suất $2^{-d-1}$. Có nhiều nhất là $s$ đỉnh như vậy, vì dưới mỗi đỉnh có một lá, và các lá dưới các đỉnh khác nhau ở cùng một độ sâu là khác nhau. Vậy

$$ \sum_{\lvert S \rvert > d} \hat{f}(S)^2 = \sum_{\lvert S \rvert > d} (\hat{f}(S) - \hat{g}(S))^2 \le \mathbb{E}[(f - g)^2] \le s \, 2^{-d-1} < \varepsilon , $$

trong đó bất đẳng thức thứ nhất suy ra từ đẳng thức Parseval cho $f - g$, và bước cuối dùng $2^{d + 1} > s/\varepsilon$.
:::

## Ba hàm trên mười hai bit

@fig:tlrn-tail vẽ đuôi $\sum_{\lvert S \rvert > k} \hat{f}(S)^2$ theo $k$ cho ba hàm trên $12$ bit. Chương trình tính chính xác các hệ số.

- Nửa không gian $\operatorname{sgn}(2x_1 + x_2 + \dots + x_{12})$ có $\mathbf{I}[f] = 2.7070$ và một đuôi bằng $0.3338$ ở các bậc lớn hơn $1$. Nó là một hàm lẻ, nên trọng lượng của nó nằm trên các kích thước lẻ, và đuôi chỉ giảm tại các $k$ lẻ.
- Hàm bộ lạc với bốn bộ lạc, mỗi bộ lạc ba bit, có $\mathbf{I}[f] = 2.0098$ và một đuôi bằng $0.0909$ ở các bậc lớn hơn $3$.
- Một bảng ngẫu nhiên, với hạt giống $(12, 2026)$, có $\mathbf{I}[f] = 5.9854$, gần $\frac{n}{2} = 6$, và một đuôi bằng $0.6069$ ở các bậc lớn hơn $5$.

Với hàm bộ lạc và $\varepsilon = 0.1$, @prop:tlrn-influence cho bậc $20.098$. Số này lớn hơn $n$, nên cận không nói gì. Đuôi thật ở các bậc lớn hơn $3$ đã nhỏ hơn $0.1$. Cận của mệnh đề là thô, nhưng nó đúng với mọi hàm, và đó là cận mà ta có thể chứng minh cho toàn bộ các lớp hàm trong @sec:tlrn-classes.

::: figure fig:tlrn-tail {fig=d9-tlrn-tail width=0.7}
Trọng lượng đuôi ở các bậc lớn hơn $k$, với $k = 0, \dots, 12$, của ba hàm trên $12$ bit: nửa không gian $\operatorname{sgn}(2x_1 + x_2 + \dots + x_{12})$, hàm bộ lạc với bốn bộ lạc ba bit, và một bảng ngẫu nhiên. Đuôi của hàm bộ lạc xuống dưới $0.1$ từ $k = 3$. Đuôi của nửa không gian giảm chậm, và chỉ giảm tại các $k$ lẻ. Bảng ngẫu nhiên giữ phần lớn trọng lượng của nó ở các bậc lớn hơn $4$.
:::

::: check chk:tlrn-concentration

1. Một hàm $f$ trên $20$ bit có $\mathbf{I}[f] = 3$. Nó là $0.1$-tập trung đến bậc nào?
2. Vì sao cây trong @prop:tlrn-tree không được có chỉ số lặp lại trên một đường đi, để @eq:tlrn-path là một khai triển Fourier?
3. Hàm chẵn lẻ $\chi_{[n]}$ có tập trung đến bậc $n - 1$ với một $\varepsilon < 1$ nào đó không?
:::
