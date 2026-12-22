---
title: Phân phối siêu bội
source: content/P1-probability/05-discrete-distributions/03-dl-hypergeometric.md
source_hash: "92c6c20d"
translator: agent
reviewed_by: ""
---

Một nhà máy giao các hộp 100 bóng đèn. Người mua kiểm tra 10 bóng của mỗi hộp, chọn ngẫu nhiên, và nhận hộp nếu cả 10 bóng đều sáng. Một hộp có 5 bóng hỏng. Khả năng người mua nhận hộp đó là bao nhiêu? Các lần kiểm tra là các lần rút không hoàn lại: một bóng đã kiểm tra thì không được kiểm tra lại. Vậy các lần rút không độc lập, và số bóng hỏng trong mẫu không có phân phối nhị thức. Mục này cho phân phối của nó, và chỉ ra khi nào phân phối nhị thức vẫn là một xấp xỉ tốt.

## Rút không hoàn lại

Một cái bình chứa $N$ quả bóng, trong đó $K$ quả màu đỏ. Ta rút ngẫu nhiên $n \le N$ quả không hoàn lại, sao cho mỗi tập trong $\binom{N}{n}$ tập gồm $n$ quả bóng có cùng xác suất. Gọi $X$ là số quả đỏ rút được. Một tập có đúng $k$ quả đỏ gồm $k$ quả trong $K$ quả đỏ và $n - k$ quả trong $N - K$ quả còn lại. Vậy có $\binom{K}{k} \binom{N-K}{n-k}$ tập như vậy.

::: definition def:hypergeometric (Phân phối siêu bội)
Cho $N \ge 1$, $0 \le K \le N$ và $1 \le n \le N$ là các số nguyên. Một biến ngẫu nhiên $X$ có **phân phối siêu bội** với các tham số $N$, $K$ và $n$ nếu
$$ \mathbb{P}(X = k) = \frac{\binom{K}{k} \binom{N - K}{n - k}}{\binom{N}{n}} , \qquad k = 0, 1, \ldots, n , $$
với quy ước $\binom{a}{b} = 0$ khi $b > a$. Ta viết $X \sim \operatorname{Hyp}(N, K, n)$.
:::

::: lean def:hypergeometric
:::

Quy ước này làm xác suất bằng 0 khi $k > K$ hoặc $n - k > N - K$, tức là khi bình có quá ít bóng của một màu. Tổng các xác suất bằng 1, vì các tập $n$ quả bóng được phân chia theo số quả đỏ của chúng. @fig:dl-hypergeometric-urn vẽ một cái bình và phân phối của số quả đỏ.

::: figure fig:dl-hypergeometric-urn {fig=p1-hypergeometric-urn width=1}
Rút không hoàn lại. (a) Một cái bình có $N = 20$ quả bóng, trong đó $K = 8$ quả màu đỏ (tô đậm); một lần rút $n = 5$ quả được khoanh tròn. (b) Phân phối $\operatorname{Hyp}(20, 8, 5)$ của số quả đỏ rút được (cột) và phân phối $\operatorname{Bin}(5, 0.4)$ của các lần rút có hoàn lại (chấm). Phân phối siêu bội hẹp hơn một chút.
:::

::: example ex:dl-lotto (Các ví dụ: xổ số và hộp bóng đèn)
1. Trong một kỳ xổ số, 6 trong các số từ 1 đến 49 được rút ra, và một người chơi đã chọn 6 số. Số con số của người chơi nằm trong các số được rút có phân phối $\operatorname{Hyp}(49, 6, 6)$: bình chứa 49 số, và 6 số đã chọn là các quả “đỏ”. Khả năng đúng chính xác 3 số là $\binom63 \binom{43}{3} / \binom{49}{6} \approx 0.0177$, và khả năng đúng cả 6 số là $1 / 13\,983\,816$.
2. Trong hộp bóng đèn, số bóng hỏng trong mẫu có phân phối $\operatorname{Hyp}(100, 5, 10)$. Người mua nhận hộp với xác suất $\binom{95}{10} / \binom{100}{10} \approx 0.584$. Nếu rút có hoàn lại, số đếm sẽ là $\operatorname{Bin}(10, 0.05)$, và khả năng không có bóng hỏng nào sẽ là $0.95^{10} \approx 0.599$.
:::

## Kỳ vọng và phương sai

Ta xếp các quả bóng theo thứ tự rút. Khi đó mỗi lần rút có thứ tự trong $N (N-1) \cdots (N - n + 1)$ lần rút có thứ tự có cùng xác suất. Gọi $I_i$ là hàm chỉ thị của biến cố quả bóng thứ $i$ được rút là quả đỏ, sao cho $X = I_1 + \cdots + I_n$. Các hàm chỉ thị không độc lập, nhưng tính tuyến tính không cần tính độc lập.

::: proposition prop:dl-hypergeometric-mean-variance (Kỳ vọng và phương sai của phân phối siêu bội)
Cho $X \sim \operatorname{Hyp}(N, K, n)$, và đặt $p = K / N$. Khi đó
$$ \mathbb{E}[X] = np \qquad \text{và} \qquad \operatorname{Var}(X) = np(1 - p) \, \frac{N - n}{N - 1} , $$
trong đó thừa số cuối được hiểu là 1 khi $N = 1$.
:::

