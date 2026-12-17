---
title: "Đường hypebol"
source: content/S24-precalculus/04-conic-sections/03-con-hyperbola.md
source_hash: "88118adb"
translator: agent
reviewed_by: ""
---

Hai chiếc micrô đặt cách nhau 2 kilômét. Một quả pháo hoa nổ ở đâu đó, và tiếng nổ đến chiếc micrô thứ nhất sớm hơn chiếc thứ hai 3 giây. Âm thanh truyền đi khoảng 340 mét mỗi giây, nên quả pháo hoa gần micrô thứ nhất hơn micrô thứ hai 1020 mét. Điều đó không xác định được điểm nổ, nhưng xác định được một đường cong: các điểm có hiệu khoảng cách đến hai micrô bằng 1020 mét. Đường elip đến từ một tổng hai khoảng cách. Đường cong này đến từ một hiệu.

## Định nghĩa

::: definition def:con-hyperbola (Đường hypebol)
Cho $F_1$ và $F_2$ là hai điểm của mặt phẳng cách nhau một khoảng $2c$, và cho $0 < a < c$. **Đường hypebol** với các tiêu điểm $F_1$ và $F_2$ và hằng số $2a$ là tập các điểm $P$ với
$$ |PF_1 - PF_2| = 2a. $$
:::

Ở đây điều kiện là $a < c$, ngược lại với đường elip. Bất đẳng thức tam giác cho $|PF_1 - PF_2| \le F_1F_2 = 2c$, nên không có điểm nào có hiệu lớn hơn $2c$. Các điểm với $PF_1 - PF_2 = 2a$ tạo thành một nhánh, gần $F_2$ hơn. Các điểm với $PF_2 - PF_1 = 2a$ tạo thành nhánh kia, gần $F_1$ hơn.

::: theorem thm:con-hyperbola-equation (Phương trình của đường hypebol)
Cho $0 < a < c$ và $b = \sqrt{c^2 - a^2}$. Đường hypebol với các tiêu điểm $(\pm c, 0)$ và hằng số $2a$ là đường cong
$$ \frac{x^2}{a^2} - \frac{y^2}{b^2} = 1. $$
Với một điểm $(x, y)$ của nó, các khoảng cách đến các tiêu điểm là $PF_1 = \left|\frac{c}{a}x + a\right|$ và $PF_2 = \left|\frac{c}{a}x - a\right|$.
:::

::: proof
Như với đường elip, $r_1 = PF_1$ và $r_2 = PF_2$ thỏa mãn $r_1^2 - r_2^2 = 4cx$. Cho $P$ nằm trên nhánh có $r_1 - r_2 = 2a$. Khi đó $r_1 + r_2 = \frac{4cx}{2a} = \frac{2c}{a}x$, nên $r_1 = \frac{c}{a}x + a$ và $r_2 = \frac{c}{a}x - a$. Bình phương đẳng thức thứ nhất,
$$ (x + c)^2 + y^2 = \frac{c^2}{a^2}x^2 + 2cx + a^2, $$
và sau khi các số hạng $2cx$ triệt tiêu, $x^2\left(\frac{c^2}{a^2} - 1\right) - y^2 = c^2 - a^2$. Đây là $\frac{b^2}{a^2}x^2 - y^2 = b^2$, và chia cho $b^2$ cho phương trình. Nhánh kia, với $r_2 - r_1 = 2a$, cho cùng phương trình bằng các bước tương tự.

Ngược lại, cho $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$. Khi đó $y^2 = \frac{b^2}{a^2}x^2 - b^2$, và với $b^2 = c^2 - a^2$,
$$ r_1^2 = x^2 + 2cx + c^2 + \frac{c^2 - a^2}{a^2}x^2 - c^2 + a^2 = \frac{c^2}{a^2}x^2 + 2cx + a^2 = \left(\frac{c}{a}x + a\right)^2. $$
Vậy $r_1 = \left|\frac{c}{a}x + a\right|$, và tương tự $r_2 = \left|\frac{c}{a}x - a\right|$. Phương trình buộc $x^2 \ge a^2$. Nếu $x \ge a$ thì $\frac{c}{a}x \ge c > a$, cả hai biểu thức đều dương, và $r_1 - r_2 = 2a$. Nếu $x \le -a$, cả hai đều âm, $r_1 = -\frac{c}{a}x - a$ và $r_2 = -\frac{c}{a}x + a$, và $r_2 - r_1 = 2a$.
:::

