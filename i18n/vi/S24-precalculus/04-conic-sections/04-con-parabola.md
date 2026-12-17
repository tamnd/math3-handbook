---
title: "Parabol giữa các đường cônic"
source: content/S24-precalculus/04-conic-sections/04-con-parabola.md
source_hash: "b9374d73"
translator: agent
reviewed_by: ""
---

S15 đã gặp parabol như đồ thị của $y = ax^2$ và các phép tịnh tiến của nó. @ex:con-three-cuts lại tìm thấy một parabol, là nhát cắt của một mặt nón bởi một mặt phẳng song song với một đường sinh. Mục này kiểm tra rằng hai parabol đó là cùng một đường cong, chỉ ra rằng mọi parabol có chung một hình dạng, và tìm thấy parabol ở cuối một họ các đường elip.

## Nhát cắt song song với một đường sinh

::: proposition prop:con-parabola-cut (Nhát cắt song song là một parabol)
Nếu độ nghiêng của mặt phẳng là $\theta = 90^\circ - \alpha$, nhát cắt là parabol
$$ u = p\,v^2 - \frac{d}{2\sin\theta}, \qquad p = \frac{1}{2k^2 d \sin\theta}, $$
trong tọa độ $(u, v)$ của mặt phẳng. Đỉnh của nó là điểm $u = -\frac{d}{2\sin\theta}$, $v = 0$, và trục đối xứng của nó là trục $u$.
:::

::: proof
Theo @prop:con-cut, $A = 0$, nên nhát cắt là $v^2 = Bu + C$ với $B = 2k^2 d\sin\theta > 0$ và $C = k^2d^2$. Giải theo $u$: $u = \frac{v^2 - C}{B} = \frac{v^2}{B} - \frac{C}{B}$, và $\frac{C}{B} = \frac{d}{2\sin\theta}$.
:::

Vậy nhát cắt là một parabol theo nghĩa của S15, với vai trò của hai trục đổi chỗ: $u$ là một hàm số bậc hai của $v$. Nó mở lên theo sườn dốc của mặt phẳng, ra xa đỉnh của mặt nón. [[axis-of-symmetry|Trục đối xứng]] của nó là đường dốc nhất đi qua $D$, tức là trục $u$.

## Mọi parabol có chung một hình dạng

Hai đường tròn luôn có cùng hình dạng: đường này là một phép phóng to của đường kia. Hai đường elip thì không nhất thiết. Đường elip $\frac{x^2}{4} + y^2 = 1$ có chiều dài gấp đôi chiều rộng, còn $\frac{x^2}{100} + y^2 = 1$ dài gấp mười lần, và không phép phóng to nào thay đổi được tỉ số này. Các parabol hành xử giống như đường tròn.

::: proposition prop:con-parabolas-similar (Mọi parabol đều đồng dạng)
Với mọi $a > 0$, phép phóng to $(x, y) \mapsto (ax, ay)$ tâm là gốc tọa độ, với tỉ số $a$, biến parabol $y = ax^2$ thành parabol $y = x^2$. Vậy hai parabol bất kỳ là hai hình đồng dạng.
:::

::: proof
Cho $(x, y)$ nằm trên $y = ax^2$, và đặt $X = ax$ và $Y = ay$. Khi đó $Y = a \cdot ax^2 = (ax)^2 = X^2$, nên $(X, Y)$ nằm trên $Y = X^2$. Ngược lại, một điểm $(X, Y)$ với $Y = X^2$ đến từ $\left(\frac{X}{a}, \frac{Y}{a}\right)$, điểm này thỏa mãn $\frac{Y}{a} = a\left(\frac{X}{a}\right)^2$. Với $a < 0$, trước hết lấy đối xứng qua trục $x$. Mọi parabol khác là một phép tịnh tiến hay một phép quay của một $y = ax^2$ nào đó, điều này không làm thay đổi hình dạng.
:::

@fig:con-parabolas-similar vẽ phép phóng to với tỉ số 2, từ $y = x^2$ thành $y = \frac{x^2}{2}$. Parabol rộng hơn chính là parabol hẹp hơn nhìn qua một chiếc kính lúp. Một parabol trông dẹt trên một đồ thị chỉ là một parabol được vẽ ở tỉ lệ nhỏ: thu nhỏ hình lại thì nó hẹp đi. Đó là lý do một chiếc chảo ăng-ten vệ tinh và một chiếc đèn pha ô tô, được cắt ra từ các parabol có kích thước khác nhau, có thể có cùng một hình dạng.

::: figure fig:con-parabolas-similar {fig=s24-con-parabolas-similar width=0.75}
Các parabol $y = x^2$ và $y = \frac{x^2}{2}$. Phép phóng to tâm $(0, 0)$ với tỉ số 2 biến mỗi điểm của parabol thứ nhất thành một điểm của parabol thứ hai, dọc theo các tia nét đứt.
:::

