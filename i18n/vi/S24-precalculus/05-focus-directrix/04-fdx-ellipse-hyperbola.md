---
title: "Các đường chuẩn của đường elip và đường hypebol"
source: content/S24-precalculus/05-focus-directrix/04-fdx-ellipse-hyperbola.md
source_hash: "ab97424a"
translator: agent
reviewed_by: ""
---

@thm:fdx-eccentricity bắt đầu từ một tiêu điểm và một đường chuẩn và tìm ra một đường elip hoặc một đường hypebol. Mục này đi theo chiều ngược lại. Nó bắt đầu từ các đường elip và các đường hypebol của Chương 4, ở vị trí chuẩn của chúng, và tìm tâm sai và các đường chuẩn của chúng. Do tính đối xứng, mỗi đường có hai tiêu điểm, nên mỗi đường có hai đường chuẩn.

## Đường elip

Lấy đường elip $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ với $a > b > 0$, các tiêu điểm $F_1 = (-c, 0)$ và $F_2 = (c, 0)$ của nó, và $c^2 = a^2 - b^2$. Đặt $e = \frac{c}{a}$. Vì $0 < c < a$, số $e$ nằm giữa 0 và 1.

::: theorem thm:fdx-ellipse-directrix (Các đường chuẩn của đường elip)
Đường elip $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ là tập hợp các điểm $P$ thỏa mãn $PF_2 = e \cdot d(P, \ell_2)$, trong đó $\ell_2$ là đường thẳng $x = \frac{a}{e}$. Tương tự, nó là tập hợp các điểm thỏa mãn $PF_1 = e \cdot d(P, \ell_1)$, trong đó $\ell_1$ là đường thẳng $x = -\frac{a}{e}$. Vậy tâm sai của nó là $e = \frac{c}{a}$ và các đường chuẩn của nó là các đường thẳng $x = \pm\frac{a}{e} = \pm\frac{a^2}{c}$.
:::

::: proof
Điều kiện $PF_2 = e\left|x - \frac{a}{e}\right| = |ex - a|$ tương đương với bình phương của nó, $(x - c)^2 + y^2 = (ex - a)^2$. Khai triển hai vế, dùng $ea = c$ và $e^2 = \frac{c^2}{a^2}$:
$$ x^2 - 2cx + c^2 + y^2 = \frac{c^2}{a^2}x^2 - 2cx + a^2. $$
Các số hạng $-2cx$ triệt tiêu. Gom lại: $x^2\left(1 - \frac{c^2}{a^2}\right) + y^2 = a^2 - c^2$, tức là $\frac{b^2}{a^2}x^2 + y^2 = b^2$. Chia cho $b^2$ để được $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$. Mỗi bước đều có thể đi ngược lại. Tiêu điểm và đường chuẩn bên trái suy ra bằng phép đối xứng $x \mapsto -x$, phép này biến đường elip thành chính nó.
:::

Chứng minh khớp với @thm:con-ellipse-equation, định lý đã cho $PF_2 = a - \frac{c}{a}x = a - ex$ với mọi điểm của đường elip. Viết thành $PF_2 = e\left(\frac{a}{e} - x\right)$, nó nói rằng khoảng cách đến tiêu điểm bằng $e$ lần khoảng cách đến đường thẳng $x = \frac{a}{e}$. Vì $e < 1$, đường chuẩn $x = \frac{a}{e}$ nằm ngoài đỉnh $(a, 0)$: các đường chuẩn của một đường elip nằm bên ngoài nó.

::: example ex:fdx-ellipse-numbers (Đường elip $\frac{x^2}{25} + \frac{y^2}{9} = 1$)
Ở đây $a = 5$, $b = 3$ và $c = 4$, nên $e = \frac{4}{5}$ và các đường chuẩn là $x = \pm\frac{25}{4}$. Lấy điểm $P = \left(3, \frac{12}{5}\right)$ của đường elip, vẽ trong @fig:fdx-ellipse-dir. Khoảng cách từ nó đến $F_2 = (4, 0)$ là $\sqrt{1 + 5.76} = 2.6$. Khoảng cách từ nó đến đường chuẩn bên phải là $PQ = 6.25 - 3 = 3.25$, và quả thật $0.8 \times 3.25 = 2.6$.
:::

