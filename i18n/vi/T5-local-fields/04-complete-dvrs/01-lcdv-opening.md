---
title: "Mỗi lần nâng lũy thừa xuống thêm một mức"
source: content/T5-local-fields/04-complete-dvrs/01-lcdv-opening.md
source_hash: "fe0cd275"
translator: agent
reviewed_by: ""
---

Lấy $u = 6$ trong $\mathbb{Z}_5$ và nâng nó lên lũy thừa bậc năm nhiều lần liên tiếp.

| $n$ | $0$ | $1$ | $2$ | $3$ |
| --- | --- | --- | --- | --- |
| $6^{5^n}$ modulo $5^5$ | $6$ | $1526$ | $1376$ | $626$ |
| $v_5(6^{5^n} - 1)$ | $1$ | $2$ | $3$ | $4$ |

Lý do nằm ở công thức nhị thức. Cho $u = 1 + 5^ny$ với $n \geq 1$ và với $y \in \mathbb{Z}_5$ không chia hết cho $5$. Ta nói rằng $u$ có *mức* $n$. Khi đó
$$ u^5 = 1 + 5 \cdot 5^ny + 10 \cdot 5^{2n}y^2 + 10 \cdot 5^{3n}y^3 + 5 \cdot 5^{4n}y^4 + 5^{5n}y^5 . $$ {#eq:lcdv-fifth-power}
Mọi số hạng kể từ số hạng thứ ba đều chia hết cho $5^{n + 2}$. Vậy $u^5 \equiv 1 + 5^{n + 1}y \pmod{5^{n + 2}}$. Phần tử khả nghịch $u$ chuyển từ mức $n$ sang mức $n + 1$, và chữ số đầu tiên của nó ở mức mới chính là chữ số cũ.

Cũng công thức đó còn cho biết nhiều hơn. Modulo các lũy thừa ngày càng cao của $5$, ánh xạ $1 + 5^ny \mapsto 5^ny$ biến tích thành tổng, với một sai số cỡ $5^{2n}$. Ta muốn có một ánh xạ không có sai số, và ứng viên là chuỗi quen thuộc của giải tích:
$$ \log(1 + x) = x - \frac{x^2}2 + \frac{x^3}3 - \frac{x^4}4 + \cdots $$
Trong $\mathbb{Q}_5$, số hạng $x^n/n$ có thể lớn hơn $x^n$, vì ta chia cho $n$. Mỗi phép chia cho $5$, cho $25$, v.v. làm mất một số chữ số. Liệu $x^n$ có đủ nhỏ để bù lại phần mất đó không?

::: example ex:lcdv-level-jump (Các bước nhảy không đều khi $p = 2$)
Trong $\mathbb{Z}_2$, phần tử khả nghịch $5 = 1 + 4$ có mức $2$, và $5^2 - 1 = 24$ nên bình phương của nó có mức $3$. Phần tử khả nghịch $3 = 1 + 2$ có mức $1$, nhưng $3^2 - 1 = 8$, nên bình phương của nó có mức $3$. Với $7 = 1 + 6$, mức chuyển từ $1$ sang $4$, vì $7^2 - 1 = 48$. Còn $-1$ có mức $1$, trong khi $(-1)^2 - 1 = 0$, nên $(-1)^2$ nằm trong mọi mức. Vậy hai phần tử khả nghịch cùng mức có thể có bình phương ở các mức khác nhau. Ta sẽ thấy rằng điều này chỉ xảy ra với nhiều nhất một mức, ở đây là mức $1$.
:::

Nếu có một lôgarit trên cả nhóm $1 + 2\mathbb{Z}_2$ biến tích thành tổng thì $2\log(-1) = \log 1 = 0$. Vậy lôgarit đó không thể là đơn ánh. Các căn của đơn vị trong $K$ là một trở ngại đối với lôgarit, và ta phải biết chúng.

## Câu hỏi tương tự cho chuỗi Laurent

Trong $\mathbb{F}_5((t))$, lấy $u = 1 + t^n$. Bây giờ $u^5 = 1 + t^{5n}$, vì các hệ số nhị thức ở giữa bằng $0$. Mức không tăng thêm $1$ mà được nhân với $5$. Các trường $\mathbb{Q}_5$ và $\mathbb{F}_5((t))$ trông giống nhau khi vẽ thành cây, nhưng các nhóm phần tử khả nghịch của chúng không đẳng cấu. Trong $\mathbb{Q}_5$, mỗi phần tử khả nghịch có mức $2$ là lũy thừa bậc năm của một phần tử khả nghịch có mức $1$. Trong $\mathbb{F}_5((t))$, không có phần tử khả nghịch nào có mức $2$ là một lũy thừa bậc năm.

## Các chữ số bảo toàn tích

Bây giờ lấy một phần tử khả nghịch không gần $1$, và nâng nó lên lũy thừa bậc năm nhiều lần liên tiếp. Modulo $5^5 = 3125$, dãy bắt đầu từ $2$ là
$$ 2 , \quad 2^5 = 32 , \quad 2^{25} \equiv 1307 , \quad 2^{125} \equiv 1432 , \quad 2^{625} \equiv 2057 , \quad 2^{3125} \equiv 2057 . $$ {#eq:lcdv-powers-of-two}
Từ một lúc nào đó, dãy không đổi nữa. Giới hạn trong $\mathbb{Z}_5$ là một số $\zeta$ với $\zeta^5 = \zeta$ và $\zeta \equiv 2 \pmod 5$, nên $\zeta$ là một căn bậc bốn của đơn vị. Ta đã tìm được một phần tử có cấp $4$ trong lớp của $2$ mà không phải chọn gì cả. Bốn giới hạn xuất phát từ $1, 2, 3, 4$ lập thành một nhóm, và đó là một bản sao của $\mathbb{F}_5^\times$ trong $\mathbb{Z}_5^\times$.

Vậy nhóm $\mathbb{Q}_5^\times$ có ba phần: các lũy thừa của $5$, bốn căn của đơn vị, và các phần tử khả nghịch gần $1$. Hai phần đầu dễ mô tả. Phần còn lại của chương phát biểu chính xác điều này cho mọi trường địa phương, và xác định phần thứ ba.

::: check chk:lcdv-opening
1. $v_7(8^{49} - 1)$ bằng bao nhiêu?
2. Mức của $(1 + t^2)^{25}$ trong $\mathbb{F}_5((t))$ là bao nhiêu, và mức của $26^{25}$ trong $\mathbb{Q}_5$ là bao nhiêu?
3. Vì sao $v_2(u^2 - 1) \geq 3$ với mỗi số nguyên lẻ $u$?
:::