::: proof
Quả bóng thứ $i$ được rút có khả năng như nhau là mỗi quả trong $N$ quả bóng, do tính đối xứng: đổi vai trò của các vị trí $1$ và $i$ cho một song ánh từ tập các lần rút có thứ tự lên chính nó. Vậy $\mathbb{P}(I_i = 1) = K / N = p$, và $\mathbb{E}[X] = np$ theo @thm:linearity-expectation. Tương tự, với $i \ne j$, cặp gồm quả bóng thứ $i$ và thứ $j$ có khả năng như nhau là mỗi cặp có thứ tự trong $N(N-1)$ cặp có thứ tự gồm hai quả bóng khác nhau. Vậy $\mathbb{E}[I_i I_j] = \mathbb{P}(I_i = I_j = 1) = \frac{K(K-1)}{N(N-1)}$. Bây giờ $X(X - 1) = X^2 - X = \sum_{i \ne j} I_i I_j$, vì $I_i^2 = I_i$. Có $n(n-1)$ cặp có thứ tự $i \ne j$, nên
$$ \mathbb{E}[X(X-1)] = n(n-1) \frac{K(K-1)}{N(N-1)} = n(n-1) \, p \, \frac{K - 1}{N - 1} . $$
Khi đó $\operatorname{Var}(X) = \mathbb{E}[X(X-1)] + np - n^2 p^2$. Đưa $np$ ra ngoài và quy đồng phần còn lại với mẫu số $N - 1$:
$$ \operatorname{Var}(X) = np \Big( \frac{(n - 1)(K - 1) + (N - 1) - np(N - 1)}{N - 1} \Big) . $$
Với $K = pN$, tử số là $nK - n - K + 1 + N - 1 - npN + np = N - n - K + np = (N - n)(1 - p)$. Điều này cho công thức cần chứng minh.
:::

::: lean prop:dl-hypergeometric-mean-variance
:::

Kỳ vọng giống như khi rút có hoàn lại. Phương sai nhỏ hơn theo thừa số $\frac{N - n}{N - 1}$, gọi là hệ số hiệu chỉnh tổng thể hữu hạn. Khi không hoàn lại, mỗi quả đỏ được rút làm cho quả đỏ tiếp theo khó xuất hiện hơn, và số đếm ít phân tán hơn. Nếu ta rút cả $N$ quả bóng, thừa số này bằng 0: khi đó chắc chắn $X = K$.

## Khi bình lớn

Nếu bình chứa một triệu quả bóng và ta rút mười quả, việc có bỏ bóng lại hay không hầu như không quan trọng. Mệnh đề tiếp theo làm điều này chính xác.

::: proposition prop:hypergeometric-binomial-limit (Phân phối siêu bội tiến tới phân phối nhị thức)
Cố định $n \ge 1$ và $0 \le k \le n$. Với mỗi $N$, cho $X_N \sim \operatorname{Hyp}(N, K_N, n)$, và giả sử $K_N / N \to p$ khi $N \to \infty$. Khi đó
$$ \lim_{N \to \infty} \mathbb{P}(X_N = k) = \binom{n}{k} p^k (1 - p)^{n - k} . $$
:::

::: proof
Viết $(a)_j = a(a-1) \cdots (a - j + 1)$ cho tích giảm gồm $j$ thừa số. Vì $\binom{a}{j} = (a)_j / j!$,
$$ \mathbb{P}(X_N = k) = \frac{(K_N)_k}{k!} \cdot \frac{(N - K_N)_{n-k}}{(n-k)!} \cdot \frac{n!}{(N)_n} = \binom{n}{k} \frac{(K_N)_k \, (N - K_N)_{n-k}}{(N)_n} . $$
Tách $(N)_n$ thành $k$ thừa số đầu và $n - k$ thừa số cuối. Khi đó phân số là tích của $n$ tỉ số:
$$ \prod_{i=0}^{k-1} \frac{K_N - i}{N - i} \cdot \prod_{j=0}^{n-k-1} \frac{N - K_N - j}{N - k - j} . $$
Với $i$ và $j$ cố định, chia tử số và mẫu số cho $N$: các tỉ số thứ nhất tiến tới $p$ và các tỉ số thứ hai tiến tới $1 - p$. Tích của hữu hạn thừa số hội tụ thì hội tụ tới tích các giới hạn, tức là $p^k (1-p)^{n-k}$.
:::

::: lean prop:hypergeometric-binomial-limit
:::

Hộp bóng đèn cho thấy độ lớn của sai số với một cái bình cỡ vừa: 0.584 so với 0.599. Một quy tắc dùng trong thực hành là xấp xỉ nhị thức tốt khi mẫu nhỏ hơn khoảng một phần mười của bình.

::: pitfall pit:dl-sampling-independence (Mẫu lấy từ một tổng thể)
Một cuộc thăm dò hỏi 1000 người của một thành phố là một lần rút không hoàn lại, nên số câu trả lời “có” có phân phối siêu bội, không phải phân phối nhị thức. Với một thành phố một triệu dân, sự khác biệt quá nhỏ để đáng kể, theo @prop:hypergeometric-binomial-limit. Với một lớp 30 học sinh và một mẫu 10 người thì không như vậy: thừa số $\frac{N-n}{N-1} = \frac{20}{29}$ làm phương sai giảm gần một phần ba.
:::

::: check chk:dl-hypergeometric
1. Chọn ngẫu nhiên một ủy ban 4 người từ 6 nữ và 4 nam. Tìm xác suất ủy ban có đúng 2 nữ, và kỳ vọng của số nữ.
2. Chia một xấp 13 lá bài từ một bộ 52 lá. Tìm kỳ vọng và phương sai của số lá át.
3. Giải thích mà không tính toán vì sao $\operatorname{Hyp}(N, K, N)$ là phân phối của một hằng số.
:::
