---
title: Chu vi vòng lớn và sắc số lớn
source: content/D3-graph-theory/05-vertex-coloring/04-vcol-erdos-girth.md
source_hash: "ffe45321"
translator: agent
reviewed_by: ""
---

Một đồ thị có chu vi vòng lớn trông giống một cây ở gần mỗi đỉnh: quả cầu bán kính $r$ quanh một đỉnh là một cây khi chu vi vòng lớn hơn $2r + 1$. Cây cần hai màu. Năm 1959 P. Erdős chứng minh rằng một đồ thị có thể trông giống một cây ở gần mọi đỉnh mà vẫn cần nhiều màu [@erdos1959]. Chứng minh của ông thực hiện lời hứa trong phần ghi chú của D1, Chương 13. Nó dùng một đồ thị ngẫu nhiên và chỉ dùng xác suất hữu hạn của D1, Chương 15.

::: theorem thm:vcol-erdos-girth (Định lý Erdős về chu vi vòng và sắc số) {lean="none: Mathlib has the random graph G(V, p), but not the bounds on short cycles and independent sets in it"}
Với mọi số nguyên $k \ge 1$ và $g \ge 3$, có một đồ thị với chu vi vòng lớn hơn $g$ và sắc số lớn hơn $k$.
:::

## Đồ thị ngẫu nhiên

Cố định $n$ và một số $p$ với $0 < p < 1$. Cho $N = \binom{n}{2}$. Không gian $\mathcal{G}(n, p)$ gồm tất cả $2^N$ đồ thị trên tập đỉnh $\{1, \dots, n\}$, và một đồ thị có $m$ cạnh có trọng số
$$ p^m (1 - p)^{N - m} . $$
Hãy nghĩ tới một đồng xu, được tung một lần cho mỗi cặp đỉnh, làm cho cặp đó thành một cạnh với xác suất $p$. Theo định lý nhị thức, tổng các trọng số là $(p + (1 - p))^N = 1$, nên đây là một không gian xác suất hữu hạn như trong D1.

::: lemma lem:vcol-random-pairs (Các cặp cố định trong một đồ thị ngẫu nhiên) {lean="none: Mathlib has the random graph G(V, p) and the probability of one graph, but not the probability that all pairs of a set are edges"}
Cho $F$ là một tập gồm $f$ cặp đỉnh. Trong $\mathcal{G}(n, p)$, xác suất để mọi cặp của $F$ đều là cạnh là $p^f$, và xác suất để không cặp nào của $F$ là cạnh là $(1 - p)^f$.
:::

