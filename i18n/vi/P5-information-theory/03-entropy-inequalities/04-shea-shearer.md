---
title: "Bất đẳng thức Shearer"
source: content/P5-information-theory/03-entropy-inequalities/04-shea-shearer.md
source_hash: "bb223a83"
translator: agent
reviewed_by: ""
---

Bất đẳng thức Han dùng mọi tập có $n - 1$ phần tử. Trong một bài toán tổ hợp, các tập khác có thể tự nhiên hơn: các cạnh của một đồ thị, hoặc lân cận của các đỉnh. Điều quan trọng là mỗi chỉ số xuất hiện bao nhiêu lần.

Lấy bốn biến và các tập $S_1 = \{1, 2, 3\}$, $S_2 = \{1, 4\}$, $S_3 = \{2, 4\}$ và $S_4 = \{3\}$. Mỗi chỉ số nằm trong đúng hai tập. Khai triển mỗi entropy $H(X_{S_j})$ bằng quy tắc dây chuyền, theo thứ tự của các chỉ số. @fig:shea-cover cho thấy các số hạng, mỗi tập một hàng. Trong cột của chỉ số 3 có $H(X_3 \mid X_1, X_2)$ và $H(X_3)$. Cả hai đều ít nhất bằng $H(X_3 \mid X_1, X_2)$, vì điều kiện trong hàng của một tập chỉ gồm các chỉ số đứng trước, không bao giờ nhiều hơn toàn bộ các chỉ số đó. Vậy tổng của mỗi cột ít nhất bằng hai lần số ở chân cột, và tổng của các số ở chân cột là $H(X_1, \ldots, X_4)$.

::: figure fig:shea-cover {fig=p5-shea-cover width=1.0}
Một họ gồm bốn tập, trong đó mỗi chỉ số xuất hiện hai lần. Hàng của $S_j$ chứa các số hạng của quy tắc dây chuyền cho $H(X_{S_j})$, trong đó $H(3 \mid 1, 2)$ là cách viết ngắn của $H(X_3 \mid X_1, X_2)$. Hàng cuối cùng chứa các số hạng cho cả bốn biến. Trong mỗi cột, mỗi số hạng đều ít nhất bằng số hạng ở hàng cuối cùng.
:::

