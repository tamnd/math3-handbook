---
title: "Định lý Dilworth"
source: content/D13-posets-lattices-matroids/01-chains-and-antichains/04-dlw-dilworth.md
source_hash: "40fc69d6"
translator: agent
reviewed_by: ""
---

Các xích của @eq:dlw-five-chains có được nhờ tìm kiếm, không phải nhờ một quy tắc. Mục này chứng minh rằng một phủ bằng xích với kích thước $w(P)$ luôn tồn tại. Chứng minh là phép quy nạp ngắn của F. Galvin [@galvin1994]. Ở cuối mục ta sẽ thấy vì sao quy tắc đơn giản của @sec:dlw-mirsky không có hình ảnh phản chiếu.

::: theorem thm:dlw-dilworth (Định lý Dilworth) {lean="none: Mathlib has no theorem of Dilworth at commit fc4f59e577f; planned for Math3/D13/Ch01Dilworth.lean"}
Cho $P$ là một tập sắp thứ tự hữu hạn. Kích thước nhỏ nhất của một phủ bằng xích của $P$ là $w(P)$, và $P$ có một phân hoạch thành xích với $w(P)$ thành viên.
:::

Đây là **định lý Dilworth**, được R. P. Dilworth công bố năm 1950 [@dilworth1950]. Dưới đây là kế hoạch của chứng minh, bằng quy nạp theo số phần tử.

1. Bỏ đi một phần tử tối đại $a$, và phủ phần còn lại bằng $w'$ xích rời nhau.
2. Trong mỗi xích, lấy phần tử cao nhất nằm trong một phản xích nào đó có $w'$ phần tử. Các phần tử này lập thành một phản xích $X$.
3. Nếu $a$ không nằm trên phần tử nào của $X$, thì $X \cup \{a\}$ là một phản xích lớn hơn, và $a$ có một xích riêng.
4. Nếu $a$ nằm trên một phần tử $x_i$ của $X$, bỏ đi $a$ và phần của xích chứa $x_i$ từ dưới lên đến $x_i$. Phần còn lại có độ rộng nhỏ hơn $w'$, và phép quy nạp phủ được nó.

::: proof
Theo @prop:dlw-easy, mỗi phủ bằng xích có ít nhất $w(P)$ thành viên, và theo @prop:dlw-partition, mỗi phủ bằng xích cho một phân hoạch thành xích mà không có thêm thành viên. Vậy chỉ cần chứng minh rằng $P$ là hợp của $w(P)$ xích. Ta chứng minh điều này bằng quy nạp theo $\lvert P \rvert$, và ta giả sử nó đúng với mọi tập sắp thứ tự có ít phần tử hơn. Nếu $P$ rỗng, họ rỗng là một phủ có kích thước $0 = w(P)$.

