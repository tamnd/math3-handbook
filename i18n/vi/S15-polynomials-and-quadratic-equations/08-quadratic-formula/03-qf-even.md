---
title: "Hệ số ở giữa chẵn"
source: content/S15-polynomials-and-quadratic-equations/08-quadratic-formula/03-qf-even.md
source_hash: "ef3d8b85"
translator: agent
reviewed_by: ""
---

Trong phương trình $x^2 - 6x + 4 = 0$, hệ số của $x$ là số chẵn. Công thức cho
$$ x = \frac{6 \pm \sqrt{36 - 16}}{2} = \frac{6 \pm \sqrt{20}}{2} = \frac{6 \pm 2\sqrt{5}}{2} = 3 \pm \sqrt{5}. $$
Thừa số 2 xuất hiện dưới dấu căn, được đưa ra ngoài thành $2\sqrt{5}$, rồi được giản ước với số 2 ở mẫu. Khi $b$ chẵn, điều này luôn xảy ra. Một công thức ngắn hơn làm phép giản ước trước khi ta bắt đầu.

## Công thức nghiệm thu gọn

Đặt $b = 2b'$, để $b' = \frac{b}{2}$ là một nửa hệ số ở giữa. Khi đó
$$ D = b^2 - 4ac = 4b'^2 - 4ac = 4\left(b'^2 - ac\right). $$

::: definition def:qf-reduced (Biệt thức thu gọn)
Với phương trình $ax^2 + 2b'x + c = 0$, số
$$ D' = b'^2 - ac $$
là **biệt thức thu gọn**. Nó bằng một phần tư biệt thức: $D = 4D'$.
:::

::: proposition prop:qf-reduced (Công thức nghiệm thu gọn)
Cho $a \ne 0$, và xét $ax^2 + 2b'x + c = 0$ với $D' = b'^2 - ac$.

1. Nếu $D' > 0$, phương trình có hai nghiệm
$$ x = \frac{-b' \pm \sqrt{D'}}{a}. $$
2. Nếu $D' = 0$, nó có nghiệm kép $x = -\frac{b'}{a}$.
3. Nếu $D' < 0$, nó không có nghiệm.
:::

::: proof
Vì $D = 4D'$, các số $D$ và $D'$ cùng dấu. Vậy @thm:qf-discriminant cho ba trường hợp. Nếu $D' > 0$, thì $\sqrt{D} = \sqrt{4D'} = 2\sqrt{D'}$, và công thức nghiệm cho
$$ x = \frac{-2b' \pm 2\sqrt{D'}}{2a} = \frac{2\left(-b' \pm \sqrt{D'}\right)}{2a} = \frac{-b' \pm \sqrt{D'}}{a}. $$
Nếu $D' = 0$, nghiệm kép là $-\frac{b}{2a} = -\frac{2b'}{2a} = -\frac{b'}{a}$.
:::

Công thức thu gọn không có số 2 và không có số 4. Các số nhỏ hơn, và có ít thứ phải giản ước hơn. Trong sách giáo khoa ở Việt Nam, biệt thức thu gọn $\Delta'$ được dạy cùng với $\Delta$, và học sinh dùng nó mỗi khi $b$ chẵn.

::: example ex:qf-reduced
Giải $x^2 - 6x + 4 = 0$ bằng công thức thu gọn.

Ở đây $a = 1$, $b' = -3$, $c = 4$. Vậy $D' = 9 - 4 = 5 > 0$, và
$$ x = \frac{3 \pm \sqrt{5}}{1} = 3 \pm \sqrt{5}. $$
Kết quả này khớp với phép tính dài ở trên.
:::

::: example ex:qf-reduced-fraction
Giải $5x^2 + 8x - 4 = 0$.

Ở đây $a = 5$, $b' = 4$, $c = -4$. Vậy $D' = 16 + 20 = 36$, và $\sqrt{D'} = 6$:
$$ x = \frac{-4 \pm 6}{5}, \quad\text{nên}\quad x = \frac{2}{5} \quad\text{hoặc}\quad x = -2. $$
Thử lại $x = -2$: $5 \cdot 4 - 16 - 4 = 0$. Thử lại $x = \frac{2}{5}$: $5 \cdot \frac{4}{25} + \frac{16}{5} - 4 = \frac{4}{5} + \frac{16}{5} - \frac{20}{5} = 0$.
:::

::: example ex:qf-reduced-surd
Giải $3x^2 - 2\sqrt{3}\,x + 1 = 0$.

Hệ số ở giữa là $-2\sqrt{3}$, nên $b' = -\sqrt{3}$. Khi đó $D' = 3 - 3 = 0$. Phương trình có nghiệm kép
$$ x = \frac{\sqrt{3}}{3}. $$
Thật vậy, $3x^2 - 2\sqrt{3}\,x + 1 = \left(\sqrt{3}\,x - 1\right)^2$.
:::

Ví dụ cuối cho thấy “chẵn” có nghĩa là “gấp đôi một số đơn giản”. Hệ số $-2\sqrt{3}$ không phải là số nguyên, nhưng nó gấp đôi $-\sqrt{3}$, và công thức thu gọn giúp ta bớt công việc.

::: pitfall pit:qf-reduced-denominator
Công thức thu gọn có $a$ ở mẫu số, không phải $2a$. Giá trị $\frac{-b' \pm \sqrt{D'}}{2a}$ trộn lẫn hai công thức và cho một nửa các nghiệm đúng. Với $x^2 - 6x + 4 = 0$, nó sẽ cho $\frac{3 \pm \sqrt{5}}{2}$, và các số này không phải là nghiệm.
:::

::: pitfall pit:qf-reduced-sign
Số $b'$ là một nửa của $b$, giữ nguyên dấu. Trong $x^2 - 10x + 21 = 0$, $b' = -5$, nên $-b' = 5$ và $D' = 25 - 21 = 4$. Các nghiệm là $5 \pm 2$, tức là 7 và 3.
:::

## Phương trình có hệ số cao nhất bằng 1 và hệ số ở giữa chẵn

Khi $a = 1$, công thức còn ngắn hơn. Các nghiệm của $x^2 + 2b'x + c = 0$ là
$$ x = -b' \pm \sqrt{b'^2 - c}. $$
Nói bằng lời: lấy số đối của một nửa hệ số ở giữa, rồi cộng hoặc trừ căn bậc hai của bình phương của nửa đó trừ đi hạng tử tự do. Nhiều người giải nhẩm các phương trình có hệ số cao nhất bằng 1 theo dạng này. Với $x^2 + 4x - 1 = 0$: $x = -2 \pm \sqrt{4 + 1} = -2 \pm \sqrt{5}$.

::: check chk:qf-even
1. Giải bằng công thức thu gọn: (a) $x^2 + 8x + 11 = 0$ (b) $3x^2 - 4x - 4 = 0$ (c) $4x^2 - 12x + 9 = 0$.
2. Với $ax^2 + 2b'x + c = 0$, có bao nhiêu nghiệm khi $D' = -1$?
3. Một học sinh giải $x^2 - 8x + 13 = 0$ và viết $x = \frac{4 \pm \sqrt{3}}{2}$. Hãy tìm lỗi và cho biết các nghiệm đúng.
:::
