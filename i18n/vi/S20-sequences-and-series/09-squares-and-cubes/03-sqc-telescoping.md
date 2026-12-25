---
title: "Công thức từ một tổng thu gọn"
source: content/S20-sequences-and-series/09-squares-and-cubes/03-sqc-telescoping.md
source_hash: "3676751b"
translator: agent
reviewed_by: ""
---

Các chứng minh của @sec:sqc-squares-proof xuất phát từ công thức. Ở đây, ta tìm công thức mà không cần đoán gì cả. Công cụ là tổng thu gọn của Chương 6, và ý tưởng là ý tưởng của @ex:sig-again-gauss, với lũy thừa cao hơn một bậc.

## Các lập phương tự thu gọn

Theo [[cube-of-sum|lập phương của một tổng]], với mọi số tự nhiên $k$,
$$ (k + 1)^3 - k^3 = 3k^2 + 3k + 1. $$
@fig:sqc-cube-shell cho thấy điều này với $k = 3$. Lấy một khối lập phương cạnh $k + 1$ làm từ các khối lập phương nhỏ. Bên trong nó là một khối lập phương cạnh $k$. Phần còn lại là ba tấm $k$ nhân $k$ nhân 1, ba thanh $k$ nhân 1 nhân 1 ở chỗ hai tấm gặp nhau, và một khối lập phương nhỏ ở góc, nơi cả ba tấm gặp nhau.

::: figure fig:sqc-cube-shell {fig=s20-sqc-cube-shell width=0.85}
Khối lập phương cạnh 4 được tách thành các phần: một khối lập phương cạnh 3, ba tấm gồm $3 \cdot 3$ khối lập phương nhỏ, ba thanh gồm 3 khối lập phương nhỏ và một khối lập phương nhỏ. Vậy $4^3 = 3^3 + 3 \cdot 3^2 + 3 \cdot 3 + 1$, tức là $64 = 27 + 27 + 9 + 1$.
:::

Bây giờ cộng các đẳng thức với $k = 1, 2, \dots, n$. Vế trái là một tổng thu gọn, và theo @thm:sig-telescope với $b_k = k^3$,
$$ \sum_{k=1}^{n} \left((k + 1)^3 - k^3\right) = (n + 1)^3 - 1. $$
Vế phải được tách ra theo các quy tắc tính tổng @prop:sig-add, @prop:sig-factor và @prop:sig-constant:
$$ \sum_{k=1}^{n} \left(3k^2 + 3k + 1\right) = 3\sum_{k=1}^{n} k^2 + 3\sum_{k=1}^{n} k + n = 3P_n + 3T_n + n. $$
Hai vế bằng nhau, nên $3P_n = (n + 1)^3 - 1 - n - 3T_n$. Chỉ có $P_n$ là chưa biết, và ta giải để tìm nó.

::: proposition prop:sqc-derive (Tổng các bình phương, được suy ra)
Với mọi số tự nhiên $n \ge 1$, $3P_n = (n + 1)^3 - (n + 1) - 3T_n$, và do đó $P_n = \frac{n(n + 1)(2n + 1)}{6}$.
:::

::: proof
Đẳng thức thứ nhất là phép tính ở trên, với $1 + n = n + 1$. Mỗi phần của vế phải của nó có thừa số $n + 1$:
$$ \begin{aligned} (n + 1)^3 - (n + 1) - \frac{3n(n + 1)}{2} &= (n + 1)\left((n + 1)^2 - 1 - \frac{3n}{2}\right) \\ &= (n + 1)\,\frac{2n^2 + 4n - 3n}{2} = \frac{(n + 1)\,n\,(2n + 1)}{2}. \end{aligned} $$
Chia cho 3.
:::

::: example ex:sqc-fold-check (Kiểm tra phép thu gọn bằng các số)
Với $n = 4$: vế trái là $5^3 - 1 = 124$. Vế phải là $3 \cdot 30 + 3 \cdot 10 + 4 = 90 + 30 + 4 = 124$.
:::

## Cùng một phương pháp cho mọi lũy thừa