::: theorem thm:shea-shearer (Bất đẳng thức Shearer) {lean="none: chưa có trong Mathlib"}
Cho $X_1, \ldots, X_n$ nhận giá trị trong các bảng chữ cái hữu hạn. Cho $S_1, \ldots, S_m \subseteq [n]$ là các tập, trong đó cùng một tập có thể xuất hiện nhiều lần, và cho $t \ge 1$ là một số nguyên. Nếu mỗi $i \in [n]$ nằm trong ít nhất $t$ tập trong số đó, thì
$$ t \, H(X_1, \ldots, X_n) \le \sum_{j=1}^m H(X_{S_j}) . $$ {#eq:shea-shearer}
:::

Đây là **bất đẳng thức Shearer**.

::: proof
Đặt $a_i = H(X_i \mid X_1, \ldots, X_{i-1})$. Theo quy tắc dây chuyền (@thm:entr-chain-rule), $H(X_1, \ldots, X_n) = a_1 + \cdots + a_n$. Với một tập $S$, quy tắc dây chuyền theo thứ tự của các chỉ số cho
$$ H(X_S) = \sum_{i \in S} H(X_i \mid X_{S \cap [i-1]}) \ge \sum_{i \in S} a_i . $$ {#eq:shea-expand}
Ở đây ta đã dùng phần 2 của @thm:entr-conditioning: điều kiện $X_{S \cap [i-1]}$ là một phần của $X_{[i-1]}$, nên entropy còn lại ít nhất bằng $a_i$. Cộng @eq:shea-expand cho $S_1, \ldots, S_m$. Ở vế phải, số $a_i$ xuất hiện một lần cho mỗi tập chứa $i$, tức là ít nhất $t$ lần. Vì $a_i \ge 0$, nên nếu xuất hiện nhiều hơn $t$ lần thì cũng không mất gì, và tổng ít nhất là $t (a_1 + \cdots + a_n)$.
:::

Nếu mỗi chỉ số nằm trong *đúng* $t$ tập, thì chứng minh không dùng đến $a_i \ge 0$. Hai bất đẳng thức trước đây là các trường hợp riêng. Các tập $[n] \setminus \{i\}$ với $t = n - 1$ cho bất đẳng thức Han. Các tập $\{1\}, \ldots, \{n\}$ với $t = 1$ cho tính cộng tính dưới.

## Các trọng số

Thay vì lặp lại các tập, ta có thể gán trọng số cho mỗi tập trong họ. Với ba cặp của ba biến, trọng số $\frac12$ cho mỗi cặp là đủ.

::: corollary cor:shea-weighted (Bất đẳng thức Shearer với trọng số) {lean="none: chưa có trong Mathlib"}
Cho $X = (X_1, \ldots, X_n)$ nhận giá trị trong các bảng chữ cái hữu hạn, cho $S_1, \ldots, S_m \subseteq [n]$, và cho $w_1, \ldots, w_m \ge 0$ là các số thực. Nếu $\sum_{j : i \in S_j} w_j \ge 1$ với mỗi $i \in [n]$, thì
$$ H(X) \le \sum_{j=1}^m w_j H(X_{S_j}) . $$
:::

::: proof
Nhân @eq:shea-expand, viết cho $S = S_j$, với $w_j \ge 0$, rồi cộng theo $j$. Ở vế phải, số $a_i \ge 0$ có hệ số $\sum_{j : i \in S_j} w_j \ge 1$. Vậy tổng ít nhất là $a_1 + \cdots + a_n = H(X)$.
:::

## Đếm bằng các hình chiếu

Cho $A$ là một tập các vectơ $x = (x_1, \ldots, x_n)$. Với $S \subseteq [n]$, gọi $A_S$ là tập mọi danh sách $x_S = (x_i)_{i \in S}$ với $x \in A$. Ta gọi $A_S$ là cái bóng, hay *hình chiếu*, của $A$ lên các tọa độ thuộc $S$.

::: corollary cor:shea-projections (Đếm bằng các hình chiếu) {lean="none: trường hợp ba cặp là bài tập Lean của chương này"}
Cho $A$ là một tập hữu hạn các vectơ có $n$ tọa độ, và giả sử $A$ khác rỗng.

1. Nếu mỗi $i \in [n]$ nằm trong ít nhất $t \ge 1$ tập trong các tập $S_1, \ldots, S_m$, thì $|A|^t \le |A_{S_1}| \cdots |A_{S_m}|$.
2. Nếu $w_1, \ldots, w_m \ge 0$ và $\sum_{j : i \in S_j} w_j \ge 1$ với mỗi $i$, thì $|A| \le |A_{S_1}|^{w_1} \cdots |A_{S_m}|^{w_m}$.
:::

::: proof
Cho $X$ là một phần tử ngẫu nhiên có phân phối đều trên $A$. Khi đó $H(X) = \log |A|$. Biến $X_{S_j}$ nhận giá trị trong $A_{S_j}$, nên $H(X_{S_j}) \le \log |A_{S_j}|$ theo @thm:entr-bounds. Phần 1 được suy ra từ @thm:shea-shearer và phần 2 từ @cor:shea-weighted, bằng cách lấy lũy thừa cơ số $2$ của cả hai vế.
:::

Nói chung, phân phối của $X_{S_j}$ không phải là phân phối đều trên $A_{S_j}$, và khi đó cận là bất đẳng thức ngặt. Với ba tọa độ và ba cặp, phần 1 là cận $|A|^2 \le |A_{12}| \, |A_{13}| \, |A_{23}|$ của @sec:shea-opening. Với $n$ tọa độ và các tập $[n] \setminus \{i\}$, đó là bất đẳng thức rời rạc của Loomis và Whitney:
$$ |A|^{n-1} \le \prod_{i=1}^n |A_{[n] \setminus \{i\}}| . $$ {#eq:shea-loomis-whitney}

::: example ex:shea-tables (Ba bảng)
Một cửa hàng có ba bảng. Một bảng ghi khách hàng nào đã mua mặt hàng nào, một bảng ghi khách hàng nào thanh toán bằng cách nào, và một bảng ghi mặt hàng nào được phép thanh toán bằng cách nào. Mỗi bảng có 1000 hàng. Một chương trình thực hiện phép nối các bảng: chương trình liệt kê mọi bộ ba (khách hàng, mặt hàng, cách thanh toán) mà cả ba cặp của bộ đều có trong các bảng. Danh sách này có thể dài bao nhiêu? Các bộ ba tạo thành một tập $A$ có ba hình chiếu nằm trong ba bảng. Vậy $|A| \le \sqrt{1000^3} < 31623$, và danh sách có nhiều nhất 31622 hàng. Phép nối chỉ hai bảng có 1000 hàng có thể cho $1000^2$ hàng, nếu mọi hàng đều có cùng một khách hàng. Bảng thứ ba làm danh sách ngắn đi ít nhất 31 lần.
:::

## Cận này tốt đến mức nào?

Với các hình chiếu có 4, 6 và 9 điểm, cận là 14. Tập của @ex:shea-twelve có 12 điểm. Có tập nào có 13 hoặc 14 điểm không? Ta đếm lần thứ hai, không dùng entropy.

Cho $A \subset \mathbb{Z}^3$ là một tập hữu hạn, và gọi $c(x, y)$ là số điểm của $A$ nằm phía trên điểm $(x, y)$ của sàn. Đẩy mỗi cột xuống: thay các điểm phía trên $(x, y)$ bằng các điểm ở các độ cao $0, 1, \ldots, c(x, y) - 1$. Số điểm và hình chiếu trên sàn không thay đổi. Trong hình chiếu $A_{13}$, phần ứng với một $x$ cố định bây giờ có $\max_y c(x, y)$ điểm. Trước khi đẩy, phần này có ít nhất chừng ấy điểm, vì nó chứa các độ cao của cột có nhiều điểm nhất. Điều tương tự đúng với $A_{23}$. Vậy không hình chiếu nào lớn lên.

Do đó chỉ cần xét các chồng. Một chồng được cho bởi một tập có 4 điểm trên sàn và một số dương $c$ tại mỗi điểm đó. Hai hình chiếu kia của chồng có $\sum_x \max_y c(x, y)$ và $\sum_y \max_x c(x, y)$ điểm. Chỉ có kiểu sắp xếp của các điểm trên sàn là quan trọng, tức là những điểm nào có chung một hàng hoặc một cột. Không cột nào cao hơn số nhỏ hơn trong hai số điểm của hai hình chiếu kia. Chương trình liệt kê mọi kiểu sắp xếp và mọi độ cao không vượt quá 6. Trong các chồng mà hai hình chiếu kia có lần lượt không quá 6 và 9 điểm, chồng lớn nhất có 12 điểm. Vậy đáp số cho câu hỏi của mục mở đầu là 12, còn entropy cho 14.

Phần mất mát nhỏ này là do các con số phải là số nguyên. Với các hình hộp có các cạnh $a$, $b$ và $c$ thì cận là chính xác, và có những hình hộp lớn tùy ý. Vì vậy số mũ $\frac12$ trong $\sqrt{|A_{12}| \, |A_{13}| \, |A_{23}|}$ không thể nhỏ hơn.

::: check chk:shea-shearer
1. Chứng minh của @thm:shea-shearer dùng việc entropy không âm ở chỗ nào? Nêu một họ tập hợp mà với họ đó bước này làm mất đi một phần.
2. Cho các tập $\{1, 2\}, \{2, 3\}, \{3, 4\}, \{4, 5\}, \{5, 1\}$ và các số $|A_{S_j}| = 4$. Theo @cor:shea-projections, số $|A|$ có thể lớn đến bao nhiêu? Nêu một tập có cỡ này.
3. Một người dùng các trọng số $w_{12} = 1$ và $w_{13} = w_{23} = 0$ cho ba tọa độ. Điều kiện nào không được thỏa mãn?
:::
