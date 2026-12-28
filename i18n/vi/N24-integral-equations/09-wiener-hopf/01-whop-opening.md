---
title: "Nửa đường thẳng không có đầu xa"
source: content/N24-integral-equations/09-wiener-hopf/01-whop-opening.md
source_hash: "7b96c48b"
translator: agent
reviewed_by: ""
---

Một hạt xuất phát từ một điểm $x > 0$ của đường thẳng. Tại mỗi điểm mà hạt đến, nó dừng lại với xác suất $\frac14$. Nếu không dừng, hạt nhảy sang trái hoặc sang phải một khoảng ngẫu nhiên $t$ có mật độ $\frac12 e^{-|t|}$. Một hạt rơi vào một điểm $x < 0$ thì bị mất. Gọi $u(x)$ là số trung bình các điểm $\ge 0$ mà hạt đến, trong đó điểm xuất phát là điểm đầu tiên. Sau bước nhảy đầu tiên, ta lại đếm từ đầu, bắt đầu từ điểm mới. Vậy
$$ u(x) = 1 + \lambda \int_0^\infty e^{-|x - y|} \, u(y) \, dy , \qquad x > 0 , $$ {#eq:whop-opening}
với $\lambda = \frac34 \cdot \frac12 = \frac38$. Ta nghiên cứu phương trình này với mỗi số thực $\lambda$. Đây là một phương trình tích phân có nhân chỉ phụ thuộc vào $x - y$, nhưng khoảng lấy tích phân chỉ có một đầu mút.

::: example ex:whop-opening (Nghiệm khi λ = 3/8)
Ta thử $u(x) = 4 - 2e^{-x/2}$ tại $x = 0$. Vế trái là 2. Vế phải là
$$ 1 + \tfrac38 \int_0^\infty e^{-y} \big( 4 - 2e^{-y/2} \big) \, dy = 1 + \tfrac38 \Big( 4 - \frac{2}{3/2} \Big) = 1 + \tfrac38 \cdot \tfrac83 = 2 . $$
Hàm này cũng thỏa mãn phương trình tại mỗi $x$ khác (@exr:whop-check-solution). Dưới đây là một số giá trị của nó.

| $x$ | 0 | 1 | 2 | 4 | 8 |
| --- | --- | --- | --- | --- | --- |
| $u(x)$ | 2 | 2.7869 | 3.2642 | 3.7293 | 3.9634 |

Nếu không có mép, thì hạt không bao giờ bị mất ở một đầu. Hạt đến ít nhất $n$ điểm với xác suất $\big( \frac34 \big)^{n-1}$, nên số trung bình là $\frac{1}{1 - 3/4} = 4$. Đây là nghiệm hằng của phương trình trên cả đường thẳng, vì $\int_{-\infty}^\infty e^{-|x-y|} \, dy = 2$ và $4 = 1 + \frac38 \cdot 2 \cdot 4$.
:::

Ở xa mép, $u$ gần 4, là giá trị ứng với cả đường thẳng. Tại mép, $u$ bằng một nửa số này. Hiệu là $2e^{-x/2}$, nên cứ thêm độ dài 2 thì hiệu giảm $e$ lần (@fig:whop-edge). Ảnh hưởng của mép kéo dài trên một đoạn có độ dài khoảng 2, dù nhân $e^{-|x-y|}$ có độ dài 1.

## Một phương trình với các đạo hàm

Với nhân này, ta có thể tìm mọi nghiệm bằng tay. Cho $u$ là một hàm bị chặn, và đặt
$$ v(x) = \int_0^\infty e^{-|x-y|} \, u(y) \, dy = e^{-x} \int_0^x e^y \, u(y) \, dy + e^x \int_x^\infty e^{-y} \, u(y) \, dy . $$
Nếu $u$ liên tục, thì lấy đạo hàm hai lần ta được $v'' = v - 2u$. Tại mép ta có $v'(0) = v(0)$, vì cả hai số đều bằng $\int_0^\infty e^{-y} u(y) \, dy$. Một nghiệm của @eq:whop-opening có dạng $u = 1 + \lambda v$, nên nghiệm này liên tục và thỏa mãn
$$ u'' = (1 - 2\lambda) \, u - 1 , \qquad u'(0) = u(0) - 1 . $$ {#eq:whop-opening-ode}
Ngược lại, cho $u$ là một nghiệm bị chặn của @eq:whop-opening-ode, và đặt $w = u - 1 - \lambda v$. Khi đó $w'' = (1 - 2\lambda)u - 1 - \lambda v + 2\lambda u = w$ và $w'(0) = w(0)$. Vậy $w$ là một bội của $e^x$. Vì $w$ bị chặn, ta có $w = 0$, và $u$ là nghiệm của phương trình tích phân.

*Trường hợp $\lambda < \frac12$.* Với $b = \sqrt{1 - 2\lambda}$, các nghiệm bị chặn của phương trình vi phân là $\frac{1}{b^2} + Ce^{-bx}$. Điều kiện tại 0 là $-bC = \frac{1}{b^2} + C - 1$. Vậy có đúng một nghiệm bị chặn:
$$ u(x) = \frac{1}{b^2} - \Big( \frac{1}{b^2} - \frac1b \Big) e^{-bx} , \qquad u(0) = \frac1b , \quad u(\infty) = \frac{1}{b^2} . $$ {#eq:whop-opening-solution}
Với $\lambda = \frac38$ ta có $b = \frac12$.

*Trường hợp $\lambda = \frac12$.* Hạt không bao giờ dừng lại. Trên cả đường thẳng, số trung bình các lần đến là vô hạn. Trên nửa đường thẳng, các nghiệm của phương trình vi phân là $-\frac{x^2}{2} + ax + a + 1$, và không có nghiệm nào trong số đó bị chặn. Phương trình không có số hạng 1 có nghiệm $1 + x$, và nghiệm này tăng ra vô cực.

*Trường hợp $\lambda > \frac12$.* Với $\beta = \sqrt{2\lambda - 1}$, phương trình không có số hạng 1 có nghiệm bị chặn
$$ u(x) = \sin \beta x + \beta \cos \beta x , $$ {#eq:whop-opening-wave}
vì $u'(0) = \beta = u(0)$ và $u'' = -\beta^2 u$. Vậy một nghiệm bị chặn của @eq:whop-opening không bao giờ là duy nhất.

## Ba con số cần giải thích

Ba con số mô tả nghiệm khi $\lambda = \frac38$: giới hạn 4, giá trị 2 tại mép, và tốc độ $\frac12$ của hàm mũ. Ta đã tìm chúng nhờ một phương trình vi phân, và cách này chỉ dùng được với các nhân như $e^{-|x|}$. Chương này tìm giới hạn và giá trị tại mép cho cả các nhân khả tích $k(x - y)$ khác, và tìm các tốc độ nếu nhân là một tổng các hàm mũ. Cả ba con số đều đến từ một hàm, gọi là *ký hiệu*
$$ \sigma(\omega) = 1 - \int_{-\infty}^\infty k(x) \, e^{i\omega x} \, dx , \qquad \omega \in \mathbb{R} . $$
Với $k(x) = \frac38 e^{-|x|}$, hàm này là $\sigma(\omega) = \frac{\omega^2 + 1/4}{\omega^2 + 1}$. Giới hạn là $\frac{1}{\sigma(0)} = 4$, và đây là một tính chất của phương trình trên cả đường thẳng. Các không điểm của $\sigma$ là $\pm \frac i2$, và chúng cho tốc độ $\frac12$. Giá trị tại mép là $\frac{1}{\sqrt{\sigma(0)}} = 2$. Quy tắc cuối này không dễ đoán ra. Nó đúng với mỗi nhân chẵn thực thỏa mãn $\int |k| \, dx < 1$, và @prop:whop-constant chứng minh quy tắc này.

Ba trường hợp cũng hiện rõ ở ký hiệu. Với $\lambda < \frac12$, ký hiệu dương trên đường thẳng thực. Với $\lambda = \frac12$, ký hiệu bằng 0 tại $\omega = 0$. Với $\lambda > \frac12$, ký hiệu bằng 0 tại $\omega = \pm\beta$, và đây là tần số của sóng @eq:whop-opening-wave.

::: check chk:whop-opening
1. Bây giờ hạt dừng lại tại mỗi điểm với xác suất $\frac19$. Tìm $\lambda$, $u(0)$ và $u(\infty)$.
2. Với những $\lambda < 0$ nào thì giá trị của $u$ tại mép bằng 3 lần giới hạn $u(\infty)$?
3. Cho $\lambda = \frac12$. Vì sao hàm $1 + x$ là một nghiệm của phương trình @eq:whop-opening sau khi ta bỏ số hạng 1?
:::
