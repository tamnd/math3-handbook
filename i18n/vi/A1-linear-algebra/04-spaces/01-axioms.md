---
title: Các tiên đề
source: content/A1-linear-algebra/04-spaces/01-axioms.md
source_hash: "f5eebbd7"
translator: agent
reviewed_by: ""
---

Trong Chương 1 ta đã cộng các vectơ của $\mathbb{R}^n$ và nhân chúng với số, và ta đã chứng minh tám quy tắc cho hai phép toán này (@prop:vector-arithmetic). Mọi chứng minh về sau về tổng và bội trong $\mathbb{R}^n$ đều chỉ dùng các quy tắc này, không dùng thêm điều gì khác về danh sách số. Vì vậy các chứng minh đó đúng cho mọi đối tượng mà ta cộng được và nhân được với số, miễn là tám quy tắc được thỏa mãn. Mục này biến các quy tắc đó thành một định nghĩa.

::: definition def:vector-space (Không gian vectơ)
**Không gian vectơ** là một tập hợp $V$ cùng với hai phép toán và hai lựa chọn:

- một phép cộng, cho ứng với mọi $\mathbf{u}$ và $\mathbf{v}$ thuộc $V$ một vectơ $\mathbf{u} + \mathbf{v}$ thuộc $V$;
- một phép nhân vô hướng, cho ứng với mọi số thực $c$ và mọi $\mathbf{v}$ thuộc $V$ một vectơ $c\mathbf{v}$ thuộc $V$;
- một vectơ $\mathbf{0}$ thuộc $V$, gọi là vectơ không;
- với mỗi $\mathbf{v}$ thuộc $V$, một vectơ $-\mathbf{v}$ thuộc $V$, gọi là vectơ đối của $\mathbf{v}$;

sao cho với mọi $\mathbf{u}$, $\mathbf{v}$, $\mathbf{w}$ thuộc $V$ và mọi số thực $c$, $d$:

1. $\mathbf{u} + \mathbf{v} = \mathbf{v} + \mathbf{u}$;
2. $(\mathbf{u} + \mathbf{v}) + \mathbf{w} = \mathbf{u} + (\mathbf{v} + \mathbf{w})$;
3. $\mathbf{v} + \mathbf{0} = \mathbf{v}$;
4. $\mathbf{v} + (-\mathbf{v}) = \mathbf{0}$;
5. $1\mathbf{v} = \mathbf{v}$;
6. $(cd)\mathbf{v} = c(d\mathbf{v})$;
7. $c(\mathbf{u} + \mathbf{v}) = c\mathbf{u} + c\mathbf{v}$;
8. $(c + d)\mathbf{v} = c\mathbf{v} + d\mathbf{v}$.

Các phần tử của $V$ được gọi là vectơ, còn các số thực được gọi là vô hướng. Nói chính xác, $V$ là một không gian vectơ thực; @sec:other-fields lấy vô hướng từ những hệ thống số khác.
:::

Tám quy tắc trên là các tiên đề của không gian vectơ. Chúng chính là các quy tắc của @prop:vector-arithmetic, theo đúng thứ tự, nên $\mathbb{R}^n$ với các phép toán của Chương 1 là một không gian vectơ. Mệnh đề đó giờ trở thành một ví dụ của định nghĩa. Mục sau đưa ra nhiều ví dụ khác, và trong mỗi ví dụ, việc cần làm là kiểm tra tám quy tắc.

Hai dòng đầu của định nghĩa ẩn chứa thêm hai điều kiện. Tổng của hai vectơ của $V$ phải thuộc $V$, và mỗi bội cũng vậy. Ta nói $V$ đóng với phép cộng và với phép nhân vô hướng. Các điều kiện này bị vi phạm thường xuyên hơn tám quy tắc. Hãy xét ba tập hợp không phải là không gian vectơ với các phép toán thông thường của $\mathbb{R}^2$ hoặc $\mathbb{R}^3$.

