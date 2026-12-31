---
title: "Giả thuyết và độ rộng hai"
source: content/D13-posets-lattices-matroids/02-linear-extensions/07-lnx-width-two.md
source_hash: "36cee22b"
translator: agent
reviewed_by: ""
---

Mục này phát biểu giả thuyết $1/3$-$2/3$ và chứng minh nó cho các tập sắp thứ tự có độ rộng $2$. Chứng minh theo dõi một phần tử của một xích khi nó di chuyển dọc theo xích kia. Các tỉ phần của phần tử đó lập thành một dãy đi từ $1$ xuống $0$ với các bước nhỏ, và một dãy có các bước nhỏ không thể nhảy qua dải từ $1/3$ đến $2/3$.

::: remark rem:lnx-one-third (Giả thuyết $1/3$-$2/3$)
**Giả thuyết 1/3-2/3** nói rằng: mỗi tập sắp thứ tự hữu hạn không phải là xích có một cặp cân bằng. Nói cách khác, $\delta(P) \ge 1/3$ với mỗi tập sắp thứ tự hữu hạn $P$ không phải là xích.
:::

Không thể nâng hằng số $1/3$ lên, vì $\delta(2 + 1) = 1/3$ theo @ex:lnx-shares. Điều tương tự đúng với mỗi tổng thứ tự của các bản sao của $2 + 1$ và các phần tử đơn lẻ, nếu tổng đó có ít nhất một bản sao của $2 + 1$ (@exr:lnx-sums-of-two-one). Nếu giả thuyết đúng, thì mỗi tập sắp thứ tự được sắp xếp với nhiều nhất $\log_{3/2} e(P)$ câu hỏi (@exr:lnx-sorting). Số này bằng một hằng số nhân với cận của @prop:lnx-information.

Chứng minh cho độ rộng $2$ bắt đầu bằng một phép rút gọn. Một phần tử so sánh được với mọi phần tử khác cắt tập sắp thứ tự thành một tổng thứ tự, và các tỉ phần bên trong mỗi phần không thay đổi.

::: lemma lem:lnx-reduction (Một phần tử cắt) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Cho $z$ là một phần tử của một tập sắp thứ tự hữu hạn $P$ so sánh được với mọi phần tử khác. Đặt $P_1 = \{x : x < z\}$ và $P_2 = \{x : x > z\}$. Khi đó $P = P_1 \oplus \{z\} \oplus P_2$. Nếu $x$ và $y$ cùng nằm trong $P_1$, thì $p(x, y)$ trong $P$ bằng $p(x, y)$ trong $P_1$. Điều tương tự đúng với $P_2$.
:::

::: proof
Mỗi phần tử khác $z$ nằm trong $P_1$ hoặc trong $P_2$. Nếu $x \in P_1$ và $y \in P_2$, thì $x < z < y$, nên $x < y$. Vậy $P$ là tổng thứ tự đó. Theo @prop:lnx-sums, mỗi mở rộng tuyến tính của $P$ có dạng $L_1$, rồi $z$, rồi $L_2$, với $L_1$ là một mở rộng tuyến tính của $P_1$ và $L_2$ là một mở rộng tuyến tính của $P_2$, và mỗi cặp như vậy xuất hiện một lần. Cho $x, y \in P_1$, và gọi $N_1$ là số các $L_1$ đặt $x$ trước $y$. Khi đó số mở rộng tuyến tính của $P$ đặt $x$ trước $y$ là $N_1 \, e(P_2)$. Chia cho $e(P) = e(P_1) \, e(P_2)$. Với $P_2$, lập luận cũng như vậy.
:::

::: theorem thm:lnx-width-two (Định lý Linial) {lean="none: planned for Math3/D13/Ch02LinearExtensions.lean, which is not written yet"}
Cho $P$ là một tập sắp thứ tự hữu hạn có độ rộng nhiều nhất là $2$ và không phải là xích. Khi đó $P$ có một cặp cân bằng, nên $\delta(P) \ge 1/3$.
:::

::: proof
Ta dùng phép quy nạp theo số phần tử. Trước hết giả sử rằng có một phần tử $z$ so sánh được với mọi phần tử khác. Lấy $P_1$ và $P_2$ như trong @lem:lnx-reduction. Hai phần tử không so sánh được của $P$ cùng nằm trong $P_1$ hoặc cùng nằm trong $P_2$, vì một phần tử của $P_1$ nằm dưới mỗi phần tử của $P_2$. Vậy $P_1$ hoặc $P_2$ không phải là xích, và tập đó có độ rộng nhiều nhất là $2$ và có ít phần tử hơn. Theo giả thiết quy nạp, nó có một cặp cân bằng, và theo @lem:lnx-reduction, cặp đó cũng cân bằng trong $P$.

