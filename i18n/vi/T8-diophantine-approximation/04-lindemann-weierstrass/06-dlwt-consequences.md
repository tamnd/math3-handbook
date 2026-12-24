---
title: "Các hệ quả"
source: content/T8-diophantine-approximation/04-lindemann-weierstrass/06-dlwt-consequences.md
source_hash: "f43af36f"
translator: agent
reviewed_by: ""
---

Định lý áp dụng được cho những số nào? Câu hỏi luôn là: ta có thể viết số đó dưới dạng một tổng các hàm mũ với hệ số đại số và số mũ đại số hay không?

::: proposition prop:dlwt-decide (Những tổng các hàm mũ nào là số đại số) {lean="none: it rests on the theorem of this chapter"}
Cho $A$ là một tổng hình thức với các hệ số và các số mũ đại số. Khi đó $\operatorname{ev}(A)$ là số đại số khi và chỉ khi $A = \beta[0]$ với một $\beta \in \overline{\mathbb{Q}}$ nào đó.
:::

::: proof
Nếu $A = \beta[0]$, thì $\operatorname{ev}(A) = \beta$. Bây giờ giả sử $\gamma = \operatorname{ev}(A)$ là số đại số. Tổng hình thức $A - \gamma[0]$ có các hệ số và các số mũ đại số, và giá trị của nó là $0$. Theo @thm:dlwt-linear, nó bằng không, nên $A = \gamma[0]$.
:::

Để xác định một số như vậy có siêu việt hay không, ta gộp các số mũ bằng nhau rồi xem có còn số mũ nào khác $0$ hay không. Chẳng hạn, $e^{\sqrt2} + e^{\sqrt3}$, $e^{\sqrt2}\cos1$ và $3 + ie^{1/7}$ siêu việt. Không có gì phải tính toán.

## Các hàm sơ cấp

::: corollary cor:dlwt-functions (Giá trị tại các điểm đại số) {lean="none: it rests on the theorem of this chapter"}
Cho $\alpha$ là một số đại số.

1. Nếu $\alpha \neq 0$, thì $e^\alpha$, $\sin\alpha$ và $\cos\alpha$ siêu việt. Hơn nữa, $\cos\alpha \neq 0$, và $\tan\alpha$ siêu việt.
2. Nếu $\alpha \neq 0$, thì mọi số phức $w \neq 0$ với $e^w = \alpha$ đều siêu việt. Vậy với $\alpha \neq 0, 1$, mỗi giá trị của $\log\alpha$ đều siêu việt.
:::

::: proof
(1) Các số $e^\alpha$, $\sin\alpha$ và $\cos\alpha$ là các giá trị của
$$ [\alpha], \qquad \frac{1}{2i}\bigl([i\alpha] - [-i\alpha]\bigr), \qquad \frac12\bigl([i\alpha] + [-i\alpha]\bigr) . $$
Các số mũ là số đại số và khác $0$. Với $\alpha \neq 0$, ta có $i\alpha \neq -i\alpha$, nên không có gì triệt tiêu. Bây giờ ta dùng @prop:dlwt-decide. Nói riêng, $\cos\alpha$ khác $0$, nên $\tan\alpha$ xác định.

Giả sử $\beta = \tan\alpha$ là số đại số. Khi đó $\sin\alpha = \beta\cos\alpha$. Nhân với $2i$ và viết hai vế bằng các hàm mũ: $(1 - i\beta)e^{i\alpha} - (1 + i\beta)e^{-i\alpha} = 0$. Tổng của $1 - i\beta$ và $1 + i\beta$ là $2$, nên các hệ số không cùng bằng không. Điều này mâu thuẫn với @thm:dlwt-linear.

(2) Nếu $w \neq 0$ là số đại số, thì $e^w$ siêu việt theo phần 1, nên nó khác $\alpha$. Với $\alpha \neq 1$, phương trình $e^w = \alpha$ suy ra $w \neq 0$.
:::

Với $\alpha = 1$, các giá trị của lôgarit là $2\pi ik$ với $k \in \mathbb{Z}$. Một trong chúng là $0$, và các giá trị khác siêu việt. Với $\alpha = -1$, ta lại được $i\pi$. Các số $\log2$, $\log3$ và $\log\sqrt{10}$ siêu việt.

Ta cũng có thể đọc hệ quả này từ phải sang trái. Nếu $\sin\theta$ là số đại số và $\theta \neq 0$, thì $\theta$ siêu việt. Vậy $\arcsin\frac13$ siêu việt, và mọi góc $\theta \neq 0$ tính bằng radian có cosin đại số cũng siêu việt. Các góc trong một tam giác vuông với các cạnh $3$, $4$, $5$ thuộc loại này.

