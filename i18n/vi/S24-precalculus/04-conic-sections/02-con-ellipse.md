---
title: "Đường elip"
source: content/S24-precalculus/04-conic-sections/02-con-ellipse.md
source_hash: "cdf5d8c5"
translator: agent
reviewed_by: ""
---

Một người làm vườn muốn có một luống hoa hình bầu dục cắm hai cọc xuống đất và buộc hai đầu một sợi dây vào chúng. Sợi dây dài hơn khoảng cách giữa hai cọc. Với một chiếc que tì vào sợi dây và giữ cho dây luôn căng, người làm vườn đi một vòng quanh hai cọc, và chiếc que vạch một hình bầu dục trên đất. Mọi điểm của hình bầu dục có cùng một tính chất: tổng khoảng cách từ nó đến hai cọc bằng chiều dài sợi dây.

## Định nghĩa

::: definition def:con-ellipse (Đường elip)
Cho $F_1$ và $F_2$ là hai điểm của mặt phẳng cách nhau một khoảng $2c$, và cho $a > c$. **Đường elip** với các tiêu điểm $F_1$ và $F_2$ và hằng số $2a$ là tập các điểm $P$ với
$$ PF_1 + PF_2 = 2a. $$
Các điểm $F_1$ và $F_2$ là các tiêu điểm của đường elip. Mỗi điểm là một **tiêu điểm**.
:::

Điều kiện $a > c$ là cần thiết. Nếu $2a = 2c$, các điểm với $PF_1 + PF_2 = 2c$ tạo thành đoạn thẳng $F_1F_2$, theo bất đẳng thức tam giác của S12. Nếu $2a < 2c$, không có điểm nào như vậy cả. Nếu $c = 0$, hai tiêu điểm là một điểm $F$, và đường elip là đường tròn tâm $F$ bán kính $a$.

@fig:con-string minh họa phương pháp này trên giấy. Để tìm một phương trình, đặt các tiêu điểm trên trục $x$, tại $F_1 = (-c, 0)$ và $F_2 = (c, 0)$, sao cho trung điểm của $F_1F_2$ là gốc tọa độ.

::: figure fig:con-string {fig=s24-con-string width=0.75}
Phương pháp của người làm vườn với hai chiếc đinh ghim $F_1$ và $F_2$ và một sợi chỉ dài 6 buộc vào chúng. Một chiếc bút chì tại $P$ giữ cho sợi chỉ căng, nên $PF_1 + PF_2 = 6$ tại mọi điểm mà nó vẽ.
:::

::: theorem thm:con-ellipse-equation (Phương trình của đường elip)
Cho $0 \le c < a$ và $b = \sqrt{a^2 - c^2}$. Đường elip với các tiêu điểm $(\pm c, 0)$ và hằng số $2a$ là đường cong
$$ \frac{x^2}{a^2} + \frac{y^2}{b^2} = 1. $$
Với một điểm $(x, y)$ của nó, các khoảng cách đến các tiêu điểm là $PF_1 = a + \frac{c}{a}x$ và $PF_2 = a - \frac{c}{a}x$.
:::

::: proof
Cho $P = (x, y)$, và viết $r_1 = PF_1$ và $r_2 = PF_2$. Theo công thức khoảng cách, $r_1^2 = (x + c)^2 + y^2$ và $r_2^2 = (x - c)^2 + y^2$. Trừ cho nhau, hầu hết các số hạng triệt tiêu:
$$ r_1^2 - r_2^2 = 4cx. $$

