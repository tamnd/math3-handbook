---
title: "Công thức nghiệm"
source: content/S15-polynomials-and-quadratic-equations/08-quadratic-formula/01-qf-formula.md
source_hash: "93027dce"
translator: agent
reviewed_by: ""
---

Ta bắt đầu từ cuối Chương 7. Cho $a \ne 0$. Theo @prop:cs-equivalent, phương trình $ax^2 + bx + c = 0$ có cùng các nghiệm với
$$ \left(x + \frac{b}{2a}\right)^2 = \frac{b^2 - 4ac}{4a^2}. $$
Vế trái là một bình phương, và vế phải là một số. Vậy ta dùng được @prop:cs-shifted-square. Việc duy nhất còn lại là viết căn bậc hai của vế phải dưới một dạng tốt.

## Thiết lập công thức

Đặt $D = b^2 - 4ac$. Giả sử $D \ge 0$. Căn bậc hai của vế phải là
$$ \sqrt{\frac{D}{4a^2}} = \frac{\sqrt{D}}{\sqrt{4a^2}} = \frac{\sqrt{D}}{2|a|}, $$
theo quy tắc khai căn một thương (@prop:surd-quotient) và quy tắc $\sqrt{t^2} = |t|$ với $t = 2a$ (@prop:surd-sqrt-square). Vậy các nghiệm thỏa mãn
$$ x + \frac{b}{2a} = \pm\frac{\sqrt{D}}{2|a|}. $$
Giá trị tuyệt đối không gây hại gì. Nếu $a > 0$, thì $2|a| = 2a$. Nếu $a < 0$, thì $2|a| = -2a$, và dấu trừ chỉ đổi chỗ hai số của cặp $\pm$. Trong cả hai trường hợp, cặp số $\pm\frac{\sqrt{D}}{2|a|}$ chính là cặp $\pm\frac{\sqrt{D}}{2a}$. Vậy
$$ x = -\frac{b}{2a} \pm \frac{\sqrt{D}}{2a} = \frac{-b \pm \sqrt{D}}{2a}. $$

