---
title: "Các cận theo entropy"
source: content/P5-information-theory/05-source-coding/04-srcd-bounds.md
source_hash: "81ce6d61"
translator: agent
reviewed_by: ""
---

Cho $X$ là một chữ cái ngẫu nhiên có phân phối $p$. Một mã với các độ dài $\ell_x$ có độ dài trung bình
$$ L = \mathbb{E}[\ell_X] = \sum_x p(x) \, \ell_x . $$
Ta tìm $L$ nhỏ nhất dưới điều kiện Kraft. Trong @ex:entr-no-fewer, một phương pháp hỏi là một mã với hai chữ số. Cùng chứng minh ấy dùng được cho mọi mã.

::: theorem thm:srcd-entropy-bound (Các cận của độ dài trung bình) {lean="none: chưa có trong Mathlib"}
Cho $X$ có phân phối $p$ trên một bảng chữ cái hữu hạn hoặc đếm được $\mathcal{X}$, và xét các mã dùng $D$ chữ số.

1. Mỗi mã giải mã được duy nhất cho $\mathcal{X}$ có $L \ge H_D(X)$. Nếu $H(X) < \infty$, thì đẳng thức xảy ra khi và chỉ khi $p(x) = D^{-\ell_x}$ với mọi $x \in \mathcal{X}$.
2. Giả sử ít nhất hai chữ cái có xác suất dương, và $H(X) < \infty$. Khi đó các chữ cái có xác suất dương có một mã tiền tố với $L < H_D(X) + 1$.
3. Nếu chỉ một chữ cái có xác suất dương, thì $H_D(X) = 0$, và $L$ nhỏ nhất là 1.
:::

::: proof
*Phần 1.* Đặt $q(x) = D^{-\ell_x}$. Theo @thm:srcd-mcmillan, $\sum_x q(x) \le 1$. Bất đẳng thức Gibbs (@lem:entr-gibbs) cho
$$ H(X) \le \sum_x p(x) \log \frac1{q(x)} = \sum_x p(x) \, \ell_x \log D = L \log D . $$
Chia cho $\log D$. Với $H(X) = \infty$, bất đẳng thức này nói rằng $L = \infty$. Với $H(X) < \infty$, đẳng thức xảy ra khi và chỉ khi $q = p$ trên toàn bộ bảng chữ cái.

