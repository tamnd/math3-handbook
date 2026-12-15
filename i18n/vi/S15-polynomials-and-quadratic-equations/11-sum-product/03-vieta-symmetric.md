---
title: "Biểu thức của các nghiệm"
source: content/S15-polynomials-and-quadratic-equations/11-sum-product/03-vieta-symmetric.md
source_hash: "b0857ba2"
translator: agent
reviewed_by: ""
---

Các nghiệm của $x^2 - 5x + 3 = 0$ là $\frac{5 \pm \sqrt{13}}{2}$. Tổng các bình phương của chúng là bao nhiêu? Ta có thể bình phương cả hai nghiệm rồi cộng lại, với một số phép tính với căn thức. Hệ thức Vi-ét cho câu trả lời nhanh hơn, và không cần các nghiệm.

## Biểu thức đối xứng

::: definition def:vieta-symmetric (Biểu thức đối xứng)
Một biểu thức của hai chữ $r$ và $s$ là một **biểu thức đối xứng** nếu nó không thay đổi khi ta đổi chỗ $r$ và $s$.
:::

Tổng $r + s$ và tích $rs$ là đối xứng. Các biểu thức $r^2 + s^2$, $\frac1r + \frac1s$, $(r - s)^2$ và $r^2s + rs^2$ cũng vậy. Hiệu $r - s$ không đối xứng: phép đổi chỗ cho $s - r$, là một số khác khi $r \ne s$. Biểu thức $r + 2s$ cũng không đối xứng.

Tại sao các biểu thức đối xứng là những biểu thức phù hợp với hệ thức Vi-ét? Các hệ số của một phương trình không cho biết nghiệm nào là $r$ và nghiệm nào là $s$. Tổng $S$ và tích $P$ cho ta cặp nghiệm, nhưng không cho thứ tự của nó. Trong @fig:vieta-swap đường thẳng $x + y = 5$ và đường cong $xy = 3$ cắt nhau tại hai điểm, $(r, s)$ và $(s, r)$, điểm này là ảnh đối xứng của điểm kia qua đường thẳng $y = x$. Một số mà ta tính chỉ từ $S$ và $P$ phải như nhau với cả hai thứ tự.

::: figure fig:vieta-swap {fig=s15-vieta-swap width=0.8}
Các điểm $(x, y)$ có tổng $x + y = 5$ (một đường thẳng) và tích $xy = 3$ (một đường cong có hai nhánh). Hai điểm chung là $(r, s)$ và $(s, r)$, đối xứng với nhau qua đường nét đứt $y = x$.
:::

## Các công thức chính

Đặt $S = r + s$ và $P = rs$. Bình phương của một tổng (@thm:sp-square-sum) cho $S^2 = r^2 + 2rs + s^2$. Vậy
$$ r^2 + s^2 = S^2 - 2P. $$
@fig:vieta-square-sum cho thấy điều này bằng diện tích, với $r$ và $s$ dương.

::: figure fig:vieta-square-sum {fig=s15-vieta-square-sum width=0.6}
Hình vuông cạnh $r + s$ có diện tích $S^2$. Nó gồm các hình vuông $r^2$ và $s^2$ và hai hình chữ nhật có diện tích $rs$. Vậy $r^2 + s^2 = S^2 - 2P$.
:::

Các công thức khác được suy ra theo cùng cách.

::: proposition prop:vieta-symmetric (Các công thức theo tổng và tích)
Đặt $S = r + s$ và $P = rs$. Khi đó
$$ r^2 + s^2 = S^2 - 2P, \qquad (r - s)^2 = S^2 - 4P, \qquad r^3 + s^3 = S^3 - 3PS, $$
và, khi $r$ và $s$ khác 0,
$$ \frac1r + \frac1s = \frac{S}{P}, \qquad \frac{r}{s} + \frac{s}{r} = \frac{S^2 - 2P}{P}. $$
:::

::: proof
Công thức thứ nhất ở trên. Với công thức thứ hai, $(r - s)^2 = r^2 + s^2 - 2rs = (S^2 - 2P) - 2P = S^2 - 4P$. Với công thức thứ ba, lập phương của một tổng (@prop:sp-cube-sum) cho $S^3 = r^3 + 3r^2s + 3rs^2 + s^3 = r^3 + s^3 + 3rs(r + s)$, nên $r^3 + s^3 = S^3 - 3PS$. Với công thức thứ tư, $\frac1r + \frac1s = \frac{s + r}{rs} = \frac{S}{P}$. Với công thức cuối, $\frac{r}{s} + \frac{s}{r} = \frac{r^2 + s^2}{rs} = \frac{S^2 - 2P}{P}$.
:::

::: example ex:vieta-symmetric
Cho $r$ và $s$ là các nghiệm của $x^2 - 5x + 3 = 0$. Biệt thức là $25 - 12 = 13 > 0$, nên các nghiệm tồn tại, và $S = 5$, $P = 3$. Khi đó
$$ r^2 + s^2 = 25 - 6 = 19, \qquad \frac1r + \frac1s = \frac53, \qquad r^3 + s^3 = 125 - 45 = 80. $$
:::

