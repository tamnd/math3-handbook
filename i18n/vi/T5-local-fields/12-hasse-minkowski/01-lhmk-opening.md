---
title: "Có nghiệm hữu tỉ hay không?"
source: content/T5-local-fields/12-hasse-minkowski/01-lhmk-opening.md
source_hash: "2711a75e"
translator: agent
reviewed_by: ""
---

Ta tìm các nghiệm của
$$ 5x^2 + 7y^2 = 13z^2 $$ {#eq:lhmk-opening}
gồm các số hữu tỉ không đồng thời bằng không. Ta có thể nhân với một mẫu số chung, nên câu hỏi về nghiệm hữu tỉ và câu hỏi về nghiệm nguyên là một. Ta xét lần lượt các chỗ.

*Các số thực.* Cả hai vế đều có thể dương, nên có nghiệm trong $\mathbb{R}$.

*Các số nguyên tố không chia hết $2 \cdot 5 \cdot 7 \cdot 13$.* Tại một số nguyên tố $p$ như vậy, $\langle 5, 7, -13 \rangle$ là một dạng khả nghịch hạng $3$. Theo @prop:lqfm-unimodular, nó có nghiệm trong $\mathbb{Q}_p$. Vậy có vô số chỗ mà ta không phải tính gì.

*Số nguyên tố $5$.* Một nghiệm cần $7y^2 \equiv 13z^2 \pmod 5$. Sau khi nhân với $7$, điều này nói rằng $7 \cdot 13 = 91$ là bình phương modulo $5$. Điều đó đúng, vì $91 \equiv 1$.

*Số nguyên tố $7$.* Bây giờ $5 \cdot 13 = 65$ phải là bình phương modulo $7$, và $65 \equiv 2 \equiv 3^2$.

*Số nguyên tố $13$.* Ở đây $5x^2 + 7y^2 \equiv 0$, nên $-35$ phải là bình phương modulo $13$, và $-35 \equiv 4 = 2^2$.

Tại ba số nguyên tố lẻ này, đồng dư thức có nghiệm, và bổ đề Hensel nâng nghiệm đó lên $\mathbb{Z}_p$. Chỉ còn lại số nguyên tố $2$. Theo @eq:lqfm-ternary, dấu tại $2$ là $(5 \cdot 13, 7 \cdot 13)_2 = (65, 91)_2$. Dấu này bằng $1$, vì $65 \equiv 1 \pmod 8$ là bình phương trong $\mathbb{Q}_2$.

Vậy có nghiệm tại mỗi chỗ. Theo @thm:padl-ternary, có nghiệm trong $\mathbb{Q}$, và trong trường hợp này nghiệm nhỏ: $5 \cdot 9 + 7 \cdot 1 = 52 = 13 \cdot 4$.

::: example ex:lhmk-opening-more (Từ một nghiệm đến nhiều nghiệm)
Ta chia cho $z^2$. Các nghiệm trở thành các điểm hữu tỉ trên đường cong $5X^2 + 7Y^2 = 13$ của @fig:lhmk-opening, và $(3, 1, 2)$ trở thành $P = (\frac32, \frac12)$. Một đường thẳng qua $P$ với hệ số góc hữu tỉ $m$ cắt đường cong tại một điểm thứ hai. Điểm này hữu tỉ, vì tổng hai nghiệm của một phương trình bậc hai với hệ số hữu tỉ là số hữu tỉ. Với $X = \frac32 + s$ và $Y = \frac12 + ms$, phương trình trở thành
$$ s \bigl( (5 + 7m^2)s + 15 + 7m \bigr) = 0 . $$
Vậy $s = -\frac{15 + 7m}{5 + 7m^2}$. Hệ số góc $m = -1$ cho $s = -\frac8{12} = -\frac23$ và điểm $(\frac56, \frac76)$. Đây là nghiệm $(5, 7, 6)$. Hệ số góc $m = \frac12$ cho $s = -\frac{74}{27}$ và điểm $(-\frac{67}{54}, -\frac{47}{54})$. Mỗi điểm hữu tỉ khác $P$ nằm trên đúng một đường thẳng qua $P$ có hệ số góc hữu tỉ, hoặc nằm trên đường thẳng đứng. Vậy ta có mọi nghiệm.
:::

Với một dạng hạng $3$ trở lên, một nghiệm cho vô số nghiệm. Vậy câu hỏi khó là có một nghiệm nào hay không.

::: example ex:lhmk-no-zero (Một phương trình không có nghiệm)
Với $3x^2 + 5y^2 = 7z^2$, các chỗ xấu là $3$ và $7$, theo @ex:lqfm-ternary-signs. Chẳng hạn, $5y^2 \equiv 7z^2 \pmod 3$ nói rằng $2y^2 \equiv z^2$, và điều này buộc $y \equiv z \equiv 0$. Khi đó $9$ là ước của $3x^2$, nên $3$ là ước của $x$, và ta có thể chia nghiệm cho $3$ mãi mãi. Ta không cần tìm thử nữa.
:::

## Số nguyên tố 2 có được miễn kiểm tra không?

Trong ví dụ đầu tiên, số nguyên tố $2$ là chỗ tốt, và ta kiểm tra nó sau cùng. Trong T2, thuật toán của Legendre không bao giờ xét đến $2$ (@alg:padl-legendre). Thuật toán làm được như vậy nhờ một định luật liên kết các chỗ. Ở Chương 11 ta đã thấy định luật này trong các ví dụ: số chỗ xấu của một đường cônic luôn chẵn. Nếu đây là một định lý thì chỗ cuối cùng không cần kiểm tra. Nếu $\mathbb{R}$, $5$, $7$ và $13$ đều tốt thì có không quá một chỗ xấu, và một là số lẻ.

Với nhiều biến hơn, có thể chỉ có một chỗ xấu.

::: example ex:lhmk-one-bad-place (Một chỗ xấu với bốn biến)
Phương trình $x^2 + y^2 + z^2 = 7w^2$ có nghiệm trong $\mathbb{R}$. Nó có nghiệm trong $\mathbb{Q}_p$ với mỗi số nguyên tố lẻ $p$, vì $\langle 1, 1, 1 \rangle$ là một dạng khả nghịch hạng $3$ và cho một nghiệm với $w = 0$. Tại $p = 2$ thì không có nghiệm nào. Thật vậy, cho $(x, y, z, w)$ là một nghiệm nguyên thủy. Nếu $w$ lẻ thì $x^2 + y^2 + z^2 \equiv 7 \pmod 8$, và điều này không thể xảy ra với các bình phương $0, 1, 4$. Nếu $w$ chẵn thì $x^2 + y^2 + z^2 \equiv 0 \pmod 4$, nên $x$, $y$ và $z$ cũng chẵn, và nghiệm không nguyên thủy.
:::

Vậy định luật này phải là một khẳng định về các đường cônic, tức là về ký hiệu Hilbert. Tiếp theo ta chứng minh nó.

::: check chk:lhmk-opening
1. Tìm điểm của $5X^2 + 7Y^2 = 13$ mà đường thẳng qua $(\frac32, \frac12)$ với hệ số góc $1$ cho ta. Đó là nghiệm nào của @eq:lhmk-opening?
2. Bạn phải kiểm tra những chỗ nào với $6x^2 + 5y^2 = 11z^2$? Tìm một nghiệm nhỏ.
3. Chứng tỏ trực tiếp rằng $x^2 + y^2 + z^2 = 15w^2$ không có nghiệm trong $\mathbb{Q}_2$.
:::
