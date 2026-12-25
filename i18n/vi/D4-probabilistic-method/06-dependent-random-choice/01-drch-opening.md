---
title: Nhiều đỉnh kề chung
source: content/D4-probabilistic-method/06-dependent-random-choice/01-drch-opening.md
source_hash: "16eaea33"
translator: agent
reviewed_by: ""
---

Cho $G$ là một đồ thị hai phía với hai phần $X$ và $Y$, mỗi phần $n$ đỉnh, và có $e$ cạnh. Ta tìm một tập lớn $U \subseteq X$ trong đó mỗi $r$ đỉnh có ít nhất $m$ đỉnh kề chung. Một tập như vậy chứa các bản sao của những đồ thị hai phía thưa, như @sec:drch-embedding sẽ chỉ ra.

::: definition def:drch-common-neighborhood (Lân cận chung)
Cho $G$ là một đồ thị, và $S$ là một tập đỉnh của $G$. [Lân cận chung]{.idx} của $S$ là
$$ N(S) = \{ v \in V(G) : v \text{ kề với mọi đỉnh của } S \} . $$
Với một đỉnh, $N(\{v\}) = N(v)$ là [[neighbourhood|lân cận]] của $v$. Với tập rỗng, $N(\emptyset) = V(G)$, vì mỗi đỉnh đều kề với mọi đỉnh của $\emptyset$. Với một danh sách $T$ các đỉnh, có thể lặp lại, $N(T)$ là lân cận chung của tập các phần tử của nó.
:::

::: lean def:drch-common-neighborhood
:::

Một đồ thị không có khuyên, nên khi $S$ khác rỗng thì không đỉnh nào của $S$ nằm trong $N(S)$. Trong đồ thị hai phía $G$, lân cận chung của một tập khác rỗng trong $Y$ nằm trong $X$.

## Một lân cận chung ngẫu nhiên

Chọn $t$ đỉnh $y_1, \dots, y_t$ của $Y$, mỗi đỉnh chọn ngẫu nhiên đều, độc lập, và cho phép lặp lại. Gọi $T$ là danh sách $(y_1, \dots, y_t)$, và đặt $A = N(T)$. Một đỉnh $x \in X$ nằm trong $A$ khi và chỉ khi mỗi $y_i$ là một đỉnh kề của $x$. Mỗi $y_i$ là đỉnh kề với xác suất $d(x)/n$, trong đó $d(x)$ là [[vertex-degree|bậc]] của $x$. Vậy
$$ \mathbb{P}(x \in A) = \left( \frac{d(x)}{n} \right)^t , \qquad \mathbb{E} \lvert A \rvert = \sum_{x \in X} \left( \frac{d(x)}{n} \right)^t . $$ {#eq:drch-mean-a}
Công thức thứ hai là tính tuyến tính của kỳ vọng (@thm:linearity-expectation-finite). Bậc trung bình của một đỉnh của $X$ là $e/n$. Hàm $z \mapsto \max(z, 0)^t$ lồi trên $\mathbb{R}$, nên bất đẳng thức Jensen (@thm:jensen) cho một đỉnh ngẫu nhiên đều của $X$ cho
$$ \mathbb{E} \lvert A \rvert \ge n \left( \frac{e}{n^2} \right)^t . $$ {#eq:drch-mean-bound}
Trong @fig:drch-opening, $n = 12$, $e = 74$ và $t = 2$. Tổng @eq:drch-mean-a bằng $3.74$, và cận @eq:drch-mean-bound bằng $12 \cdot (74/144)^2 = 3.17$.

Bây giờ cho $S$ là một tập đỉnh của $X$. Tập $S$ nằm trong $A$ khi và chỉ khi mỗi $y_i$ kề với mọi đỉnh của $S$, nghĩa là khi mỗi $y_i$ nằm trong $N(S)$. Vậy
$$ \mathbb{P}(S \subseteq A) = \left( \frac{\lvert N(S) \rvert}{n} \right)^t . $$ {#eq:drch-subset}
Một tập có ít đỉnh kề chung hiếm khi nằm trong $A$, và xác suất đó giảm nhanh khi $t$ tăng. Cách chọn một tập ngẫu nhiên như vậy gọi là **lựa chọn ngẫu nhiên phụ thuộc**. Các biến cố $x \in A$ không độc lập: hai đỉnh có nhiều đỉnh kề chung có xu hướng cùng nằm trong $A$.

::: example ex:drch-two-blocks (Hai khối)
Cho $n$ chẵn. Chia $X$ thành hai nửa $X_1, X_2$ và $Y$ thành hai nửa $Y_1, Y_2$, rồi nối mỗi đỉnh của $X_i$ với mỗi đỉnh của $Y_i$. Khi đó $e = n^2/2$, và mỗi đỉnh có bậc $n/2$. Một cặp $x_1 \in X_1$, $x_2 \in X_2$ không có đỉnh kề chung nào. Một tập ngẫu nhiên gồm $a$ đỉnh của $X$ chứa khoảng $a^2/4$ cặp như vậy.

Lựa chọn ngẫu nhiên phụ thuộc tránh được chúng. Nếu cả $T$ rơi vào $Y_1$ thì $A = X_1$, và mọi tập đỉnh khác rỗng trong $A$ có $n/2$ đỉnh kề chung. Nếu cả $T$ rơi vào $Y_2$ thì $A = X_2$. Trong các trường hợp còn lại, $A$ rỗng. Vậy $\mathbb{P}(A \ne \emptyset) = 2 \cdot 2^{-t}$, và $\mathbb{E} \lvert A \rvert = 2^{1-t} \cdot n/2 = n \, 2^{-t}$, đúng bằng giá trị của @eq:drch-mean-a.
:::

Ví dụ cho thấy cái giá của phương pháp. Trung bình của $\lvert A \rvert$ giảm như $(e/n^2)^t$, nên $t$ phải nhỏ. Trong ví dụ, các cặp xấu không bao giờ vào $A$, nhưng trong một đồ thị tổng quát thì một số tập xấu có vào. @sec:drch-lemma đếm chúng và bỏ một đỉnh khỏi mỗi tập, như phương pháp xóa của Chương 2.

::: check chk:drch-opening
1. Vì sao không đỉnh nào của $Y$ nằm trong $A$?
2. Cho $t = 1$. $A$ là gì, và $\mathbb{E} \lvert A \rvert$ bằng bao nhiêu? Cận @eq:drch-mean-bound có chặt không?
3. Trong @ex:drch-two-blocks với $n = 100$ và $t = 3$, hãy tìm $\mathbb{P}(A \ne \emptyset)$ và $\mathbb{E} \lvert A \rvert$.
:::
