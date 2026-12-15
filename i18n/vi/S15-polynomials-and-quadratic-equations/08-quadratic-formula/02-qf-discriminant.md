---
title: "Biệt thức"
source: content/S15-polynomials-and-quadratic-equations/08-quadratic-formula/02-qf-discriminant.md
source_hash: "33d5f6f3"
translator: agent
reviewed_by: ""
---

Số $b^2 - 4ac$ nằm dưới dấu căn bậc hai trong công thức. Nếu nó âm, căn bậc hai không tồn tại, và công thức không cho số nào. Nếu nó bằng 0, kí hiệu $\pm$ cộng và trừ 0. Vậy chỉ một số này quyết định có bao nhiêu nghiệm.

::: definition def:qf-discriminant (Biệt thức)
**Biệt thức** của đa thức bậc hai $ax^2 + bx + c$, và của phương trình $ax^2 + bx + c = 0$, là số
$$ D = b^2 - 4ac. $$
:::

Từ tiếng Anh “discriminant” bắt nguồn từ một từ Latin có nghĩa là “phân biệt”: biệt thức phân biệt ba trường hợp. Một số sách viết $\Delta$ (chữ delta hoa của Hy Lạp) ở chỗ của $D$.

## Hai nghiệm, một nghiệm hay không có nghiệm

::: theorem thm:qf-discriminant (Số nghiệm)
Cho $a \ne 0$, và cho $D = b^2 - 4ac$ là biệt thức của $ax^2 + bx + c = 0$.

1. Nếu $D > 0$, phương trình có đúng hai nghiệm phân biệt, $\frac{-b + \sqrt{D}}{2a}$ và $\frac{-b - \sqrt{D}}{2a}$.
2. Nếu $D = 0$, phương trình có đúng một nghiệm, $-\frac{b}{2a}$.
3. Nếu $D < 0$, phương trình không có nghiệm.
:::

::: proof
Theo @prop:cs-equivalent, phương trình có cùng các nghiệm với $\left(x + \frac{b}{2a}\right)^2 = \frac{D}{4a^2}$. Mẫu số $4a^2$ dương, vì $a \ne 0$. Vậy $\frac{D}{4a^2}$ cùng dấu với $D$. Bây giờ @prop:cs-shifted-square với $h = \frac{b}{2a}$ và $k = \frac{D}{4a^2}$ cho ba trường hợp.

Nếu $D > 0$, thì $k > 0$, và có đúng hai nghiệm. @thm:qf-formula cho ta hai nghiệm đó. Chúng khác nhau, vì hiệu của chúng là $\frac{2\sqrt{D}}{2a} = \frac{\sqrt{D}}{a} \ne 0$.

Nếu $D = 0$, thì $k = 0$, và nghiệm duy nhất là $x = -h = -\frac{b}{2a}$.

Nếu $D < 0$, thì $k < 0$, và không có nghiệm.
:::

::: example ex:qf-count
Mỗi phương trình sau có bao nhiêu nghiệm? Không giải phương trình.

(a) $2x^2 - 7x + 3 = 0$: $D = 49 - 24 = 25 > 0$. Hai nghiệm.

(b) $x^2 - 6x + 9 = 0$: $D = 36 - 36 = 0$. Một nghiệm, $x = 3$.

(c) $x^2 + x + 1 = 0$: $D = 1 - 4 = -3 < 0$. Không có nghiệm.

(d) $3x^2 + 5x - 7 = 0$: $D = 25 + 84 = 109 > 0$. Hai nghiệm.
:::

Trong (d), ta không tính $\sqrt{109}$. Chỉ cần nhìn các dấu: khi $a$ và $c$ trái dấu, $-4ac$ dương, nên $D = b^2 - 4ac > 0$. Mọi phương trình có $a$ và $c$ trái dấu đều có hai nghiệm. @fig:qf-three-cases cho thấy ba trường hợp bằng đồ thị.

::: figure fig:qf-three-cases {fig=s15-qf-three-cases width=1}
Ba đồ thị với $a = 1$ và $b = -4$. (a) $y = x^2 - 4x + 3$, với $D = 4 > 0$, cắt trục $x$ hai lần, tại 1 và 3. (b) $y = x^2 - 4x + 4$, với $D = 0$, chạm trục $x$ một lần, tại 2. (c) $y = x^2 - 4x + 5$, với $D = -4 < 0$, nằm ở phía trên trục $x$.
:::