::: definition def:qf-formula (Công thức nghiệm)
**Công thức nghiệm** của phương trình $ax^2 + bx + c = 0$ với $a \ne 0$ là
$$ x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}. $$ {#eq:qf-formula}
Ký hiệu $\pm$ cho hai số, một số với $+$ và một số với $-$.
:::

Ta tập hợp các bước thành một định lý. Mỗi bước là một phép biến đổi tương đương, nên công thức cho mọi nghiệm và chỉ cho các nghiệm.

::: theorem thm:qf-formula (Công thức nghiệm)
Cho $a$, $b$ và $c$ là các số với $a \ne 0$, và cho $b^2 - 4ac \ge 0$. Khi đó các nghiệm của $ax^2 + bx + c = 0$ là
$$ x_1 = \frac{-b + \sqrt{b^2 - 4ac}}{2a} \quad\text{và}\quad x_2 = \frac{-b - \sqrt{b^2 - 4ac}}{2a}, $$
và phương trình không có nghiệm nào khác.
:::

::: proof
Đặt $D = b^2 - 4ac$, khi đó $D \ge 0$.

| Bước | Lý do |
|---|---|
| $ax^2 + bx + c = 0$ | phương trình đã cho |
| $\iff \left(x + \frac{b}{2a}\right)^2 = \frac{D}{4a^2}$ | @prop:cs-equivalent |
| $\iff x + \frac{b}{2a} = \sqrt{\frac{D}{4a^2}}$ hoặc $x + \frac{b}{2a} = -\sqrt{\frac{D}{4a^2}}$ | @prop:cs-shifted-square, vì $\frac{D}{4a^2} \ge 0$ |
| $\iff x + \frac{b}{2a} = \frac{\sqrt{D}}{2a}$ hoặc $x + \frac{b}{2a} = -\frac{\sqrt{D}}{2a}$ | $\sqrt{\frac{D}{4a^2}} = \frac{\sqrt{D}}{2\lvert a\rvert}$, và $\pm\frac{1}{2\lvert a\rvert}$ là cặp $\pm\frac{1}{2a}$ |
| $\iff x = \frac{-b + \sqrt{D}}{2a}$ hoặc $x = \frac{-b - \sqrt{D}}{2a}$ | trừ $\frac{b}{2a}$ |

Ký hiệu $\iff$ có nghĩa là hai dòng có cùng các nghiệm. Vậy các nghiệm của dòng đầu tiên đúng là hai số của dòng cuối cùng.
:::

Khi $D = 0$, hai số $x_1$ và $x_2$ là cùng một số $-\frac{b}{2a}$, và phương trình chỉ có một nghiệm. Mục 2 xét trường hợp này và trường hợp $D < 0$. @fig:qf-steps tập hợp các bước của phép thiết lập.

::: figure fig:qf-steps {fig=s15-qf-steps width=1}
Thiết lập công thức nghiệm qua năm bước. Mỗi mũi tên là một bước giữ nguyên các nghiệm: chia cho $a$, chuyển hạng tử tự do, cộng bình phương của một nửa hệ số của $x$, viết bình phương, và lấy căn bậc hai.
:::

## Dùng công thức

Để dùng công thức, trước hết hãy viết phương trình ở dạng chuẩn $ax^2 + bx + c = 0$. Sau đó đọc ra $a$, $b$ và $c$ cùng với dấu của chúng, tính $b^2 - 4ac$, và thay các số vào @eq:qf-formula.

::: example ex:qf-opening
Giải $2x^2 + 3x - 1 = 0$.

Ở đây $a = 2$, $b = 3$, $c = -1$. Vậy $b^2 - 4ac = 9 - 4 \cdot 2 \cdot (-1) = 9 + 8 = 17$, và
$$ x = \frac{-3 \pm \sqrt{17}}{4}. $$
Kết quả này khớp với lời giải ở phần mở đầu.
:::

::: example ex:qf-whole
Giải $x^2 - 5x + 6 = 0$.

Ở đây $a = 1$, $b = -5$, $c = 6$. Vậy $b^2 - 4ac = 25 - 24 = 1$, và
$$ x = \frac{5 \pm 1}{2}, $$
nên $x = 3$ hoặc $x = 2$. Phân tích thành nhân tử cho cùng các nghiệm nhanh hơn: $x^2 - 5x + 6 = (x - 2)(x - 3)$.
:::

::: example ex:qf-simplify
Giải $3x^2 - 2x - 2 = 0$.

Ở đây $b^2 - 4ac = 4 + 24 = 28$, và $\sqrt{28} = 2\sqrt{7}$. Vậy
$$ x = \frac{2 \pm 2\sqrt{7}}{6} = \frac{1 \pm \sqrt{7}}{3}. $$
Ta đã chia cả tử số và mẫu số cho 2. Tử số có hai hạng tử, và cả hai đều được chia.
:::

::: example ex:qf-negative-a
Giải $-x^2 + 4x - 1 = 0$.

Ở đây $a = -1$, $b = 4$, $c = -1$. Vậy $b^2 - 4ac = 16 - 4 = 12$, và $\sqrt{12} = 2\sqrt{3}$. Khi đó
$$ x = \frac{-4 \pm 2\sqrt{3}}{-2} = 2 \mp \sqrt{3}. $$
Các nghiệm là $2 - \sqrt{3}$ và $2 + \sqrt{3}$. Ta cũng có thể nhân phương trình với $-1$ trước: $x^2 - 4x + 1 = 0$ có cùng các nghiệm và có hệ số cao nhất dương.
:::

Ký hiệu $\mp$ trong ví dụ cuối có nghĩa là “trừ hoặc cộng”. Cặp số đó vẫn là cặp số với $\pm$, theo thứ tự ngược lại.

::: pitfall pit:qf-bar
Gạch phân số của công thức nằm dưới toàn bộ tử số $-b \pm \sqrt{D}$. Dạng $x = -b \pm \frac{\sqrt{D}}{2a}$ là sai. Với $x^2 - 5x + 6 = 0$, nó cho $5 \pm \frac{1}{2}$, và $5.5$ không phải là một nghiệm. Trên máy tính cầm tay, hãy đặt tử số trong ngoặc.
:::

::: pitfall pit:qf-signs
Hãy đọc dấu cùng với các hệ số. Trong $x^2 - 5x + 6 = 0$, hệ số $b$ là $-5$, nên $-b = 5$ và $b^2 = 25$. Trong $2x^2 + 3x - 1 = 0$, hệ số $c$ là $-1$, nên $-4ac = +8$. Hầu hết các lỗi khi dùng công thức là lỗi về dấu.
:::

## Thử lại bằng số thập phân

Các nghiệm chứa căn thức của một phương trình khó thử lại một cách chính xác. Thử lại bằng số thập phân thì nhanh. Với $x = \frac{1 + \sqrt{7}}{3} \approx 1.2153$ trong @ex:qf-simplify:
$$ 3 \cdot 1.2153^2 - 2 \cdot 1.2153 - 2 \approx 4.4309 - 2.4306 - 2 = 0.0003. $$
Kết quả gần 0, đúng như phải thế. Nó không đúng bằng 0, vì $1.2153$ là một giá trị đã làm tròn.

::: check chk:qf-formula
1. Giải bằng công thức: (a) $x^2 + 4x - 21 = 0$ (b) $2x^2 - 5x + 1 = 0$ (c) $-3x^2 + x + 1 = 0$.
2. Viết $5x = 2 - 3x^2$ ở dạng chuẩn, và giải nó.
3. Một học sinh giải $x^2 + 3x - 4 = 0$ và viết $x = -3 \pm \frac{5}{2}$. Hãy tìm lỗi, và cho biết các nghiệm.
4. Vì sao công thức cần $a \ne 0$? Điều gì xảy ra với nó khi $a = 0$?
:::
