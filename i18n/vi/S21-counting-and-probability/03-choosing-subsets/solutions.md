---
title: Lời giải
source: content/S21-counting-and-probability/03-choosing-subsets/solutions.md
source_hash: "7be5aef7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cmb-order
1. Không. Một nhóm 4 học sinh là cùng một nhóm theo thứ tự bất kỳ.
2. Có. Ana làm lớp trưởng và Bo làm lớp phó khác với Bo làm lớp trưởng và Ana làm lớp phó.
3. Không. Học sinh trả lời cùng một tập gồm 3 câu hỏi.
4. Có. Các lần đi thăm diễn ra lần lượt, nên hai thứ tự là hai kế hoạch khác nhau.
:::

::: answer chk:cmb-formula
1. $\{A, B, C\}$, $\{A, B, D\}$, $\{A, C, D\}$, $\{B, C, D\}$. Có 4 tổ hợp, mỗi tổ hợp ứng với một chữ cái bị bỏ ra.
2. $\binom{8}{3} = \frac{8 \cdot 7 \cdot 6}{6} = 56$ và $\binom{12}{2} = \frac{12 \cdot 11}{2} = 66$.
3. $\binom{20}{4} = \frac{20 \cdot 19 \cdot 18 \cdot 17}{24} = 4845$.
4. YNNYYN ghép với $\{1, 4, 5\}$, và $\{2, 3\}$ ghép với NYYNNN.
:::

::: answer chk:cmb-symmetry
1. $\binom{50}{48} = \binom{50}{2} = 1225$ và $\binom{15}{12} = \binom{15}{3} = 455$.
2. Chọn 7 loại nhân cũng chính là chọn 3 loại nhân mà bạn bỏ ra. Vậy có $\binom{10}{7} = \binom{10}{3} = 120$ cách.
3. $1 + 5 + 10 + 10 + 5 + 1 = 32 = 2^5$.
4. Với $n = 7$, các số $k$ và $7 - k$ khác tính chẵn lẻ, và $\binom{7}{k} = \binom{7}{7 - k}$. Vậy số tập con có số phần tử lẻ bằng số tập con có số phần tử chẵn. Tổng cộng chúng là $2^7 = 128$, nên mỗi loại có 64 tập con.
:::

::: answer chk:cmb-mixed
1. $\binom{8}{3} \binom{7}{2} = 56 \cdot 21 = 1176$.
2. $\binom{10}{2} = 45$ đoạn thẳng và $\binom{10}{3} = 120$ tam giác.
3. Có $\binom{12}{2} = 66$ đoạn thẳng nối hai đỉnh, và 12 đoạn trong số đó là cạnh. Vậy có 54 đường chéo.
4. $2 \binom{6}{2} = 2 \cdot 15 = 30$ và $6 \binom{5}{1} = 6 \cdot 5 = 30$.
:::

::: answer chk:cmb-stars
1. $\binom{5 + 2}{2} = \binom{7}{2} = 21$.
2. $\binom{4}{2} = 6$.
3. $\binom{8 + 3}{3} = \binom{11}{3} = 165$.
4. Chia 10 ổ bánh mì cho 3 loại: $\binom{12}{2} = 66$.
:::

## Bài tập

::: solution exr:cmb-compute
$\binom{7}{3} = 35$, $\binom{9}{0} = 1$, $\binom{11}{9} = \binom{11}{2} = 55$ và $\binom{20}{1} = 20$.
:::

::: solution exr:cmb-books
(a) Thứ tự không quan trọng: $\binom{9}{3} = 84$. (b) Thứ tự trên giá là quan trọng: $9 \cdot 8 \cdot 7 = 504$. Chú ý rằng $504 = 84 \cdot 3!$.
:::

::: solution exr:cmb-choir
$\binom{12}{5} = 792$.
:::

::: solution exr:cmb-handshakes
Một cái bắt tay là một tập gồm 2 người, nên có $\binom{20}{2} = 190$ cái bắt tay.
:::

::: solution exr:cmb-bits
Một xâu được xác định bởi 3 vị trí của các chữ số 1, nên có $\binom{8}{3} = 56$ xâu.
:::

::: solution exr:cmb-toppings
Có $\binom{8}{3} = 56$ bánh pizza có đúng 3 loại nhân. Với nhiều nhất 3 loại nhân, có $\binom{8}{0} + \binom{8}{1} + \binom{8}{2} + \binom{8}{3} = 1 + 8 + 28 + 56 = 93$ bánh.
:::

::: solution exr:cmb-committee
$\binom{8}{3} \binom{6}{2} = 56 \cdot 15 = 840$. Với ít nhất 4 nữ, ban có 4 nữ và 1 nam hoặc có 5 nữ: $\binom{8}{4} \binom{6}{1} + \binom{8}{5} = 70 \cdot 6 + 56 = 476$.
:::