Các nghiệm của $ax^2 + bx + c = 0$ là các số tại đó đồ thị của $y = ax^2 + bx + c$ gặp trục $x$. Chương 9 giải thích vì sao đồ thị có hình dạng này. Ở đây, chỉ cần biết rằng một hình cái chén có thể cắt một đường thẳng hai lần, chạm nó một lần, hoặc không gặp nó.

::: pitfall pit:qf-minus-square
Biệt thức có $b^2$, và $b^2$ không bao giờ âm. Với $b = -4$, $b^2 = (-4)^2 = 16$, không phải $-16$. Trên máy tính cầm tay, $-4^2$ thường có nghĩa là $-(4^2) = -16$, nên hãy gõ $(-4)^2$ có dấu ngoặc.
:::

::: pitfall pit:qf-negative-c
Khi $c$ âm, $-4ac$ đổi dấu. Với $x^2 + 2x - 3 = 0$: $D = 4 - 4 \cdot 1 \cdot (-3) = 4 + 12 = 16$. Giá trị sai $4 - 12 = -8$ sẽ cho rằng không có nghiệm, nhưng $x = 1$ là một nghiệm.
:::

## Nghiệm kép

Khi $D = 0$, dạng hoàn thành bình phương của Chương 7 có $k = -\frac{D}{4a} = 0$. Vậy
$$ ax^2 + bx + c = a\left(x + \frac{b}{2a}\right)^2 = a(x - r)^2, \quad\text{với}\quad r = -\frac{b}{2a}. $$
Đa thức bằng $a$ nhân một bình phương. Nhân tử $x - r$ xuất hiện hai lần.

::: definition def:qf-double-root (Nghiệm kép)
Nếu $ax^2 + bx + c = a(x - r)^2$ với $a \ne 0$, thì $r$ là một **nghiệm kép** của đa thức và của phương trình $ax^2 + bx + c = 0$.
:::

Vậy một phương trình bậc hai có nghiệm kép khi và chỉ khi biệt thức của nó bằng 0. Ví dụ, $4x^2 - 12x + 9 = (2x - 3)^2 = 4\left(x - \frac{3}{2}\right)^2$ có nghiệm kép $\frac{3}{2}$, và $D = 144 - 144 = 0$.

Vì sao gọi là “kép”? Hãy thay đổi hạng tử tự do một chút. Phương trình $x^2 - 6x + 9 = 0$ có nghiệm kép 3. Phương trình $x^2 - 6x + 8.99 = 0$ có hai nghiệm $3 \pm 0.1$, tức là 2.9 và 3.1. Khi hạng tử tự do tăng tới 9, hai nghiệm dịch lại gần nhau và gặp nhau tại 3. Theo một nghĩa nào đó, nghiệm kép là hai nghiệm ở cùng một chỗ. Chương 11 đếm một nghiệm kép hai lần, và Chương 12 dùng nghiệm kép để tìm tiếp tuyến (@def:sys-tangent).

## Tính đối xứng của hai nghiệm

Công thức viết hai nghiệm dưới dạng
$$ x = -\frac{b}{2a} \pm \frac{\sqrt{D}}{2a}. $$
Vậy các nghiệm nằm ở hai phía của số $-\frac{b}{2a}$, cách nó cùng một khoảng $\frac{\sqrt{D}}{2|a|}$ (@fig:qf-symmetric). Số $-\frac{b}{2a}$ là trung bình cộng của hai nghiệm. Khi $D$ giảm tới 0, khoảng cách giảm tới 0, và hai nghiệm gặp nhau tại nghiệm kép.

::: figure fig:qf-symmetric {fig=s15-qf-symmetric width=0.85}
Hai nghiệm trên trục số. Cả hai cách tâm $-\frac{b}{2a}$ cùng một khoảng $\frac{\sqrt{D}}{2|a|}$, mỗi nghiệm ở một phía. Trung bình cộng của chúng là $-\frac{b}{2a}$.
:::

