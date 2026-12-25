---
title: "Các biến dưới Gauss"
source: content/C5-data-analysis/10-random-projections/02-jll-subgaussian.md
source_hash: "17329169"
translator: agent
reviewed_by: ""
---

Mỗi phần tử của $Gx$ là một tổng $\sum_j g_j x_j$ của các số hạng độc lập. Với một ma trận dấu, tổng này không có phân phối chuẩn, nhưng các đuôi của nó giảm nhanh như các đuôi chuẩn.

## Định nghĩa

::: definition def:jll-subgaussian (Biến ngẫu nhiên dưới Gauss)
Cho $\sigma \ge 0$. Một biến ngẫu nhiên $X$ là **dưới Gauss** với **phương sai đại diện** $\sigma^2$ khi $\operatorname{E} X = 0$ và
$$ \operatorname{E} e^{tX} \le e^{\sigma^2 t^2 / 2} \quad \text{for every } t \in \mathbb{R} . $$ {#eq:jll-subgaussian}
Ta viết $X \in \operatorname{subG}(\sigma^2)$.
:::

::: lean def:jll-subgaussian
:::

Vế phải của @eq:jll-subgaussian là hàm sinh mômen của một biến chuẩn với trung bình 0 và phương sai $\sigma^2$ (@prop:mgf-normal). Ba sự kiện suy ra ngay. Nếu $X \in \operatorname{subG}(\sigma^2)$ thì $cX \in \operatorname{subG}(c^2 \sigma^2)$ với mỗi số thực $c$, và $X \in \operatorname{subG}(\tau^2)$ với mỗi $\tau \ge \sigma$. Phương sai của $X$ không quá $\sigma^2$ (@exr:jll-variance-proxy).

::: proposition prop:jll-gaussian-bounded (Biến chuẩn và biến bị chặn)
1. Nếu $X$ có phân phối chuẩn với trung bình 0 và phương sai $\sigma^2$ thì $X \in \operatorname{subG}(\sigma^2)$.
2. Nếu $a \le X \le b$ và $\operatorname{E} X = 0$ thì $X \in \operatorname{subG}\big((b - a)^2/4\big)$.

Nói riêng, một dấu ngẫu nhiên và một biến phân phối đều trên $[-1, 1]$ đều thuộc $\operatorname{subG}(1)$.
:::

::: proof
Với phần 1, @prop:mgf-normal cho $\operatorname{E} e^{tX} = e^{\sigma^2 t^2/2}$, nên @eq:jll-subgaussian xảy ra dấu bằng. Với phần 2, bổ đề Hoeffding (@lem:lln-hoeffding-lemma) cho
$$ \operatorname{E} e^{tX} \le e^{t^2 (b - a)^2 / 8} = e^{\sigma^2 t^2 / 2} \quad \text{with } \sigma^2 = \frac{(b - a)^2}{4} . $$
Một dấu ngẫu nhiên và biến phân phối đều có trung bình 0 và nằm trong $[-1, 1]$, nên $\sigma^2 = 2^2/4 = 1$.
:::

::: lean prop:jll-gaussian-bounded
:::

Phương sai đại diện của phần 2 không phải lúc nào cũng nhỏ nhất: biến phân phối đều trên $[-1, 1]$ thuộc $\operatorname{subG}(\frac13)$ (@exr:jll-uniform-proxy).

## Cận đuôi

::: proposition prop:jll-subgaussian-tail (Đuôi dưới Gauss)
Cho $X \in \operatorname{subG}(\sigma^2)$ với $\sigma > 0$. Với mọi $s \ge 0$,
$$ P(X \ge s) \le e^{-s^2/(2\sigma^2)} , \qquad P(\lvert X \rvert \ge s) \le 2 e^{-s^2/(2\sigma^2)} . $$ {#eq:jll-subgaussian-tail}
:::

::: proof
Theo cận Chernoff (@thm:chernoff-bound) và @eq:jll-subgaussian, với mỗi $t \ge 0$,
$$ P(X \ge s) \le e^{-ts} \operatorname{E} e^{tX} \le \exp\Big( -ts + \frac{\sigma^2 t^2}{2} \Big) . $$
Số mũ nhỏ nhất tại $t = s/\sigma^2$, nơi nó bằng $-s^2/(2\sigma^2)$. Đây là cận thứ nhất. Biến $-X$ có trung bình 0 và $\operatorname{E} e^{t(-X)} = \operatorname{E} e^{(-t)X} \le e^{\sigma^2 t^2/2}$, nên $-X \in \operatorname{subG}(\sigma^2)$ và $P(X \le -s) \le e^{-s^2/(2\sigma^2)}$. Cận hợp (@thm:union-bound) cộng hai đuôi lại.
:::

::: lean prop:jll-subgaussian-tail
:::

@fig:jll-subgaussian so sánh cận này với ba đuôi chính xác.

::: figure fig:jll-subgaussian {fig=c5-jll-subgaussian width=1}
Các đuôi hai phía $P(\lvert X \rvert \ge s)$ của ba biến thuộc $\operatorname{subG}(1)$ theo $s$, trên thang lôgarit: một biến chuẩn tắc, một dấu ngẫu nhiên và một biến phân phối đều trên $[-1, 1]$. Đường cong nét đứt là cận $2 e^{-s^2/2}$ của @prop:jll-subgaussian-tail. Dấu ngẫu nhiên và biến phân phối đều không có đuôi vượt quá $s = 1$.
:::

Với một biến chuẩn tắc $Z$, $P(\lvert Z \rvert \ge 3) = 0.0027$, so với cận $2 e^{-4.5} = 0.0222$. Cận này quá lớn, nhưng số mũ của nó thì đúng.

## Tổng của các biến độc lập

::: theorem thm:jll-subgaussian-sum (Tổng của các biến dưới Gauss)
Cho $X_1, \dots, X_n$ là các biến ngẫu nhiên độc lập với $X_i \in \operatorname{subG}(\sigma_i^2)$, và cho $a_1, \dots, a_n$ là các số thực. Khi đó
$$ \sum_{i=1}^n a_i X_i \in \operatorname{subG}\Big( \sum_{i=1}^n a_i^2 \sigma_i^2 \Big) . $$ {#eq:jll-subgaussian-sum}
:::

::: proof
Tổng có trung bình 0 theo tính tuyến tính của kỳ vọng (@thm:linearity-expectation). Với mỗi $t$, các biến $e^{t a_i X_i}$ độc lập, nên kỳ vọng của tích của chúng bằng tích các kỳ vọng của chúng (@thm:expectation-product-independent). Áp dụng @eq:jll-subgaussian tại điểm $t a_i$,
$$ \operatorname{E} \exp\Big( t \sum_{i=1}^n a_i X_i \Big) = \prod_{i=1}^n \operatorname{E} e^{(t a_i) X_i} \le \prod_{i=1}^n e^{\sigma_i^2 a_i^2 t^2 / 2} = \exp\Big( \frac{t^2}{2} \sum_{i=1}^n a_i^2 \sigma_i^2 \Big) . $$
:::

::: lean thm:jll-subgaussian-sum
:::

Chứng minh cần tính độc lập. Không có nó, $X + X = 2X$ thuộc $\operatorname{subG}(4\sigma^2)$ và nói chung không thuộc $\operatorname{subG}(2\sigma^2)$ (@exr:jll-independence).

Định lý cho bất đẳng thức Hoeffding của P1 (@thm:hoeffding) trong hai dòng. Cho $X_1, \dots, X_n$ độc lập với $a_i \le X_i \le b_i$, và cho $S = \sum_i X_i$. Theo @prop:jll-gaussian-bounded, $X_i - \operatorname{E} X_i \in \operatorname{subG}((b_i - a_i)^2/4)$. Theo @thm:jll-subgaussian-sum và @prop:jll-subgaussian-tail,
$$ P(S - \operatorname{E} S \ge s) \le \exp\Big( -\frac{2 s^2}{\sum_i (b_i - a_i)^2} \Big) . $$ {#eq:jll-hoeffding}

## Một hàng của một phép chiếu

Cho $g \in \mathbb{R}^d$ có các phần tử độc lập thuộc $\operatorname{subG}(1)$, chuẩn tắc hoặc là dấu, và cho $x \in \mathbb{R}^d$ cố định. Theo @thm:jll-subgaussian-sum, $g^{\mathsf T} x \in \operatorname{subG}(\lVert x \rVert^2)$, và theo @prop:jll-subgaussian-tail
$$ P\big( \lvert g^{\mathsf T} x \rvert \ge s \lVert x \rVert \big) \le 2 e^{-s^2/2} . $$
Như vậy mỗi phần tử của $Gx$ có đuôi chuẩn trên thang $\lVert x \rVert$. Mục tiếp theo chặn đuôi của $\lVert Gx \rVert^2$, một tổng của $k$ bình phương độc lập của các phần tử như thế.

::: check chk:jll-subgaussian
1. Cho $X$ nhận các giá trị $1$ và $-1$ với xác suất $\frac12$ mỗi giá trị. Hãy chứng minh rằng $\operatorname{E} e^{tX} = \cosh t$. @prop:jll-gaussian-bounded cho phương sai đại diện nào, và nó cho phương sai đại diện nào với $3X$?
2. Cho $X \in \operatorname{subG}(\sigma^2)$. $X + X$ có thuộc $\operatorname{subG}(2\sigma^2)$ không? Giả thiết nào của @thm:jll-subgaussian-sum không thỏa mãn?
3. Với 100 lần tung một đồng xu cân đối, @eq:jll-hoeffding cho gì đối với $P(\lvert S - 50 \rvert \ge 20)$?
:::
