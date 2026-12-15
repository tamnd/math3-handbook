---
title: Vẽ một đường xu hướng
source: content/S14-linear-functions/09-trend-lines/02-trd-line.md
source_hash: "1351da97"
translator: agent
reviewed_by: ""
---

Các điểm của sải tay và chiều cao nằm gần một đường thẳng, nhưng không có đường thẳng nào đi qua tất cả các điểm. Ta muốn một đường thẳng bám theo quy luật. Những người khác nhau có thể vẽ bằng mắt những đường thẳng hơi khác nhau. Trong mục này, ta nói thế nào là một đường thẳng tốt, và ta đưa ra một phương pháp luôn cho cùng một đường thẳng.

## Đường xu hướng

::: definition def:trd-line (Đường xu hướng) {lean="none: a line drawn to follow the pattern of the points of a scatter plot, judged by eye or by a method"}
Một **đường xu hướng** của một biểu đồ phân tán là một đường thẳng bám theo quy luật của các điểm. Nó chạy qua giữa đám điểm, với số điểm ở phía trên nó xấp xỉ bằng số điểm ở phía dưới nó.
:::

Một đường xu hướng là một đường thẳng, nên nó có một phương trình $y = mx + b$. Hệ số góc của nó cho biết $y$ tăng nhanh đến đâu theo $x$ dọc theo quy luật. Phương trình của nó biến quy luật thành một quy tắc mà ta có thể dùng để tính toán.

## Phương pháp hai nhóm

1. Sắp xếp các điểm theo $x$, và chia chúng thành một nhóm bên trái và một nhóm bên phải có cùng số điểm.
2. Tìm điểm trung bình của mỗi nhóm.
3. Vẽ đường thẳng qua hai điểm này, và tìm phương trình của nó như trong Chương 4.

::: proposition prop:trd-groups (Đường thẳng của hai nhóm)
Chia $2k$ điểm thành hai nhóm, mỗi nhóm $k$ điểm. Gọi $A = (p_1, q_1)$ và $B = (p_2, q_2)$ là các điểm trung bình của hai nhóm, với $p_1 \neq p_2$. Khi đó đường thẳng qua $A$ và $B$ đi qua điểm trung bình của cả $2k$ điểm.
:::

::: proof
Các số thứ nhất của nhóm bên trái có tổng là $kp_1$, và các số thứ nhất của nhóm bên phải có tổng là $kp_2$. Vậy trung bình cộng của tất cả các số thứ nhất là $p = \frac{kp_1 + kp_2}{2k} = \frac{p_1 + p_2}{2}$. Tương tự, $q = \frac{q_1 + q_2}{2}$.

Đường thẳng qua $A$ và $B$ có hệ số góc $m = \frac{q_2 - q_1}{p_2 - p_1}$ và phương trình $y = q_1 + m(x - p_1)$. Tại $x = p$, nó cho
$$q_1 + m \times \frac{p_2 - p_1}{2} = q_1 + \frac{q_2 - q_1}{2} = \frac{q_1 + q_2}{2} = q.$$
Vậy điểm $(p, q)$ nằm trên đường thẳng.
:::

Điểm trung bình là trung điểm của $A$ và $B$. @fig:trd-groups cho thấy phương pháp này với tám học sinh.

::: figure fig:trd-groups {fig=s14-trd-groups width=0.6}
Nhóm bên trái gồm bốn học sinh có điểm trung bình $A = (156, 156)$, và nhóm bên phải có $B = (168, 168)$. Đường xu hướng qua $A$ và $B$ là $y = x$. Nó đi qua điểm trung bình của cả tám học sinh, $M = (162, 162)$.
:::

::: example ex:trd-groups (Sải tay và chiều cao)
Tìm một đường xu hướng cho tám học sinh bằng phương pháp hai nhóm.

Bước 1. Nhóm bên trái có các sải tay 150, 154, 158 và 162. Nhóm bên phải có 164, 166, 168 và 174.

Bước 2. Trong nhóm bên trái, các sải tay có tổng là 624 và các chiều cao có tổng là $152 + 154 + 160 + 158 = 624$. Vậy $A = (156, 156)$. Trong nhóm bên phải, các sải tay có tổng là 672 và các chiều cao có tổng là $163 + 170 + 166 + 173 = 672$. Vậy $B = (168, 168)$.

Bước 3. Hệ số góc là $\frac{168 - 156}{168 - 156} = 1$, và đường thẳng là $y = 156 + 1 \times (x - 156)$, tức là $y = x$.

Đường xu hướng nói rằng chiều cao xấp xỉ bằng sải tay. Theo @prop:trd-groups, nó đi qua $(162, 162)$. Ba điểm nằm phía trên nó, bốn điểm nằm phía dưới nó, và một điểm nằm trên chính đường thẳng.
:::

::: example ex:trd-bad-line (Một phản ví dụ: đường thẳng qua hai điểm ở đầu)
Tuan vẽ đường thẳng qua hai điểm bên trái nhất, $(150, 152)$ và $(154, 154)$. Hệ số góc của nó là $\frac{2}{4} = \frac{1}{2}$, và phương trình của nó là $y = \frac{1}{2}x + 77$. Tại $x = 174$, nó cho 164, nhưng học sinh cao nhất cao 173 cm. Trong sáu điểm còn lại, năm điểm nằm phía trên đường thẳng này và một điểm nằm trên chính nó. Nó đi qua hai điểm dữ liệu, nhưng không bám theo quy luật, nên nó không phải là một đường xu hướng.
:::

::: pitfall pit:trd-origin (Không đi qua gốc tọa độ)
Mai vẽ đường xu hướng của mình từ điểm $(0, 0)$, như thể mọi đường thẳng đều bắt đầu từ đó. Nhưng dữ liệu nằm gần $x = 160$, xa 0, và đường thẳng phải bám theo các điểm ở đó. Đường xu hướng không nhất thiết đi qua gốc tọa độ. Tung độ gốc $b$ của nó đến từ dữ liệu, theo phương pháp hai nhóm.
:::

::: check chk:trd-line
1. Tìm đường xu hướng của các điểm $(1, 2)$, $(2, 4)$, $(3, 3)$, $(4, 6)$, $(5, 6)$ và $(6, 9)$ bằng phương pháp hai nhóm.
2. Kiểm tra rằng đường thẳng của bạn ở Câu 1 đi qua điểm trung bình của sáu điểm.
3. Lan vẽ một đường thẳng mà cả tám điểm của các học sinh đều nằm phía trên nó. Đó có phải là một đường xu hướng không? Giải thích.
4. Hai nhóm của một tập dữ liệu có các điểm trung bình $(2, 10)$ và $(8, 4)$. Tìm đường xu hướng, và dùng nó để ước lượng $y$ tại $x = 5$.
:::
