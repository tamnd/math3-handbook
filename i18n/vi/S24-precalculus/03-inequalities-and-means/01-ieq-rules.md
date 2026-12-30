---
title: "Các quy tắc về thứ tự"
source: content/S24-precalculus/03-inequalities-and-means/01-ieq-rules.md
source_hash: "87d58815"
translator: agent
reviewed_by: ""
---

Mọi quy tắc về bất đẳng thức đều suy ra từ một ý duy nhất. Số $a$ nhỏ hơn $b$ đúng khi hiệu $b - a$ dương. Ta dùng hai sự kiện về các số dương: tổng của hai số dương là số dương, và tích của hai số dương là số dương. Mọi điều khác trong mục này là một chứng minh từ hai sự kiện đó.

## Những phép biến đổi giữ hoặc đảo chiều thứ tự

::: proposition prop:ieq-rules (Các quy tắc về thứ tự)
Cho $a$, $b$, $c$ và $d$ là các số thực.

1. Nếu $a < b$ và $b < c$ thì $a < c$.
2. Nếu $a < b$ thì $a + c < b + c$.
3. Nếu $a < b$ và $c < d$ thì $a + c < b + d$.
4. Nếu $a < b$ và $c > 0$ thì $ac < bc$.
5. Nếu $a < b$ và $c < 0$ thì $ac > bc$.
6. Nếu $0 < a < b$ thì $\frac{1}{a} > \frac{1}{b} > 0$.
:::

::: proof
1. Các hiệu $b - a$ và $c - b$ đều dương, nên tổng của chúng $c - a$ dương.
2. $(b + c) - (a + c) = b - a > 0$.
3. $(b + d) - (a + c) = (b - a) + (d - c)$ là tổng của hai số dương.
4. $bc - ac = (b - a)c$ là tích của hai số dương.
5. $ac - bc = (b - a)(-c)$ là tích của hai số dương, vì $-c > 0$.
6. $\frac{1}{a} - \frac{1}{b} = \frac{b - a}{ab}$. Tử số dương, và mẫu số $ab$ dương theo quy tắc thứ tư. Một số dương chia cho một số dương là số dương, nên $\frac{1}{a} > \frac{1}{b}$. Còn $\frac{1}{b} > 0$ vì $b \cdot \frac{1}{b} = 1 > 0$ và $b > 0$.
:::

Các quy tắc trên vẫn đúng khi thay $<$ bằng $\le$, với cùng các chứng minh. Riêng trong quy tắc thứ sáu, $a$ vẫn phải dương: nếu $0 < a \le b$ thì $\frac{1}{a} \ge \frac{1}{b} > 0$. S11 đã dùng các quy tắc thứ hai, thứ tư và thứ năm để giải bất phương trình bậc nhất. Quy tắc thứ ba nói rằng các bất đẳng thức cùng chiều có thể cộng vế theo vế. Không có quy tắc nào cho phép trừ chúng, và @pit:ieq-subtract cho thấy lý do.

Quy tắc thứ tư có một hệ quả cho bình phương và căn bậc hai. Với các số không âm, phép bình phương và phép lấy căn bậc hai giữ nguyên thứ tự.

::: proposition prop:ieq-squares (Bình phương và căn bậc hai giữ thứ tự)
Cho $a \ge 0$ và $b \ge 0$. Khi đó $a < b$ đúng khi $a^2 < b^2$, và đúng khi $\sqrt{a} < \sqrt{b}$.
:::

::: proof
Ta có $b^2 - a^2 = (b - a)(b + a)$. Nếu $a < b$ thì $b + a > 0$, và tích là số dương. Nếu $a \ge b$ thì $b - a \le 0$ và $b + a \ge 0$, nên tích không dương. Điều này chứng minh phần đầu. Với phần thứ hai, áp dụng phần đầu cho các số $\sqrt{a}$ và $\sqrt{b}$, có bình phương là $a$ và $b$.
:::

Điều kiện $a, b \ge 0$ là cần thiết. Từ $-3 < 2$ ta không thể kết luận $9 < 4$.

::: example ex:ieq-compare (Số nào lớn hơn?)
Số nào lớn hơn, $\sqrt{2} + \sqrt{3}$ hay $\sqrt{10}$? Máy tính cho $3.146$ và $3.162$. Để chứng minh, để ý rằng cả hai số đều dương, nên theo @prop:ieq-squares ta có thể so sánh bình phương của chúng:
$$ \left(\sqrt{2} + \sqrt{3}\right)^2 = 5 + 2\sqrt{6}, \qquad \left(\sqrt{10}\right)^2 = 10. $$
Bây giờ so sánh $2\sqrt{6}$ với 5. Cả hai đều dương, và bình phương của chúng là 24 và 25. Vậy $2\sqrt{6} < 5$, rồi $5 + 2\sqrt{6} < 10$, và $\sqrt{2} + \sqrt{3} < \sqrt{10}$. Mỗi bước là một phép tương đương, nên chứng minh đi được theo cả hai chiều.
:::

## Ước lượng

Thường ta không biết chính xác một số, nhưng biết một khoảng chứa nó. Một độ dài đo được là 2.5 cm, làm tròn đến milimét, nằm giữa 2.45 và 2.55. Các quy tắc về thứ tự cho biết khi đó ta biết gì về tổng, hiệu, tích và thương.

::: example ex:ieq-chain (Ước lượng từ hai khoảng)
Cho $2 < x < 3$ và $1 < y < 2$.