Vậy giả sử không có phần tử nào so sánh được với mọi phần tử khác. Theo định lý Dilworth (@thm:dlw-dilworth), $P$ là hợp của hai xích rời nhau
$$ A : a_1 < a_2 < \dots < a_k \qquad \text{và} \qquad B : b_1 < b_2 < \dots < b_l , $$
và cả hai xích đều khác rỗng, vì $P$ không phải là xích. Phần tử $a_1$ là tối tiểu trong $P$. Thật vậy, một phần tử nằm dưới $a_1$ phải là một $b_j$ nào đó, và khi đó $b_1 \le b_j < a_1$. Như vậy $b_1$ sẽ nằm dưới toàn bộ $A$ và toàn bộ $B$, điều đã bị loại trừ. Tương tự, $b_1$ là tối tiểu. Vậy $a_1$ và $b_1$ là hai phần tử tối tiểu khác nhau, và chúng không so sánh được.

Cho $L$ là một mở rộng tuyến tính ngẫu nhiên đều, và gọi $N$ là số phần tử của $B$ đứng trước $a_1$ trong $L$. Vì $B$ là một xích, $N \ge j$ khi và chỉ khi $b_j$ đứng trước $a_1$. Đặt $q_j = \Pr(N \ge j)$ với $0 \le j \le l + 1$. Khi đó $q_0 = 1$, $q_{l+1} = 0$, $q_j = p(b_j, a_1)$ với $1 \le j \le l$, và
$$ q_j - q_{j+1} = \Pr(N = j) . $$

*Các bước giảm dần.* Ta chỉ ra rằng $\Pr(N = i + 1) \le \Pr(N = i)$ với $0 \le i < l$. Cho $L$ có $N = i + 1$. Khi đó $b_{i+1}$ đứng trước $a_1$, và $b_{i+2}$, nếu có, đứng sau $a_1$. Không có phần tử nào nằm giữa $b_{i+1}$ và $a_1$ trong $L$. Một phần tử của $B$ ở đó phải là $b_{i+2}$ hoặc một phần tử sau nó, và một phần tử của $A$ ở đó sẽ đứng trước $a_1$, phần tử nhỏ nhất của $A$. Vậy $b_{i+1}$ và $a_1$ kề nhau. Chúng không so sánh được: $a_1 < b_{i+1}$ sai vì $b_{i+1}$ đứng trước, và $b_{i+1} < a_1$ sai vì $a_1$ là tối tiểu. Đổi chỗ chúng. Theo @sec:lnx-extensions, kết quả là một mở rộng tuyến tính, và nó có $N = i$. Các $L$ khác nhau cho các kết quả khác nhau, nên $\Pr(N = i + 1) \le \Pr(N = i)$. Lập luận chỉ dùng hai điều: $a_1$ là phần tử nhỏ nhất của $A$, và $a_1$ là tối tiểu trong $P$. Phần tử $b_1$ cũng là tối tiểu trong $P$, nên lập luận cũng đúng khi đổi tên $A$ và $B$ cho nhau.

*Dãy đi xuống.* Đổi tên $A$ và $B$ cho nhau nếu cần, để có $p(a_1, b_1) \le 1/2$. Khi đó $\Pr(N = 0) = p(a_1, b_1)$. Nếu $p(a_1, b_1) \ge 1/3$, thì cặp $a_1, b_1$ là cân bằng. Trong trường hợp ngược lại, mọi bước đều nhỏ: $\Pr(N = i) \le \Pr(N = 0) < 1/3$ với mọi $i$. Ngoài ra $q_1 = 1 - \Pr(N = 0) > 2/3$. Gọi $j$ là chỉ số nhỏ nhất với $q_j \le 2/3$. Chỉ số này tồn tại, vì $q_{l+1} = 0$, và $j \ge 2$. Khi đó
$$ q_j = q_{j-1} - \Pr(N = j - 1) > \tfrac{2}{3} - \tfrac{1}{3} = \tfrac{1}{3} . $$
Vậy $1/3 < q_j \le 2/3$. Vì $q_{l+1} = 0$, chỉ số $j$ nhiều nhất là $l$, và $q_j = p(b_j, a_1)$. Tỉ phần này nằm ngặt giữa $0$ và $1$, nên $b_j$ và $a_1$ không so sánh được, và chúng lập thành một cặp cân bằng.
:::

