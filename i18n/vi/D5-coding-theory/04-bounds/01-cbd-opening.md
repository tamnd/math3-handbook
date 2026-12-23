---
title: "Một mã có thể lớn đến đâu"
source: content/D5-coding-theory/04-bounds/01-cbd-opening.md
source_hash: "5248acc8"
translator: agent
reviewed_by: ""
---

Người thiết kế cố định độ dài $n$ và số lỗi cần sửa. Điều này cố định khoảng cách nhỏ nhất $d$ mà mã cần có, và câu hỏi là có thể xếp được bao nhiêu từ mã.

::: definition def:cbd-aqnd (Kích thước lớn nhất của một mã)
Cho $q \ge 2$ và $1 \le d \le n$, và cho $Q$ là một bảng chữ cái có $q$ chữ cái. Khi đó $A_q(n, d)$ là số từ lớn nhất của một tập $C \subseteq Q^n$ trong đó hai từ khác nhau bất kỳ có khoảng cách ít nhất là $d$.
:::

::: lean def:cbd-aqnd
:::

Tập $\{aa \dots a : a \in Q\}$ có $q$ từ, đôi một cách nhau $n$, nên $A_q(n, d) \ge q$. Một mã có kích thước $A_q(n, d)$ có thể có khoảng cách tối thiểu lớn hơn $d$. Nhưng khi đó có một mã cùng kích thước với khoảng cách tối thiểu đúng bằng $d$ (@exr:cbd-exact-distance). Vậy $A_q(n, d)$ cũng là số $M$ lớn nhất sao cho có một mã $(n, M, d)_q$.

Có hai trường hợp dễ. Với $d = 1$, mọi từ đều được phép, và $A_q(n, 1) = q^n$. Với $d = n$, các từ phải khác nhau ở tọa độ đầu tiên, nên $A_q(n, n) = q$.

::: example ex:cbd-search (Khoảng cách 3)
Một phép tìm kiếm bằng máy tính cho $A_2(n, 3) = 2, 2, 4, 8, 16$ với $n = 3, 4, 5, 6, 7$. Ta có thể cộng một từ cố định vào mọi từ mã, nên có thể giả sử $0$ thuộc mã. Các từ mã còn lại có trọng số ít nhất 3, và hai từ bất kỳ trong số đó có khoảng cách ít nhất 3. Nối hai từ có trọng số ít nhất 3 bằng một cạnh khi khoảng cách giữa chúng ít nhất là 3. Bây giờ một mã là một tập đỉnh đôi một được nối với nhau, cùng với $0$. Với $n = 7$, đồ thị có 99 đỉnh, và `LargestCode` trong `examples/D5/bounds` tìm tập lớn nhất như vậy.

Với $n = 7$, mã có 16 từ là mã Hamming của A1. Với $n = 8$, đồ thị có 219 đỉnh. Ta chưa chạy xong phép tìm kiếm này, và cận trên 20 trong @fig:cbd-opening đến từ chứng minh $A_2(9, 4) \le 20$ trong [@best1978]. Chương trình của ta kiểm tra một mã có 20 từ.
:::

Tìm kiếm trên các tập con của $2^n$ từ là vô vọng khi $n$ lớn. Ngay cả bảng với $q = 2$ cũng sớm có những ô trống. Vì vậy ta đi tìm các cận. Ba phép đổi độ dài đơn giản sau đây rất có ích.

::: lemma lem:cbd-change-length (Đổi độ dài) {lean="none: phát biểu gồm nhiều bất đẳng thức từ mã rút ngắn và mã đục lỗ, phải chia nhiều trường hợp; chứng minh dài"}
Cho $q \ge 2$ và $n \ge 2$.

1. Nếu $2 \le d \le n$ thì $A_q(n, d) \le A_q(n - 1, d - 1)$.
2. Nếu $1 \le d \le n - 1$ thì $A_q(n, d) \le q \, A_q(n - 1, d)$.
3. Nếu $d$ lẻ và $1 \le d \le n$ thì $A_2(n, d) = A_2(n + 1, d + 1)$.
:::

::: proof
Cho $C$ là một mã có $A_q(n, d)$ từ với mọi khoảng cách ít nhất là $d$.

1. Xóa tọa độ cuối của mọi từ mã. Mỗi khoảng cách giảm nhiều nhất 1, nên vẫn ít nhất là $d - 1 \ge 1$. Vậy các từ mới đôi một khác nhau, và số từ vẫn như trước.
2. Có một chữ cái $a$ là chữ cái cuối của ít nhất $|C|/q$ từ mã. Lấy các từ mã này và xóa chữ cái cuối $a$ của chúng. Khoảng cách giữa chúng không đổi, nên $|C|/q \le A_q(n - 1, d)$.
3. Phần thứ nhất cho $A_2(n + 1, d + 1) \le A_2(n, d)$. Với chiều ngược lại, thêm vào mỗi từ của $C$ một bit làm cho trọng số của nó chẵn. Hai từ có trọng số chẵn có khoảng cách chẵn, theo công thức $\operatorname{wt}(x + y) = \operatorname{wt}(x) + \operatorname{wt}(y) - 2 \operatorname{wt}(x \wedge y)$ của @exr:chan-weight-parity. Các khoảng cách mới ít nhất là $d$ và chẵn, còn $d$ lẻ, nên chúng ít nhất là $d + 1$.
:::

Theo phần thứ ba, hàng $d = 4$ của @fig:cbd-opening chính là hàng $d = 3$ dịch đi một bước. Phần thứ hai cho $A_2(9, 3) \le 2 \cdot 20 = 40$. Vậy các giá trị 40 và $A_2(9, 4) = 20$ suy ra từ $A_2(8, 3) = 20$ và một mã có 40 từ. Chương trình của ta kiểm tra một mã như vậy.

## Mặt phẳng tốc độ và khoảng cách

Một mã độ dài $n$ có $M$ từ thì có tốc độ $R = \frac{1}{n} \log_q M$ và khoảng cách tương đối $\delta = d/n$. Trong Chương 1, ta đã vẽ mã đó thành điểm $(\delta, R)$ của hình vuông đơn vị (@sec:chan-limits). Mỗi cận trên của $A_q(n, d)$ cấm một miền của hình vuông này, và mỗi cận dưới hứa hẹn có mã trong một miền. Các Mục 4.2 đến 4.4 chứng minh ba cận trên, @sec:cbd-gv chứng minh một cận dưới, và @sec:cbd-asymptotic vẽ tất cả các cận này khi $n$ lớn.

::: check chk:cbd-opening
1. Tìm $A_3(2, 2)$ và $A_2(3, 2)$.
2. Dùng hình vẽ và @lem:cbd-change-length để tìm $A_2(10, 4)$ và $A_2(10, 6)$.
3. Vì sao ta có thể giả sử $0$ là một từ mã khi tìm $A_2(n, d)$?
:::