::: example ex:not-spaces (Ba tập hợp không phải là không gian vectơ)
1. Mặt phẳng $z = 1$ trong $\mathbb{R}^3$. Tổng $(0, 0, 1) + (0, 0, 1) = (0, 0, 2)$ không thuộc mặt phẳng này, nên mặt phẳng không đóng với phép cộng.
2. Các vectơ của $\mathbb{R}^2$ có thành phần là số nguyên. Tổng của hai vectơ như vậy có thành phần nguyên, nhưng $\tfrac12 (1, 0)$ thì không. Tập này không đóng với phép nhân vô hướng.
3. Tập $\mathbb{R}^2$ với phép cộng thông thường và một phép nhân mới $c \odot (x, y) = (cx, 0)$. Cả hai phép toán đều cho kết quả trong $\mathbb{R}^2$, và bạn có thể kiểm tra rằng các quy tắc 1 đến 4 và 6 đến 8 đều đúng. Quy tắc 5 sai: $1 \odot (1, 1) = (1, 0)$, khác $(1, 1)$.
:::

Tập thứ ba cho thấy quy tắc 5 là cần thiết. Đó là quy tắc duy nhất ngăn phép nhân làm mất thông tin.

## Những hệ quả đầu tiên

Trong $\mathbb{R}^n$, các đẳng thức $0\mathbf{v} = \mathbf{0}$ và $(-1)\mathbf{v} = -\mathbf{v}$ là hiển nhiên, vì ta có thể tính theo từng thành phần. Trong một không gian vectơ tổng quát, ta không biết gì về các vectơ ngoài tám quy tắc, nên phải chứng minh những điều như vậy từ các quy tắc. Mỗi bước trong các chứng minh dưới đây đều ghi rõ quy tắc được dùng.

::: proposition prop:zero-unique (Một vectơ không và một vectơ đối)
Cho $V$ là một không gian vectơ.

1. Nếu một vectơ $\mathbf{z}$ của $V$ thỏa mãn $\mathbf{v} + \mathbf{z} = \mathbf{v}$ với mọi $\mathbf{v}$ thuộc $V$, thì $\mathbf{z} = \mathbf{0}$.
2. Nếu $\mathbf{v} + \mathbf{w} = \mathbf{0}$ thì $\mathbf{w} = -\mathbf{v}$.
:::

::: proof
Với phần 1, lấy $\mathbf{v} = \mathbf{0}$ trong điều kiện của $\mathbf{z}$, ta được $\mathbf{0} + \mathbf{z} = \mathbf{0}$. Khi đó
$$ \mathbf{z} \overset{3}{=} \mathbf{z} + \mathbf{0} \overset{1}{=} \mathbf{0} + \mathbf{z} = \mathbf{0} , $$
trong đó số ghi trên mỗi dấu bằng là quy tắc được dùng. Với phần 2,
$$ \mathbf{w} \overset{3}{=} \mathbf{w} + \mathbf{0} \overset{4}{=} \mathbf{w} + (\mathbf{v} + (-\mathbf{v})) \overset{2}{=} (\mathbf{w} + \mathbf{v}) + (-\mathbf{v}) \overset{1}{=} (\mathbf{v} + \mathbf{w}) + (-\mathbf{v}) = \mathbf{0} + (-\mathbf{v}) \overset{1}{=} -\mathbf{v} + \mathbf{0} \overset{3}{=} -\mathbf{v} . $$
:::

::: lean prop:zero-unique
:::

Như vậy vectơ không và các vectơ đối được xác định hoàn toàn bởi phép cộng. Một không gian vectơ không thể có hai vectơ không, và một vectơ không thể có hai vectơ đối. Phần 2 cho một cách nhận ra vectơ đối: vectơ nào cộng với $\mathbf{v}$ cho $\mathbf{0}$ thì chính là $-\mathbf{v}$. Ta viết $\mathbf{u} - \mathbf{v}$ thay cho $\mathbf{u} + (-\mathbf{v})$.

