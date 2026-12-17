---
title: "Parabol từ một điểm và một đường thẳng"
source: content/S24-precalculus/05-focus-directrix/01-fdx-parabola.md
source_hash: "845e4c2f"
translator: agent
reviewed_by: ""
---

Trong S15, parabol là đồ thị của $y = ax^2$ và các phép tịnh tiến của nó, và trong Chương 4, nó là một nhát cắt của một mặt nón và là giới hạn của một họ đường elip. Cả hai cách mô tả đều không cho biết tiêu điểm của một chiếc chảo nằm ở đâu, hay vì sao nó phải tồn tại. Mục này cho parabol một cách mô tả thứ ba, bằng một điểm và một đường thẳng, và đó là cách mô tả mà chiếc chảo cần.

## Khoảng cách đến một đường thẳng

Khoảng cách từ một điểm $P$ đến một đường thẳng $\ell$ là khoảng cách ngắn nhất từ $P$ đến một điểm của $\ell$. Theo S16, đó là độ dài $PD$, trong đó $D$ là [[foot-of-perpendicular|chân đường vuông góc]] hạ từ $P$ xuống $\ell$. Mọi điểm $E$ khác của $\ell$ đều ở xa hơn, vì $PE$ là cạnh huyền của tam giác vuông $PDE$. Ta viết $d(P, \ell)$ cho khoảng cách này.

Với một đường thẳng nằm ngang, khoảng cách này dễ tính. Khoảng cách từ $P = (x, y)$ đến đường thẳng $y = c$ là $|y - c|$, hiệu của hai độ cao, vì chân đường vuông góc là $(x, c)$. Tương tự, khoảng cách từ $(x, y)$ đến đường thẳng đứng $x = c$ là $|x - c|$.

::: pitfall pit:fdx-distance-line (Khoảng cách theo phương vuông góc)
Khoảng cách từ một điểm đến một đường thẳng được đo dọc theo đường vuông góc, không bao giờ dọc theo một đoạn xiên. Điểm $(3, 4)$ cách điểm $(0, 0)$ của trục $x$ một khoảng 5, nhưng cách chính trục $x$ một khoảng 4.
:::

## Tiêu điểm và đường chuẩn

::: definition def:fdx-parabola (Parabol theo tiêu điểm và đường chuẩn)
Cho $F$ là một điểm và $\ell$ là một đường thẳng không đi qua $F$. Parabol có tiêu điểm $F$ và **đường chuẩn** $\ell$ là tập hợp các điểm $P$ thỏa mãn
$$ PF = d(P, \ell). $$
:::

Vậy một điểm nằm trên parabol khi nó cách tiêu điểm bằng khoảng cách từ nó đến đường chuẩn. @fig:fdx-definition vẽ một điểm $P$ như vậy, với chân $D$ của đường vuông góc hạ từ nó xuống $\ell$, sao cho $PF = PD$. Điểm của parabol gần $\ell$ nhất là trung điểm $V$ của đoạn nối $F$ với chân đường vuông góc hạ từ điểm đó xuống $\ell$, tức là đỉnh. Đường thẳng qua $F$ vuông góc với $\ell$ là một trục đối xứng, vì phép đối xứng qua nó giữ nguyên $F$ và $\ell$ và bảo toàn mọi khoảng cách.

::: figure fig:fdx-definition {fig=s24-fdx-definition width=0.7}
Parabol $x^2 = 4y$ với tiêu điểm $F = (0, 1)$ và đường chuẩn $\ell$ là đường thẳng $y = -1$. Điểm $P = (2.5, 1.5625)$ có $PF = PD = 2.5625$, trong đó $D$ là chân đường vuông góc hạ từ nó xuống $\ell$. Đỉnh $V$ nằm chính giữa $F$ và $\ell$.
:::

Để tìm phương trình, đặt đỉnh tại gốc tọa độ và tiêu điểm trên trục $y$. Nếu tiêu điểm là $F = (0, f)$, đường chuẩn là đường thẳng $y = -f$ ở phía bên kia của $V$, với cùng khoảng cách.

::: theorem thm:fdx-parabola-equation (Phương trình của parabol)
Cho $f \neq 0$. Parabol có tiêu điểm $(0, f)$ và đường chuẩn $y = -f$ là đường cong
$$ x^2 = 4fy, \qquad \text{tức là} \qquad y = \frac{x^2}{4f}. $$
:::

::: proof
Với $P = (x, y)$, [[distance-formula|công thức khoảng cách]] cho $PF = \sqrt{x^2 + (y - f)^2}$, và $d(P, \ell) = |y + f|$. Cả hai đều không âm, nên chúng bằng nhau khi và chỉ khi bình phương của chúng bằng nhau:
$$ x^2 + (y - f)^2 = (y + f)^2. $$
Khai triển cả hai bình phương: $x^2 + y^2 - 2fy + f^2 = y^2 + 2fy + f^2$. Giản ước $y^2$ và $f^2$ ở hai vế, và phương trình trở thành $x^2 = 4fy$. Mỗi bước đều có thể đi ngược lại, nên các điểm thỏa mãn $PF = d(P, \ell)$ chính là các điểm của $x^2 = 4fy$.
:::

Với $f > 0$, parabol mở lên trên, về phía tiêu điểm; với $f < 0$, tiêu điểm nằm dưới đỉnh và parabol mở xuống dưới. Số $|f|$ là khoảng cách từ đỉnh đến tiêu điểm, và từ đỉnh đến đường chuẩn. Ta gọi nó là tiêu cự.