Phương pháp này không cần một dự đoán, nên nó cũng dùng được cho các lũy thừa cao hơn. Viết $(k + 1)^{m+1} - k^{m+1}$ thành một tổng các lũy thừa của $k$, cộng với $k = 1$ đến $n$, và thu gọn vế trái. Vế phải có $(m + 1)\sum k^m$ và các tổng của những lũy thừa thấp hơn, mà ta đã biết. Vậy ta tìm được các tổng lũy thừa lần lượt từng cái một.

Với $(k + 1)^4 - k^4 = 4k^3 + 6k^2 + 4k + 1$, phương pháp cho tổng các lập phương. Ta tìm cùng tổng này trong @sec:sqc-cubes theo một cách khác, và @exr:sqc-cubes-fold yêu cầu bạn tìm nó bằng phương pháp này. Với $(k + 1)^5 - k^5$, nó cho
$$ \sum_{k=1}^{n} k^4 = \frac{n(n + 1)(2n + 1)(3n^2 + 3n - 1)}{30}, $$
và @exr:sqc-fourth yêu cầu các bước tính. Các công thức dài hơn với mỗi lũy thừa, nhưng phương pháp vẫn giữ nguyên.

## Tổng lớn đến mức nào?

Công thức cho $P_n = \frac{n^3}{3} + \frac{n^2}{2} + \frac{n}{6}$. Với $n$ lớn, phần thứ nhất lớn hơn rất nhiều so với hai phần còn lại. Một hình chóp có đáy là hình vuông cạnh $n$ và chiều cao $n$ có thể tích $\frac13 n^2 \cdot n = \frac{n^3}{3}$, theo [[volume-of-pyramid|thể tích hình chóp]] ở S12. Vậy một đống $n$ tầng quả bóng chứa xấp xỉ số quả bóng bằng số khối lập phương đơn vị mà hình chóp đặc chứa được.

::: proposition prop:sqc-bounds (Tổng nằm giữa hai hình chóp)
Với mọi số tự nhiên $n \ge 1$,
$$ \frac{n^3}{3} < P_n < \frac{(n + 1)^3}{3}. $$
:::

::: proof
Theo @thm:sqc-squares, $P_n - \frac{n^3}{3} = \frac{n^2}{2} + \frac{n}{6} > 0$. Ngoài ra, $\frac{(n + 1)^3}{3} = \frac{n^3}{3} + n^2 + n + \frac13$, nên
$$ \frac{(n + 1)^3}{3} - P_n = \frac{n^2}{2} + \frac{5n}{6} + \frac13 > 0. $$
:::

@fig:sqc-volume cho thấy hai cận với $n = 6$. Các cột có chiều cao $1, 4, \dots, 36$ và chiều rộng 1 có tổng diện tích $P_6 = 91$. Trong (a), chúng đứng trên các đoạn từ 0 đến 6, và mỗi cột vươn lên trên đường cong $y = x^2$. Trong (b), cũng các cột đó đứng dịch sang phải một vị trí, từ 1 đến 7, và mỗi cột nằm dưới đường cong. Trong N1 Giải tích, bạn sẽ học rằng diện tích dưới đường cong từ 0 đến $a$ là $\frac{a^3}{3}$, nên hình vẽ cho $72 < 91 < 114\frac13$.

::: figure fig:sqc-volume {fig=s20-sqc-volume width=0.95}
Các cột có chiều cao $1, 4, 9, 16, 25, 36$ và đường cong $y = x^2$. Trong (a), các cột đứng trên các đoạn từ 0 đến 6 và vươn lên trên đường cong. Trong (b), chúng đứng trên các đoạn từ 1 đến 7 và nằm dưới đường cong.
:::

Archimedes đã dùng công thức tổng các bình phương, được viết bằng các đoạn thẳng, để tìm diện tích của các đường xoắn ốc và thể tích của các vật thể [@heath1897, pages 107 to 109 and 162]. Các cận của ông cùng loại với @prop:sqc-bounds.

::: check chk:sqc-telescoping
1. Kiểm tra $(k + 1)^3 - k^3 = 3k^2 + 3k + 1$ với $k = 5$.
2. Tính $\sum_{k=1}^{10} \left((k + 1)^3 - k^3\right)$ theo hai cách.
3. Kiểm tra @prop:sqc-bounds với $n = 10$.
4. Số nào lớn hơn, $1^2 + 2^2 + \dots + 100^2$ hay $350\,000$? Hãy trả lời bằng @prop:sqc-bounds, không dùng công thức.
:::