::: pitfall pit:dlwt-exponent (Số mũ phải là số đại số)
Số $2^{\sqrt2} = e^{\sqrt2\log2}$ là một lũy thừa với cơ số và số mũ đại số. Nhưng định lý cần một số đại số ở số mũ của $e$, còn $\sqrt2\log2$ siêu việt theo hệ quả. Vậy định lý không nói gì về $2^{\sqrt2}$. Với $e^\pi$ cũng vậy. Cả hai số đều siêu việt theo định lý của Chương 5.
:::

## Cung và dây cung

Định lý Lindemann nói rằng một đường tròn có bán kính đại số thì có độ dài siêu việt. Một phần của đường tròn thì sao?

::: proposition prop:dlwt-arcs (Cung và dây cung) {lean="none: it rests on the theorem of this chapter"}
Trên một đường tròn có bán kính đại số $r > 0$, lấy một cung có độ dài $s$ với $0 < s < 2\pi r$, và gọi $h$ là độ dài dây cung của nó. Khi đó $s$ và $h$ không thể cùng là số đại số.
:::

::: proof
Cung ứng với một góc $s/r$ ở tâm, nên $h = 2r\sin\frac{s}{2r}$. Nếu $s$ là số đại số, thì $\frac{s}{2r}$ là số đại số và khác $0$. Theo @cor:dlwt-functions, sin của nó siêu việt, và $h$ cũng vậy.
:::

Vậy nếu một đường tròn có bán kính đại số và các đầu mút của một cung trên đó có tọa độ đại số, thì cung có độ dài siêu việt. Hình quạt ứng với cung có diện tích $\frac{rs}{2}$, và trong cùng trường hợp đó, diện tích này siêu việt. Không hình quạt nào có các đỉnh với tọa độ đại số có thể biến thành một hình vuông bằng thước và compa.

## Đồ thị của hàm mũ

::: proposition prop:dlwt-graph (Một điểm đại số) {lean="none: it rests on the theorem of this chapter"}
Điểm duy nhất $(x, y) \in \mathbb{C}^2$ với $y = e^x$ và với cả hai tọa độ đại số là $(0, 1)$.
:::

::: proof
Điểm $(0, 1)$ nằm trên đồ thị. Nếu $x \neq 0$ là số đại số, thì $y = e^x$ siêu việt.
:::

Một đường thẳng hay một parabol với hệ số hữu tỉ chứa vô hạn điểm có tọa độ hữu tỉ. Đồ thị trong @fig:dlwt-curve đi qua gần nhiều điểm như vậy và chỉ gặp một trong số chúng.

::: figure fig:dlwt-curve {fig=t8-dlwt-curve width=0.7}
Đồ thị của $y = e^x$ và các điểm của lưới có bước $\frac18$. Đồ thị chứa một điểm có tọa độ đại số, là điểm $(0, 1)$. Điểm $(\frac34, \frac{17}{8})$ cách đồ thị một khoảng thẳng đứng là $0.008$, và nó không nằm trên đồ thị.
:::

Mệnh đề nói về cả hai tọa độ. Có nhiều điểm với một tọa độ đại số. Với mỗi $x$ đại số có một điểm ở phía trên nó, và với mỗi $y \neq 0$ đại số có các điểm tại mỗi giá trị của $\log y$.

::: example ex:dlwt-fixed-point (Điểm bất động của cosin)
Phương trình $\cos x = x$ có một nghiệm thực, $x = 0.73908\ldots$. Nghiệm này khác $0$. Nếu nó là số đại số, thì $\cos x$ siêu việt và khác $x$. Vậy nghiệm này siêu việt. Ta không cần công thức nào cho nó. Cùng lập luận này dùng được cho mỗi phương trình $P(x, e^x) = 0$ hoặc $P(x, e^{ix}) = 0$ với hệ số đại số, nếu mỗi $x \neq 0$ đại số để lại một đa thức khác không theo hàm mũ.
:::

::: check chk:dlwt-consequences
1. Theo định lý, những số nào sau đây siêu việt: $e^{1/2} - e^{-1/2}$, $\ \sin^21 + \cos^21$, $\ e^{\log3}$, $\ \sin1\cos1$?
2. Hệ quả có áp dụng cho $\sin(\pi^2)$ không?
3. Một cung trên đường tròn đơn vị có dây cung độ dài $1$. Độ dài $s$ của nó là bao nhiêu, và tại sao $s$ siêu việt?
:::