::: proof
Một đồ thị chứa mọi cặp của $F$ là $F$ cùng với một tập $E'$ gồm các cặp trong $N - f$ cặp còn lại. Trọng số của nó là $p^f \cdot p^{\lvert E' \rvert} (1 - p)^{N - f - \lvert E' \rvert}$. Tổng trên mọi $E'$ là $p^f (p + 1 - p)^{N - f} = p^f$. Khẳng định thứ hai được suy ra theo cùng cách.
:::

## Chứng minh

Ý tưởng có hai bước. Thứ nhất, một đồ thị ngẫu nhiên với $p$ phù hợp có ít chu trình ngắn và không có tập độc lập lớn, với một xác suất dương. Thứ hai, ta xóa một đỉnh khỏi mỗi chu trình ngắn. Đây là [phương pháp xóa]{.idx}. @fig:vcol-girth cho thấy bước thứ hai trên một ví dụ nhỏ.

::: figure fig:vcol-girth {fig=d3-vcol-girth width=1.0}
Phương pháp xóa trên một đồ thị ngẫu nhiên với 14 đỉnh và $p = 0.2$. (a) Các cạnh đậm tạo thành các chu trình độ dài 3 và 4, và trên mỗi chu trình có một đỉnh rỗng được chọn. (b) Bỏ các đỉnh rỗng đi, đồ thị có chu vi vòng 5.
:::

::: proof
Cố định một số $\theta$ với $0 < \theta < 1/g$, và cho $p = n^{\theta - 1}$. Ta lấy $n$ lớn, và ở mỗi bước ta nói nó phải lớn đến mức nào.

*Các chu trình ngắn.* Cho $X$ là số chu trình có độ dài nhiều nhất $g$ trong đồ thị ngẫu nhiên. Một chu trình độ dài $i$ trong $K_n$ được cho bởi một dãy $i$ đỉnh phân biệt, nên $K_n$ có nhiều nhất $n^i$ chu trình như vậy. Theo @lem:vcol-random-pairs mỗi chu trình nằm trong đồ thị ngẫu nhiên với xác suất $p^i$. Theo tính tuyến tính của kỳ vọng (@thm:linearity-expectation-finite, ở dạng @eq:dp-count-mean),
$$ \mathbb{E}[X] \le \sum_{i=3}^{g} n^i p^i = \sum_{i=3}^{g} n^{\theta i} \le g \, n^{\theta g} . $$
Theo bất đẳng thức Markov (@prop:dp-markov),
$$ \mathbb{P}\left( X \ge \frac{n}{2} \right) \le \frac{2 \, \mathbb{E}[X]}{n} \le 2 g \, n^{\theta g - 1} . $$
Vì $\theta g < 1$, vế phải dần tới 0. Vậy nó nhỏ hơn $1/2$ với $n$ lớn.

*Các tập độc lập.* Cho $a = \lceil 3 \ln n / p \rceil$, và cho $Y$ là số tập độc lập cỡ $a$. Một tập gồm $a$ đỉnh là độc lập khi không cặp nào trong $\binom{a}{2}$ cặp của nó là cạnh. Với @lem:vcol-random-pairs, $\binom{n}{a} \le n^a$ và $1 - p \le e^{-p}$,
$$ \mathbb{E}[Y] = \binom{n}{a} (1 - p)^{\binom{a}{2}} \le n^a e^{-p a (a - 1)/2} = \left( n \, e^{-p (a - 1)/2} \right)^a . $$
Ở đây $p(a - 1)/2 \ge (3 \ln n - p)/2 \ge \tfrac{3}{2} \ln n - \tfrac{1}{2}$, nên cơ số nhiều nhất là $e^{1/2} n^{-1/2}$. Với $n \ge 3$ cơ số nhỏ hơn 1, nên $\mathbb{E}[Y] \le e^{1/2} n^{-1/2}$, và số này nhỏ hơn $1/2$ với $n$ lớn. Theo bất đẳng thức Markov, $\mathbb{P}(\alpha \ge a) = \mathbb{P}(Y \ge 1) \le \mathbb{E}[Y] < 1/2$.

*Phép xóa.* Hai biến cố xấu có xác suất mỗi biến cố nhỏ hơn $1/2$, nên với một xác suất dương không biến cố nào xảy ra. Cố định một đồ thị $G$ với $X < n/2$ và $\alpha(G) < a$. Xóa một đỉnh khỏi mỗi chu trình độ dài nhiều nhất $g$. Đồ thị $G'$ còn lại có nhiều hơn $n/2$ đỉnh và không có chu trình nào độ dài nhiều nhất $g$. Một tập độc lập của $G'$ là độc lập trong $G$, nên $\alpha(G') < a$. Theo @eq:vcol-bounds,
$$ \chi(G') \ge \frac{\lvert V(G') \rvert}{\alpha(G')} > \frac{n/2}{a} \ge \frac{n}{2 (3 n^{1 - \theta} \ln n + 1)} \ge \frac{n^\theta}{8 \ln n} , $$
trong đó bước cuối đúng với $n \ge 3$. Vế phải dần tới vô cùng, nên nó lớn hơn $k$ với $n$ lớn. Khi đó $G'$ có chu vi vòng lớn hơn $g$ và $\chi(G') > k$.
:::

Với $n$ lớn, phần lớn các đồ thị trong $\mathcal{G}(n, p)$ cho một $G'$ tốt, nhưng chứng minh không cho biết cách dựng một đồ thị như vậy.

::: remark rem:vcol-local-global (Tô màu không phải là một tính chất địa phương)
Trong một đồ thị có chu vi vòng lớn hơn $2r + 1$, mỗi quả cầu bán kính $r$ là một cây và tô được bằng 2 màu. Tuy vậy, theo @thm:vcol-erdos-girth, toàn bộ đồ thị có thể cần nhiều hơn $k$ màu. Vậy không thông tin địa phương nào quyết định được sắc số.
:::

::: check chk:vcol-erdos-girth
1. Chứng minh dùng $\theta < 1/g$ ở đâu?
2. Vì sao chứng minh xóa đỉnh chứ không xóa cạnh? Điều gì có thể hỏng nếu xóa cạnh?
3. Vì sao mỗi biến cố trong hai biến cố của chứng minh được làm cho có xác suất nhỏ hơn $1/2$, chứ không phải nhỏ hơn 1?
:::