Trước hết cho $P$ nằm trên đường elip, nên $r_1 + r_2 = 2a$. Vì $r_1^2 - r_2^2 = (r_1 + r_2)(r_1 - r_2)$, ta được $r_1 - r_2 = \frac{4cx}{2a} = \frac{2c}{a}x$. Cộng và trừ đẳng thức này với $r_1 + r_2 = 2a$ cho $r_1 = a + \frac{c}{a}x$ và $r_2 = a - \frac{c}{a}x$. Bây giờ bình phương đẳng thức thứ nhất:
$$ (x + c)^2 + y^2 = a^2 + 2cx + \frac{c^2}{a^2}x^2. $$
Các số hạng $2cx$ triệt tiêu, và phần còn lại là $x^2\left(1 - \frac{c^2}{a^2}\right) + y^2 = a^2 - c^2$, tức là $\frac{b^2}{a^2}x^2 + y^2 = b^2$. Chia cho $b^2$.

Ngược lại, cho $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$. Khi đó $x^2 \le a^2$, nên $|x| \le a$, và $y^2 = b^2 - \frac{b^2}{a^2}x^2$. Thay vào, dùng $b^2 = a^2 - c^2$:
$$ r_1^2 = x^2 + 2cx + c^2 + a^2 - c^2 - \frac{a^2 - c^2}{a^2}x^2 = \frac{c^2}{a^2}x^2 + 2cx + a^2 = \left(a + \frac{c}{a}x\right)^2. $$
Vì $|x| \le a$ và $c < a$, ta có $\frac{c}{a}|x| < a$, nên $a + \frac{c}{a}x > 0$ và $r_1 = a + \frac{c}{a}x$. Tương tự $r_2 = a - \frac{c}{a}x$, và $r_1 + r_2 = 2a$.
:::

Chứng minh gồm hai nửa, và cả hai đều cần thiết. Nửa thứ nhất chỉ ra rằng mọi điểm của đường elip thỏa mãn phương trình. Nửa thứ hai chỉ ra rằng mọi nghiệm của phương trình là một điểm của đường elip, nên phương trình không có điểm thừa. Phép bình phương có thể thêm nghiệm, như trong S17, và chiều ngược lại là phép kiểm tra rằng điều đó đã không xảy ra.

## Các thành phần của đường elip

Phương trình $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$ không đổi khi thay $x$ bằng $-x$, hay $y$ bằng $-y$. Vậy đường elip đối xứng qua cả hai trục và qua gốc tọa độ, là tâm của nó. Nó gặp trục $x$ tại các đỉnh $(\pm a, 0)$ và trục $y$ tại $(0, \pm b)$. Đoạn thẳng từ $(-a, 0)$ đến $(a, 0)$ là **trục lớn**, có độ dài $2a$, và đoạn thẳng từ $(0, -b)$ đến $(0, b)$ là trục nhỏ, có độ dài $2b$. Các số $a$ và $b$ là các bán trục. Các tiêu điểm nằm trên trục lớn.

Ba số $a$, $b$ và $c$ liên hệ với nhau bởi $a^2 = b^2 + c^2$, và @fig:con-ellipse-parts cho thấy lý do. Đầu mút $(0, b)$ của trục nhỏ cách đều hai tiêu điểm, nên mỗi khoảng cách bằng $a$. Khi đó tam giác vuông có các đỉnh $(0, 0)$, $(c, 0)$ và $(0, b)$ có cạnh huyền $a$, và định lý Pythagore cho $b^2 + c^2 = a^2$. Nói bằng lời: khoảng cách từ đầu mút của trục nhỏ đến một tiêu điểm bằng bán trục lớn.

::: figure fig:con-ellipse-parts {fig=s24-con-ellipse-parts width=0.8}
Đường elip $\frac{x^2}{25} + \frac{y^2}{9} = 1$, với trục lớn (nét đậm) từ $(-5, 0)$ đến $(5, 0)$, trục nhỏ từ $(0, -3)$ đến $(0, 3)$, và các tiêu điểm $(\pm 4, 0)$. Tam giác vuông tô bóng có các cạnh góc vuông $b$ và $c$ và cạnh huyền $a$.
:::