::: figure fig:fdx-ellipse-dir {fig=s24-fdx-ellipse-dir width=0.75}
Đường elip $\frac{x^2}{25} + \frac{y^2}{9} = 1$ với $e = 0.8$ và các đường chuẩn $x = \pm 6.25$ của nó. Với điểm $P$, khoảng cách $PF_2 = 2.6$ bằng $0.8$ lần khoảng cách $PQ = 3.25$ đến đường chuẩn bên phải.
:::

## Đường hypebol

Lấy đường hypebol $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$ với các tiêu điểm $(\pm c, 0)$ và $c^2 = a^2 + b^2$. Đặt $e = \frac{c}{a}$; bây giờ $c > a$, nên $e > 1$.

::: proposition prop:fdx-hyperbola-directrix (Các đường chuẩn của đường hypebol)
Đường hypebol $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$ là tập hợp các điểm $P$ thỏa mãn $PF_2 = e \cdot d(P, \ell_2)$, trong đó $\ell_2$ là đường thẳng $x = \frac{a}{e}$, và cũng là tập hợp các điểm thỏa mãn $PF_1 = e \cdot d(P, \ell_1)$, trong đó $\ell_1$ là đường thẳng $x = -\frac{a}{e}$. Tâm sai của nó là $e = \frac{c}{a} > 1$.
:::

::: proof
Phần đại số giống như với đường elip. Bình phương $PF_2 = |ex - a|$ rồi khai triển, với $ea = c$:
$$ x^2 - 2cx + c^2 + y^2 = \frac{c^2}{a^2}x^2 - 2cx + a^2. $$
Gom lại: $x^2\left(1 - \frac{c^2}{a^2}\right) + y^2 = a^2 - c^2$. Bây giờ $a^2 - c^2 = -b^2$, nên đây là $-\frac{b^2}{a^2}x^2 + y^2 = -b^2$. Chia cho $-b^2$ để được $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$. Tiêu điểm và đường chuẩn bên trái suy ra do tính đối xứng.
:::

Điều này khớp với công thức $PF_2 = \left|\frac{c}{a}x - a\right|$ của @thm:con-hyperbola-equation. Vì $e > 1$, đường chuẩn $x = \frac{a}{e}$ nằm giữa tâm và đỉnh $(a, 0)$: các đường chuẩn của một đường hypebol nằm giữa hai nhánh của nó.

::: example ex:fdx-hyperbola-numbers (Đường hypebol $\frac{x^2}{16} - \frac{y^2}{9} = 1$)
Ở đây $a = 4$, $b = 3$ và $c = 5$, nên $e = \frac{5}{4}$ và các đường chuẩn là $x = \pm\frac{16}{5} = \pm 3.2$. Điểm $P = \left(5, \frac{9}{4}\right)$ nằm trên đường hypebol, vì $\frac{25}{16} - \frac{81}{144} = \frac{25}{16} - \frac{9}{16} = 1$. Nó nằm ngay phía trên $F_2 = (5, 0)$, nên $PF_2 = 2.25$. Khoảng cách từ nó đến đường chuẩn bên phải là $PQ = 5 - 3.2 = 1.8$, và $1.25 \times 1.8 = 2.25$. @fig:fdx-hyperbola-dir vẽ điểm này.
:::

::: figure fig:fdx-hyperbola-dir {fig=s24-fdx-hyperbola-dir width=0.75}
Đường hypebol $\frac{x^2}{16} - \frac{y^2}{9} = 1$ với $e = 1.25$ và các đường chuẩn $x = \pm 3.2$ của nó, nằm giữa hai nhánh. Với điểm $P$, khoảng cách $PF_2 = 2.25$ bằng $1.25$ lần khoảng cách $PQ = 1.8$.
:::

