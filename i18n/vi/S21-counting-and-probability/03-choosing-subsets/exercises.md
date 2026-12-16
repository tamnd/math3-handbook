---
title: Bài tập
source: content/S21-counting-and-probability/03-choosing-subsets/exercises.md
source_hash: "46064e8f"
translator: agent
reviewed_by: ""
---

::: exercise exr:cmb-compute {level=1}
Tính $\binom{7}{3}$, $\binom{9}{0}$, $\binom{11}{9}$ và $\binom{20}{1}$.
:::

::: exercise exr:cmb-books {level=1}
Áp dụng phép thử của @sec:cmb-order, rồi đếm. (a) Bạn có thể chọn 3 trong 9 cuốn sách để đọc trong kỳ nghỉ theo bao nhiêu cách? (b) Bạn có thể đặt 3 trong 9 cuốn sách lên một cái giá, thành một hàng, theo bao nhiêu cách?
:::

::: exercise exr:cmb-choir {level=1}
Một dàn hợp xướng có 12 ca sĩ cử 5 ca sĩ đi dự một liên hoan. Dàn hợp xướng có thể chọn họ theo bao nhiêu cách?
:::

::: exercise exr:cmb-handshakes {level=1}
Ở một bữa tiệc có 20 người, mỗi người bắt tay mỗi người khác một lần. Có bao nhiêu cái bắt tay?
:::

::: exercise exr:cmb-bits {level=1}
Có bao nhiêu xâu gồm 8 chữ số 0 hoặc 1 có đúng ba chữ số 1?
:::

::: exercise exr:cmb-toppings {level=1}
Một tiệm pizza có 8 loại nhân. Có bao nhiêu bánh pizza có đúng 3 loại nhân khác nhau? Có bao nhiêu bánh có nhiều nhất 3 loại nhân khác nhau?
:::

::: exercise exr:cmb-committee {level=2}
Một câu lạc bộ có 8 nữ và 6 nam. Có bao nhiêu ban gồm 5 thành viên có 3 nữ và 2 nam? Có bao nhiêu ban có ít nhất 4 nữ?
:::

::: exercise exr:cmb-two-pairs {level=2}
Một bộ 5 lá bài trên tay có “hai đôi” khi nó có hai lá cùng một giá trị, hai lá cùng một giá trị thứ hai, và một lá có giá trị thứ ba. Có bao nhiêu bộ bài trên tay có hai đôi?
:::

::: exercise exr:cmb-points {level=2}
Mười hai điểm nằm trong một mặt phẳng, và không có ba điểm nào thẳng hàng. Có bao nhiêu đường thẳng đi qua hai trong các điểm đó? Có bao nhiêu tam giác có các đỉnh nằm trong số các điểm đó?
:::

::: exercise exr:cmb-diagonals {level=2}
Chứng tỏ rằng một đa giác $n$ cạnh có $\frac{n (n - 3)}{2}$ đường chéo. Đa giác nào có 35 đường chéo?
:::

::: exercise exr:cmb-pairs {level=2}
6 người có thể tạo thành 3 cặp theo bao nhiêu cách? Các cặp không có tên hay số.
:::

::: exercise exr:cmb-sweets {level=2}
12 cái kẹo giống nhau có thể được chia cho 4 đứa trẻ theo bao nhiêu cách, nếu mỗi đứa nhận ít nhất 2 cái kẹo?
:::

::: exercise exr:cmb-gaps {level=3}
Có bao nhiêu tập con có 3 phần tử của $\{1, 2, \dots, 10\}$ không chứa hai số liên tiếp nào, chẳng hạn 4 và 5?
:::

::: exercise exr:cmb-boys-girls {level=3}
Một lớp có $m$ bạn nam và $n$ bạn nữ. Đếm các cặp học sinh theo hai cách, và chứng minh rằng $\binom{m + n}{2} = \binom{m}{2} + \binom{n}{2} + mn$.
:::

::: exercise exr:cmb-dice {level=3}
Ba con xúc xắc cùng màu được gieo cùng lúc, nên ta chỉ thấy có bao nhiêu con xúc xắc hiện mỗi số. Có bao nhiêu kết quả khác nhau?
:::

::: exercise exr:cmb-weighted-sum {level=4}
Chứng minh rằng
$$ 1 \cdot \binom{n}{1} + 2 \cdot \binom{n}{2} + \dots + n \cdot \binom{n}{n} = n \cdot 2^{n - 1} $$
với mỗi số tự nhiên $n \ge 1$. Hãy đếm các ban có trưởng ban, với ban có số thành viên bất kỳ.
:::

## Cùng trao đổi

1. Công thức $\frac{n!}{k! \, (n - k)!}$ là một phân số. Tại sao $\binom{n}{k}$ luôn là một số tự nhiên? Hãy đưa ra hai lý do.
2. Tìm ba thứ trong đời sống hằng ngày được gọi là “tổ hợp” hay “lựa chọn”. Áp dụng phép thử của @sec:cmb-order cho mỗi thứ.
3. Dự án. Tìm hiểu luật của một trò xổ số ở nước bạn hoặc ở một nước gần bạn. Đếm các vé có các dấu khác nhau. Nếu một người mua một vé mỗi tuần, trung bình mất bao nhiêu năm để trúng giải nhất?