*Phần 2.* Bây giờ $0 < p(x) < 1$ với mỗi chữ cái có xác suất dương. Lấy
$$ \ell_x = \Big\lceil \log_D \frac1{p(x)} \Big\rceil \ge 1 . $$ {#eq:srcd-shannon}
Khi đó $D^{-\ell_x} \le p(x)$, nên tổng Kraft không vượt quá 1. Theo @thm:srcd-kraft, có một mã tiền tố với các độ dài này. Ta có $\ell_x < \log_D \frac1{p(x)} + 1$, và lấy trung bình theo $p$ ta được $L < H_D(X) + 1$.

*Phần 3.* Entropy là $1 \cdot \log 1 = 0$. Một từ mã không rỗng, nên $L \ge 1$, và một từ gồm một chữ số có $L = 1$.
:::

Mã có các độ dài ở @eq:srcd-shannon là **mã Shannon** của phân phối $p$. Một chữ cái nhận số chữ số mà độ bất ngờ $\log_D(1/p(x))$ của nó đòi hỏi, làm tròn lên. Toàn bộ phần mất thêm đến từ việc làm tròn.

Trong phần 1, một chữ cái có xác suất 0 cũng được tính. Tính trung bình, từ mã của chữ cái này không tốn gì, nhưng nó chiếm một phần của tổng Kraft. Vậy một mã có một chữ cái như thế không bao giờ có đẳng thức. Với $D = 2$, đẳng thức cần các xác suất như $\frac12, \frac14, \frac18, \frac18$.

::: example ex:srcd-ten (Mười chữ cái)
Mười chữ cái có các xác suất 0.24, 0.18, 0.14, 0.11, 0.09, 0.08, 0.06, 0.05, 0.03 và 0.02. Entropy là 3.015. Mã Shannon có các độ dài 3, 3, 3, 4, 4, 4, 5, 5, 6, 6 và trung bình 3.65. Tổng Kraft của mã này là $\frac{21}{32}$, nên còn nhiều từ chưa dùng. Một mã tối ưu, lấy từ mục tiếp theo, có trung bình 3.05. @fig:srcd-lengths so sánh các độ dài.
:::

::: figure fig:srcd-lengths {fig=p5-srcd-lengths width=1.0}
Các độ dài của mã Shannon (các cột) và của mã Huffman (các điểm) cho mười chữ cái. Đường kẻ biểu diễn $\log(1/p(x))$. Mã Shannon không bao giờ xuống dưới đường này. Mã Huffman xuống dưới đường này ở bảy trong mười chữ cái, và mã Huffman có trung bình nhỏ hơn, 3.05 so với 3.65.
:::

## Chi phí của một phân phối sai

Một mã được làm cho phân phối $q$, nhưng các chữ cái có phân phối $p$. Độ phân kỳ của Chương 2 là cái giá phải trả cho mỗi chữ cái, sai khác không quá một bit.

::: proposition prop:srcd-wrong-law (Mã cho một phân phối sai) {lean="none: chưa có trong Mathlib"}
Cho $\mathcal{X}$ là hữu hạn, cho $p$ và $q$ là các phân phối trên $\mathcal{X}$, và giả sử $0 < q(x) < 1$ với mọi $x$. Các độ dài $\ell_x = \lceil \log(1/q(x)) \rceil$ thuộc về một mã tiền tố với hai chữ số. Nếu $X$ có phân phối $p$, thì độ dài trung bình thỏa mãn
$$ H(X) + D(p \,\Vert\, q) \le L < H(X) + D(p \,\Vert\, q) + 1 . $$
:::

::: proof
Vì $q(x) < 1$, mỗi $\ell_x$ ít nhất là 1. Vì $2^{-\ell_x} \le q(x)$, tổng Kraft không vượt quá 1, và mã tồn tại. Lấy trung bình theo $p$ trong $\log \frac1{q(x)} \le \ell_x < \log \frac1{q(x)} + 1$. Theo @eq:mutu-cross, trung bình của $\log(1/q(X))$ là $H(X) + D(p \,\Vert\, q)$.
:::

Chẳng hạn, giả sử mười chữ cái của @ex:srcd-ten thật ra đồng khả năng. Entropy của chúng là $\log 10 = 3.322$. Với mã Shannon của phân phối sai, độ dài trung bình là $\frac1{10}(3 + 3 + 3 + 4 + 4 + 4 + 5 + 5 + 6 + 6) = 4.3$. Độ phân kỳ của phân phối đều so với phân phối của ví dụ là 0.354, nên hai cận là 3.676 và 4.676.

## Các khối chữ cái

Một bit cho mỗi chữ cái là cái giá cao nếu entropy nhỏ. Một mã cho các khối gồm $n$ chữ cái chỉ trả cái giá của việc làm tròn một lần cho cả khối.

::: corollary cor:srcd-blocks (Mã cho các khối) {lean="none: chưa có trong Mathlib"}
Cho $X_1, X_2, \ldots$ là một nguồn dừng có bảng chữ cái hữu hạn và tốc độ entropy $\overline H$. Gọi $L_n$ là độ dài trung bình nhỏ nhất của một mã giải mã được duy nhất với hai chữ số cho các từ $X^n$. Khi đó
$$ H(X^n) \le L_n \le H(X^n) + 1 , $$
và $\frac1n L_n \to \overline H$. Không mã nào cho các khối tốn ít hơn $\overline H$ cho mỗi chữ cái.
:::

::: proof
Từ $X^n$ là một chữ cái ngẫu nhiên của bảng chữ cái hữu hạn gồm các từ có xác suất dương. Cận dưới là phần 1 của @thm:srcd-entropy-bound. Nếu có ít nhất hai từ có xác suất dương, thì phần 2 cho $L_n < H(X^n) + 1$. Nếu chỉ có đúng một từ như vậy, thì $L_n = 1 = H(X^n) + 1$ theo phần 3. Chia cho $n$. Theo phần 2 của @thm:aepr-rate-exists, $\frac1n H(X^n)$ dần tới $\overline H$ và ít nhất là $\overline H$.
:::

Các từ có xác suất 0 không cần từ mã, vì chúng không bao giờ xuất hiện. Với các chữ cái độc lập có cùng một phân phối, $\overline H = H(X_1)$ và $\frac1n L_n$ nằm giữa $H(X_1)$ và $H(X_1) + \frac1n$.

::: example ex:srcd-blocks (Một đồng xu có xác suất 0.1)
Entropy của một lần tung là $h(0.1) = 0.469$. Một mã cho từng lần tung cần một bit cho mỗi lần, vì một từ mã không rỗng. Với các cặp, hãy cho 00, 01, 10, 11 các độ dài 1, 2, 3, 3. Trung bình là $0.81 + 0.18 + 0.27 + 0.03 = 1.29$, tức là 0.645 cho mỗi lần tung. Các mã tối ưu cho các khối gồm 3, 4 và 8 lần tung cần 0.533, 0.493 và 0.476 bit cho mỗi lần tung. @fig:srcd-blocks cho thấy mười giá trị đầu tiên. Không phải ở bước nào chi phí cũng giảm: giá trị 0.470 với $n = 6$ nhỏ hơn giá trị 0.474 với $n = 7$.
:::

::: figure fig:srcd-blocks {fig=p5-srcd-blocks width=0.9}
Chi phí nhỏ nhất cho mỗi lần tung, đối với các khối gồm $n$ lần tung của một đồng xu có xác suất 0.1. Đường nét đứt: entropy 0.469. Đường cong mảnh: cận trên $0.469 + \frac1n$ của hệ quả.
:::

Danh sách tất cả các khối là chỗ khó. Với $n = 100$ có $2^{100}$ từ, và không máy nào chứa được mã của chúng. @sec:srcd-arithmetic tìm từ mã của một khối mà không cần danh sách.

## Từng văn bản riêng lẻ

Cận theo entropy nói về các giá trị trung bình. Liệu có mã nào tốt cho hầu hết các văn bản và chỉ trả giá bằng một vài từ dài không? Định lý tiếp theo nói rằng không. Số $\log(1/p(x))$ gần như là một cận dưới cho từng chữ cái hay từng văn bản riêng lẻ.

::: theorem thm:srcd-competitive (Độ dài của từng từ riêng lẻ) {lean="none: chưa có trong Mathlib"}
1. Cho $X$ có phân phối $p$ trên một bảng chữ cái hữu hạn hoặc đếm được, và cho $\ell_x$ là các độ dài của một mã giải mã được duy nhất với hai chữ số. Với mỗi số thực $c > 0$, ta có
$$ \mathbb{P}\Big( \ell_X \le \log \frac1{p(X)} - c \Big) \le 2^{-c} . $$
2. Cho $X_1, X_2, \ldots$ là các chữ cái ngẫu nhiên thuộc một bảng chữ cái hữu hạn, và với mỗi $n$, giả sử một mã giải mã được duy nhất trên các từ có độ dài $n$ gán cho $X^n$ độ dài $\ell^{(n)}(X^n)$. Với xác suất một, với mọi $n$ trừ hữu hạn giá trị, ta có
$$ \ell^{(n)}(X^n) > \log \frac1{p(X^n)} - 2 \log n . $$
:::

::: proof
*Phần 1.* Gọi $A$ là tập mọi $x$ có $p(x) > 0$ và $\ell_x \le \log \frac1{p(x)} - c$. Với $x \in A$ ta có $p(x) \le 2^{-c} \, 2^{-\ell_x}$. Các chữ cái có $p(x) = 0$ xuất hiện với xác suất 0. Vậy xác suất cần xét là
$$ \sum_{x \in A} p(x) \le 2^{-c} \sum_{x \in A} 2^{-\ell_x} \le 2^{-c} , $$
theo @thm:srcd-mcmillan.

*Phần 2.* Cho $n \ge 2$, và gọi $B_n$ là biến cố bất đẳng thức sai. Áp dụng phần 1 cho chữ cái $X^n$ với $c = 2 \log n$, ta được $\mathbb{P}(B_n) \le n^{-2}$. Tổng của các số này hữu hạn. Theo @thm:borel-cantelli-first, với xác suất một chỉ có hữu hạn biến cố $B_n$ xảy ra.
:::

Phần 2 không cần điều kiện nào về nguồn. Với các chữ cái độc lập có phân phối $p$, ta có $\frac1n \log \frac1{p(X^n)} \to H(p)$ với xác suất một (@thm:aepr-iid). Vậy đối với mỗi dãy mã, với xác suất một, $\liminf_{n \to \infty} \frac1n \ell^{(n)}(X^n) \ge H(p)$. Số bit cho mỗi chữ cái không xuống dưới $H(p)$ khi qua giới hạn. Mã Shannon của $X^n$ đạt giá trị này, vì từ mã của nó dài hơn $\log \frac1{p(X^n)}$ chưa đến một bit.

Phần 1 cũng so sánh mã Shannon với một mã khác bất kỳ. Giả sử mã kia ngắn hơn từ $k$ bit trở lên. Mã Shannon có ít hơn $\log(1/p(x)) + 1$ bit, nên việc này xảy ra với xác suất không vượt quá $2^{1-k}$. Xác suất để lợi được 10 bit nhỏ hơn 0.002.

::: check chk:srcd-bounds
1. Một chữ cái có xác suất $2^{-0.1}$. Mã Shannon cho nó bao nhiêu bit, và phần đóng góp của nó vào phần mất thêm $L - H$ lớn bao nhiêu?
2. Với những phân phối nào trên bốn chữ cái, mã gồm bốn từ có độ dài 2 có $L = H$?
3. Một người bạn nói rằng chương trình của anh ấy làm cho mỗi tệp 1000 bit ngắn đi ít nhất một bit. Bất đẳng thức Kraft nói gì?
:::
