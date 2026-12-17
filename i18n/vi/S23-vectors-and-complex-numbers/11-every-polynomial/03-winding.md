---
title: Vì sao định lý đúng
source: content/S23-vectors-and-complex-numbers/11-every-polynomial/03-winding.md
source_hash: "3dd0c346"
translator: agent
reviewed_by: ""
---

Mục này giải thích vì sao mọi đa thức đều có nghiệm, bằng một ý tưởng mà nhiều sách hiện đại sử dụng. Hãy đi một vòng quanh một đường tròn, và quan sát xem đa thức đưa đường đi đó tới đâu. Lời giải thích dùng hai sự kiện mà các tập sau sẽ chứng minh, và ta sẽ nói rõ chúng được dùng ở chỗ nào.

## Các đường tròn và ảnh của chúng

Lại xét $p(z) = z^3 - z + 1$. Cho $z$ đi một vòng ngược chiều kim đồng hồ quanh đường tròn $|z| = r$. Khi đó điểm $w = p(z)$ đi dọc theo một đường cong đóng trong một mặt phẳng thứ hai, đó là ảnh của đường tròn. @fig:fta-circles vẽ ba đường tròn, và @fig:fta-winding vẽ ảnh của chúng.

::: figure fig:fta-circles {fig=s23-fta-circles width=0.5}
Các đường tròn $|z| = 0.5$, $|z| = 1$ và $|z| = 2$, cùng ba nghiệm của $z^3 - z + 1$. Đường tròn nhỏ không chứa nghiệm nào bên trong, đường tròn giữa chứa hai nghiệm, và đường tròn lớn chứa ba nghiệm.
:::

::: figure fig:fta-winding {fig=s23-fta-winding width=1.0}
Ảnh $p(z)$ của ba đường tròn ở @fig:fta-circles qua $p(z) = z^3 - z + 1$, mỗi hình vẽ theo tỉ lệ riêng. Dấu chấm trên đường cong là điểm xuất phát $p(r)$, và mũi tên chỉ chiều đi. Đường cong đi quanh $0$ không lần nào ở (a), hai lần ở (b) và ba lần ở (c).
:::

Hãy đếm xem mỗi đường cong đi quanh điểm $0$ bao nhiêu lần. Ảnh nhỏ ở (a) nằm gần $p(0) = 1$, và nó không đi quanh $0$. Ảnh lớn ở (c) đi quanh $0$ ba lần, giống như ảnh của $z^3$. Ở giữa hai trường hợp đó, số lần thay đổi. Trong @fig:fta-circles, đường tròn $|z| = 1$ chứa hai nghiệm bên trong, và đường cong (b) đi quanh $0$ hai lần.