Công thức thứ hai của @prop:vieta-symmetric cho khoảng cách giữa hai nghiệm.

::: proposition prop:vieta-distance (Khoảng cách giữa hai nghiệm)
Nếu $ax^2 + bx + c = 0$ có các nghiệm $r$ và $s$ và biệt thức $D \ge 0$, thì
$$ (r - s)^2 = \frac{D}{a^2} \quad \text{và} \quad |r - s| = \frac{\sqrt{D}}{|a|}. $$
:::

::: proof
Theo @thm:vieta-formulas và @prop:vieta-symmetric, $(r - s)^2 = \frac{b^2}{a^2} - \frac{4c}{a} = \frac{b^2 - 4ac}{a^2} = \frac{D}{a^2}$. Số $|r - s|$ không âm, và bình phương của nó là $\frac{D}{a^2}$. Vậy $|r - s| = \sqrt{\frac{D}{a^2}} = \frac{\sqrt{D}}{|a|}$.
:::

Với $x^2 - 5x + 3 = 0$ hai nghiệm cách nhau $\sqrt{13}$. Điều này phù hợp với công thức: các nghiệm $\frac{5 + \sqrt{13}}{2}$ và $\frac{5 - \sqrt{13}}{2}$ khác nhau $\sqrt{13}$.

::: pitfall pit:vieta-square-of-sum (Tổng các bình phương)
Tổng các bình phương không phải là bình phương của tổng. Với các nghiệm của $x^2 - 5x + 3 = 0$, $r^2 + s^2 = 19$, nhưng $(r + s)^2 = 25$. Đừng quên hạng tử $-2P$.
:::

## Phương trình mới từ phương trình cũ

Với các công thức này ta có thể viết một phương trình có các nghiệm được tạo từ các nghiệm của một phương trình khác, mà không cần chính các nghiệm đó.

::: example ex:vieta-new-equation
Cho $r$ và $s$ là các nghiệm của $x^2 - 5x + 3 = 0$. Tìm một phương trình có các nghiệm $r^2$ và $s^2$.

Các nghiệm mới có tổng $r^2 + s^2 = 19$ và tích $r^2s^2 = (rs)^2 = 9$. Theo @prop:vieta-converse, chúng là các nghiệm của $t^2 - 19t + 9 = 0$.
:::

## Lũy thừa của các nghiệm

Đặt $p_n = r^n + s^n$ với $n = 0, 1, 2, \ldots$. Vậy $p_0 = 2$, $p_1 = S$ và $p_2 = S^2 - 2P$. Kết quả sau tính mọi $p_n$ từng bước một.

::: proposition prop:vieta-power-sums (Tổng các lũy thừa)
Đặt $S = r + s$ và $P = rs$, và đặt $p_n = r^n + s^n$. Khi đó với mọi $n \ge 2$
$$ p_n = S\,p_{n-1} - P\,p_{n-2}. $$
:::

::: proof
Khai triển vế phải:
$$ (r + s)(r^{n-1} + s^{n-1}) - rs(r^{n-2} + s^{n-2}) = r^n + rs^{n-1} + sr^{n-1} + s^n - r^{n-1}s - rs^{n-1}. $$
Các hạng tử ở giữa triệt tiêu, và còn lại $r^n + s^n = p_n$.
:::

Với $x^2 - 5x + 3 = 0$, với $S = 5$ và $P = 3$:
$$ p_3 = 5 \cdot 19 - 3 \cdot 5 = 80, \qquad p_4 = 5 \cdot 80 - 3 \cdot 19 = 343. $$
Giá trị của $p_3$ phù hợp với @ex:vieta-symmetric. Mọi $p_n$ đều là số nguyên, mặc dù các nghiệm không phải là số nguyên. @exr:vieta-power-sums dùng điều này cho phương trình $x^2 - x - 1 = 0$.

Các ví dụ gợi ý một sự kiện tổng quát. Mọi đa thức đối xứng của $r$ và $s$ đều viết được dưới dạng một đa thức của $S$ và $P$. Ta không chứng minh điều này ở đây. Đó là một định lý của đại số cao cấp, và nó đúng với một số lượng chữ bất kỳ.

::: check chk:vieta-symmetric
1. Biểu thức nào là đối xứng? (a) $r^2s + rs^2$ (b) $r^2 - s^2$ (c) $(r + 1)(s + 1)$ (d) $\frac{r}{s}$.
2. Cho $r$ và $s$ là các nghiệm của $x^2 - 6x + 4 = 0$. Tìm $r^2 + s^2$, $\frac1r + \frac1s$ và $|r - s|$.
3. Viết $(r + 1)(s + 1)$ theo $S$ và $P$.
4. Cho $r$ và $s$ là các nghiệm của $x^2 - 3x + 1 = 0$. Tìm $r^4 + s^4$.
:::
