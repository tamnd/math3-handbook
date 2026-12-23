---
title: "Các đường thẳng của mặt bậc ba Fermat"
source: content/G7-algebraic-varieties/11-cubic-surfaces/01-cubs-opening.md
source_hash: "45caf225"
translator: agent
reviewed_by: ""
---

## Một mặt có nhiều đường thẳng

Những đường thẳng nào nằm trên mặt
$$ x^3 + y^3 + z^3 + w^3 = 0 $$ {#eq:cubs-fermat}
trong $\mathbb{P}^3$? Một đường rất dễ thấy. Nếu $y = -x$ và $w = -z$, thì các lập phương triệt tiêu nhau theo từng cặp. Vậy đường thẳng gồm các điểm $[s : -s : t : -t]$ nằm trên mặt. Còn có những cách khác để các lập phương triệt tiêu nhau. Ta có thể ghép $x$ với $z$ hoặc với $w$. Và ta có thể dùng các căn bậc ba khác: nếu $\omega^3 = 1$ và $x = -\omega y$, thì cũng có $x^3 + y^3 = 0$.

Cho $\operatorname{char} k \ne 3$. Khi đó phương trình $\omega^3 = 1$ có ba nghiệm trong $k$. Với cách ghép $x$ với $y$ và $z$ với $w$, ta được các đường thẳng
$$ x + \omega y = z + \omega' w = 0 , \qquad \omega^3 = \omega'^3 = 1 . $$ {#eq:cubs-fermat-lines}
Đó là $3 \cdot 3 = 9$ đường thẳng. Hai cách ghép còn lại, mỗi cách cho $9$ đường thẳng (@fig:cubs-opening). Một đường thẳng của cách ghép này không phải là đường thẳng của cách ghép khác: trên đường thẳng @eq:cubs-fermat-lines các tọa độ $x$ và $z$ độc lập, và $x$ và $w$ cũng vậy. Tổng cộng ta đã tìm được $27$ đường thẳng.

::: figure fig:cubs-opening {fig=g7-cubs-opening width=0.95}
Ba cách ghép cặp bốn biến, và chín đường thẳng của mỗi cách. Mỗi ô ứng với đường thẳng có $\omega$ và $\omega'$ đã cho, trong đó $\zeta$ là một căn bậc ba của $1$ khác $1$. Ba ô được đánh dấu là các đường thẳng thực.
:::

::: proposition prop:cubs-fermat (Các đường thẳng của mặt bậc ba Fermat) {lean="none: the 27 lines of the Fermat cubic need the solution of the equations of a line in the surface over k with char k not 3, a computation that Mathlib does not give as a short proof"}
Cho $\operatorname{char} k \ne 3$. Mặt $x^3 + y^3 + z^3 + w^3 = 0$ chứa đúng $27$ đường thẳng: các đường thẳng @eq:cubs-fermat-lines và các đường thẳng của hai cách ghép còn lại.
:::

::: proof
Cho $L$ là một đường thẳng trên mặt. Trên $L$ các tọa độ là các dạng tuyến tính $x, y, z, w \in k[s, t]$ sinh ra không gian hai chiều gồm mọi dạng tuyến tính, và $x^3 + y^3 = -(z^3 + w^3)$.

*Trường hợp thứ nhất: $x^3 + y^3 = 0$ trên $L$.* Dạng này là tích của ba nhân tử $x + \omega y$. Vậy một trong các nhân tử đó bằng $0$ trên $L$. Điều tương tự đúng với $z^3 + w^3$. Vậy $L$ là một trong các đường thẳng @eq:cubs-fermat-lines.

*Trường hợp thứ hai: $x^3 + y^3 \ne 0$ trên $L$.* Trước hết ta chứng tỏ rằng $x$ và $y$ độc lập. Nếu không, cả hai là bội của một dạng tuyến tính $g$. Khi đó ba nhân tử $z + \omega' w$ chia hết một bội của $g^3$, nên chúng là các bội của $g$. Vậy $z$ và $w$ cũng là các bội của $g$, và bốn tọa độ không sinh ra cả không gian. Điều này mâu thuẫn.

Vậy $z = \alpha x + \beta y$ và $w = \gamma x + \delta y$ với các hằng số. Ta so sánh các hệ số trong $x^3 + y^3 + z^3 + w^3 = 0$ và chia cho $3$ ở những chỗ có thể:
$$ \alpha^3 + \gamma^3 = -1 , \quad \alpha^2\beta + \gamma^2\delta = 0 , \quad \alpha\beta^2 + \gamma\delta^2 = 0 , \quad \beta^3 + \delta^3 = -1 . $$ {#eq:cubs-fermat-system}
Giả sử không hằng số nào trong bốn hằng số bằng $0$. Hai phương trình ở giữa cho $\alpha/\beta = \gamma/\delta$. Vậy $z$ và $w$ tỉ lệ với nhau, và $z^3 + w^3$ là một hằng số nhân với một lập phương. Nhưng $x^3 + y^3$ có ba nhân tử khác nhau. Vậy có một hằng số bằng $0$. Nếu $\beta = 0$ thì $\delta^3 = -1$, nên $\gamma = 0$ và $\alpha^3 = -1$. Khi đó $z = \alpha x$ và $w = \delta y$, và $L$ là một đường thẳng của cách ghép $x$ với $z$. Trường hợp $\gamma = 0$ cũng vậy. Nếu $\alpha = 0$ hoặc $\delta = 0$, thì tương tự $\alpha = \delta = 0$ và $\beta^3 = \gamma^3 = -1$. Vậy $L$ là một đường thẳng của cách ghép $x$ với $w$.
:::

Trên $\mathbb{R}$ căn bậc ba duy nhất của $1$ là $1$. Vậy chỉ có ba trong $27$ đường thẳng là thực, mỗi cách ghép một đường. Nhưng ta vẫn thấy một phần của quy luật: hai đường bất kỳ trong ba đường thẳng này cắt nhau. Chẳng hạn $x + y = z + w = 0$ và $x + z = y + w = 0$ cắt nhau tại $[1 : -1 : -1 : 1]$. Cả ba đường nằm trong mặt phẳng $x + y + z + w = 0$.

Chứng minh đã dùng phương trình đặc biệt này. Với một mặt bậc ba khác ta không có công thức nào cho các đường thẳng. Phải chăng con số $27$ là nét riêng của phương trình này? Các mục sau đây cho thấy là không.

::: check chk:cubs-opening
1. Hãy cho tọa độ của các điểm trên ba đường thẳng thực.
2. Những đường thẳng nào của mặt đi qua điểm $[1 : -1 : 0 : 0]$? Chúng nằm trong mặt phẳng nào?
3. Mặt @eq:cubs-fermat là gì trong đặc số $3$, và nó chứa bao nhiêu đường thẳng?
:::
