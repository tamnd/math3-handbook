---
title: "Chỗ cắt nhau và chỗ gãy"
source: content/G7-algebraic-varieties/06-plane-curves/01-pcrv-opening.md
source_hash: "8b746748"
translator: agent
reviewed_by: ""
---


## Nhìn gần hơn

Lấy đường cong $y^2 = x^3 + x^2$ và nhìn gốc tọa độ qua một kính lúp ngày càng mạnh. Một điểm $(x, y)$ của hình là điểm $(tx, ty)$ của đường cong, trong đó $t$ nhỏ. Vậy hình cho thấy đường cong
$$ (ty)^2 = (tx)^3 + (tx)^2 , \qquad \text{tức là} \qquad y^2 = x^2 + t x^3 . $$
Khi $t \to 0$ số hạng $tx^3$ biến mất. Cái còn lại là $y^2 = x^2$, hai đường thẳng cắt nhau. Trên $\mathbb{R}$ ta thấy đường cong tiến đến các đường thẳng này như thế nào (@fig:pcrv-lowest).

::: figure fig:pcrv-lowest {fig=g7-pcrv-lowest width=0.95}
Đường cong $y^2 = x^3 + x^2$ gần gốc tọa độ, được phóng to $1$, $4$ và $16$ lần. Các đường nét đứt là các không điểm của phần thấp nhất $y^2 - x^2$. Hình cuối gần như chỉ cho thấy các đường thẳng này.
:::

Việc này không cần giới hạn: ta đã sắp các số hạng theo bậc và giữ những số hạng thấp nhất. Điều đó làm được trên mọi trường, và ta sẽ định nghĩa các tiếp tuyến tại các điểm kỳ dị như vậy. Đây là các phần thấp nhất của sáu đường cong trong hình mở đầu.

| Đường cong | Phần thấp nhất tại gốc tọa độ | Các không điểm của phần thấp nhất |
| --- | --- | --- |
| $y^2 = x^3 + x^2$ | $y^2 - x^2$ | các đường thẳng $y = x$ và $y = -x$ |
| $y^2 = x^3 - x^2$ | $y^2 + x^2$ | các đường thẳng $y = ix$ và $y = -ix$, trong đó $i^2 = -1$ |
| $y^2 = x^3$ | $y^2$ | đường thẳng $y = 0$, hai lần |
| $y^2 - y^3 = x^4$ | $y^2$ | đường thẳng $y = 0$, hai lần |
| $(x^2 + y^2)^2 + 3x^2y = y^3$ | $3x^2y - y^3$ | các đường thẳng $y = 0$ và $y = \pm\sqrt{3}\,x$ |
| $y^3 = x^4$ | $y^3$ | đường thẳng $y = 0$, ba lần |

## Điều một hình thực che giấu

Một hình thực có thể đánh lừa ta theo ba cách.

- *Thiếu nhánh.* Điểm thực cô lập của đường cong thứ hai là một chỗ cắt nhau trên $\mathbb{C}$, nhưng hai tiếp tuyến của nó không thực.
- *Thiếu chỗ gãy.* Các điểm thực của $y^3 = x^4$ lập thành đồ thị của $y = x^{4/3}$, vốn có đạo hàm tại $0$. Nhưng phần thấp nhất có bậc $3$.
- *Thiếu điểm.* Một hình thực cho thấy một phần afin của đường cong, và các điểm ở vô cực cũng có thể kỳ dị.

Vì vậy ta làm việc với các phương trình trên một trường đóng đại số. Các hình trong chương này là hình thực, và ta nói rõ chúng bỏ sót điều gì.

## Hai câu hỏi

1. Phần thấp nhất có phụ thuộc vào tọa độ không? Một đường cong trong $\mathbb{P}^2$ không có phần afin nào được ưu tiên. Đây là chủ đề của @sec:pcrv-multiplicity.
2. Khi nào hai điểm kỳ dị trông giống nhau? Đường cong thứ ba và đường cong thứ tư có cùng phần thấp nhất $y^2$. Trong @sec:pcrv-double ta tìm ra những số hạng tiếp theo nào là đáng kể.

::: example ex:pcrv-hidden (Các số hạng tiếp theo)
Cho $\operatorname{char} k \ne 2$ và $f = y^2 - 2x^2y + x^4 + y^3$. Phần thấp nhất là $y^2$. Các số hạng tiếp theo trên trục $x$ dường như là $x^4$, như với $y^2 + x^4$, nơi hai nhánh chạm nhau: $y^2 + x^4 = (y - ix^2)(y + ix^2)$ với $i^2 = -1$. Nhưng $f = (y - x^2)^2 + y^3$. Với $u = y - x^2$ ta được $f = u^2 + (x^2 + u)^3 = u^2 + x^6 + \cdots$. Vậy hai nhánh ở gần $u = \pm ix^3$. Cả hai đi theo parabol $y = x^2$, và chúng tiếp xúc nhau chặt hơn hai nhánh của $y^2 + x^4 = 0$.
:::

Vậy trước khi đọc ra một số hạng, ta phải chọn đúng tọa độ, ở đây là $x$ và $u$. Nói chung $u$ là $y$ trừ đi một chuỗi lũy thừa theo $x$, và bổ đề Hensel sẽ tìm ra chuỗi đó.

::: check chk:pcrv-opening
1. Tìm phần thấp nhất của $x^3 + y^3 - 3xy$ tại gốc tọa độ, và tại điểm $(1, 1)$ phần thấp nhất của $x^2 + y^2 - 2$. Cho $k = \mathbb{C}$.
2. Phóng to đường cong $y = x^2 + x^3$ tại gốc tọa độ với hệ số $1/t$, như trên. Bạn thấy đường thẳng nào khi $t$ nhỏ?
3. Vì sao hình thực của $x^2 + y^2 = 0$ che giấu một chỗ cắt nhau?
:::
