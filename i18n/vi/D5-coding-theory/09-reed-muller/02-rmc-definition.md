---
title: "Các mã RM(r, m)"
source: content/D5-coding-theory/09-reed-muller/02-rmc-definition.md
source_hash: "d272311f"
translator: agent
reviewed_by: ""
---

::: definition def:rmc-rm (Mã Reed-Muller)
Cho $0 \le r \le m$. **Mã Reed-Muller** $\operatorname{RM}(r, m)$ bậc $r$ là tập mọi từ độ dài $2^m$ có đa thức rút gọn bậc nhiều nhất là $r$. Ta cũng đặt $\operatorname{RM}(-1, m) = \{0\}$.
:::

::: lean def:rmc-rm
:::

Tổng của hai đa thức rút gọn bậc nhiều nhất là $r$ là một đa thức rút gọn bậc nhiều nhất là $r$, nên đây là một mã tuyến tính. (Ở đây đa thức 0 được tính với mọi $r$.) Thứ tự của các điểm là @eq:rmc-order. Một thứ tự khác cho một mã tương đương (@def:lcod-equivalent). Trong chương này, khi nói một mã “là mã” của một chương khác, ta hiểu là hai mã bằng nhau sai khác thứ tự của các vị trí.

::: theorem thm:rmc-dimension (Số chiều)
Với $0 \le r \le m$, mã $\operatorname{RM}(r, m)$ có độ dài $2^m$ và số chiều
$$ k = \sum_{i=0}^{r} \binom{m}{i} . $$ {#eq:rmc-dimension}
:::

::: proof
Các từ của các đơn thức $x_S$ với $|S| \le r$ sinh ra mã. Theo tính duy nhất trong @prop:rmc-polynomials, không có tổng không tầm thường nào của chúng là từ 0, nên chúng độc lập tuyến tính. Có $\binom{m}{i}$ tập $S$ với $|S| = i$.
:::

::: lean thm:rmc-dimension
:::

Vậy $\operatorname{RM}(1, 5)$ có số chiều $1 + 5 = 6$. Đó là mã của phần mở đầu.

## Hai đầu của dãy

Với $m$ cố định, các mã $\operatorname{RM}(0, m) \subset \dots \subset \operatorname{RM}(m, m)$ tạo thành một dãy lồng nhau. Mã đầu tiên chỉ gồm các hàm hằng, nên nó là mã lặp độ dài $2^m$. Mã cuối cùng là toàn không gian. Với mã đứng ngay trước mã cuối, ta cần tổng của mọi chữ cái.

::: lemma lem:rmc-sum (Tổng của mọi giá trị)
Cho $c$ là từ của đa thức rút gọn $\sum_S a_S x_S$. Khi đó
$$ \sum_{x \in \mathbb{F}_2^m} c(x) = a_{\{1, \dots, m\}} . $$ {#eq:rmc-sum}
:::

::: proof
Từ của $x_S$ có $2^{m - |S|}$ chữ số 1. Số này lẻ chỉ khi $|S| = m$. Vậy trong $\mathbb{F}_2$, chỉ đơn thức $x_1 x_2 \cdots x_m$ đóng góp vào tổng.
:::

::: lean lem:rmc-sum
:::

Một từ có trọng số chẵn khi và chỉ khi tổng các chữ cái của nó bằng 0. Vậy với $m \ge 1$, mã $\operatorname{RM}(m - 1, m)$ là mã trọng số chẵn.

@fig:rmc-params liệt kê các tham số với $m \le 6$. Mục tiếp theo chứng minh các khoảng cách $d = 2^{m-r}$.

::: figure fig:rmc-params {fig=d5-rmc-params width=1}
Các tham số $[n, k, d]$ của $\operatorname{RM}(r, m)$ với $m \le 6$. Các ô được tô bóng: các mã có $r = 1$, trong đó có mã của phần mở đầu.
:::

## Một bộ mã hóa nhanh

Giá trị của @eq:rmc-polynomial tại $x$ là tổng các hệ số $a_S$ lấy trên mọi $S$ nằm trong tập $\{i : x_i = 1\}$. Ta viết các hệ số thành một danh sách độ dài $2^m$ theo cùng thứ tự đó: $a_S$ đứng tại điểm có các chữ số 1 ở đúng các vị trí trong $S$. Khi đó mỗi biến cần một lượt duyệt, và các lượt này tìm ra mọi giá trị.

::: algorithm alg:rmc-encode (Giá trị từ các hệ số)
1. đầu vào: danh sách $c$ gồm $2^m$ hệ số
2. với $i = 1, \dots, m$:
3. | với mỗi điểm $x$ có $x_i = 1$: $c(x) \leftarrow c(x) + c(x + e_i)$
4. trả về $c$, danh sách các giá trị
:::

Ở đây $e_i$ là điểm có một chữ số 1 duy nhất ở vị trí $i$. Lượt duyệt cho $x_i$ cộng các số hạng có nhân tử $x_i$ vào tại các điểm mà nhân tử này bằng 1. Mỗi lượt có $2^{m-1}$ phép cộng, nên tổng cộng có $m 2^{m-1}$ phép cộng.

Mỗi lượt là nghịch đảo của chính nó, và các lượt có thể làm theo bất kỳ thứ tự nào. Vậy thuật toán là nghịch đảo của chính nó: từ các giá trị, nó tìm ra các hệ số. Trong chương trình, đó là hàm `Encode`.

::: check chk:rmc-definition
1. Tìm số chiều và tốc độ của $\operatorname{RM}(2, 6)$.
2. Từ $00010001$ có thuộc $\operatorname{RM}(1, 3)$ không?
3. @alg:rmc-encode cần bao nhiêu phép cộng với $m = 5$?
:::