Các bước của dãy đều nhỏ hơn $1/3$, và dải $[1/3, 2/3]$ có độ dài $1/3$. Vậy dãy rơi vào dải. Bước cuối cùng, từ $q_l$ xuống $0$, cũng nhỏ hơn $1/3$, nên trước bước đó dãy đã ở dưới $2/3$. Đó là lý do $j \le l$, và là lý do cặp tìm được dùng một phần tử $b_j$ của $B$.

N. Linial chứng minh định lý này năm 1984, trong một bài báo về việc trộn hai danh sách đã sắp xếp [@linial1984]. Trộn hai danh sách đã sắp xếp là trường hợp của một tập sắp thứ tự là hợp của hai xích không có quan hệ nào giữa chúng.

::: example ex:lnx-width-two-walk (Dãy trên sáu phần tử)
Cho $A$ là $a_1 < a_2 < a_3$, cho $B$ là $b_1 < b_2 < b_3$, và thêm quan hệ $b_2 < a_2$. Không có phần tử nào so sánh được với mọi phần tử khác: $a_1$ không so sánh được với bất kỳ $b_j$ nào, và $b_3$ không so sánh được với bất kỳ $a_i$ nào. Các phần tử $a_2$ và $a_3$ đứng sau $a_1$ và $b_2$, và chúng xen tự do với $b_3$.

Đếm theo vị trí của $a_1$ giữa $b_1, b_2, b_3$. Nếu $N = 0$, $1$ hoặc $2$, thì $a_1$ và $b_1, b_2$ đứng theo một thứ tự cố định, và $a_2 < a_3$ xen với $b_3$ theo $3$ cách. Nếu $N = 3$, mở rộng là $b_1 b_2 b_3 a_1 a_2 a_3$. Vậy $e(P) = 10$, và $\Pr(N = i) = 3/10, 3/10, 3/10, 1/10$ với $i = 0, 1, 2, 3$. Các bước giảm dần, như chứng minh đã nói.

Ở đây $p(a_1, b_1) = 3/10 < 1/3$, nên cặp đầu tiên không cân bằng. Dãy là
$$ q_0 = 1, \quad q_1 = \tfrac{7}{10}, \quad q_2 = \tfrac{2}{5}, \quad q_3 = \tfrac{1}{10}, \quad q_4 = 0 . $$
@fig:lnx-ladder cho thấy dãy này. Giá trị đầu tiên không vượt quá $2/3$ là $q_2 = 2/5$. Vậy $b_2, a_1$ là một cặp cân bằng, với $p(b_2, a_1) = 2/5$. Chương trình cho $\delta(P) = 2/5$, nên không có cặp nào của $P$ tốt hơn.
:::

::: figure fig:lnx-ladder {fig=d13-lnx-ladder width=0.85}
Dãy của @ex:lnx-width-two-walk trên đoạn thẳng từ $0$ đến $1$. Dải tô màu là $[1/3, 2/3]$. Các giá trị $q_0 = 1$, $q_1 = 7/10$, $q_2 = 2/5$, $q_3 = 1/10$ và $q_4 = 0$ nối tiếp nhau, và mỗi cung được ghi bước của nó $\Pr(N = i)$. Mỗi bước nhỏ hơn $1/3$, nên dãy không thể nhảy qua dải, và $q_2$ rơi vào dải.
:::

::: check chk:lnx-width-two

1. Chạy chứng minh của @thm:lnx-width-two trên $2 + 1$, với $A = \{a < b\}$ và $B = \{c\}$. Chứng minh đổi tên nào cho nhau, và nó tìm được cặp cân bằng nào?
2. Tìm mọi phần tử của $(2 + 1) \oplus 1 \oplus (2 + 1)$ so sánh được với mọi phần tử khác. Phép rút gọn dẫn tới phần nào?
3. Vì sao chứng minh cần phép rút gọn? Nêu một tập sắp thứ tự có độ rộng $2$ trong đó các phần tử nhỏ nhất của hai xích của một phân hoạch thành xích so sánh được với nhau.
:::