1. Tổng: cộng hai bất đẳng thức cho $3 < x + y < 5$.
2. Hiệu: trước hết nhân $1 < y < 2$ với $-1$. Thứ tự đảo chiều, nên $-2 < -y < -1$. Bây giờ cộng lại: $0 < x - y < 2$.
3. Tích: mọi số đều dương, nên theo quy tắc thứ tư dùng hai lần, $x y < 3y < 3 \cdot 2 = 6$, và $xy > 2y > 2 \cdot 1 = 2$. Vậy $2 < xy < 6$.
4. Thương: theo quy tắc thứ sáu, $\frac{1}{2} < \frac{1}{y} < 1$. Nhân như ở bước 3 cho $1 < \frac{x}{y} < 3$.
:::

@fig:ieq-estimate minh họa bước thứ hai. Các cặp $(x, y)$ lấp đầy một hình chữ nhật trong mặt phẳng, và hiệu $x - y$ không đổi dọc theo mỗi đường thẳng có hệ số góc 1. Hình chữ nhật nằm giữa các đường thẳng $x - y = 0$ và $x - y = 2$, và chỉ chạm chúng tại hai góc.

::: figure fig:ieq-estimate {fig=s24-ieq-estimate width=0.6}
Hình chữ nhật $2 < x < 3$, $1 < y < 2$, và các đường thẳng $x - y = 0$, 1 và 2. Hình chữ nhật nằm giữa hai đường ngoài cùng, nên $0 < x - y < 2$. Cận 0 đến từ góc $(2, 2)$, và cận 2 từ góc $(3, 1)$.
:::

::: pitfall pit:ieq-subtract (Đừng trừ các bất đẳng thức)
Từ $2 < x < 3$ và $1 < y < 2$, trừ các đầu bên trái với nhau và các đầu bên phải với nhau cho $1 < x - y < 1$, điều này không thể xảy ra. Các cận đúng, $0 < x - y < 2$, đến từ $x$ nhỏ nhất với $y$ lớn nhất, và $x$ lớn nhất với $y$ nhỏ nhất. Hãy luôn biến một hiệu thành một tổng, $x + (-y)$, và đảo chiều bất đẳng thức cho $-y$ trước. Điều tương tự đúng với thương: biến $\frac{x}{y}$ thành $x \cdot \frac{1}{y}$, và đảo chiều bất đẳng thức cho $\frac{1}{y}$.
:::

## Nhân với một biểu thức

Để giải $\frac{1}{x} < 2$, ta dễ muốn nhân hai vế với $x$ và được $1 < 2x$, nên $x > \frac{1}{2}$. Nhưng quy tắc thứ tư cần một thừa số dương, mà $x$ có thể âm. Với $x = -1$ bất phương trình vẫn đúng, vì $-1 < 2$, thế nhưng $-1$ không thuộc đáp số $x > \frac{1}{2}$.

::: example ex:ieq-reciprocal (Một bất phương trình chứa phân thức)
Giải $\frac{1}{x} < 2$. Chuyển mọi thứ về một vế và gộp thành một phân thức:
$$ \frac{1}{x} - 2 = \frac{1 - 2x}{x} < 0. $$
Tử số bằng 0 tại $x = \frac{1}{2}$, và mẫu số bằng 0 tại $x = 0$. Một [[sign-chart|bảng xét dấu]] với hai số này cho các dấu. Với $x < 0$ tử số dương và mẫu số âm, nên phân thức âm. Với $0 < x < \frac{1}{2}$ cả hai đều dương. Với $x > \frac{1}{2}$ tử số âm và mẫu số dương. Đáp số là $x < 0$ hoặc $x > \frac{1}{2}$.
:::

@fig:ieq-reciprocal biểu diễn đáp số trên đồ thị: đường hypebol $y = \frac{1}{x}$ nằm dưới đường thẳng $y = 2$ trên toàn bộ nhánh trái, và trên nhánh phải sau điểm $\left(\frac{1}{2}, 2\right)$.

::: figure fig:ieq-reciprocal {fig=s24-ieq-reciprocal width=0.85}
Đồ thị của $y = \frac{1}{x}$ và đường thẳng $y = 2$. Đồ thị nằm dưới đường thẳng khi $x < 0$ và khi $x > \frac{1}{2}$, là các phần tô đậm của trục $x$. Nhân $\frac{1}{x} < 2$ với $x$ làm mất phần bên trái.
:::

::: pitfall pit:ieq-unknown-sign (Nhân với một biểu thức chưa biết dấu)
Đừng bao giờ nhân một bất đẳng thức với một biểu thức mà bạn chưa biết dấu. Hoặc chia thành các trường hợp, mỗi trường hợp ứng với một dấu, hoặc chuyển mọi thứ về một vế và dùng bảng xét dấu, như trong @ex:ieq-reciprocal. Bình phương hai vế cũng có cùng mối nguy: nó chỉ an toàn khi cả hai vế không âm, theo @prop:ieq-squares.
:::

::: check chk:ieq-rules
1. Cho $-1 < x < 2$ và $3 < y < 4$. Tìm các cận tốt nhất cho $x + y$, $y - x$ và $2x - y$.
2. Số nào lớn hơn, $\sqrt{5} + \sqrt{7}$ hay $\sqrt{3} + 3$? Chứng minh mà không dùng máy tính.
3. Giải $\frac{3}{x - 1} > 1$.
4. Đúng hay sai: nếu $a < b$ thì $a^2 < b^2$. Đưa ra một chứng minh hoặc một phản ví dụ.
:::