Với $2x^2 + 3x - 1 = 0$, tâm là $-\frac{3}{4}$, và khoảng cách là $\frac{\sqrt{17}}{4} \approx 1.03$. Các nghiệm là $-0.75 + 1.03 = 0.28$ và $-0.75 - 1.03 = -1.78$.

## Phương trình chứa tham số

Thường có một hệ số là một chữ, gọi là *tham số*, và ta hỏi với những giá trị nào thì phương trình có một số nghiệm cho trước. Biệt thức trả lời câu hỏi đó mà không cần giải.

::: example ex:qf-parameter
Với những số $k$ nào thì $x^2 + kx + 9 = 0$ có nghiệm kép?

$D = k^2 - 36$. Để có nghiệm kép, ta cần $D = 0$, nên $k^2 = 36$ và $k = 6$ hoặc $k = -6$. Với $k = 6$, phương trình là $(x + 3)^2 = 0$, có nghiệm kép $-3$. Với $k = -6$, phương trình là $(x - 3)^2 = 0$, có nghiệm kép 3.

Phương trình có hai nghiệm khi $k^2 > 36$, tức là khi $k > 6$ hoặc $k < -6$. Nó không có nghiệm khi $-6 < k < 6$. @fig:qf-family cho thấy ba phương trình của họ này.
:::

::: figure fig:qf-family {fig=s15-qf-family width=0.8}
Các đồ thị của $y = x^2 + kx + 9$ với $k = -8$, $k = -6$ và $k = -4$. Với $k = -8$ ($D = 28$), đồ thị cắt trục $x$ hai lần. Với $k = -6$ ($D = 0$), nó chạm trục $x$ tại 3. Với $k = -4$ ($D = -20$), nó không gặp trục $x$.
:::

::: example ex:qf-parameter-a
Với những số $m$ nào thì $mx^2 - 4x + 1 = 0$ có hai nghiệm?

Nếu $m = 0$, phương trình là $-4x + 1 = 0$. Nó là phương trình bậc nhất, có một nghiệm $\frac{1}{4}$. Nếu $m \ne 0$, nó là phương trình bậc hai với $D = 16 - 4m$. Để có hai nghiệm, ta cần $D > 0$, nên $m < 4$. Đáp số: $m < 4$ và $m \ne 0$.
:::

Trường hợp $m = 0$ cần một dòng riêng, vì định lí chỉ dùng cho $a \ne 0$.

## Nghiệm thực trong mặt phẳng (b, c)

Xét các phương trình $x^2 + bx + c = 0$ với $a = 1$. Mỗi cặp $(b, c)$ là một điểm của một mặt phẳng. Biệt thức $b^2 - 4c$ không âm khi và chỉ khi $c \le \frac{b^2}{4}$. Vậy các phương trình có nghiệm là các điểm nằm trên hoặc ở phía dưới đường cong $c = \frac{b^2}{4}$ (@fig:qf-bc-plane). Trên đường cong, nghiệm là nghiệm kép. Ở phía trên đường cong, phương trình không có nghiệm.

::: figure fig:qf-bc-plane {fig=s15-qf-bc-plane width=0.75}
Mỗi phương trình $x^2 + bx + c = 0$ là một điểm $(b, c)$. Trên hoặc ở phía dưới đường cong $c = \frac{b^2}{4}$, phương trình có nghiệm; trên đường cong, nghiệm là nghiệm kép. Ở phía trên đường cong, phương trình không có nghiệm. Điểm $(-4, 3)$ nằm ở phía dưới đường cong, và $x^2 - 4x + 3 = 0$ có các nghiệm 1 và 3.
:::

::: check chk:qf-discriminant
1. Tính biệt thức, và cho biết số nghiệm: (a) $x^2 - 3x - 10 = 0$ (b) $4x^2 + 4x + 1 = 0$ (c) $2x^2 - x + 3 = 0$.
2. Với những $c$ nào thì $x^2 - 8x + c = 0$ có nghiệm kép? Nghiệm đó là gì?
3. Không tính toán, hãy giải thích vì sao $5x^2 + 17x - 2 = 0$ có hai nghiệm.
4. Với những $k$ nào thì $kx^2 + 2x + 1 = 0$ có đúng một nghiệm? (Đừng quên $k = 0$.)
:::