Đường hypebol có cùng các tính chất đối xứng như đường elip: qua cả hai trục và qua tâm $(0, 0)$. Nó gặp trục $x$ tại các đỉnh $(\pm a, 0)$, nhưng không bao giờ gặp trục $y$, vì $x = 0$ sẽ cần $y^2 = -b^2$. Đoạn thẳng nối hai đỉnh là trục thực, có độ dài $2a$. Với đường hypebol, ba số liên hệ với nhau bởi $c^2 = a^2 + b^2$, nên bây giờ $c$ là số lớn nhất.

## Các đường tiệm cận

@fig:con-hyperbola gợi ý rằng ở xa tâm, các nhánh chạy sát hai đường thẳng, là các đường chéo của hình chữ nhật có các đỉnh $(\pm a, \pm b)$. Đó là các đường thẳng $y = \pm\frac{b}{a}x$.

::: figure fig:con-hyperbola {fig=s24-con-hyperbola width=0.85}
Đường hypebol $\frac{x^2}{4} - \frac{y^2}{9/4} = 1$, với $a = 2$, $b = \frac{3}{2}$ và các tiêu điểm $(\pm\frac{5}{2}, 0)$. Các đường tiệm cận $y = \pm\frac{3}{4}x$ là các đường chéo của hình chữ nhật nét đứt có các đỉnh $(\pm a, \pm b)$. Với điểm $P$, $PF_1 - PF_2 = 4$.
:::

::: proposition prop:con-asymptotes (Các đường tiệm cận của đường hypebol)
Đường hypebol $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$ có các đường tiệm cận $y = \frac{b}{a}x$ và $y = -\frac{b}{a}x$. Chính xác hơn, với điểm $\left(x, \frac{b}{a}\sqrt{x^2 - a^2}\right)$ của phần trên bên phải, với $x \ge a$,
$$ 0 < \frac{b}{a}x - \frac{b}{a}\sqrt{x^2 - a^2} \le \frac{ab}{x}. $$
:::

::: proof
Nhân và chia cho $x + \sqrt{x^2 - a^2}$, là một số dương:
$$ x - \sqrt{x^2 - a^2} = \frac{x^2 - (x^2 - a^2)}{x + \sqrt{x^2 - a^2}} = \frac{a^2}{x + \sqrt{x^2 - a^2}}. $$
Phân thức này dương, và mẫu số của nó ít nhất bằng $x$, nên nó không vượt quá $\frac{a^2}{x}$. Nhân với $\frac{b}{a}$. Ba phần còn lại của đường cong suy ra nhờ tính đối xứng.
:::

Khi $x$ tăng, $\frac{ab}{x}$ co dần về 0, và đường cong tiến gần đường thẳng tùy ý mà không chạm vào nó. Đây là [[slant-asymptote|tiệm cận xiên]] của S17, với một đường cong không phải là đồ thị của một hàm số duy nhất. Một bản phác họa tốt của đường hypebol bắt đầu với hình chữ nhật và các đường chéo của nó. Sau đó các nhánh đi qua các đỉnh và ôm sát các đường chéo.

::: example ex:con-hyperbola-read (Đọc một đường hypebol)
Phác họa $9x^2 - 16y^2 = 144$. Chia cho 144: $\frac{x^2}{16} - \frac{y^2}{9} = 1$. Vậy $a = 4$, $b = 3$, và $c^2 = 16 + 9 = 25$. Các đỉnh là $(\pm 4, 0)$, các tiêu điểm $(\pm 5, 0)$, và các đường tiệm cận $y = \pm\frac{3}{4}x$. Hình chữ nhật có các đỉnh $(\pm 4, \pm 3)$. Tại $x = 8$ đường cong có $y = \frac{3}{4}\sqrt{48} \approx 5.20$, trong khi đường tiệm cận có $y = 6$: khoảng cách là $0.80$, dưới cận $\frac{ab}{x} = 1.5$.
:::

