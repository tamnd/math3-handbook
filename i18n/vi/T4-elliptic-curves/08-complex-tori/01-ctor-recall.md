---
title: "Từ N5 đến số học"
source: content/T4-elliptic-curves/08-complex-tori/01-ctor-recall.md
source_hash: "022a49d3"
translator: agent
reviewed_by: ""
---

Mục này nhắc lại các kết quả của N5 về dàn và $\wp$, và chỉ ra vì sao quy tắc dây cung của Chương 2 chính là phép cộng trên mặt xuyến.

## Dàn và đường cong của nó

Một dàn $\Lambda = \mathbb{Z}\omega_1 + \mathbb{Z}\omega_2$ được sinh bởi hai số phức độc lập tuyến tính trên $\mathbb{R}$ (@def:ell-lattice). Hàm Weierstrass của nó $\wp(z) = \wp(z; \Lambda)$ là tổng trong @def:ell-wp. Hàm này chẵn, có các chu kỳ $\Lambda$, và các cực điểm duy nhất của nó là các cực điểm kép tại các điểm của $\Lambda$.

Các bất biến của nó là $g_2(\Lambda) = 60G_4$ và $g_3(\Lambda) = 140G_6$, với $G_k$ lấy từ @def:ell-eisenstein. Theo @eq:ell-differential-equation,
$$ \wp'(z)^2 = 4\wp(z)^3 - g_2\wp(z) - g_3 . $$
Vậy điểm $(\wp(z), \wp'(z))$ nằm trên đường cong
$$ E_\Lambda : \ Y^2 = 4X^3 - g_2X - g_3 , $$ {#eq:ctor-lattice-curve}
là đường cong eliptic của @def:ell-elliptic-curve, với điểm $O$ ở vô cực. Biệt thức $g_2^3 - 27g_3^2$ của nó khác $0$ theo @prop:ell-distinct-roots.

Đặt $Y = 2y$ biến $E_\Lambda$ thành $y^2 = x^3 + ax + b$ với $a = -g_2/4$, $b = -g_3/4$. Biệt thức $-16(4a^3 + 27b^2)$ của nó (@def:glaw-discriminant) bằng $-16(-g_2^3/16 + 27g_3^2/16) = g_2^3 - 27g_3^2$.

Ánh xạ $\Phi(z) = (\wp(z), \wp'(z))$ với $z \notin \Lambda$, cùng $\Phi(0) = O$, là một song ánh từ $\mathbb{C}/\Lambda$ lên $E_\Lambda$ (@prop:ell-torus-curve). Mặt xuyến là hình bình hành có các cạnh đối diện được dán với nhau (@def:ell-torus), và @fig:ctor-torus dán nó trong không gian.

::: figure fig:ctor-torus {fig=t4-ctor-torus width=0.95}
Trái: một hình bình hành chu kỳ với các cạnh $\omega_1$ và $\omega_2$. Hai cạnh đánh dấu một mũi tên được dán với nhau, và hai cạnh đánh dấu hai mũi tên cũng vậy. Giữa: dán cặp thứ nhất cho một hình trụ. Phải: dán hai đầu của hình trụ cho một mặt xuyến trong không gian, với hai đường tròn được đánh dấu đến từ các cạnh của hình bình hành.
:::

## Phép cộng là quy tắc dây cung

Theo @eq:ell-group-law, $\Phi(z + w) = \Phi(z) + \Phi(w)$ với luật dây cung và tiếp tuyến. N5 đã chứng minh điều này qua định lý cộng (@thm:ell-addition). Sau đây là lý do, nói bằng ngôn ngữ của Chương 2.

Lấy một đường thẳng $Y = mX + c$. Một điểm $\Phi(z)$ với $z \notin \Lambda$ nằm trên nó đúng khi $h(z) = \wp'(z) - m\wp(z) - c$ triệt tiêu. Hàm $h$ là hàm eliptic, và các cực điểm duy nhất của nó là các cực điểm bội ba tại các điểm của $\Lambda$. Vậy nó có cấp 3, và theo @thm:ell-zeros-poles nó có ba không điểm $z_1, z_2, z_3$ trong một hình bình hành chu kỳ, tính cả bội. Một không điểm kép là một điểm mà tại đó đường thẳng tiếp xúc với đường cong. Theo hệ thức Abel (@thm:ell-abel),
$$ z_1 + z_2 + z_3 \in \Lambda . $$ {#eq:ctor-collinear}
Một đường thẳng đứng cắt $E_\Lambda$ tại $\Phi(z)$, $\Phi(-z)$ và $O = \Phi(0)$, nên @eq:ctor-collinear đúng với mọi đường thẳng.

Bây giờ hãy so sánh với @def:glaw-group. Với $P = \Phi(z)$ và $Q = \Phi(w)$, điểm thứ ba $P * Q$ trên đường thẳng qua chúng là $\Phi(-z - w)$. Điểm thứ ba trên đường thẳng qua $O$ và $\Phi(u)$ là $\Phi(-u)$. Do đó
$$ P + Q = O * (P * Q) = \Phi(z + w) . $$
Các phép đổi biến $Y = 2y$ cho dạng rút gọn, và $Y = 2y + a_1x + a_3$ trong trường hợp tổng quát, biến đường thẳng thành đường thẳng và giữ cố định $O$. Vậy điều tương tự đúng trên mọi dạng Weierstrass (@fig:ctor-addition).

::: figure fig:ctor-addition {fig=t4-ctor-addition width=0.95}
Phép cộng trong hai bức hình, cho $y^2 + y = x^3 - x$ ở dạng dàn của nó. Trái: các điểm $z_P$, $z_Q$ và $z_P + z_Q$ trong hình bình hành chu kỳ, cùng các vectơ được cộng. Phải: các điểm thực $P$, $Q$ và điểm thứ ba $P * Q$ trên dây cung của chúng, và $P + Q$ là điểm đối xứng của $P * Q$.
:::

Vì $\wp$ chẵn và $\wp'$ lẻ, $\Phi(-z) = (\wp(z), -\wp'(z))$ là điểm đối xứng $-P$ của $P = \Phi(z)$.

Điều chương này thêm vào là con đường quay lại, từ một đường cong về dàn của nó (@sec:ctor-uniformization, @sec:ctor-periods), và việc dùng nó cho các điểm xoắn, các điểm thực và các ánh xạ.

::: check chk:ctor-recall
1. Những điểm $z$ nào của $\mathbb{C}/\Lambda$ cho $\Phi(z)$ nằm trên trục $X$?
2. Ba điểm của $E_\Lambda$ trên một đường thẳng có các giá trị $z$ là $z_1$, $z_2$ và $z_3$. Nếu $z_1 = z_2 = z$ thì $z_3$ bằng bao nhiêu, và đường thẳng làm gì tại $\Phi(z)$?
3. Hãy kiểm tra rằng biệt thức của $y^2 = x^3 - x$ bằng $64$, và dạng dàn $Y^2 = 4X^3 - 4X$ của nó có $g_2^3 - 27g_3^2 = 64$.
:::
