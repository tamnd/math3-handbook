---
title: "Đường cycloid"
source: content/N24-integral-equations/04-abel-radon/05-abeq-tautochrone.md
source_hash: "5dfa6b7b"
translator: agent
reviewed_by: ""
---

Ta trở lại với hạt cườm. Một *máng trượt* được cho bởi một hàm $x$ liên tục tuyệt đối trên $[0, H]$. Điểm của máng trượt ở độ cao $y$ là $(x(y), y)$. Độ dài lên đến độ cao $y$ và thời gian trượt xuống là
$$ S(y) = \int_0^y \sqrt{1 + x'(\eta)^2} \, d\eta , \qquad T(h) = \int_0^h \frac{S'(y)}{\sqrt{2g(h - y)}} \, dy . $$ {#eq:abeq-slide-time}
Vậy $S$ liên tục tuyệt đối, $S(0) = 0$, và $S' = \sqrt{1 + x'^2} \ge 1$ hầu khắp nơi. Theo @thm:abeq-inversion với $\alpha = \frac12$ và $f = \sqrt{2g} \, T$, hàm $T$ xác định $S'$ hầu khắp nơi. Ngược lại, một hàm $T$ là thời gian của một máng trượt với hầu khắp độ cao khi và chỉ khi @eq:abeq-descent có một nghiệm $S' \in L^1$ với $S' \ge 1$. Khi đó có thể lấy $x' = \sqrt{S'^2 - 1}$.

::: example ex:abeq-straight (Thời gian là một bội của căn của độ cao)
Cho $T(h) = c \sqrt h$. Khi đó $f(t) = c \sqrt{2g} \, \sqrt t$, và theo @ex:abeq-powers, nghiệm là hằng số $S' = c \sqrt{\frac g2}$. Vậy $x'$ có độ lớn không đổi, và một máng trượt với $x'$ liên tục là một đường thẳng. Góc $\vartheta$ của đường thẳng này với mặt đất thỏa mãn $\frac{1}{\sin \vartheta} = c \sqrt{\frac g2}$. Muốn vậy cần có $c \ge \sqrt{2/g}$, và với $c = \sqrt{2/g}$ hạt rơi thẳng xuống.

Với $g = 9.81$, số $c$ nhỏ nhất là $0.4515$. Với $c = 0.8$, ta được $S' = 1.7718$ và $\vartheta = 34.4^\circ$.
:::

::: definition def:abeq-tautochrone (Đường đẳng thời) {lean="none: Mathlib không có đường cong loại này"}
Một máng trượt trên $[0, H]$ là một **đường đẳng thời** (tautochrone) nếu $T(h)$ là cùng một số với mọi $h \in (0, H]$.
:::

Từ tautochrone là tiếng Hy Lạp và có nghĩa là “cùng một thời gian”.

::: theorem thm:abeq-tautochrone (Đường đẳng thời là một đường cycloid) {lean="none: Mathlib không có phương trình Abel"}
Cho $x$ là một máng trượt trên $[0, H]$ và cho $T_0 > 0$. Đặt $R = \frac{g T_0^2}{\pi^2}$, nên $T_0 = \pi \sqrt{\frac Rg}$.

1. Ta có $T(h) = T_0$ với mọi $h \in (0, H]$ khi và chỉ khi
$$ S(y)^2 = \frac{8 g T_0^2}{\pi^2} \, y = 8Ry \qquad \text{với } 0 \le y \le H . $$ {#eq:abeq-tautochrone-length}
Trong trường hợp này $H \le 2R$, và $x'(y)^2 = \frac{2R - y}{y}$ với hầu khắp $y$.
2. Nếu ngoài ra $x'$ liên tục trên $(0, H]$, thì máng trượt là một cung của đường cycloid
$$ x = \pm R (\varphi + \sin \varphi) + x(0) , \qquad y = R (1 - \cos \varphi) , \qquad 0 \le \varphi \le \varphi_H \le \pi . $$ {#eq:abeq-cycloid}
Ngược lại, mỗi cung như vậy là một đường đẳng thời với thời gian $\pi \sqrt{\frac Rg}$.
:::

::: proof
*Phần 1.* Cho $T(h) = T_0$ với mọi $h \in (0, H]$. Khi đó $f = \sqrt{2g} \, T_0$ là hằng số, và @eq:abeq-smooth-data cho $S'(y) = \frac{\sqrt{2g} \, T_0}{\pi \sqrt y}$ với hầu khắp $y$. Lấy tích phân rồi bình phương, ta được @eq:abeq-tautochrone-length. Ngược lại, @eq:abeq-tautochrone-length cho $S'(y) = \sqrt{\frac{2R}{y}}$ với $y > 0$, và với mọi $h \in (0, H]$,
$$ T(h) = \sqrt{\frac Rg} \int_0^h \frac{dy}{\sqrt{y (h - y)}} = \sqrt{\frac Rg} \; B \big( \tfrac12, \tfrac12 \big) = \pi \sqrt{\frac Rg} = T_0 . $$
Từ $1 + x'^2 = S'^2 = \frac{2R}{y}$, ta được $x'^2 = \frac{2R - y}{y}$ hầu khắp nơi. Đại lượng này không âm, nên $H \le 2R$.

*Phần 2.* Hàm $x'$ liên tục trên $(0, H]$ và khác 0 với $y < 2R$. Vậy $x'$ không đổi dấu ở đó, giả sử dấu là $+$. Với $0 < \varphi \le \varphi_H$, đặt $y = R(1 - \cos \varphi)$, trong đó $\varphi_H \in (0, \pi]$ ứng với $y = H$. Khi đó
$$ \frac{dx}{d\varphi} = \sqrt{\frac{2R - y}{y}} \; \frac{dy}{d\varphi} = \sqrt{\frac{1 + \cos \varphi}{1 - \cos \varphi}} \; R \sin \varphi = R (1 + \cos \varphi) , $$
vì $\sin \varphi = \sqrt{(1 - \cos \varphi)(1 + \cos \varphi)}$. Từ đó $x = R(\varphi + \sin \varphi) + x(0)$. Ngược lại, trên một cung như vậy $x'(y)^2 = \frac{2R - y}{y}$, nên $S'(y) = \sqrt{2R/y}$ và $S(y)^2 = 8Ry$. Bây giờ dùng phần 1.
:::

Đường cycloid do một điểm của một đường tròn bán kính $R$ vẽ ra, khi đường tròn này lăn ở phía dưới đường thẳng $y = 2R$. Tại $y = 2R$, cung có tiếp tuyến thẳng đứng, và quãng đường từ đó đến mặt đất có độ dài $S(2R) = 4R$. Với $R = 1$ mét, thời gian là $1.0030$ giây từ mỗi độ cao. Nếu muốn thời gian là 1 giây, thì $R = \frac{g}{\pi^2} = 0.9940$ mét, và máng trượt cao nhiều nhất $1.988$ mét.

Cơ học cho ta một lý do vì sao các thời gian bằng nhau. Gọi $s(t)$ là độ dài còn lại phía trước hạt tại thời điểm $t$. Trên đường cycloid, độ cao của hạt là $y = \frac{s^2}{8R}$ theo @eq:abeq-tautochrone-length, nên định luật bảo toàn năng lượng là
$$ \frac12 \Big( \frac{ds}{dt} \Big)^2 + \frac{g}{8R} \, s^2 = gh . $$
Lực dọc theo sợi dây cho $s'' = -\frac{g}{4R} \, s$. Đây là phương trình của một vật nặng gắn vào một lò xo, và hạt xuất phát từ trạng thái đứng yên tại $s(0) = S(h)$. Vậy hạt chuyển động theo $s(t) = S(h) \cos \frac{\pi t}{2T_0}$, và chu kỳ dao động của một lò xo không phụ thuộc vào biên độ. Độ cao là $y(t) = h \cos^2 \frac{\pi t}{2T_0}$, và @fig:abeq-cycloid ở đầu chương cho thấy độ cao này với ba hạt.

::: pitfall pit:abeq-folded (Thời gian không cho biết hướng)
Nếu không giả thiết $x'$ liên tục, thì đường cycloid không phải là lời giải duy nhất. Tích phân @eq:abeq-slide-time chỉ chứa $x'^2$. Vậy ta có thể lấy đối xứng phần của máng trượt nằm phía trên một độ cao bất kỳ, và ta có thể làm như vậy ở nhiều độ cao. Khi đó hạt đi qua đi lại, và vẫn cần cùng một thời gian. Hàm $T$ xác định độ dài $S(y)$, chứ không xác định đường cong.
:::

::: check chk:abeq-tautochrone
1. Số $R$ phải thay đổi thế nào nếu muốn thời gian $T_0$ dài gấp đôi?
2. Có máng trượt nào trên $[0, H]$ với $T(h) = ch$ và $c > 0$ không?
3. Sau phần nào của thời gian $T_0$ thì một hạt trên đường cycloid đi được một nửa quãng đường của nó?
:::