::: pitfall pit:con-hyperbola-axis (Nó mở theo hướng nào?)
Đường hypebol mở theo trục của bình phương mang dấu dương. Vậy $\frac{y^2}{9} - \frac{x^2}{16} = 1$ mở lên trên và xuống dưới, với các đỉnh $(0, \pm 3)$ và các tiêu điểm $(0, \pm 5)$, dù 16 là số lớn hơn. Với đường elip, mẫu số lớn hơn quyết định hướng. Với đường hypebol, dấu quyết định hướng.
:::

::: example ex:con-microphones (Định vị một âm thanh)
Trở lại với các micrô ở phần mở đầu. Đặt chúng tại $(-1, 0)$ và $(1, 0)$, tính bằng kilômét, nên $c = 1$. Quả pháo hoa gần micrô thứ nhất hơn $1.02$ km, nên nó nằm trên nhánh gần $(-1, 0)$ với $2a = 1.02$, tức là $a = 0.51$. Khi đó $b^2 = 1 - 0.2601 = 0.7399$, và quả pháo hoa nằm trên
$$ \frac{x^2}{0.2601} - \frac{y^2}{0.7399} = 1, \qquad x < 0. $$
Một micrô thứ ba cho một đường hypebol thứ hai, và quả pháo hoa nằm ở nơi hai đường cong cắt nhau. Trong thế kỷ hai mươi, tàu thuyền đã dùng ý tưởng này để xác định vị trí của mình từ các tín hiệu vô tuyến.
:::

## Đường cong $y = \frac{1}{x}$

S17 đã gọi đồ thị của $y = \frac{1}{x}$ là một đường hypebol. Nó có các trục tọa độ làm đường tiệm cận, và không có dạng $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$. Dù vậy nó vẫn là một đường hypebol, bị xoay đi $45^\circ$, như @fig:con-xy cho thấy.

::: figure fig:con-xy {fig=s24-con-xy width=0.5}
Đường cong $xy = 1$ là một đường hypebol với các đỉnh $(1, 1)$ và $(-1, -1)$ nằm trên đường thẳng $y = x$, các tiêu điểm $\left(\pm\sqrt{2}, \pm\sqrt{2}\right)$, và các trục tọa độ là các đường tiệm cận.
:::

::: example ex:con-xy (Đường hypebol $xy = 1$)
Đo vị trí của một điểm dọc theo đường thẳng $y = x$ và ngang qua nó, với các tọa độ mới $u = \frac{x + y}{\sqrt{2}}$ và $v = \frac{y - x}{\sqrt{2}}$. Đây là các tọa độ trong hệ trục bị xoay đi $45^\circ$, một [[rotation-about-a-point|phép quay]] quanh gốc tọa độ, nên khoảng cách được giữ nguyên. Khi đó
$$ u^2 - v^2 = \frac{(x + y)^2 - (y - x)^2}{2} = \frac{4xy}{2} = 2xy. $$
Vậy $xy = 1$ trở thành $u^2 - v^2 = 2$, tức là $\frac{u^2}{2} - \frac{v^2}{2} = 1$. Đây là một đường hypebol với $a = b = \sqrt{2}$ và $c = 2$. Các đỉnh của nó ở $u = \pm\sqrt{2}$, $v = 0$, tức là các điểm $(1, 1)$ và $(-1, -1)$. Các tiêu điểm của nó ở $u = \pm 2$ trên đường thẳng $y = x$, tức là $\left(\sqrt{2}, \sqrt{2}\right)$ và $\left(-\sqrt{2}, -\sqrt{2}\right)$.
:::

Một đường hypebol với $a = b$ có hai đường tiệm cận vuông góc với nhau, và được gọi là đường hypebol vuông. Mọi đồ thị $y = \frac{k}{x}$ với $k > 0$ đều là một đường hypebol vuông.

::: check chk:con-hyperbola
1. Tìm các đỉnh, các tiêu điểm và các đường tiệm cận của $\frac{x^2}{9} - \frac{y^2}{16} = 1$.
2. Tìm phương trình của đường hypebol có các tiêu điểm $(\pm 13, 0)$ và các đỉnh $(\pm 5, 0)$.
3. $y^2 - 4x^2 = 4$ mở theo hướng nào? Tìm các tiêu điểm của nó.
4. Tìm các đỉnh và các tiêu điểm của đường hypebol $xy = 8$.
:::
