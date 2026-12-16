---
title: Bài tập
source: content/S21-counting-and-probability/04-pascals-triangle/exercises.md
source_hash: "203f2a7a"
translator: agent
reviewed_by: ""
---

::: exercise exr:pas-rows-eight {level=1}
Viết các hàng 8 và 9 của tam giác Pascal từ hàng 7 ở @fig:pas-opening. Chỉ dùng phép cộng.
:::

::: exercise exr:pas-read {level=1}
Đọc trong tam giác: $\binom{7}{3}$, $\binom{8}{2}$, $\binom{9}{8}$ và $\binom{6}{6}$.
:::

::: exercise exr:pas-rule-use {level=1}
$\binom{15}{6} = 5005$ và $\binom{15}{7} = 6435$. Tìm $\binom{16}{7}$ và $\binom{16}{9}$.
:::

::: exercise exr:pas-small-grids {level=1}
Có bao nhiêu đường đi trên lưới từ $(0, 0)$ đến $(6, 1)$? Có bao nhiêu đường đi từ $(0, 0)$ đến $(3, 4)$?
:::

::: exercise exr:pas-sum-rows {level=1}
Tìm tổng của hàng 10 và tổng của hàng 12 của tam giác.
:::

::: exercise exr:pas-hockey-check {level=1}
Dùng các số của tam giác để kiểm tra rằng $1 + 5 + 15 + 35 = \binom{8}{5}$. Bốn số ở vế trái là những hệ số nhị thức nào?
:::

::: exercise exr:pas-through-point {level=2}
Có bao nhiêu đường đi trên lưới từ $(0, 0)$ đến $(6, 4)$? Bao nhiêu đường đi trong số đó đi qua $(3, 2)$?
:::

::: exercise exr:pas-avoid {level=2}
Có bao nhiêu đường đi trên lưới từ $(0, 0)$ đến $(4, 4)$ không đi qua điểm $(2, 2)$?
:::

::: exercise exr:pas-find-n {level=2}
Tìm $n$ nếu $\binom{n}{2} = 45$. Tìm $n$ nếu $\binom{n}{2} = 78$.
:::

::: exercise exr:pas-twice {level=2}
Áp dụng quy tắc Pascal hai lần để chứng minh rằng
$$ \binom{n}{k} = \binom{n - 2}{k - 2} + 2 \binom{n - 2}{k - 1} + \binom{n - 2}{k} $$
với $2 \le k \le n - 2$. Kiểm tra đẳng thức với $n = 6$ và $k = 3$.
:::

::: exercise exr:pas-fifty {level=2}
Dùng đẳng thức gậy khúc côn cầu để tính $1 + 2 + 3 + \dots + 50$ và $\binom{3}{3} + \binom{4}{3} + \dots + \binom{10}{3}$.
:::

::: exercise exr:pas-space {level=2}
Trong không gian, một đường đi đi từ $(0, 0, 0)$ đến $(2, 2, 2)$. Mỗi bước cộng 1 vào một trong ba tọa độ. Có bao nhiêu đường đi?
:::

::: exercise exr:pas-oranges {level=3}
Một cửa hàng xếp cam thành một kim tự tháp có đáy là một tam giác, như ở @ex:pas-pyramid. Kim tự tháp có 10 lớp. Nó có bao nhiêu quả cam?
:::

::: exercise exr:pas-increase {level=3}
Chứng minh rằng
$$ \frac{\binom{n}{k}}{\binom{n}{k - 1}} = \frac{n - k + 1}{k} $$
với $1 \le k \le n$. Suy ra rằng các số của hàng $n$ tăng dần đến giữa hàng rồi giảm dần.
:::

::: exercise exr:pas-squares {level=3}
(a) Kiểm tra rằng $m^2 = 2 \binom{m}{2} + \binom{m}{1}$ với mỗi số tự nhiên $m \ge 2$.

(b) Dùng đẳng thức gậy khúc côn cầu để chứng minh rằng
$$ 1^2 + 2^2 + \dots + n^2 = 2 \binom{n + 1}{3} + \binom{n + 1}{2} = \frac{n (n + 1) (2n + 1)}{6}. $$

(c) Tính $1^2 + 2^2 + \dots + 10^2$.
:::

::: exercise exr:pas-fibonacci {level=3}
Với $n \ge 0$, gọi $f(n)$ là tổng của các số $\binom{n - j}{j}$ với $j = 0, 1, 2, \dots$ chừng nào $j \le n - j$. Chẳng hạn $f(4) = \binom{4}{0} + \binom{3}{1} + \binom{2}{2} = 5$. Các số này nằm trên một đường thoải trong tam giác.

(a) Tính $f(0), f(1), \dots, f(6)$.

(b) Dùng quy tắc Pascal để chứng minh rằng $f(n) = f(n - 1) + f(n - 2)$ với $n \ge 2$. Vậy các số $f(n)$ là các [[fibonacci-sequence|số Fibonacci]].
:::

::: exercise exr:pas-squares-sum {level=4}
Chứng minh rằng
$$ \binom{n}{0}^2 + \binom{n}{1}^2 + \dots + \binom{n}{n}^2 = \binom{2n}{n}. $$
Hãy đếm các đường đi trên lưới từ $(0, 0)$ đến $(n, n)$, và phân loại chúng theo điểm mà chúng cắt đường thẳng $x + y = n$.
:::

## Cùng trao đổi

1. Để tìm $\binom{20}{10}$, bạn có thể cộng các hàng đến hàng 20, hoặc dùng công thức của @thm:cmb-formula. Cách nào nhanh hơn khi tính bằng tay? Cách nào dễ hơn cho một chương trình máy tính?
2. Quy tắc Pascal có một chứng minh bằng phép đếm và một chứng minh bằng đại số. Chứng minh nào cho bạn biết nhiều hơn? Chứng minh nào dễ kiểm tra hơn?
3. Dự án. Viết các hàng 0 đến 15 của tam giác trên giấy kẻ ô, hoặc dùng một bảng tính. Tô màu mỗi số lẻ. Mô tả quy luật mà bạn thấy, và dự đoán quy luật của các hàng 16 đến 31.
