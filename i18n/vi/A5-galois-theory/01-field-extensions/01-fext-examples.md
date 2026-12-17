---
title: Bốn trường để tính toán
source: content/A5-galois-theory/01-field-extensions/01-fext-examples.md
source_hash: "d55ecfcc"
translator: agent
reviewed_by: ""
---

Đây là một bài toán của đại số phổ thông: hãy viết $1/(1 + \sqrt 2 + \sqrt 3)$ sao cho mẫu số không còn căn. Một biểu thức liên hợp không khử hết các căn, nhưng hai biểu thức liên hợp liên tiếp thì khử được. Trước hết hãy nhân cả tử và mẫu với $1 + \sqrt 2 - \sqrt 3$. Mẫu số trở thành $(1 + \sqrt 2)^2 - 3 = 2\sqrt 2$, nên
$$ \frac{1}{1 + \sqrt 2 + \sqrt 3} = \frac{1 + \sqrt 2 - \sqrt 3}{2\sqrt 2} = \frac{\sqrt 2 + 2 - \sqrt 6}{4} . $$ {#eq:fext-rationalize}
Kết quả là một tổ hợp hữu tỉ của $1$, $\sqrt 2$, $\sqrt 3$ và $\sqrt 6$. Mục này chỉ ra vì sao một kết quả như vậy luôn tồn tại. Mục xem xét bốn trường, mỗi trường được dựng từ các số hữu tỉ hoặc từ $\mathbb{F}_2$ bằng một hoặc hai phần tử mới, và tính toán bằng tay trong mỗi trường.

## Trường Q(√2)

A2 đã chỉ ra rằng các số thực $a + b\sqrt 2$ với $a, b \in \mathbb{Q}$ tạo thành một trường $\mathbb{Q}(\sqrt 2)$ (A2, @ex:fld-q-sqrt2). Tổng và tích vẫn nằm trong tập đó, theo
$$ (a + b\sqrt 2)(c + d\sqrt 2) = (ac + 2bd) + (ad + bc)\sqrt 2 , $$
và số liên hợp $a - b\sqrt 2$ cho nghịch đảo:
$$ \frac{1}{a + b\sqrt 2} = \frac{a - b\sqrt 2}{a^2 - 2b^2} . $$
Mẫu số $a^2 - 2b^2$ chỉ bằng không khi $a = b = 0$, vì $\sqrt 2$ vô tỉ. Ví dụ $1/(3 + 2\sqrt 2) = 3 - 2\sqrt 2$, vì $9 - 8 = 1$. Mỗi phần tử chỉ có một dạng như vậy: nếu $a + b\sqrt 2 = 0$ với $b \neq 0$, thì $\sqrt 2 = -a/b$ sẽ là số hữu tỉ. Vậy $1$ và $\sqrt 2$ tạo thành một cơ sở của $\mathbb{Q}(\sqrt 2)$ trên $\mathbb{Q}$, và lưới của @fig:fext-opening là một hình ảnh của cơ sở này. Số $a^2 - 2b^2$ là chuẩn của $a + b\sqrt 2$ mà A4 đã dùng cho $\mathbb{Z}[\sqrt 2]$ (A4, @sec:idom-quadratic). @sec:fext-compute cho mọi trường của chương này một chuẩn.

## Trường Q(√2, √3)

Bây giờ hãy thêm $\sqrt 3$. Tập $\mathbb{Q}(\sqrt 2, \sqrt 3)$ các số
$$ a + b\sqrt 2 + c\sqrt 3 + d\sqrt 6, \qquad a, b, c, d \in \mathbb{Q}, $$
đóng với phép cộng, và đóng với phép nhân theo bảng $\sqrt 2 \cdot \sqrt 3 = \sqrt 6$, $\sqrt 2 \cdot \sqrt 6 = 2\sqrt 3$, $\sqrt 3 \cdot \sqrt 6 = 3\sqrt 2$, cùng với các bình phương $2$, $3$ và $6$. Kết quả @eq:fext-rationalize nói rằng nghịch đảo của $1 + \sqrt 2 + \sqrt 3$ nằm trong tập đó. @ex:fext-inverse-sqrt23 chỉ ra rằng mọi phần tử khác không đều có nghịch đảo trong tập đó.

::: example ex:fext-inverse-sqrt23 (Nghịch đảo qua hai bước)
Hãy viết một phần tử dưới dạng $u + v\sqrt 3$ với $u = a + b\sqrt 2$ và $v = c + d\sqrt 2$ trong $\mathbb{Q}(\sqrt 2)$. Khi đó
$$ (u + v\sqrt 3)(u - v\sqrt 3) = u^2 - 3v^2 , $$
số này nằm trong $\mathbb{Q}(\sqrt 2)$, và nghịch đảo của $u^2 - 3v^2$ có được từ công thức cho $\mathbb{Q}(\sqrt 2)$ ở trên. Cách này dùng được khi $u^2 - 3v^2 \neq 0$. Nếu $u^2 = 3v^2$ với $v \neq 0$, thì $\sqrt 3 = \pm u/v$ sẽ nằm trong $\mathbb{Q}(\sqrt 2)$, và A2 đã chỉ ra rằng điều đó không đúng (A2, @ex:fld-tower-sqrt2-sqrt3). Thật vậy, từ $(a + b\sqrt 2)^2 = 3$ suy ra $2ab = 0$ và $a^2 + 2b^2 = 3$, nên $3$ hoặc $6$ sẽ là bình phương của một số hữu tỉ. Với $1 + \sqrt 2 + \sqrt 3$ ta có $u = 1 + \sqrt 2$ và $v = 1$, nên $u^2 - 3v^2 = 2\sqrt 2$, chính là mẫu số của @eq:fext-rationalize.
:::

Vậy $\sqrt 3$ là mới trên $\mathbb{Q}(\sqrt 2)$, và bốn số $1$, $\sqrt 2$, $\sqrt 3$, $\sqrt 6$ là một cơ sở của $\mathbb{Q}(\sqrt 2, \sqrt 3)$ trên $\mathbb{Q}$: một tổ hợp $u + v\sqrt 3$ bằng không thì có $v = 0$ (nếu không thì $\sqrt 3 = -u/v$), và khi đó $u = 0$. Trường này là một không gian có số chiều 4 trên $\mathbb{Q}$, và là một không gian có số chiều 2 trên $\mathbb{Q}(\sqrt 2)$.

## Trường Q(∛2)

Cho $\theta = \sqrt[3]{2}$ là căn bậc ba thực của 2, và cho $\mathbb{Q}(\theta)$ là tập các số $a + b\theta + c\theta^2$ với $a$, $b$, $c$ hữu tỉ. Các tích suy ra từ $\theta^3 = 2$:
$$ \theta \cdot \theta^2 = 2, \qquad \theta^2 \cdot \theta^2 = 2\theta . $$
Để tìm nghịch đảo thì một số liên hợp là không đủ. Để nghịch đảo $1 + \theta + \theta^2$, hãy nhớ lại đẳng thức $(\theta - 1)(\theta^2 + \theta + 1) = \theta^3 - 1 = 1$. Vậy
$$ \frac{1}{1 + \sqrt[3]{2} + \sqrt[3]{4}} = \sqrt[3]{2} - 1 . $$ {#eq:fext-cbrt-inverse}
Nói chung không có thừa số nào để đoán, và @sec:fext-compute tìm nghịch đảo bằng thuật toán Euclid mở rộng. Các số $1$, $\theta$, $\theta^2$ là một cơ sở trên $\mathbb{Q}$. Nếu $a + b\theta + c\theta^2 = 0$ với $(a, b, c) \neq 0$, thì $\theta$ sẽ là một nghiệm của một đa thức bậc không quá 2 trên $\mathbb{Q}$, và @ex:fext-cbrt2-degree chỉ ra rằng không phải vậy. Trường $\mathbb{Q}(\theta)$ có bậc 3 trên $\mathbb{Q}$, và nó nằm trong $\mathbb{R}$. Hai căn bậc ba còn lại của 2 là $\omega\theta$ và $\omega^2\theta$, với $\omega$ ở dưới đây (@fig:fext-cube-roots), và chúng không phải là số thực. Vậy chúng không nằm trong $\mathbb{Q}(\theta)$.

::: figure fig:fext-cube-roots {fig=a5-fext-cube-roots width=0.6}
Ba căn bậc ba của 2 trong mặt phẳng phức, tại các đỉnh của một tam giác đều trên đường tròn bán kính $\sqrt[3]{2}$. Chỉ có $\theta = \sqrt[3]{2}$ là số thực. Trường $\mathbb{Q}(\theta)$ nằm trong $\mathbb{R}$, nên nó không chứa $\omega\theta$ và cũng không chứa $\omega^2\theta$, dù cả ba có cùng đa thức $x^3 - 2$.
:::

## Các trường Q(i) và Q(ω)

Các số hữu tỉ Gauss $\mathbb{Q}(i) = \{a + bi : a, b \in \mathbb{Q}\}$ là các số phức có phần thực và phần ảo hữu tỉ. Chúng tạo thành một trường, với $1/(a + bi) = (a - bi)/(a^2 + b^2)$.

Cho $\omega = (-1 + \sqrt{-3})/2 = e^{2\pi i/3}$, một nghiệm của $x^2 + x + 1$, nên $\omega^2 = -1 - \omega$ và $\omega^3 = 1$. Tập $\mathbb{Q}(\omega)$ các số $a + b\omega$ đóng với phép nhân:
$$ (a + b\omega)(c + d\omega) = ac + (ad + bc)\omega + bd\omega^2 = (ac - bd) + (ad + bc - bd)\omega . $$
Số liên hợp của $a + b\omega$ là $a + b\omega^2 = (a - b) - b\omega$, và $(a + b\omega)(a + b\omega^2) = a^2 - ab + b^2$, số này dương trừ khi $a = b = 0$. Vậy $\mathbb{Q}(\omega)$ là một trường. Vì $\sqrt{-3} = 2\omega + 1$, nó là trường $\mathbb{Q}(\sqrt{-3})$. Các căn của đơn vị $i$ và $\omega$ trở lại trong Chương 7, chương xây dựng các trường của mọi căn của đơn vị.

## Trường có bốn phần tử

Trường thứ tư là hữu hạn. Cho $\mathbb{F}_4 = \mathbb{F}_2[x]/(x^2 + x + 1)$, và cho $\alpha$ là lớp của $x$ (A4, @ex:rquo-f4). Các phần tử của nó là $0$, $1$, $\alpha$ và $\alpha + 1$, và một quy tắc duy nhất $\alpha^2 = \alpha + 1$ cho mọi tích. @fig:fext-f4 cho thấy hai bảng. Ở đây $1 + 1 = 0$, nên $\mathbb{F}_4$ có đặc số 2. Cơ sở $1$, $\alpha$ làm nó thành một không gian có số chiều 2 trên $\mathbb{F}_2$, và vì vậy nó có $2^2 = 4$ phần tử. Các lũy thừa của $\alpha$ chạy qua cả ba phần tử khác không: $\alpha$, $\alpha^2 = \alpha + 1$, $\alpha^3 = 1$.

::: figure fig:fext-f4 {fig=a5-fext-f4 width=0.95}
Trường $\mathbb{F}_4$. Bên trái và ở giữa: bảng cộng và bảng nhân của nó, với mỗi ô được tô theo giá trị của nó. Bên phải: ba phần tử khác không trên một đường tròn, mỗi mũi tên là một phép nhân với $\alpha$. Các mũi tên khép lại sau ba bước, vì $\alpha^3 = 1$. Vậy các phần tử khác không tạo thành một nhóm cyclic cấp 3.
:::

## Bốn trường có gì chung

Mỗi trường trong bốn trường được dựng từ một trường nhỏ hơn $K$, ở đây là $\mathbb{Q}$ hoặc $\mathbb{F}_2$, bằng một hoặc hai phần tử mới. Mỗi trường là một không gian vectơ hữu hạn chiều trên $K$, với một cơ sở gồm các tích của các lũy thừa của các phần tử mới. Trong mỗi trường, một đa thức trên $K$ cho phép nhân: $x^2 - 2$ và $x^2 - 3$, $x^3 - 2$, $x^2 + 1$, $x^2 + x + 1$. Và trong mỗi trường, việc tìm nghịch đảo cần một phép tính: một số liên hợp, một thừa số của $\theta^3 - 1$, hoặc một bảng. Phần còn lại của chương làm chính xác ba sự kiện này cho mọi trường.

::: check chk:fext-examples
1. Viết $1/(1 - \sqrt 2)$ dưới dạng $a + b\sqrt 2$.
2. Trong $\mathbb{Q}(\sqrt 2, \sqrt 3)$, tính $(\sqrt 2 + \sqrt 3)^2$ và $(\sqrt 2 + \sqrt 6)\sqrt 3$ theo cơ sở $1$, $\sqrt 2$, $\sqrt 3$, $\sqrt 6$.
3. Trong $\mathbb{Q}(\sqrt[3]{2})$, tính $(1 + \sqrt[3]{2})^3$ theo cơ sở $1$, $\sqrt[3]{2}$, $\sqrt[3]{4}$.
4. Trong $\mathbb{F}_4$, tính $(\alpha + 1)^2$ và nghịch đảo của $\alpha$.
:::