Cho $P$ khác rỗng, và cho $a$ là một phần tử tối đại của $P$. Đặt $P' = P \setminus \{a\}$ và $w' = w(P')$. Theo giả thiết quy nạp và @prop:dlw-partition, $P'$ có một phân hoạch thành xích $C_1, \dots, C_{w'}$. Cho $A$ là một phản xích của $P'$ có $w'$ phần tử. Nó gặp mỗi $C_i$ nhiều nhất một lần, và nó có $w'$ phần tử nằm trong $w'$ xích rời nhau. Vậy nó gặp mỗi $C_i$ tại đúng một phần tử.

Vậy với mỗi $i$, có một phần tử của $C_i$ nằm trong một phản xích của $P'$ có $w'$ phần tử. Gọi $x_i$ là phần tử lớn nhất như vậy của $C_i$; nó tồn tại vì $C_i$ là một xích hữu hạn. Đặt $X = \{x_1, \dots, x_{w'}\}$.

*Tập $X$ là một phản xích.* Cho $i \ne j$, và cho $A$ là một phản xích của $P'$ có $w'$ phần tử và chứa $x_j$. Khi đó $A$ gặp $C_i$ tại một phần tử $y$, và $y \le x_i$ theo cách chọn $x_i$. Giả sử $x_i \le x_j$. Khi đó $y \le x_i \le x_j$. Nhưng $y$ và $x_j$ là hai phần tử khác nhau của $A$, vì chúng nằm trong hai xích rời nhau $C_i$ và $C_j$, nên chúng không so sánh được. Đây là một mâu thuẫn, nên $x_i \not\le x_j$. Ta đổi chỗ $i$ và $j$ và được $x_j \not\le x_i$.

*Trường hợp 1: không có $i$ nào với $a > x_i$.* Phần tử $a$ là tối đại trong $P$, nên không thể có $a < x_i$, và $a \ne x_i$ vì $x_i \in P'$. Vậy cách duy nhất để $a$ so sánh được với một $x_i$ là $a > x_i$, và trường hợp này loại trừ điều đó. Vậy $a$ không so sánh được với phần tử nào của $X$, và $X \cup \{a\}$ là một phản xích có $w' + 1$ phần tử. Mỗi phản xích của $P$ không chứa $a$ nằm trong $P'$, nên $w(P) \le w' + 1$, và do đó $w(P) = w' + 1$. Các xích $C_1, \dots, C_{w'}$ và $\{a\}$ phủ $P$ bằng $w(P)$ xích.

*Trường hợp 2: có $i$ với $a > x_i$.* Đặt $K = \{a\} \cup \{z \in C_i : z \le x_i\}$. Các phần tử $z$ lập thành một xích, và $a > x_i \ge z$ với mỗi phần tử đó, nên $K$ là một xích. Ta chỉ ra rằng $w(P \setminus K) \le w' - 1$. Giả sử $P \setminus K$ có một phản xích $A$ với $w'$ phần tử. Khi đó $A \subseteq P'$, nên $A$ gặp $C_i$ tại một phần tử $z$. Vì $z \notin K$, ta có $z \not\le x_i$, nên $z > x_i$, do $C_i$ là một xích. Nhưng $z$ nằm trong phản xích $A$ có $w'$ phần tử, và điều này mâu thuẫn với việc chọn $x_i$ là phần tử lớn nhất như vậy của $C_i$.

Tập sắp thứ tự $P \setminus K$ có ít phần tử hơn $P$. Theo giả thiết quy nạp, nó là hợp của $w(P \setminus K) \le w' - 1$ xích. Cùng với xích $K$, tập sắp thứ tự $P$ là hợp của nhiều nhất $w'$ xích. Phản xích $X$ nằm trong $P$, nên $w' \le w(P)$, và theo @prop:dlw-easy không phủ nào có ít hơn $w(P)$ xích. Vậy $P$ là hợp của đúng $w(P) = w'$ xích.
:::

Trong Trường hợp 2, phủ mới không giữ lại các xích cũ. Các phần tử của $C_i$ nằm trên $x_i$ rời khỏi xích $C_i$, và phép quy nạp đặt chúng vào các xích khác. Ví dụ tiếp theo cho thấy điều này.

::: example ex:dlw-galvin (Hai trường hợp trên sáu phần tử)
Cho $P'$ có năm phần tử $b_1, b_2, b_3, c_1, c_2$ với $b_1 < b_2 < b_3 < c_2$ và $c_1 < b_3$, cùng các quan hệ suy ra từ đó. Nó có phân hoạch thành xích $C_1 = \{b_1, b_2, b_3\}$ và $C_2 = \{c_1, c_2\}$. Phần tử $c_1$ không so sánh được với $b_1$ và $b_2$ và nằm dưới mọi phần tử khác, còn $c_2$ nằm trên mọi phần tử khác. Vậy các phản xích có hai phần tử là $\{b_1, c_1\}$ và $\{b_2, c_1\}$, và $w' = 2$. Quy tắc của chứng minh cho $x_1 = b_2$ và $x_2 = c_1$, vì không phản xích cực đại nào chứa $b_3$ hoặc $c_2$.

Bây giờ thêm vào một phần tử tối đại $a$. @fig:dlw-galvin cho thấy hai trường hợp.

1. Cho $a > b_1$, và $a$ không có quan hệ nào khác. Khi đó $a$ không nằm trên $b_2$ và cũng không nằm trên $c_1$, nên ta áp dụng Trường hợp 1. Tập $\{b_2, c_1, a\}$ là một phản xích, $w(P) = 3$, và $C_1$, $C_2$, $\{a\}$ là một phủ nhỏ nhất.
2. Cho $a > b_2$, và do đó $a > b_1$. Khi đó $a > x_1$, nên ta áp dụng Trường hợp 2 với $K = \{b_1, b_2, a\}$. Phần còn lại $\{c_1, b_3, c_2\}$ là một xích, vì $c_1 < b_3 < c_2$. Vậy $w(P) = 2$, và phủ nhỏ nhất gồm $K$ và $\{c_1, b_3, c_2\}$. Phần tử $b_3$ đã chuyển từ xích của $b_1$ và $b_2$ sang xích của $c_1$.
:::

::: figure fig:dlw-galvin {fig=d13-dlw-galvin width=0.9}
Phép quy nạp của Galvin trên tập sắp thứ tự $P'$ của @ex:dlw-galvin với một phần tử tối đại mới $a$. Bên trái, Trường hợp 1: $a$ chỉ nằm trên $b_1$, và phản xích được khoanh tròn $\{b_2, c_1, a\}$ có ba phần tử. Bên phải, Trường hợp 2: $a$ nằm trên $b_2$. Xích $K = \{b_1, b_2, a\}$ được bỏ đi, và phần còn lại $c_1, b_3, c_2$ là một xích.
:::

## Vì sao chứng minh của Mirsky không lật lại được

Với các phản xích, các chiều cao cho một quy tắc: xếp $x$ và $y$ vào cùng một nhóm khi $h(x) = h(y)$. Một quy tắc phản chiếu cho các xích sẽ xếp $x$ và $y$ vào cùng một nhóm khi $a(x) = a(y)$, trong đó $a(x)$ là số phần tử của một phản xích lớn nhất chứa $x$. Với các số từ 1 đến 10, một chương trình cho $a(1) = 1$, $a(2) = a(3) = 4$, và $a(x) = 5$ với $x = 4, \dots, 10$. Lớp ứng với giá trị $5$ là $\{4, 5, \dots, 10\}$, và nó không phải là một xích, vì $4$ và $5$ không so sánh được.

Cách thử thứ hai là tham lam: bỏ đi một xích dài nhất, rồi lặp lại với phần còn lại. Cách này cũng thất bại. @exr:dlw-six yêu cầu tìm một tập sắp thứ tự có sáu phần tử trong đó không phủ nhỏ nhất bằng xích nào chứa một xích dài nhất.

Hai chứng minh khác nhau vì một lý do. Chứng minh của Mirsky dùng một sự kiện về mỗi cặp: $x < y$ buộc $h(x) < h(y)$. Vậy một con số tăng dọc theo mỗi xích sẽ xếp các phần tử vào các phản xích, và các con số ấy có thể được tính lần lượt từng phần tử một. Một phân hoạch thành xích cần điều ngược lại: các phần tử của một lớp phải đôi một so sánh được. Tính so sánh được không có tính bắc cầu: $2$ và $1$ so sánh được, $1$ và $3$ so sánh được, nhưng $2$ và $3$ thì không. Vậy $1$ có thể vào xích của $2$ hoặc xích của $3$, nhưng không thể vào cả hai, và lựa chọn đúng phụ thuộc vào các phần tử khác. Vậy chứng minh của Dilworth phải dựng các xích và thay đổi chúng trong quá trình đó, như trong Trường hợp 2.

::: check chk:dlw-dilworth

1. Trong Trường hợp 1 của @ex:dlw-galvin, phản xích nào chỉ ra rằng $w(P) = 3$? Mỗi xích trong ba xích của phủ chứa những phần tử nào?
2. Trong chứng minh, vì sao mỗi phản xích của $P'$ có $w'$ phần tử gặp mỗi xích $C_i$?
3. Tìm một phủ bằng xích với kích thước $2$ của tập các ước của $12$, và một phản xích có hai phần tử.
:::