Số vòng đi quanh $0$ là [số vòng quấn]{.idx}. Để đo số này, hãy theo dõi acgumen của $w = p(z)$ dọc đường đi. Đừng nhảy lùi $2\pi$ khi [[argument|acgumen]] vượt qua $\pi$; hãy để nó tăng hoặc giảm một cách liên tục. Cuối đường đi, $w$ trở về điểm xuất phát, nên tổng độ thay đổi của acgumen là một bội nguyên của $2\pi$. Số vòng quấn là
$$ \frac{\text{tổng độ thay đổi acgumen của } p(z)}{2\pi}. $$ {#eq:fta-winding}
Số này chỉ được định nghĩa khi đường cong không đi qua $0$, vì $0$ không có acgumen. Các hình trong mục này được vẽ theo cách đó: máy tính cộng các thay đổi nhỏ của acgumen giữa 720 điểm của đường cong.

Có hai trường hợp không cần máy tính. Nếu $w = z^n$ và $z = r(\cos t + i\sin t)$ thì theo công thức De Moivre, $w = r^n(\cos nt + i\sin nt)$. Khi $t$ đi từ $0$ đến $2\pi$, acgumen $nt$ của $w$ tăng thêm $2\pi n$. Vậy $z^n$ quấn $n$ lần quanh $0$, và $a_n z^n$ với $a_n \ne 0$ cũng vậy. Nếu $w$ nằm trong một hình tròn không chứa $0$ thì acgumen của $w$ không thể quay trọn một vòng, và số vòng quấn bằng $0$.

## Các đường tròn nhỏ

Cho $p(z) = a_n z^n + \dots + a_1 z + a_0$ có bậc $n \ge 1$. Nếu $a_0 = 0$ thì $p(0) = 0$ và $0$ là một nghiệm. Vậy ta giả sử $a_0 \ne 0$.

::: lemma lem:fta-small (Các đường tròn nhỏ)
Cho $a_0 \ne 0$, đặt $L = |a_1| + |a_2| + \dots + |a_n|$, và cho $0 < r \le 1$ với $r L < |a_0|$. Trên đường tròn $|z| = r$, ảnh $p(z)$ luôn nằm trong hình tròn tâm $a_0$ bán kính $|a_0|$. Vậy số vòng quấn của ảnh bằng $0$.
:::

::: proof
Với $|z| = r \le 1$ ta có $|z^k| = r^k \le r$ khi $k \ge 1$. Theo bất đẳng thức tam giác cho số phức,
$$ |p(z) - a_0| = |a_n z^n + \dots + a_1 z| \le |a_n|\,r + \dots + |a_1|\,r = rL < |a_0|. $$
Vậy $p(z)$ nằm trong hình tròn. Điểm $0$ cách tâm một khoảng $|a_0|$, nên nó không nằm trong hình tròn.
:::

::: lean lem:fta-small
:::

## Các đường tròn lớn

Trên một đường tròn lớn, số hạng $a_n z^n$ lớn hơn tất cả các số hạng khác gộp lại.

::: lemma lem:fta-large (Các đường tròn lớn)
Đặt $M = |a_0| + |a_1| + \dots + |a_{n - 1}|$, và cho $R > 1$ với $R > \frac{M}{|a_n|}$. Khi đó trên đường tròn $|z| = R$,
$$ |p(z) - a_n z^n| < |a_n z^n|, $$ {#eq:fta-leash}
và ảnh $p(z)$ quấn $n$ lần quanh $0$.
:::

::: proof
Với $|z| = R > 1$ và $k \le n - 1$ ta có $|z^k| = R^k \le R^{n - 1}$. Vậy
$$ |p(z) - a_n z^n| \le |a_{n - 1}|\,R^{n - 1} + \dots + |a_0|\,R^{n - 1} = M R^{n - 1} < |a_n|\,R \cdot R^{n - 1} = |a_n z^n|. $$
Để tính số vòng quấn, đặt $u = a_n z^n$ và $w = p(z)$, và đặt $q = \frac{w}{u}$. Theo @eq:fta-leash, $|q - 1| < 1$, nên $q$ luôn nằm trong hình tròn tâm $1$ bán kính $1$. Hình tròn này không chứa $0$, nên số vòng quấn của $q$ bằng $0$. Acgumen của $w = u\,q$ bằng acgumen của $u$ cộng acgumen của $q$. Dọc đường đi, acgumen thứ nhất thay đổi $2\pi n$ và acgumen thứ hai thay đổi $0$. Vậy $w$ quấn $n$ lần quanh $0$.
:::

::: lean lem:fta-large
:::

@fig:fta-leash minh họa bổ đề với $z^3 - z + 1$ và $R = 2$. Hãy hình dung một người đi ba vòng quanh một cái cây theo đường tròn bán kính $8$, dắt theo một con chó bằng sợi dây dài nhiều nhất là $3$. Con chó luôn ở trong hình vành khăn giữa hai bán kính $5$ và $11$. Nó không thể đi qua cái cây, nên nó cũng đi ba vòng quanh cái cây.

::: figure fig:fta-leash {fig=s23-fta-leash width=0.5}
Trên $|z| = 2$, điểm $z^3$ đi ba vòng quanh đường tròn nét đứt bán kính $8$. Điểm $p(z) = z^3 - z + 1$ luôn cách nó không quá $|1 - z| \le 3$, tức là nằm trong hình vành khăn được tô màu, nên nó cũng quấn ba lần quanh $0$.
:::

## Từ không đến n

Bây giờ giả sử $p$ có bậc $n \ge 1$ và không có nghiệm nào. Khi đó không có đường cong ảnh nào đi qua $0$, và số vòng quấn $W(r)$ của ảnh của $|z| = r$ được định nghĩa với mọi $r > 0$. Theo @lem:fta-small, $W(r) = 0$ khi $r$ nhỏ. Theo @lem:fta-large, $W(r) = n \ge 1$ khi $r$ lớn. Vậy $W(r)$ thay đổi ở đâu đó giữa hai trường hợp này.

Nhưng số vòng quấn không thể thay đổi khi đường cong còn tránh xa $0$. Một thay đổi nhỏ của $r$ làm mỗi điểm của đường cong dịch đi một chút. Nếu mỗi điểm dịch đi ít hơn khoảng cách từ nó đến $0$, thì điểm mới $w'$ và điểm cũ $w$ thỏa mãn $|w' - w| < |w|$. Đây lại chính là sợi dây dắt chó của @lem:fta-large, với $w$ thay cho $a_n z^n$, nên hai đường cong có cùng số vòng quấn. Một số nguyên không thể nhảy thì giữ nguyên. Mâu thuẫn này cho thấy $p$ có nghiệm, và nó chứng minh @thm:fta-fundamental.

@fig:fta-jump cho thấy chỗ mà số vòng thay đổi đối với $z^3 - z + 1$. Với $r$ nhỏ hơn $0.869$ một chút, đường cong đi qua bên phải $0$. Tại $r = 0.869$, nó đi qua $0$: đường tròn đi qua hai nghiệm không thực. Với $r$ lớn hơn, đường cong đi qua bên trái $0$, và số vòng quấn đã đổi từ $0$ thành $2$.

::: figure fig:fta-jump {fig=s23-fta-jump width=1.0}
Ảnh của $|z| = r$ qua $z^3 - z + 1$, trong một khung nhỏ quanh $0$. (a) Với $r = 0.8$, điểm $0$ nằm ngoài các vòng. (b) Với $r = 0.869$, bằng môđun của hai nghiệm không thực, đường cong đi qua $0$. (c) Với $r = 0.95$, đường cong quấn hai lần quanh $0$.
:::

::: remark rem:fta-gaps (Những gì chứng minh để lại cho các tập sau)
Lập luận trên có hai chỗ hổng. Thứ nhất, nó cần một cách chọn acgumen liên tục dọc theo một đường cong đóng không đi qua $0$, để số vòng quấn được định nghĩa. Thứ hai, câu “mỗi điểm dịch đi ít hơn khoảng cách từ nó đến $0$” cần một khoảng cách nhỏ nhất dương từ đường cong đến $0$, chung cho mọi điểm. Một hàm số liên tục trên đường tròn chỉ nhận giá trị dương thì có giá trị nhỏ nhất dương, nhưng chứng minh điều này cần lý thuyết giới hạn. Tập N3 Giải tích thực chứng minh sự tồn tại của giá trị nhỏ nhất, còn N2 Giải tích nhiều biến và N5 Giải tích phức định nghĩa số vòng quấn một cách cẩn thận.
:::

Các hình vẽ còn gợi ý nhiều hơn định lý. Trong @fig:fta-winding, số vòng quấn bằng số nghiệm nằm trong đường tròn: $0$, $2$ và $3$. Điều này đúng với mọi đa thức và mọi đường tròn không đi qua một nghiệm nào. Đó là một trường hợp của nguyên lý acgumen trong N5 Giải tích phức.

::: check chk:fta-winding
1. Dùng @lem:fta-large để chỉ ra một bán kính $R$ sao cho ảnh của $|z| = R$ qua $z^2 - 3z + 1$ quấn hai lần quanh $0$.
2. Số vòng quấn của ảnh của $|z| = 1$ qua $p(z) = z^2 + 3$ bằng bao nhiêu? Hãy dùng @lem:fta-small.
3. Ảnh của $|z| = 2$ qua một đa thức $p$ quấn $4$ lần quanh $0$, và ảnh của $|z| = 1$ quấn một lần. Có bao nhiêu nghiệm của $p$ có môđun nằm giữa $1$ và $2$?
:::