::: example ex:con-ellipse-read (Đọc một đường elip)
Phác họa $9x^2 + 25y^2 = 225$ và tìm các tiêu điểm của nó. Chia cho 225: $\frac{x^2}{25} + \frac{y^2}{9} = 1$. Vậy $a = 5$ và $b = 3$, các đỉnh là $(\pm 5, 0)$ và các đầu mút của trục nhỏ là $(0, \pm 3)$. Khi đó $c^2 = 25 - 9 = 16$, nên các tiêu điểm là $(\pm 4, 0)$. Đây là đường elip của @fig:con-ellipse-parts. Kiểm tra: điểm $(4, \frac{9}{5})$ nằm trên đường cong, vì $\frac{16}{25} + \frac{81}{25 \cdot 9} = \frac{16}{25} + \frac{9}{25} = 1$. Các khoảng cách từ nó đến các tiêu điểm là $\frac{9}{5}$ và $\sqrt{64 + \frac{81}{25}} = \frac{41}{5}$, có tổng bằng $10 = 2a$.
:::

::: example ex:con-ellipse-upright (Một đường elip đứng)
Phương trình $\frac{x^2}{4} + \frac{y^2}{13} = 1$ có mẫu số lớn hơn nằm dưới $y^2$. Vậy trục lớn nằm trên trục $y$, từ $(0, -\sqrt{13})$ đến $(0, \sqrt{13})$, và các bán trục là $a = \sqrt{13}$ và $b = 2$. Khi đó $c^2 = 13 - 4 = 9$, và các tiêu điểm là $(0, \pm 3)$. Vai trò của $x$ và $y$ được hoán đổi, và các tiêu điểm luôn nằm trên trục dài hơn.
:::

::: example ex:con-ellipse-find (Tìm phương trình)
Tìm đường elip có các tiêu điểm $(\pm 3, 0)$ và đi qua $(0, 4)$. Điểm $(0, 4)$ là đầu mút của trục nhỏ, nên $b = 4$, và $a^2 = b^2 + c^2 = 16 + 9 = 25$. Đường elip là $\frac{x^2}{25} + \frac{y^2}{16} = 1$, với hằng số $2a = 10$: người làm vườn cần một sợi dây dài 10 mét và hai cọc cách nhau 6 mét.
:::

::: pitfall pit:con-ellipse-sign (Dấu trong $c^2 = a^2 - b^2$)
Với một đường elip, tiêu điểm nằm bên trong đường cong, nên $c < a$, và $c^2 = a^2 - b^2$. Viết $c^2 = a^2 + b^2$ đặt các tiêu điểm ra ngoài đường elip. Trong @ex:con-ellipse-read nó sẽ cho $c = \sqrt{34} \approx 5.8$, vượt quá đỉnh $(5, 0)$. Một phép thử nhanh là tam giác của @fig:con-ellipse-parts: $a$ là cạnh huyền của nó, nên $a$ là số lớn nhất trong ba số.
:::

Một đường elip là một đường tròn bị kéo giãn theo một hướng. Phép co giãn $(x, y) \mapsto \left(x, \frac{b}{a}y\right)$ của @sec:nfo-transformations biến đường tròn $x^2 + y^2 = a^2$ thành $x^2 + \left(\frac{a}{b}y\right)^2 = a^2$, tức là $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$. Đường elip là đường tròn khi $b = a$, tức là khi $c = 0$ và hai tiêu điểm trùng nhau.

## Các mặt cầu Dandelin

Bây giờ ta có hai loại đường elip: các nhát cắt kín của một mặt nón trong @sec:con-slices, và các đường cong của người làm vườn. Năm 1822, Germinal Dandelin, một nhà toán học làm việc ở Bỉ, đã tìm ra một chứng minh rằng chúng là một, mà hoàn toàn không cần phương trình. Chứng minh cần một sự kiện về mặt cầu: các đoạn tiếp tuyến kẻ từ một điểm $P$ nằm ngoài một mặt cầu đều có cùng độ dài. Thật vậy, nếu $PT$ tiếp xúc với mặt cầu tại $T$, bán kính $OT$ vuông góc với $PT$, và định lý Pythagore cho $PT^2 = PO^2 - r^2$. Điều này như nhau với mọi tiếp tuyến kẻ từ $P$, như trong @thm:cir-equal-tangents cho đường tròn. @fig:con-dandelin vẽ hai mặt cầu của chứng minh.

