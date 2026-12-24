---
title: "Các tập có hai khoảng cách"
source: content/D7-extremal-combinatorics/08-linear-algebra-method/04-ldim-two-distance.md
source_hash: "4139965a"
translator: agent
reviewed_by: ""
---

## Câu hỏi

Một tập hữu hạn các điểm trong $\mathbb{R}^n$ là một **tập hai khoảng cách** nếu có hai số $a > b > 0$ sao cho hai điểm khác nhau bất kỳ của tập có khoảng cách $a$ hoặc $b$. Tập này có thể có bao nhiêu điểm?

Với một khoảng cách, câu trả lời là $n + 1$, và số này đạt được nhờ các đỉnh của một đơn hình đều (@exr:ldim-one-distance). Với hai khoảng cách, mặt phẳng có ngũ giác đều, với 5 điểm. Hai khoảng cách là độ dài của các cạnh và độ dài của các đường chéo. Trong không gian, bát diện đều có 6 điểm, với các khoảng cách 1 và $\sqrt 2$ nếu cạnh có độ dài 1. @fig:ldim-two-distance cho thấy cả hai.

::: figure fig:ldim-two-distance {fig=d7-ldim-two-distance width=1}
Ba tập hai khoảng cách. Các đoạn thẳng có màu có cùng một độ dài, và các đoạn màu xám có độ dài kia. Bên trái: ngũ giác đều, 5 điểm trong mặt phẳng. Ở giữa: bát diện đều, 6 điểm trong không gian. Đây là tập của @ex:ldim-pairs với $n = 3$. Bên phải: cùng cách dựng đó với $n = 2$ cho ba điểm $e_1 + e_2$, $e_1 + e_3$, $e_2 + e_3$ trong mặt phẳng $x_1 + x_2 + x_3 = 2$. Đây chỉ là một tam giác, và chỉ có một khoảng cách.
:::

::: example ex:ldim-pairs (Một cách dựng với $\binom{n+1}{2}$ điểm)
Gọi $e_1, \dots, e_{n+1}$ là cơ sở chính tắc của $\mathbb{R}^{n+1}$, và lấy các điểm $e_i + e_j$ với $i < j$. Nếu hai cặp $\{i, j\}$ có một phần tử chung, thì hai điểm khác nhau ở hai tọa độ, và khoảng cách của chúng là $\sqrt 2$. Nếu không, chúng khác nhau ở bốn tọa độ, và khoảng cách là 2. Mọi điểm này nằm trong siêu phẳng $x_1 + \dots + x_{n+1} = 2$, và siêu phẳng này là một bản sao của $\mathbb{R}^n$. Vậy với mỗi $n \ge 3$ có một tập hai khoảng cách gồm $\binom{n+1}{2}$ điểm trong $\mathbb{R}^n$. Với $n = 3$, đó là bát diện đều.
:::

Số điểm trong ví dụ này tăng như $n^2/2$. Định lý tiếp theo cho thấy không tập hai khoảng cách nào lớn hơn nhiều. Cận đầu tiên thuộc loại này là $\frac12 (n+1)(n+4)$ [@larman1977]. Blokhuis thêm một bước để có cận dưới đây [@blokhuis1984].

::: theorem thm:ldim-two-distance (Hai khoảng cách)
Cho $n \ge 1$. Một tập hai khoảng cách trong $\mathbb{R}^n$ có không quá $\binom{n+2}{2}$ điểm.
:::

Ý tưởng là gán cho mỗi điểm $x$ của tập một đa thức khác 0 tại $x$ và bằng 0 tại mọi điểm khác. Các đa thức như vậy độc lập. Sau đó ta tìm một không gian nhỏ chứa tất cả các đa thức này.

::: proof
Gọi $X$ là tập đã cho, với các khoảng cách $a$ và $b$. Với $x \in X$, ta định nghĩa một đa thức theo $y = (y_1, \dots, y_n)$ bởi