::: solution exr:cmb-two-pairs
Hai giá trị của hai đôi tạo thành một tập, vì hai đôi có cùng vai trò: $\binom{13}{2} = 78$ cách. Mỗi đôi lấy 2 trong 4 lá của giá trị của nó: $6 \cdot 6 = 36$ cách. Lá cuối cùng là một lá bất kỳ trong $52 - 8 = 44$ lá của 11 giá trị còn lại. Vậy có $78 \cdot 36 \cdot 44 = 123\,552$ bộ bài trên tay.
:::

::: solution exr:cmb-points
Mỗi đường thẳng qua hai trong các điểm không chứa điểm thứ ba nào, nên các đường thẳng ghép với các cặp điểm: $\binom{12}{2} = 66$. Mỗi tập gồm ba điểm là tập các đỉnh của một tam giác: $\binom{12}{3} = 220$.
:::

::: solution exr:cmb-diagonals
Có $\binom{n}{2} = \frac{n (n - 1)}{2}$ đoạn thẳng nối hai đỉnh, và $n$ đoạn trong số đó là cạnh. Vậy có $\frac{n (n - 1)}{2} - n = \frac{n (n - 3)}{2}$ đường chéo. Từ $n (n - 3) = 70 = 10 \cdot 7$ ta được $n = 10$.
:::

::: solution exr:cmb-pairs
Người có tên đứng đầu theo thứ tự bảng chữ cái có 5 phương án để chọn bạn cặp. Trong 4 người còn lại, người có tên đứng đầu có 3 phương án. Hai người cuối cùng tạo thành cặp cuối cùng. Vậy có $5 \cdot 3 \cdot 1 = 15$ cách.
:::

::: solution exr:cmb-sweets
Trước hết cho mỗi đứa trẻ 2 cái kẹo. Sau đó chia tự do 4 cái kẹo còn lại cho 4 đứa trẻ: $\binom{4 + 3}{3} = \binom{7}{3} = 35$ cách.
:::

::: hint exr:cmb-gaps
Viết tập con dưới dạng $a < b < c$. Hãy xét các số $a$, $b - 1$ và $c - 2$.
:::

::: solution exr:cmb-gaps
Cho $a < b < c$ là một tập con không có hai số liên tiếp nào, nên $b \ge a + 2$ và $c \ge b + 2$. Khi đó $a < b - 1 < c - 2$ là ba số khác nhau từ 1 đến 8. Ngược lại, với ba số $x < y < z$ từ 1 đến 8, các số $x$, $y + 1$, $z + 2$ tạo thành một tập con đúng loại. Phép ghép này là một đối một, nên đáp số là $\binom{8}{3} = 56$.
:::

::: hint exr:cmb-boys-girls
Một cặp học sinh có hai bạn nam, hai bạn nữ, hoặc một bạn nam và một bạn nữ.
:::

::: solution exr:cmb-boys-girls
Lớp có $m + n$ học sinh, nên có $\binom{m + n}{2}$ cặp. Chia các cặp thành ba trường hợp. Có $\binom{m}{2}$ cặp gồm hai bạn nam và $\binom{n}{2}$ cặp gồm hai bạn nữ. Một cặp gồm một bạn nam và một bạn nữ được xác định bởi bạn nam, $m$ cách, và bạn nữ, $n$ cách, nên có $mn$ cặp như vậy. Các trường hợp không chồng lên nhau, nên theo @thm:mpr-addition hai số đếm bằng nhau.
:::

::: hint exr:cmb-dice
Một kết quả được xác định bởi số con xúc xắc hiện 1, số con hiện 2, và cứ thế đến 6.
:::

::: solution exr:cmb-dice
Một kết quả là một danh sách $(x_1, \dots, x_6)$ gồm các số tự nhiên $x_j \ge 0$ có tổng bằng 3, trong đó có $x_j$ con xúc xắc hiện số $j$. Theo @thm:cmb-stars với $n = 3$ và $k = 6$, có $\binom{8}{5} = 56$ kết quả.
:::

::: hint exr:cmb-weighted-sum
Một câu lạc bộ có $n$ thành viên. Đếm các ban có số thành viên bất kỳ, với một thành viên làm trưởng ban. Dùng @prop:cmb-chair, hoặc chọn trưởng ban trước.
:::

::: solution exr:cmb-weighted-sum
Đếm các cặp (ban, trưởng ban), trong đó một ban là một tập con gồm $k \ge 1$ trong $n$ thành viên và trưởng ban là một thành viên của ban. Với mỗi $k$, có $k \binom{n}{k}$ cặp như vậy, nên tổng số là tổng ở vế trái. Bây giờ chọn trưởng ban trước, theo $n$ cách. Các thành viên còn lại của ban tạo thành một tập con bất kỳ của $n - 1$ người còn lại, và theo @thm:mpr-subsets có $2^{n - 1}$ tập con. Vậy tổng số cũng là $n \cdot 2^{n - 1}$.
:::
