---
title: "Một cận dưới từ một chỗ thắt cổ chai"
source: content/D15-randomized-algorithms/09-markov-chain-monte-carlo/06-mcmc-bottleneck.md
source_hash: "6afaf1de"
translator: agent
reviewed_by: ""
---

Ghép cặp theo đường cho các cận trên. Một xích cũng có thể chậm, và cận theo chỗ thắt cổ chai của P4 (@prop:mixt-bottleneck) cho thấy điều đó. Nhắc lại luồng $Q(A, B) = \sum_{x \in A, \, y \in B} \pi(x) P(x, y)$ và độ dẫn $\Phi(A) = Q(A, A^c)/\pi(A)$ của một tập $A$ (@def:mixt-conductance). Nếu $0 < \pi(A) \le \frac12$, thì $t_{\mathrm{mix}}(\frac14) \ge 1/(4 \Phi(A))$.

Cho $K_{n, n}$ là đồ thị hai phía đầy đủ với hai phía $L$ và $R$, mỗi phía có $n$ đỉnh. Một tập là độc lập khi và chỉ khi nó nằm trong $L$ hoặc nằm trong $R$. Vậy có $2 \cdot 2^n - 1$ tập độc lập, và
$$
Z(\lambda) = 2 (1 + \lambda)^n - 1 .
$$
Ở một hoạt độ lớn, một tập độc lập điển hình là một tập con lớn của một phía. Để đi sang phía bên kia, xích phải làm trống phía thứ nhất cho tới $\emptyset$, ngược với lực kéo của $\lambda$ (@fig:mcmc-bottleneck).

::: proposition prop:mcmc-bipartite-bottleneck (Một chỗ thắt cổ chai trên đồ thị hai phía đầy đủ) {lean="none: planned for Math3/D15/Ch09MarkovChainMonteCarlo.lean"}
Với mỗi $\lambda > 0$, động lực học Glauber cho mô hình hạt cứng trên $K_{n, n}$ thỏa mãn
$$
t_{\mathrm{mix}}(\tfrac14)
    \ge \frac{(1 + \lambda) \big((1 + \lambda)^n - 1\big)}{2 \lambda} .
$$
Với $\lambda = 1$, cận là $2^n - 1$.
:::

::: proof
Xích tối giản (@sec:mcmc-rules). Cho $A$ là tập các tập con khác rỗng của $L$. Khi đó
$$
\pi(A) = \frac{(1 + \lambda)^n - 1}{2 (1 + \lambda)^n - 1} < \frac12 .
$$
Cho $I \in A$. Một bước thay đổi trạng thái tại một đỉnh. Mỗi đỉnh của $R$ là một láng giềng của mỗi đỉnh của $I$, nên nó bị chặn và vẫn trống. Một bước chỉ có thể rời $A$ nếu nó làm trống đỉnh cuối cùng của $I$, tức là chỉ nếu $I = \{u\}$ và bước đó đi tới $\emptyset$. Bước này chọn $u$ trong $2n$ đỉnh và ra sấp, nên $P(\{u\}, \emptyset) = 1/(2n(1 + \lambda))$. Với $\pi(\{u\}) = \lambda/Z$,
$$
Q(A, A^c) = n \cdot \frac{\lambda}{Z} \cdot \frac{1}{2n (1 + \lambda)}
    = \frac{\lambda}{2 Z (1 + \lambda)} .
$$
Chia cho $\pi(A) = ((1 + \lambda)^n - 1)/Z$. Ta được
$$
\Phi(A) = \frac{\lambda}{2 (1 + \lambda) \big((1 + \lambda)^n - 1\big)} .
$$
Cận theo chỗ thắt cổ chai $t_{\mathrm{mix}}(\frac14) \ge 1/(4 \Phi(A))$ cho điều cần chứng minh.
:::

Đồ thị $K_{n, n}$ có $2n$ đỉnh và $\Delta = n$. Vậy với mỗi $\lambda > 0$ cố định, thời gian trộn tăng theo hàm mũ của số đỉnh. Ở đây @prop:mcmc-hardcore-fast chỉ cho trộn nhanh với $\lambda < 1/(n - 1)$.

::: example ex:mcmc-k33 (Ba đỉnh ở mỗi phía)
Cho $n = 3$ và $\lambda = 1$. Có $15$ tập độc lập, và $\pi$ là phân phối đều. Vậy $\pi(A) = \frac{7}{15}$, $Q(A, A^c) = 3 \cdot \frac{1}{15} \cdot \frac{1}{12} = \frac{1}{60}$, $\Phi(A) = \frac{1}{28}$, và cận là $7$. Chương trình `TestNumbersBottleneck` tính được $d(29) \approx 0.2538$ và $d(30) \approx 0.2463$, nên $t_{\mathrm{mix}}(\frac14) = 30$. Với $n = 1, 2, 3, 4, 5$, các cận là $1, 3, 7, 15, 31$, và các giá trị chính xác là $3, 12, 30, 63, 124$.
:::

::: figure fig:mcmc-bottleneck {fig=d15-mcmc-bottleneck width=0.85}
$15$ tập độc lập của $K_{3, 3}$, xem như các trạng thái của xích. Bên trái là $7$ tập con khác rỗng của $L$, xếp theo cỡ, và bên phải là $7$ tập con khác rỗng của $R$. Các đoạn thẳng nối các trạng thái mà một bước có thể nối. Cách duy nhất để đi từ một phía sang phía kia là qua $\emptyset$ ở giữa, và chỉ ba tập có cỡ $1$ ở mỗi phía dẫn tới đó.
:::

Cùng ý tưởng này cho các cận dưới với các cách tô màu. Trên hình sao $K_{1, n}$ với $3$ màu, tập các cách tô màu có màu $1$ tại tâm có xác suất $\frac13$ và một độ dẫn nhỏ (@exr:mcmc-star).

::: check chk:mcmc-bottleneck

1. Tại sao $\pi(A) < \frac12$ với mọi $\lambda > 0$?
2. Hãy cho $\Phi(A)$ với $K_{2, 2}$ và $\lambda = 1$.
:::