::: figure fig:con-dandelin {fig=s24-con-dandelin width=0.6}
Các mặt cầu Dandelin cho một nhát cắt với độ nghiêng $20^\circ$ của một mặt nón có nửa góc ở đỉnh $30^\circ$, nhìn từ bên cạnh. Mặt cầu nhỏ tiếp xúc với mặt phẳng tại $F_1$ và mặt cầu lớn tại $F_2$. Mỗi mặt cầu tiếp xúc với mặt nón dọc theo một đường tròn, ở đây nhìn theo cạnh thành một dây cung nằm ngang vẽ nét đứt.
:::

::: proposition prop:con-dandelin (Các mặt cầu Dandelin)
Một nhát cắt kín của một mặt nón bởi một mặt phẳng là một đường elip. Các tiêu điểm của nó là những điểm mà hai mặt cầu nằm trong mặt nón, mỗi mặt cầu tiếp xúc với mặt nón và với mặt phẳng, tiếp xúc với mặt phẳng.
:::

::: proof
Cho mặt phẳng cắt mặt nón theo một đường cong kín. Một mặt cầu có tâm nằm trên trục tiếp xúc với mặt nón dọc theo một đường tròn nằm ngang. Cho một mặt cầu như vậy lớn dần ở bên dưới mặt phẳng cho đến khi nó cũng tiếp xúc với mặt phẳng, tại một điểm $F_1$, và cho một mặt cầu thứ hai lớn dần ở bên trên mặt phẳng cho đến khi nó tiếp xúc với mặt phẳng tại $F_2$, như trong @fig:con-dandelin. Cho hai mặt cầu tiếp xúc với mặt nón dọc theo các đường tròn $K_1$ và $K_2$.

Lấy một điểm $P$ bất kỳ của nhát cắt, và vẽ đường sinh của mặt nón qua $P$. Nó gặp $K_1$ tại một điểm $Q_1$ và $K_2$ tại $Q_2$, và $P$ nằm giữa chúng. Các đoạn $PF_1$ và $PQ_1$ đều tiếp xúc với mặt cầu dưới, $PF_1$ vì nó nằm trong mặt phẳng tiếp xúc và $PQ_1$ vì nó nằm dọc theo mặt nón. Vậy $PF_1 = PQ_1$, và tương tự $PF_2 = PQ_2$. Khi đó
$$ PF_1 + PF_2 = PQ_1 + PQ_2 = Q_1Q_2. $$
Độ dài $Q_1Q_2$ là khoảng cách dọc theo một đường sinh giữa hai đường tròn nằm ngang, và nó như nhau với mọi đường sinh. Vậy $PF_1 + PF_2$ như nhau với mọi điểm $P$ của nhát cắt.
:::

Chứng minh này giải thích điểm $D$ kỳ lạ của @pit:con-circle-only. Các tiêu điểm của nhát cắt là nơi các mặt cầu tiếp xúc với mặt phẳng, và chúng không liên quan gì đến trục của mặt nón.

::: check chk:con-ellipse
1. Tìm các đỉnh, các đầu mút của trục nhỏ và các tiêu điểm của $4x^2 + y^2 = 16$.
2. Tìm phương trình của đường elip có các tiêu điểm $(\pm 5, 0)$ và các đỉnh $(\pm 13, 0)$.
3. Một điểm $P$ của đường elip $\frac{x^2}{25} + \frac{y^2}{9} = 1$ có $x = 2.5$. Nó cách mỗi tiêu điểm bao xa?
4. Hai cọc cách nhau 8 mét, và sợi dây dài 10 mét. Luống hoa rộng bao nhiêu?
:::
