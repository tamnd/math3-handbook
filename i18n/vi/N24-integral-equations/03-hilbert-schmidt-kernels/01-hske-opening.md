---
title: "Hai nhân, hai tốc độ"
source: content/N24-integral-equations/03-hilbert-schmidt-kernels/01-hske-opening.md
source_hash: "6787e307"
translator: agent
reviewed_by: ""
---

Lấy hai toán tử tích phân trên $L^2[0, 1]$,
$$ (K f)(x) = \int_0^1 \min(x, y) \, f(y) \, dy , \qquad (G f)(x) = \int_0^1 e^{-(x - y)^2} f(y) \, dy . $$ {#eq:hske-two-kernels}
Cả hai nhân đều liên tục và đối xứng, và có các giá trị từ 0 đến 1. Với $K$, ta biết các trị riêng từ N7: đó là các số $1/((n - \frac12)^2 \pi^2)$ (@prop:cst-min-kernel). Với $G$, chúng tôi không biết công thức đơn giản nào, nên phải tìm các trị riêng bằng một chương trình. Chương trình ấy là @alg:hske-singular ở phần sau.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- |
| $\min(x, y)$ | 0.4053 | 0.0450 | 0.0162 | 0.0083 | 0.0050 | 0.0033 |
| $e^{-(x - y)^2}$ | 0.8648 | 0.1262 | 0.0086 | 0.00037 | 0.000012 | 0.0000003 |

Điều gì làm cho dãy thứ hai giảm nhanh như vậy?

Hàm $\min(x, y)$ bị gãy trên đường thẳng $x = y$, còn $e^{-(x - y)^2}$ có đạo hàm mọi cấp. Đó là lý do. @sec:hske-smooth chỉ ra rằng mỗi đạo hàm của nhân theo $x$ cho thêm một thừa số $\frac1n$. @sec:hske-analytic chỉ ra rằng với một nhân như $e^{-(x - y)^2}$, các số này giảm nhanh hơn $\rho^{-n}$ với mọi $\rho$.

Cả hai toán tử đều dương, nên các trị riêng cũng là các giá trị kỳ dị. Với $K$, đây là một phần của @prop:cst-min-kernel. Với $G$, hãy viết $e^{-(x-y)^2} = e^{-x^2} e^{-y^2} e^{2xy}$ và khai triển thừa số cuối theo các lũy thừa của $xy$. Khi đó
$$ \langle f, G f \rangle = \sum_{n=0}^\infty \frac{2^n}{n!} \, \Big| \int_0^1 y^n e^{-y^2} f(y) \, dy \Big|^2 \ge 0 . $$
Một nhân tổng quát thì không đối xứng, và có thể không có trị riêng nào. Nhưng một nhân luôn có các giá trị kỳ dị, nên các giá trị kỳ dị là đối tượng của chương này.

Tốc độ giảm của các giá trị kỳ dị quyết định hai câu hỏi khác nhau.

1. *Cần bao nhiêu tích?* Ta muốn thay $k(x, y)$ bằng một tổng các tích $a_1(x) b_1(y) + \dots + a_N(x) b_N(y)$, với sai số không vượt quá $10^{-6}$ trong $L^2$ của hình vuông. @thm:hske-schmidt chỉ ra rằng sai số tốt nhất là $\big( \sum_{n > N} s_n^2 \big)^{1/2}$. Với $e^{-(x - y)^2}$, ta cần $N = 5$ tích. Với $\min(x, y)$, ta cần 1507 tích.
2. *Có thể đi ngược lại tốt đến mức nào?* Giả sử ta đo được $g = Gf$ và muốn tìm $f$. Theo hướng của hàm riêng thứ sáu $e_6$, toán tử $G$ nhân với $s_6 = 2.97 \cdot 10^{-7}$. Vậy một sai số $10^{-6}$ của $g$ theo hướng này trở thành một sai số $10^{-6}/s_6 = 3.4$ của $f$.

Như vậy, giảm nhanh là tốt khi tính toán với $G$, và là xấu khi đảo ngược $G$. Nửa đầu của chương nói về câu hỏi thứ nhất, còn @sec:hske-picard và @sec:hske-tikhonov nói về câu hỏi thứ hai. Mục cuối xét các nhân có giá trị dương. Với các nhân này, trị riêng lớn nhất rất đặc biệt: nó có một hàm riêng dương, và mọi trị riêng khác đều có môđun nhỏ hơn.

::: check chk:hske-opening
1. Với $n$ nào thì trị riêng thứ $n$ của $\min(x, y)$ là trị riêng đầu tiên nhỏ hơn $\frac{1}{1000}$?
2. Dữ kiện $g = Gf$ có một sai số cỡ $10^{-6}$ theo hướng của $e_4$. Sai số mà nó gây ra cho $f$ lớn bao nhiêu?
3. Các trị riêng khác 0 của nhân $k(x, y) = xy$ trên $[0, 1]^2$ là những số nào?
:::