::: pitfall pit:fdx-ae (Tiêu điểm tại $\pm ae$, đường chuẩn tại $\pm\frac{a}{e}$)
Các tiêu điểm của cả hai đường cong nằm tại $x = \pm c = \pm ae$, và các đường chuẩn tại $x = \pm\frac{a}{e}$. Rất dễ nhầm hai thứ này với nhau. Một cách để nhớ: tích các khoảng cách từ tâm đến chúng là $ae \cdot \frac{a}{e} = a^2$, nên đỉnh $(a, 0)$ nằm giữa tiêu điểm bên phải và đường chuẩn bên phải, với cả hai đường cong.
:::

## Đọc hình dạng từ $e$

Tâm sai xác định tỉ số $\frac{b}{a}$, tức là hình dạng. Với một đường elip, $b^2 = a^2 - c^2 = a^2(1 - e^2)$, và với một đường hypebol, $b^2 = c^2 - a^2 = a^2(e^2 - 1)$, nên
$$ \frac{b}{a} = \sqrt{1 - e^2} \quad\text{(đường elip)}, \qquad \frac{b}{a} = \sqrt{e^2 - 1} \quad\text{(đường hypebol)}. $$
Vậy tỉ số $\frac{b}{a}$ xác định $e$ và $e$ xác định $\frac{b}{a}$. Điều này chứng minh mệnh đề đảo của @prop:fdx-same-shape: các đường elip đồng dạng có cùng tỉ số $\frac{b}{a}$, nên có cùng $e$. Bảng cho thấy một đường elip dẹt dần thế nào khi $e$ tăng.

| $e$ | 0 | 0.3 | 0.6 | 0.8 | 0.95 | 0.99 |
|---|---|---|---|---|---|---|
| $\frac{b}{a}$ | 1 | 0.954 | 0.8 | 0.6 | 0.312 | 0.141 |

Một đường elip có $e = 0.3$ khó phân biệt với một đường tròn, vì chiều rộng của nó chỉ kém chiều dài chưa đến 5%. Độ dẹt chỉ trở nên thấy được khi $e$ lớn hơn khoảng 0.6. Với một đường hypebol, $e = \sqrt{2}$ cho $b = a$, với các đường tiệm cận $y = \pm x$ vuông góc với nhau: đó là hình dạng của $xy = 1$ trong Chương 4.

::: example ex:fdx-from-directrix (Một đường elip từ một tiêu điểm và một đường chuẩn)
Tìm đường cônic có tiêu điểm $(2, 0)$, đường chuẩn $x = 8$ và $e = \frac{1}{2}$. Điều kiện là $(x - 2)^2 + y^2 = \frac{1}{4}(x - 8)^2$. Nhân với 4 rồi khai triển: $4x^2 - 16x + 16 + 4y^2 = x^2 - 16x + 64$. Các số hạng chứa $x$ triệt tiêu, và $3x^2 + 4y^2 = 48$, hay $\frac{x^2}{16} + \frac{y^2}{12} = 1$. Kiểm tra: $a = 4$, $c = \sqrt{16 - 12} = 2$, $e = \frac{2}{4}$, và $\frac{a}{e} = 8$.
:::

::: check chk:fdx-ellipse-hyperbola
1. Tìm tâm sai và các đường chuẩn của $\frac{x^2}{100} + \frac{y^2}{36} = 1$.
2. Tìm tâm sai và các đường chuẩn của $\frac{x^2}{9} - \frac{y^2}{16} = 1$.
3. Một đường elip có $a = 10$ và $e = 0.6$. Tìm $b$, các tiêu điểm và các đường chuẩn.
4. Một đường chuẩn của một đường elip có thể cắt đường elip không? Một đường chuẩn của một đường hypebol có thể cắt đường hypebol không?
:::
