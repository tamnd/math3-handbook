---
title: Đường bậc ba hữu tỉ và không hữu tỉ
source: content/T4-elliptic-curves/01-plane-cubics/06-cubc-rational.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

T1 đã tìm mọi điểm hữu tỉ của đường tròn bằng một họ đường thẳng (@prop:dio-conic-line). Hệ số góc $t$ của một đường thẳng qua $(-1, 0)$ cho điểm $\left( \frac{1 - t^2}{1 + t^2}, \frac{2t}{1 + t^2} \right)$, và mọi điểm hữu tỉ khác đều xuất hiện theo cách này. Một đường cong có các điểm đến từ các hàm hữu tỉ của một tham số là một đường cong hữu tỉ. Điểm nút và điểm lùi là như vậy; $y^2 = x^3 - x$ thì không, và điều này trả lời một câu hỏi của A5.

## Tham số hóa bằng các đường thẳng qua điểm kỳ dị

Một đường thẳng qua một điểm kỳ dị $R$ của một đường bậc ba cắt nó hai lần tại $R$, và thêm một lần nữa tại một điểm hữu tỉ khi đường thẳng hữu tỉ. Trên điểm nút $y^2 = x^3 + x^2$, đường thẳng $y = tx$ cho $t^2x^2 = x^3 + x^2$, tức là $x^2\bigl(x - (t^2 - 1)\bigr) = 0$. Điểm thứ ba là $(x, y) = (t^2 - 1,\ t^3 - t)$, chính là ánh xạ của @prop:cubc-node-cusp, với $t = y/x$. Trên điểm lùi, cũng các đường thẳng đó cho $(t^2, t^3)$. @fig:cubc-parametrize cho thấy bốn đường thẳng qua điểm nút.

::: figure fig:cubc-parametrize {fig=t4-cubc-parametrize width=0.8}
Điểm nút $y^2 = x^3 + x^2$ và bốn đường thẳng $y = tx$ qua nó. Các hệ số góc $t = 1/2$, $-1/2$, $3/2$, $2$ cho các điểm $(-3/4, -3/8)$, $(-3/4, 3/8)$, $(5/4, 15/8)$ và $(3, 6)$. Các đường thẳng $y = x$ và $y = -x$ là các tiếp tuyến tại điểm nút, và cho chính điểm nút.
:::

Theo ngôn ngữ của A5 (@sec:aclo-luroth), trường hàm $\mathbb{Q}(x, y)$ của điểm nút bằng $\mathbb{Q}(t)$ với $t = y/x$, nên nó là siêu việt thuần túy (@def:aclo-pure), giống như trường hàm của đường tròn (@prop:aclo-circle).

## Một đường bậc ba có bốn điểm hữu tỉ

Các điểm hữu tỉ của $y^2 = x^3 - x$ rất ít, nhờ phương pháp xuống thang của Fermat. T1 đã chứng minh bằng phương pháp xuống thang rằng $x^4 + y^4 = z^2$ (@thm:dio-fermat-four) và $x^4 - y^4 = z^2$ (@lem:dio-four-minus) không có nghiệm nguyên dương. Từ đó, không có tam giác vuông nào với các cạnh hữu tỉ có diện tích là một số chính phương (@thm:dio-right-triangle).

::: proposition prop:cubc-e3-points (Các điểm hữu tỉ của đường cong thứ ba)
Các điểm hữu tỉ của $y^2 = x^3 - x$ là $O$, $(0, 0)$, $(1, 0)$ và $(-1, 0)$.
:::

::: proof
Bốn điểm này nằm trên đường cong. Cho $(x, y)$ là một điểm hữu tỉ với $y \neq 0$. Khi đó $x \neq 0$ và $x \neq \pm 1$, vì tại đó $x^3 - x = 0$. Đặt $a = (x^2 - 1)/y$, $b = 2x/y$ và $c = (x^2 + 1)/y$. Đây là các số hữu tỉ khác không, và
$$ a^2 + b^2 = \frac{(x^2 - 1)^2 + 4x^2}{y^2} = \frac{(x^2 + 1)^2}{y^2} = c^2 . $$
Vậy $|a|$, $|b|$, $|c|$ là các cạnh của một tam giác vuông. Diện tích của nó là $\frac{|ab|}{2} = \frac{|x^3 - x|}{y^2} = 1 = 1^2$, bình phương của một số hữu tỉ. Điều này mâu thuẫn với @thm:dio-right-triangle. Vậy mọi điểm hữu tỉ đều có $y = 0$, và khi đó $x^3 - x = 0$.
:::