Điều này khớp với những gì ta đã tìm thấy trước đây. Trong S15, @exr:par-focus đã tìm ra điểm $\left(0, \frac{1}{4}\right)$ và đường thẳng $y = -\frac{1}{4}$ cho $y = x^2$, và Chương 4 đã tìm ra tiêu điểm $(f, 0)$ của $y^2 = 4fx$ trong @ex:con-parabola-family như điểm cuối của một họ đường elip. Xoay đi một phần tư vòng, @thm:fdx-parabola-equation nói cùng một điều: parabol $y^2 = 4fx$ có tiêu điểm $(f, 0)$ và đường chuẩn $x = -f$. Tiêu điểm của Chương 4 giờ đây có một ý nghĩa riêng, không cần đến các đường elip.

::: example ex:fdx-x-squared (Parabol $y = x^2$)
Ở đây $4f = 1$, nên $f = \frac{1}{4}$. Tiêu điểm là $\left(0, \frac{1}{4}\right)$ và đường chuẩn là $y = -\frac{1}{4}$. Kiểm tra một điểm, $P = (1, 1)$: $PF = \sqrt{1 + \frac{9}{16}} = \frac{5}{4}$, và $d(P, \ell) = 1 + \frac{1}{4} = \frac{5}{4}$.
:::

## Đỉnh bất kỳ, hướng mở bất kỳ

Một parabol ở [[vertex-form|dạng đỉnh]] là một phép tịnh tiến của $y = ax^2$. Phép tịnh tiến dời tiêu điểm và đường chuẩn đi cùng với đường cong.

::: proposition prop:fdx-vertex-form (Tiêu điểm từ dạng đỉnh)
Parabol $y - k = a(x - h)^2$ với $a \neq 0$ có tiêu điểm $\left(h, k + \frac{1}{4a}\right)$ và đường chuẩn $y = k - \frac{1}{4a}$. Tiêu cự của nó là $\frac{1}{4|a|}$.
:::

::: proof
Phương trình $y = ax^2$ là $x^2 = \frac{1}{a}y = 4fy$ với $f = \frac{1}{4a}$, nên theo @thm:fdx-parabola-equation, nó có tiêu điểm $(0, f)$ và đường chuẩn $y = -f$. Phép tịnh tiến $h$ đơn vị sang phải và $k$ đơn vị lên trên biến $y = ax^2$ thành $y - k = a(x - h)^2$. Nó biến tiêu điểm thành $(h, k + f)$ và đường chuẩn thành $y = k - f$, và nó bảo toàn khoảng cách, nên đường cong sau khi tịnh tiến có tiêu điểm và đường chuẩn đã được tịnh tiến.
:::

::: example ex:fdx-complete (Hoàn thành bình phương trước)
Tìm tiêu điểm và đường chuẩn của $y = 2x^2 - 8x + 5$. Hoàn thành bình phương: $y = 2(x^2 - 4x + 4) - 8 + 5 = 2(x - 2)^2 - 3$. Vậy $h = 2$, $k = -3$ và $a = 2$, với $\frac{1}{4a} = \frac{1}{8}$. Tiêu điểm là $\left(2, -\frac{23}{8}\right)$ và đường chuẩn là $y = -\frac{25}{8}$. Tiêu điểm chỉ cao hơn đỉnh $\frac{1}{8}$: một parabol hẹp có tiêu điểm gần đỉnh.
:::

::: example ex:fdx-from-focus (Từ tiêu điểm và đường chuẩn)
Tìm parabol có tiêu điểm $(1, 2)$ và đường chuẩn $y = -2$. Đỉnh nằm chính giữa, tại $(1, 0)$, và tiêu điểm cao hơn nó $f = 2$. Vậy parabol là $(x - 1)^2 = 8y$. Hoặc tính trực tiếp: $(x - 1)^2 + (y - 2)^2 = (y + 2)^2$ cho $(x - 1)^2 = 8y$ sau khi các bình phương của $y$ triệt tiêu.
:::

Dây cung qua tiêu điểm và song song với đường chuẩn có một độ dài đơn giản. Trên $x^2 = 4fy$ với $f > 0$, đặt $y = f$: khi đó $x^2 = 4f^2$ và $x = \pm 2f$. Vậy dây cung này có độ dài $4f$, gấp đôi khoảng cách từ tiêu điểm đến đường chuẩn. Nó cho thêm hai điểm để phác họa nhanh: vẽ đỉnh, các điểm $(\pm 2f, f)$ ngang tầm tiêu điểm, và đường cong đi qua ba điểm đó.

::: pitfall pit:fdx-focal-distance (Tiêu cự không phải là $a$)
Với $y = ax^2$, tiêu cự là $\frac{1}{4a}$, không phải $a$. Một $a$ lớn cho một parabol hẹp có tiêu điểm gần đỉnh; một $a$ nhỏ cho một parabol rộng có tiêu điểm ở xa. Với $y = \frac{x^2}{100}$, tiêu điểm cao hơn đỉnh 25 đơn vị.
:::

::: check chk:fdx-parabola
1. Tìm tiêu điểm và đường chuẩn của $x^2 = 20y$ và của $y^2 = 6x$.
2. Tìm parabol có tiêu điểm $(0, -2)$ và đường chuẩn $y = 2$.
3. Tìm tiêu điểm và đường chuẩn của $y = -x^2 + 2x$.
4. Kiểm tra rằng điểm $(6, 9)$ của $x^2 = 4y$ cách tiêu điểm một khoảng bằng khoảng cách đến đường chuẩn.
:::
