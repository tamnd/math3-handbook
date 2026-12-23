---
title: "Bóng và thứ tự đối từ điển"
source: content/D7-extremal-combinatorics/06-set-systems/06-sset-shadows.md
source_hash: "b99cb2be"
translator: agent
reviewed_by: ""
---

Bây giờ ta chuyển sang câu hỏi thứ ba của mục đầu tiên: một họ gồm $m$ tập có kích thước $k$ có thể phủ ít nhất bao nhiêu tập $(k-1)$ phần tử?

::: definition def:sset-shadow (Bóng)
Cho $k \ge 1$ và cho $\mathcal{F}$ là một họ các tập $k$ phần tử. **Bóng** của $\mathcal{F}$ là họ
$$ \partial \mathcal{F} = \{ F \setminus \{x\} : F \in \mathcal{F}, \; x \in F \} . $$
Nó gồm tất cả các tập $(k-1)$ phần tử là tập con của một thành viên của $\mathcal{F}$.
:::

Phép đếm hai cách cho một cận đầu tiên đối với các họ trong $[n]$. Mỗi thành viên của $\mathcal{F}$ có $k$ tập con kích thước $k - 1$. Mỗi tập trong $\partial \mathcal{F}$ nằm trong không quá $n - k + 1$ thành viên. Vậy $k \lvert \mathcal{F} \rvert \le (n - k + 1) \lvert \partial \mathcal{F} \rvert$, và điều này cũng có nghĩa là
$$ \frac{\lvert \partial \mathcal{F} \rvert}{\binom{n}{k-1}} \ge \frac{\lvert \mathcal{F} \rvert}{\binom{n}{k}} . $$ {#eq:sset-local-lym}
Tỉ lệ mà bóng chiếm trong tầng của nó ít nhất bằng tỉ lệ mà họ đã cho chiếm trong tầng của họ này. Cận này là chặt với cả một tầng, nhưng với các họ nhỏ thì nó yếu, và nó phụ thuộc vào $n$. Câu trả lời chính xác không phụ thuộc vào $n$.

## Một thứ tự trong đó các phần tử nhỏ đứng trước

Để bóng nhỏ, ta nên dùng ít phần tử. Vì vậy ta liệt kê các tập $k$ phần tử sao cho mọi tập $k$ phần tử trong $[a]$ đứng trước mỗi tập chứa một phần tử lớn hơn.

::: definition def:sset-colex (Thứ tự đối từ điển)
Cho $A$ và $B$ là hai tập hữu hạn khác nhau gồm các số nguyên dương. Ta viết $A < B$ nếu phần tử lớn nhất của $(A \setminus B) \cup (B \setminus A)$ nằm trong $B$. Đây là **thứ tự đối từ điển** (colexicographic order), gọi tắt là *thứ tự colex*.
:::

Quy tắc này so sánh hai tập giống như so sánh hai số nhị phân. Ta viết một tập $A$ thành số $\sum_{x \in A} 2^{x-1}$. Phần tử lớn nhất mà tại đó $A$ và $B$ khác nhau ứng với chữ số nhị phân đầu tiên từ bên trái mà tại đó hai số khác nhau. Vậy thứ tự colex là thứ tự của các số này. Nói riêng, nó là một thứ tự toàn phần, và các bộ ba bắt đầu bằng
$$ 123, \; 124, \; 134, \; 234, \; 125, \; 135, \; 235, \; 145, \; 245, \; 345, \; 126, \dots $$ {#eq:sset-triples}
Ta cũng thấy rằng $A < B$ vẫn đúng nếu ta thêm cùng một phần tử mới vào cả hai tập, hoặc bỏ cùng một phần tử chung.

::: proposition prop:sset-colex-place
Cho $B = \{b_1 < b_2 < \dots < b_k\}$ với $k \ge 1$ và $b_1 \ge 1$. Số các tập $k$ phần tử đứng trước $B$ theo thứ tự colex là
$$ \binom{b_k - 1}{k} + \binom{b_{k-1} - 1}{k-1} + \dots + \binom{b_1 - 1}{1} . $$ {#eq:sset-place}
:::

::: proof
Cho $A$ là một tập $k$ phần tử đứng trước $B$, và gọi $b_i$ là phần tử lớn nhất mà tại đó hai tập khác nhau. Phần tử này nằm trong $B$. Vậy $A$ chứa $b_{i+1}, \dots, b_k$ nhưng không chứa $b_i$, và $i$ phần tử còn lại của $A$ nhỏ hơn $b_i$. Ngược lại, mỗi cách chọn $i$ phần tử trong $[b_i - 1]$ cho một tập $A$ như vậy. Vậy có $\binom{b_i - 1}{i}$ tập ứng với $i$ này, và ta lấy tổng theo $i$.
:::

## Biểu diễn thác

Tổng trong @eq:sset-place mô tả được mọi số. Một vài số hạng cuối có thể bằng 0, và ta bỏ chúng đi.

::: proposition prop:sset-cascade (Biểu diễn thác)
Cho $k \ge 1$ và $m \ge 1$. Có đúng một cách viết
$$ m = \binom{a_k}{k} + \binom{a_{k-1}}{k-1} + \dots + \binom{a_s}{s} \quad \text{với } a_k > a_{k-1} > \dots > a_s \ge s \ge 1 . $$ {#eq:sset-cascade}
:::

Đây là **biểu diễn thác** (cascade) của $m$ ứng với kích thước $k$. Bạn tìm nó bằng cách chọn tham lam: lấy $a_k$ lớn nhất với $\binom{a_k}{k} \le m$, rồi tiếp tục với phần còn lại và $k - 1$ cho đến khi phần còn lại bằng 0.

::: proof
Gọi $B = \{b_1 < \dots < b_k\}$ là tập $k$ phần tử ở vị trí $m + 1$, nên có đúng $m$ tập đứng trước nó. Theo @prop:sset-colex-place, ta có $m = \sum_{i=1}^{k} \binom{b_i - 1}{i}$. Các số $b_i - 1$ tăng theo $i$, và $b_i - 1 \ge i - 1$. Vậy một số hạng bằng 0 khi và chỉ khi $b_i = i$, và khi đó cũng có $b_j = j$ với mọi $j < i$. Vì $m \ge 1$, có một số hạng dương. Gọi $s$ là chỉ số nhỏ nhất với $b_s > s$. Khi đó $a_i = b_i - 1$ với $i \ge s$ cho @eq:sset-cascade.

Để chứng minh tính duy nhất, lấy các số bất kỳ như trong @eq:sset-cascade. Đặt $b_i = a_i + 1$ với $i \ge s$, và $b_i = i$ với $i < s$. Vì $b_s \ge s + 1$, các số này tăng dần. Chúng tạo thành một tập $k$ phần tử có đúng $m$ tập đứng trước. Chỉ có một tập như vậy, nên các số $a_i$ và $s$ được xác định bởi $m$.
:::

::: example ex:sset-fifteen (Mười lăm bộ ba)
Cho $k = 3$ và $m = 15$. Số $a$ lớn nhất với $\binom{a}{3} \le 15$ là 5, và $15 - 10 = 5$. Số $a$ lớn nhất với $\binom{a}{2} \le 5$ là 3, và $5 - 3 = 2$. Số hạng cuối là $\binom{2}{1} = 2$. Vậy
$$ 15 = \binom{5}{3} + \binom{3}{2} + \binom{2}{1} = 10 + 3 + 2 . $$
Tập ở vị trí 16 là $\{3, 4, 6\}$. Mười lăm bộ ba đầu tiên là 10 bộ ba trong $[5]$, ba bộ ba $126, 136, 236$, và hai bộ ba $146, 246$.

Bóng của họ này có ba phần cùng kiểu như vậy. Có 10 cặp trong $[5]$. Các bộ ba $126, 136, 236$ thêm các cặp $16, 26, 36$, còn $146, 246$ chỉ thêm cặp $46$. Vậy bóng có $10 + 3 + 1 = 14$ cặp. Xem @fig:sset-colex.
:::

::: figure fig:sset-colex {fig=d7-sset-colex width=1}
(a) Hai mươi bộ ba đầu tiên theo thứ tự colex, từ trên xuống dưới rồi sang cột tiếp theo. Các hàng điểm cho thấy các phần tử từ 1 đến 6. Trong đó 15 bộ ba đầu tiên được đánh dấu. (b) Mười lăm cặp trong $[6]$ theo thứ tự colex. Ở đây 14 cặp nằm trong bóng của 15 bộ ba được đánh dấu cũng được đánh dấu. Đó là 14 cặp đầu tiên, và chỉ thiếu cặp $56$.
:::

Ba phần trong ví dụ đi theo biểu diễn thác: mỗi số hạng $\binom{a_i}{i}$ trở thành $\binom{a_i}{i-1}$. Với $m$ có biểu diễn thác @eq:sset-cascade, ta định nghĩa
$$ \partial_k(m) = \binom{a_k}{k-1} + \binom{a_{k-1}}{k-2} + \dots + \binom{a_s}{s-1} , \qquad \partial_k(0) = 0 . $$ {#eq:sset-cascade-shadow}

::: proposition prop:sset-first-sets
Cho $k \ge 1$ và $m \ge 0$. Bóng của họ gồm $m$ tập đầu tiên có kích thước $k$ theo thứ tự colex là họ gồm $\partial_k(m)$ tập đầu tiên có kích thước $k - 1$ theo thứ tự colex.
:::

::: proof
Ta dùng quy nạp theo $k$. Với $m = 0$, cả hai họ đều rỗng. Với $k = 1$ và $m \ge 1$, bóng là $\{\emptyset\}$, và $\partial_1(m) = \binom{m}{0} = 1$.

Cho $k \ge 2$ và $m \ge 1$. Gọi $a = a_k$ là số đầu tiên của biểu diễn thác, và đặt $m' = m - \binom{a}{k}$. Khi đó $m$ tập đầu tiên là tất cả các tập $k$ phần tử trong $[a]$ và các tập $G \cup \{a+1\}$, trong đó $G$ là một trong $m'$ tập đầu tiên có kích thước $k - 1$. Với $m' > 0$, các tập $G$ này nằm trong $[a]$, vì tập $(k-1)$ phần tử ở vị trí $m' + 1$ có phần tử lớn nhất là $a_{k-1} + 1 \le a$.

Bóng chứa tất cả các tập $(k-1)$ phần tử trong $[a]$, vì $a \ge k$. Trong đó có cả các tập $G$. Các tập khác của bóng là $H \cup \{a+1\}$, trong đó $H$ nằm trong bóng của $m'$ tập đầu tiên có kích thước $k - 1$. Theo giả thiết quy nạp, các tập $H$ này là $\partial_{k-1}(m')$ tập đầu tiên có kích thước $k - 2$. Vậy bóng gồm $\binom{a}{k-1} + \partial_{k-1}(m')$ tập đầu tiên có kích thước $k - 1$. Số này là $\partial_k(m)$.
:::

::: pitfall pit:sset-colex-lex (Thứ tự colex không phải là thứ tự của từ điển)
Trong một từ điển, các bộ ba trong $[6]$ bắt đầu bằng $123, 124, 125, 126, 134$. Mười từ đầu tiên là hình sao của 1. Bóng của hình sao này có tất cả $5$ cặp chứa 1 và tất cả $10$ cặp trong $\{2, \dots, 6\}$, tức là 15 cặp. Mười bộ ba đầu tiên theo thứ tự colex là các bộ ba trong $[5]$, và bóng của họ này có 10 cặp. Thứ tự của từ điển còn cần một cận $n$: nếu không có nó, các bộ ba $123, 124, 125, \dots$ không bao giờ kết thúc.
:::

::: check chk:sset-shadows
1. Trong hai tập $\{2, 5, 7\}$ và $\{3, 4, 7\}$, tập nào đứng trước theo thứ tự colex?
2. Viết biểu diễn thác của 23 với $k = 3$ và tính $\partial_3(23)$.
3. Bộ ba nào có vị trí 24 theo thứ tự colex, nếu bộ ba $123$ có vị trí 1?
:::