Mỗi điểm afin $P$ trong bốn điểm này có tiếp tuyến thẳng đứng, nên $P + P = O$.

::: theorem thm:cubc-not-rational (Đường cong thứ ba không hữu tỉ)
Không tồn tại các hàm hữu tỉ $\varphi, \psi \in \mathbb{Q}(t)$, không cùng là hằng, với $\psi^2 = \varphi^3 - \varphi$.
:::

::: proof
Giả sử tồn tại $\varphi$ và $\psi$. Nếu $\varphi$ là hằng thì $\psi^2$ cũng là hằng, và khi đó $\psi$ cũng vậy, vì $g^2 = ch^2$ với $g$, $h$ nguyên tố cùng nhau buộc bậc bằng 0. Vậy $\varphi = g/h$ không là hằng, với $g$, $h$ nguyên tố cùng nhau. Với mỗi $c \in \mathbb{Q}$, đa thức khác không $g - ch$ có nhiều nhất $\max(\deg g, \deg h)$ nghiệm. Vậy vô hạn $t_0 \in \mathbb{Q}$ nằm ngoài hữu hạn cực điểm cho các điểm hữu tỉ $(\varphi(t_0), \psi(t_0))$ với vô hạn tọa độ $x$. Điều này mâu thuẫn với @prop:cubc-e3-points.
:::

Trên mọi trường, không có đường bậc ba phẳng không kỳ dị nào là hữu tỉ, nhưng chứng minh tổng quát cần đến giống của một đường cong.

::: corollary cor:cubc-function-field (Một trường hàm không siêu việt thuần túy)
Cho $\mathbb{Q}(x, y)$ là trường hàm của $y^2 = x^3 - x$, tức là trường các thương của $\mathbb{Q}[x, y]/(y^2 - x^3 + x)$. Nó không siêu việt thuần túy trên $\mathbb{Q}$: không có $t$ nào với $\mathbb{Q}(x, y) = \mathbb{Q}(t)$.
:::

::: proof
Đa thức $y^2 - (x^3 - x)$ bất khả quy, và mọi phần tử của vành thương viết được duy nhất dưới dạng $u(x) + v(x)y$, nên $x$ siêu việt trên $\mathbb{Q}$. Giả sử $\mathbb{Q}(x, y) = \mathbb{Q}(t)$. Khi đó $t$ siêu việt, và $x = \varphi(t)$, $y = \psi(t)$ với các hàm hữu tỉ $\varphi$, $\psi$ thỏa mãn $\psi^2 = \varphi^3 - \varphi$. Hàm $\varphi$ không là hằng, vì $x \notin \mathbb{Q}$. Điều này mâu thuẫn với @thm:cubc-not-rational.
:::

Điều này trả lời A5: trường có bậc siêu việt 1 (@def:aclo-basis) nhưng không có một phần tử sinh duy nhất. Theo định lý Lüroth (@thm:aclo-luroth), nó thậm chí không nhúng được vào $\mathbb{Q}(t)$. Một đường bậc ba bất khả quy có một điểm nút hoặc một điểm lùi tại một điểm hữu tỉ là hữu tỉ, các điểm của nó đến từ một tham số. Một đường bậc ba không kỳ dị thì không, và các điểm của nó đến từ quy tắc dây cung và tiếp tuyến: đó là các [[elliptic-curve|đường cong eliptic]] của phần còn lại của cuốn sách.

::: check chk:cubc-rational
1. Trên điểm nút $y^2 = x^3 + x^2$, giá trị $t$ nào cho điểm $(3, 6)$, và $t = 3$ cho điểm nào?
2. Kiểm tra rằng $(-3, 9)$ nằm trên $y^2 = x^3 - 36x$, và rằng $(x^2 - 36)/y$, $12x/y$, $(x^2 + 36)/y$ cho, sai khác dấu, các cạnh của tam giác vuông có các cạnh 3, 4, 5. Diện tích của nó bằng bao nhiêu?
3. Vì sao một $\varphi \in \mathbb{Q}(t)$ khác hằng nhận vô hạn giá trị tại các $t$ hữu tỉ?
:::