::: pitfall pit:con-parabola-not-hyperbola (Một nhánh không phải là một parabol)
Một nhánh của đường hypebol trông rất giống một parabol ở gần đỉnh, nhưng nó không phải là parabol. Ở xa, nhánh chạy dọc theo các đường tiệm cận thẳng của nó, trong khi parabol không có đường tiệm cận nào: hệ số góc của nó cứ tăng mãi. Với $y = x^2$, hệ số góc của dây cung từ $(n, n^2)$ đến $(n + 1, (n + 1)^2)$ là $2n + 1$, và nó tăng không bị chặn.
:::

## Parabol ở cuối các đường elip

Cố định đỉnh $(0, 0)$ và tiêu điểm $(1, 0)$, rồi vẽ các đường elip ngày càng dài với đầu mút này. Một đường elip có bán trục lớn $a$ và đỉnh bên trái tại gốc tọa độ có tâm $(a, 0)$. Tiêu điểm bên trái của nó ở $(a - c, 0)$, nên $a - c = 1$ và $c = a - 1$. Khi đó $b^2 = a^2 - (a - 1)^2 = 2a - 1$, và đường elip là
$$ \frac{(x - a)^2}{a^2} + \frac{y^2}{2a - 1} = 1. $$

::: proposition prop:con-ellipse-limit (Parabol là giới hạn của các đường elip)
Đường elip có đỉnh $(0, 0)$, tiêu điểm $(1, 0)$ và bán trục lớn $a$ là đường cong
$$ y^2 = \left(2 - \frac{1}{a}\right)\left(2x - \frac{x^2}{a}\right). $$
Với mỗi $x$ cố định, vế phải dần tới $4x$ khi $a$ tăng không bị chặn.
:::

::: proof
Khai triển $(x - a)^2 = x^2 - 2ax + a^2$ và chia cho $a^2$: phân thức đầu là $\frac{x^2}{a^2} - \frac{2x}{a} + 1$. Số 1 triệt tiêu với vế phải, và
$$ \frac{y^2}{2a - 1} = \frac{2x}{a} - \frac{x^2}{a^2} = \frac{1}{a}\left(2x - \frac{x^2}{a}\right). $$
Nhân với $2a - 1$, và dùng $\frac{2a - 1}{a} = 2 - \frac{1}{a}$. Với một $x$ cố định, khi $a$ tăng, $\frac{1}{a}$ và $\frac{x^2}{a}$ co dần về 0, nên tích dần tới $2 \cdot 2x = 4x$.
:::

@fig:con-family vẽ họ đường cong này. Bảng cho $y^2$ tại $x = 1$, điểm nằm phía trên tiêu điểm.

| $a$ | 1.5 | 3 | 6 | 100 | parabol |
|---|---|---|---|---|---|
| $y^2$ tại $x = 1$ | 1.78 | 2.78 | 3.36 | 3.96 | 4 |

::: figure fig:con-family {fig=s24-con-family width=0.45}
Các đường elip có đỉnh $(0, 0)$ và tiêu điểm $F = (1, 0)$, với $a = 1.5$, 3 và 6, và parabol $y^2 = 4x$ (nét đậm). Đường elip càng dài thì càng ôm sát parabol ở gần gốc tọa độ.
:::

Parabol $y^2 = 4x$ là đường elip có đỉnh $(0, 0)$ và tiêu điểm $(1, 0)$ mà đầu mút kia đã đi ra vô cực. Tiêu điểm thứ hai của nó cũng đi theo. Theo nghĩa này, điểm $(1, 0)$ là một tiêu điểm của parabol $y^2 = 4x$, và Chương 5 chỉ ra rằng tiêu điểm này có một ý nghĩa riêng, cùng với một đường thẳng gọi là đường chuẩn.

::: example ex:con-parabola-family (Co giãn cả họ)
Thay tiêu điểm $(1, 0)$ bằng $(f, 0)$ với $f > 0$. Mọi độ dài được nhân với $f$, và giới hạn là parabol $\frac{y^2}{f^2} = 4\frac{x}{f}$, tức là $y^2 = 4fx$. Chẳng hạn, $y^2 = 12x$ có tiêu điểm $(3, 0)$, và $x^2 = 4fy$ là cùng parabol đó được xoay để mở lên trên: $y = \frac{x^2}{4f}$. Vậy $y = x^2$ có tiêu điểm $\left(0, \frac{1}{4}\right)$.
:::

::: check chk:con-parabola
1. Phép phóng to nào biến $y = 3x^2$ thành $y = x^2$? Kiểm tra trên điểm $(1, 3)$.
2. Đường elip $\frac{x^2}{9} + \frac{y^2}{4} = 1$ có đồng dạng với $\frac{x^2}{36} + \frac{y^2}{16} = 1$ không? Với $\frac{x^2}{4} + \frac{y^2}{1} = 1$ thì sao?
3. Tìm đường elip có đỉnh $(0, 0)$, tiêu điểm $(1, 0)$ và $a = 5$, và giá trị của $y^2$ tại $x = 1$.
4. Tìm tiêu điểm của $y^2 = 8x$ và của $y = \frac{x^2}{8}$.
:::
