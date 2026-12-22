---
title: "Một phần tử nhỏ trong mỗi iđêan"
source: content/T2-algebraic-number-theory/05-geometry-of-numbers/01-geon-opening.md
source_hash: "057986fa"
translator: agent
reviewed_by: ""
---

Một iđêan $\mathfrak{a}$ của $\mathcal{O}_K$ là iđêan chính khi và chỉ khi nó chứa một phần tử có chuẩn $\pm\operatorname{N}\mathfrak{a}$ (@prop:idfn-norm-principal). Mọi phần tử khác không khác của $\mathfrak{a}$ có chuẩn với giá trị tuyệt đối lớn hơn, là một bội của $\operatorname{N}\mathfrak{a}$. Vậy chuẩn nhỏ nhất trong $\mathfrak{a}$ cho biết $\mathfrak{a}$ cách một iđêan chính bao xa. Trong mục này ta tìm một chặn trên của nó bằng một hình vẽ.

## Một iđêan là một dàn

Lấy $K = \mathbb{Q}(\sqrt{-5})$ và iđêan $\mathfrak{a} = (7, 3 + \sqrt{-5})$ có chuẩn $7$. Với tư cách nhóm abel, nó có cơ sở $7$, $3 + \sqrt{-5}$. Trong mặt phẳng phức, các phần tử của nó là các điểm của một mẫu đều đặn, tức là các chấm của @fig:geon-opening. Hình bình hành có các cạnh $7$ và $3 + \sqrt{-5}$ có diện tích $7\sqrt5 = 15.65\ldots$, và các bản sao của nó lát kín mặt phẳng, mỗi bản sao ứng với một chấm.

Chuẩn của $\alpha \in K$ là $\alpha\bar\alpha = \lvert\alpha\rvert^2$, bình phương của khoảng cách từ $0$. Vậy một phần tử có chuẩn nhỏ là một chấm gần $0$, và câu hỏi là: một đĩa quanh $0$ có thể lớn đến đâu, nếu nó không chứa chấm nào khác $0$?

Đặt một đĩa bán kính $\rho$ quanh mỗi chấm. Mỗi hình bình hành ứng với một đĩa. Nếu diện tích $\pi\rho^2$ của một đĩa lớn hơn diện tích $7\sqrt5$ của một hình bình hành thì không đủ chỗ, và hai đĩa phải chồng lên nhau. Tâm $\alpha$ và $\beta$ của chúng có khoảng cách nhỏ hơn $2\rho$. Hiệu $\alpha - \beta$ lại nằm trong $\mathfrak{a}$, vì $\mathfrak{a}$ là một nhóm. Vậy $\mathfrak{a}$ chứa một phần tử khác $0$ với
$$ \lvert\alpha - \beta\rvert^2 < 4\rho^2, \qquad \text{với mỗi } \rho \text{ mà } \pi\rho^2 > 7\sqrt5 . $$
Trong một đĩa có hữu hạn chấm, nên một chấm trong số đó thỏa mãn $\lvert\alpha\rvert^2 \leq \frac{4}{\pi} \cdot 7\sqrt5 = 19.92\ldots$. Chuẩn của một phần tử của $\mathfrak{a}$ là một bội của $7$, nên có một phần tử có chuẩn $7$ hoặc $14$. Hình vẽ cho thấy điều đó. Các chấm gần nhất là $\pm(3 + \sqrt{-5})$ có chuẩn $14$. Vậy $\mathfrak{a}$ không phải iđêan chính, nhưng nó chỉ lệch một nhân tử $2$.

Lập luận không dùng số $7$. Một iđêan $\mathfrak{a}$ của $\mathbb{Z}[\sqrt{-5}]$ cho một mẫu có các ô với diện tích $\operatorname{N}\mathfrak{a} \cdot \sqrt5$, và nó chứa $\alpha \neq 0$ với
$$ \operatorname{N}(\alpha) \leq \frac{4}{\pi}\sqrt5 \cdot \operatorname{N}\mathfrak{a} = 2.847\ldots \cdot \operatorname{N}\mathfrak{a} . $$ {#eq:geon-opening-bound}
Vậy mọi iđêan của vành này chứa một phần tử có chuẩn bằng $1$ hoặc $2$ lần chuẩn của iđêan. Một con số dùng được cho vô hạn iđêan.

## Những gì hình vẽ còn để ngỏ

A7 và @prop:idfn-class-bound xử lý các trường bậc hai ảo theo một cách khác, bằng một vectơ ngắn nhất của một dàn phẳng. Chứng minh đó có hằng số tốt hơn $\frac{2}{\sqrt3} = 1.15\ldots$ thay cho $\frac{4}{\pi} = 1.27\ldots$. Nhưng đó là một chứng minh về hai chiều. Lập luận với các đĩa so sánh hai thể tích, và ta sẽ thấy nó dùng được trong $\mathbb{R}^n$ với mọi $n$. Có ba điểm cần cẩn thận.

1. Lời nói “không đủ chỗ” cần một chứng minh. Ta cũng phải nói những tập nào có thể tích, và ta dùng những quy tắc nào cho thể tích (@sec:geon-lattices và @sec:geon-minkowski).
2. Với $K = \mathbb{Q}(\sqrt2)$, một phép nhúng không tạo thành mẫu nào, vì các số $a + b\sqrt2$ trù mật trên đường thẳng. Tất cả các phép nhúng cùng nhau cho một dàn trong $\mathbb{R}^n$ (@sec:geon-embedding).
3. Khi đó chuẩn không còn là bình phương của một khoảng cách. Ta cần một vật lồi mà trên đó chuẩn nhỏ, và thể tích của nó (@sec:geon-bodies).

Kết quả là @thm:geon-small-element, một chặn giống @eq:geon-opening-bound cho mọi trường số. Hệ quả đầu tiên của nó nói về trường chứ không phải về các iđêan của trường. Iđêan $\mathcal{O}_K$ có chuẩn $1$, và chuẩn của $\alpha \neq 0$ trong nó có giá trị tuyệt đối ít nhất là $1$. Vậy hằng số của trường không thể nhỏ hơn $1$, và điều này buộc biệt thức phải lớn.

::: check chk:geon-opening
1. Iđêan $(3, 1 + \sqrt{-5})$ của $\mathbb{Z}[\sqrt{-5}]$ có chuẩn $3$. Tìm một phần tử khác $0$ có chuẩn nhỏ nhất trong nó.
2. Trong $\mathbb{Z}[i]$, các ô của một iđêan $\mathfrak{a}$ có diện tích $\operatorname{N}\mathfrak{a}$. Lập luận với các đĩa nói gì về $\mathfrak{a}$?
3. Vì sao lập luận cần $\mathfrak{a}$ là một nhóm? Cho một tập điểm trên mặt phẳng, mỗi hình vuông đơn vị ứng với một điểm, không chứa hiệu nào của hai điểm của nó.
:::