Một điều nữa sẽ giúp ích khi làm việc với vô hướng. Nếu một vectơ $\mathbf{u}$ thỏa mãn $\mathbf{u} + \mathbf{u} = \mathbf{u}$ thì $\mathbf{u} = \mathbf{0}$. Thật vậy, cộng $-\mathbf{u}$ vào bên phải hai vế rồi dùng các quy tắc 2, 4 và 3:
$$ \mathbf{u} \overset{3}{=} \mathbf{u} + \mathbf{0} \overset{4}{=} \mathbf{u} + (\mathbf{u} + (-\mathbf{u})) \overset{2}{=} (\mathbf{u} + \mathbf{u}) + (-\mathbf{u}) = \mathbf{u} + (-\mathbf{u}) \overset{4}{=} \mathbf{0} . $$ {#eq:self-sum}

::: proposition prop:scalar-rules (Số không và trừ một)
Cho $V$ là một không gian vectơ, $\mathbf{v}$ là một vectơ của $V$ và $c$ là một số thực. Khi đó
$$ 0\mathbf{v} = \mathbf{0}, \qquad c\mathbf{0} = \mathbf{0}, \qquad (-1)\mathbf{v} = -\mathbf{v} . $$
:::

::: proof
Theo quy tắc 8, $0\mathbf{v} = (0 + 0)\mathbf{v} = 0\mathbf{v} + 0\mathbf{v}$, nên $0\mathbf{v} = \mathbf{0}$ theo @eq:self-sum. Theo các quy tắc 3 và 7, $c\mathbf{0} = c(\mathbf{0} + \mathbf{0}) = c\mathbf{0} + c\mathbf{0}$, nên lại theo @eq:self-sum, $c\mathbf{0} = \mathbf{0}$. Cuối cùng,
$$ \mathbf{v} + (-1)\mathbf{v} \overset{5}{=} 1\mathbf{v} + (-1)\mathbf{v} \overset{8}{=} (1 + (-1))\mathbf{v} = 0\mathbf{v} = \mathbf{0} , $$
nên $(-1)\mathbf{v} = -\mathbf{v}$ theo phần 2 của @prop:zero-unique.
:::

::: lean prop:scalar-rules
:::

Chứng minh của $(-1)\mathbf{v} = -\mathbf{v}$ là chỗ đầu tiên dùng đến quy tắc 5. Ở tập thứ ba của @ex:not-spaces, nơi quy tắc 5 sai, ta có $(-1) \odot (1, 1) = (-1, 0)$, và đây không phải vectơ đối $(-1, -1)$.

Thư viện Lean của cuốn sách phát biểu định nghĩa dưới dạng một cấu trúc gồm hai phép toán, hai lựa chọn và tám quy tắc, theo thứ tự của văn bản. Thư viện chứng minh hai mệnh đề trên chỉ từ tám quy tắc. Sau đó nó chỉ ra rằng tám quy tắc cho ta một môđun trên $\mathbb{R}$ theo nghĩa của Mathlib, và mọi môđun như vậy đều tuân theo tám quy tắc. Sau chương này, thư viện dùng dạng của Mathlib, có cùng nội dung và đi kèm một kho kết quả lớn.

::: lean def:vector-space
:::

::: pitfall pit:zero-of-space
Vectơ không của một không gian vectơ là vectơ $\mathbf{0}$ trong quy tắc 3, và nó không nhất thiết trông giống số 0. Trong không gian các hàm số ở @sec:examples, vectơ không là hàm số có giá trị 0 tại mọi điểm. Trong @exr:axioms-check có một không gian vectơ mà vectơ không là số 1. Hãy tìm vectơ không từ quy tắc 3, đừng dựa vào cái tên của nó.
:::

::: pitfall pit:exact-degree
Các đa thức có bậc đúng bằng 2 không lập thành không gian vectơ với các phép toán thông thường. Tổng $(x^2 + x) + (-x^2) = x$ có bậc 1, nên tập này không đóng với phép cộng, và nó cũng không chứa đa thức không. Các đa thức có bậc không quá 2 thì lập thành một không gian vectơ, như @sec:examples chỉ ra.
:::

::: check chk:axioms
1. Đường thẳng $y = 2x$ trong $\mathbb{R}^2$ có đóng với phép cộng và phép nhân vô hướng không? Còn đường thẳng $y = 2x + 1$ thì sao?
2. Từ tám quy tắc, hãy chứng minh $-(-\mathbf{v}) = \mathbf{v}$. Bạn dùng phần nào của @prop:zero-unique?
3. Trong $\mathbb{R}^2$, giữ phép nhân vô hướng thông thường và định nghĩa một phép cộng mới $(x, y) \oplus (x', y') = (x + x', 0)$. Những quy tắc nào trong tám quy tắc bị vi phạm?
:::