$$ f_x(y) = \bigl( \lvert y - x \rvert^2 - a^2 \bigr) \bigl( \lvert y - x \rvert^2 - b^2 \bigr) . $$ {#eq:ldim-fx}

Khi đó $f_x(x) = a^2 b^2 \ne 0$, và $f_x(x') = 0$ với mỗi $x' \in X$ mà $x' \ne x$.

*Không gian.* Đặt $q = y_1^2 + \dots + y_n^2$. Khi đó $\lvert y - x \rvert^2 = q - 2 x \cdot y + \lvert x \rvert^2$. Hãy khai triển @eq:ldim-fx. Với $r = 2 \lvert x \rvert^2 - a^2 - b^2$ và một số thực $s$ nào đó, ta được

$$ f_x(y) = q^2 - 4 q \, (x \cdot y) + 4 (x \cdot y)^2 + r \, q - 2 r \, (x \cdot y) + s . $$ {#eq:ldim-expand}

Vậy mỗi $f_x$ thuộc không gian $W$ sinh bởi các đa thức $q^2$, $q y_i$, $y_i y_j$ với $i \le j$, $y_i$ và $1$. Số hạng $r q$ là một tổ hợp của các $y_i y_i$. Có $1 + n + \binom{n+1}{2} + n + 1$ đa thức như vậy, nên

$$ \dim W \le \tbinom{n+1}{2} + 2n + 2 = \tbinom{n+2}{2} + n + 1 . $$

*Thêm các đa thức độc lập.* Ta chứng minh rằng các đa thức $f_x$ với $x \in X$ cùng với $n + 1$ đa thức $1, y_1, \dots, y_n$ độc lập tuyến tính. Giả sử

$$ \sum_{x \in X} c_x f_x(y) = \alpha + \beta \cdot y $$ {#eq:ldim-relation}

với các số thực $c_x$, $\alpha$ và một vectơ $\beta \in \mathbb{R}^n$. Hãy so sánh các số hạng bậc 4 và bậc 3 theo @eq:ldim-expand. Vế phải của @eq:ldim-relation không có số hạng nào như vậy, nên

$$ q^2 \sum_x c_x = 0 \quad \text{và} \quad -4 q \Bigl( \sum_x c_x x \Bigr) \cdot y = 0 . $$

Vậy $\sum_x c_x = 0$ và $\sum_x c_x x = 0$. Tiếp theo, thay $y = x$ vào @eq:ldim-relation, với một điểm $x \in X$. Ở vế trái chỉ có một số hạng có thể khác 0, và ta được $c_x a^2 b^2 = \alpha + \beta \cdot x$. Nhân với $c_x$ rồi cộng theo mọi $x \in X$:

$$ a^2 b^2 \sum_x c_x^2 = \alpha \sum_x c_x + \beta \cdot \sum_x c_x x = 0 . $$

Vậy mọi $c_x$ bằng 0. Khi đó $\alpha + \beta \cdot y$ là đa thức không, nên $\alpha = 0$ và $\beta = 0$.

*Phép đếm.* Bây giờ $W$ chứa $\lvert X \rvert + n + 1$ đa thức độc lập, nên $\lvert X \rvert + n + 1 \le \dim W \le \binom{n+2}{2} + n + 1$.
:::

Bước thêm các đa thức là một mẹo đáng nhớ. Nếu các đối tượng độc lập không lấp đầy không gian, hãy thử thêm các đối tượng khác của không gian đó. Số chiều giữ nguyên, và cận trở nên nhỏ hơn.

## Cận này tốt đến đâu?

Với $n = 1$, cận là 3. Các điểm $0, 1, 2$ trên một đường thẳng có các khoảng cách 1 và 2, nên cận đạt được. Với $n = 2$, cận là 6, còn tập lớn nhất có 5 điểm, là ngũ giác đều. Với $n = 8$, cận là 45, và có một tập gồm 45 điểm [@lisonek1997]. Vậy cận của định lý là chính xác trong không gian 8 chiều. Nói chung, với $n \ge 3$ ta chỉ biết rằng kích thước lớn nhất nằm giữa $\binom{n+1}{2}$ và $\binom{n+2}{2}$. Hai số này hơn kém nhau $n + 1$. Giá trị 5 cho mặt phẳng và tập cho $n = 8$ được phát biểu ở đây mà không chứng minh.

::: pitfall pit:ldim-span (Độc lập, nhưng ở đâu?)
Tính độc lập của các $f_x$ là nửa dễ. Cận là số chiều của một không gian chứa chúng. Mọi đa thức bậc không quá 4 theo $n$ biến tạo thành một không gian có số chiều $\binom{n+4}{4}$, và điều này chỉ cho một cận có cấp $n^4$. Phần lợi đến từ @eq:ldim-expand: các số hạng bậc 4 và bậc 3 luôn là $q^2$ và $q y_i$.
:::

Nếu mọi điểm của tập nằm trên một mặt cầu có tâm 0, thì $q$ là hằng số trên tập. Các đa thức trở nên đơn giản hơn, và cận trở thành $\frac12 n(n+3)$, xem @exr:ldim-sphere. Tập của @ex:ldim-pairs nằm trên một mặt cầu, nên đối với một mặt cầu, cận chỉ lớn hơn ví dụ đúng $n$.

::: check chk:ldim-two-distance
1. Cận của @thm:ldim-two-distance với $n = 3$ là bao nhiêu, và ví dụ có bao nhiêu điểm?
2. Tại sao $a^2 b^2$ không thể bằng 0?
3. Bốn đỉnh của một hình vuông có phải là một tập hai khoảng cách không?
:::
