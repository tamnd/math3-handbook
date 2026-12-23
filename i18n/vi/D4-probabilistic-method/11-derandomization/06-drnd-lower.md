---
title: "Một cận dưới cho không gian mẫu"
source: content/D4-probabilistic-method/11-derandomization/06-drnd-lower.md
source_hash: "34f94e85"
translator: agent
reviewed_by: ""
---

Không gian đa thức có $p^k$ điểm, khoảng $n^k$ với $n$ biến. Một không gian độc lập $k$-bộ có thể nhỏ hơn nhiều không? Đại số tuyến tính cho một giới hạn, do Alon, Babai và Itai tìm ra [@alonbabaiitai1986].

## Cận

::: theorem thm:drnd-sample-lower (Kích thước của một không gian độc lập k-bộ) {lean="none: a linear algebra rank argument; the proof is long"}
Cho $k, n \ge 1$, và cho $X_1, \dots, X_n$ là các biến ngẫu nhiên độc lập $k$-bộ trên một không gian xác suất hữu hạn. Giả sử không có $X_j$ nào là hằng trên tập $\Omega'$ các điểm có xác suất dương. Khi đó
$$ \lvert \Omega' \rvert \ge \sum_{i=0}^{\lfloor k/2 \rfloor} \binom{n}{i} . $$ {#eq:drnd-sample-lower}
:::

::: proof
Gọi $V$ là không gian vectơ các hàm thực trên $\Omega'$, với tích trong $\langle f, g \rangle = \mathbb{E}[fg] = \sum_{\omega \in \Omega'} \mathbb{P}(\{\omega\}) f(\omega) g(\omega)$. Mỗi trọng số $\mathbb{P}(\{\omega\})$ đều dương, nên $\langle f, f \rangle > 0$ với $f \ne 0$, và đây là một tích trong (@def:inner-product). $\lvert \Omega' \rvert$ hàm bằng 1 tại một điểm và bằng 0 ở mọi nơi khác sinh ra $V$. Theo @thm:exchange, một họ độc lập tuyến tính trong $V$ có nhiều nhất $\lvert \Omega' \rvert$ phần tử.

Với mỗi $j$, $X_j$ nhận hai giá trị khác nhau trên $\Omega'$, cả hai đều với xác suất dương. Vậy phương sai $\sigma_j^2$ của nó dương. Đặt $\mu_j = \mathbb{E} X_j$ và $W_j = (X_j - \mu_j)/\sigma_j$. Khi đó $\mathbb{E} W_j = 0$ và $\mathbb{E} W_j^2 = 1$. Với $S \subseteq [n]$ có $\lvert S \rvert \le \lfloor k/2 \rfloor$, đặt $W_S = \prod_{j \in S} W_j$, với $W_\emptyset = 1$.

Lấy hai tập $S$ và $T$ như vậy. Khi đó
$$ W_S W_T = \prod_{j \in S \triangle T} W_j \prod_{j \in S \cap T} W_j^2 , $$
trong đó $S \triangle T$ là tập các chỉ số thuộc đúng một trong hai tập $S$ và $T$. Các biến $X_j$ với $j \in S \cup T$ có nhiều nhất $k$ biến, nên chúng độc lập. Mỗi thừa số là một hàm của một biến khác nhau trong số đó, nên các thừa số độc lập (@prop:jd-functions-independent). Theo @thm:expectation-product-independent, dùng một lần cho mỗi thừa số, trung bình của tích bằng tích các trung bình. Mỗi $W_j$ có trung bình 0 và mỗi $W_j^2$ có trung bình 1. Vậy $\langle W_S, W_T \rangle = 1$ nếu $S = T$ và bằng 0 nếu không.

Do đó các hàm $W_S$ tạo thành một họ trực chuẩn. Theo @thm:orthogonal-independent, chúng độc lập tuyến tính. Có một hàm cho mỗi tập gồm nhiều nhất $\lfloor k/2 \rfloor$ chỉ số, và số các tập này là vế phải của @eq:drnd-sample-lower.
:::

Với $k$ cố định, cận vào khoảng $n^{\lfloor k/2 \rfloor} / \lfloor k/2 \rfloor !$, nên một phép tìm kiếm tốn thời gian tăng như một lũy thừa của $n$ với số mũ tăng theo $k$. Không gian mẫu nhỏ chỉ có ích với $k$ nhỏ. Với $k = n$, cận ít nhất bằng $2^{n-1}$.

## Các cách dựng gần cận đến đâu?

Với $k = 2$, cận là $n + 1$, và không gian của @prop:drnd-pairwise-bits đạt cận này với $n = 2^b - 1$. Với $k$ lớn hơn, không gian đa thức, với $p^k$ điểm, còn cách xa cận. Alon, Babai và Itai đã dựng các bit đều độc lập $k$-bộ trên một tập điểm cỡ $n^{\lfloor k/2 \rfloor}$, bằng các mã trên trường hai phần tử [@alonbabaiitai1986]. Vậy số mũ $\lfloor k/2 \rfloor$ là đúng. @fig:drnd-lower so sánh hai kích thước với $k = 4$.

::: figure fig:drnd-lower {fig=d4-drnd-lower width=1}
Kích thước của các không gian mẫu độc lập 4-bộ cho $n$ biến, $5 \le n \le 100$, theo thang lôgarit. Cận dưới $1 + n + \binom{n}{2}$ của @thm:drnd-sample-lower, so với kích thước $p^4$ của không gian đa thức với số nguyên tố nhỏ nhất $p \ge n$. Tại $n = 100$, cận là $5051$ và không gian có $101^4 = 104060401$ điểm.
:::

Trong @fig:drnd-lower, với $k = 4$, cận tăng như $n^2$ và không gian đa thức tăng như $n^4$. Định lý đúng cho mọi biến ngẫu nhiên không phải hằng, không chỉ cho các bit.

::: check chk:drnd-lower
1. @thm:drnd-sample-lower cho gì với $n = 7$ và $k = 3$? Không gian của @prop:drnd-pairwise-bits với $b = 3$ có bao nhiêu điểm?
2. Chứng minh dùng việc các $X_j$ không phải hằng ở đâu?
3. Tại sao chứng minh dùng các tích trên các tập gồm nhiều nhất $k/2$ chỉ số, mà không phải $k$?
:::
