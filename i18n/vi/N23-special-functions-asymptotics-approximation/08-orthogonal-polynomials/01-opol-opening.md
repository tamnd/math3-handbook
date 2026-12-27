---
title: "Ba điểm là đủ"
source: content/N23-special-functions-asymptotics-approximation/08-orthogonal-polynomials/01-opol-opening.md
source_hash: "41932e25"
translator: agent
reviewed_by: ""
---

Ta muốn tìm $I = \int_{-1}^1 e^x \, dx$ từ ba giá trị của hàm. Ta đã biết kết quả, $I = e - \frac1e = 2.350402387$, nên ta có thể đo sai số. Quy tắc Simpson lấy hai đầu và điểm giữa:
$$ \tfrac13 \big( e^{-1} + 4 e^0 + e^1 \big) = 2.362053757 . $$
Sai số là $1.17 \cdot 10^{-2}$. Bây giờ ta lấy ba điểm khác và các trọng số khác:
$$ \tfrac59 \, e^{-\sqrt{3/5}} + \tfrac89 \, e^0 + \tfrac59 \, e^{\sqrt{3/5}} = 2.350336929 . $$ {#eq:opol-three-point}
Sai số là $6.5 \cdot 10^{-5}$. Số lần gọi hàm vẫn như trước, còn sai số nhỏ hơn 178 lần. Phần (a) của @fig:opol-simpson cho thấy các nút của cả hai quy tắc.

Phần (b) cho thấy lý do. Cả hai quy tắc đều chính xác với các lũy thừa thấp của $x$, nhưng quy tắc thứ hai chính xác với nhiều lũy thừa hơn. Với $m$ lẻ, cả hai quy tắc cho giá trị đúng là 0. Với $m = 4$, quy tắc Simpson cho $\frac23$ thay vì $\frac25$. Quy tắc @eq:opol-three-point chính xác với mọi đa thức bậc không vượt quá 5. Đối với $e^x$, các lũy thừa đầu tiên đóng góp phần lớn giá trị.

## Vì sao là các điểm này

Cho $x_1$, $x_2$, $x_3$ là ba điểm phân biệt, và đặt $q(x) = (x - x_1)(x - x_2)(x - x_3)$. Dù chọn các điểm thế nào, luôn có các trọng số $w_1$, $w_2$, $w_3$ sao cho
$$ \int_{-1}^1 f(x) \, dx = \sum_{k=1}^3 w_k f(x_k) $$ {#eq:opol-rule-three}
với mọi đa thức $f$ bậc không vượt quá 2: ta lấy tích phân của đa thức nội suy. Bây giờ giả sử $f$ có bậc không vượt quá 5. Ta chia cho $q$. Khi đó $f = q g + r$, trong đó $g$ và $r$ có bậc không vượt quá 2. Quy tắc không thấy phần thứ nhất, vì $q(x_k) = 0$:
$$ \sum_{k=1}^3 w_k f(x_k) = \sum_{k=1}^3 w_k r(x_k) = \int_{-1}^1 r \, dx = \int_{-1}^1 f \, dx - \int_{-1}^1 q g \, dx . $$

Vậy @eq:opol-rule-three đúng với mọi đa thức đến bậc 5 khi và chỉ khi
$$ \int_{-1}^1 q(x) \, g(x) \, dx = 0 \qquad \text{với mọi đa thức } g \text{ bậc không vượt quá 2.} $$ {#eq:opol-orthogonal-three}
Đây là một điều kiện chỉ đối với $q$. Điều kiện này nói rằng $q$ trực giao với mọi đa thức bậc thấp hơn. Đa thức $q(x) = x^3 - \frac35 x$ thỏa mãn điều kiện này. Tích phân của $q$ và của $x^2 q$ bằng 0 vì các hàm này là hàm lẻ, và
$$ \int_{-1}^1 x \, q(x) \, dx = \frac25 - \frac35 \cdot \frac23 = 0 . $$
Các không điểm của $q$ là $0$ và $\pm\sqrt{3/5}$. Các trọng số được suy ra từ các lũy thừa 1 và $x^2$: nếu hai nút ngoài có cùng trọng số $w$ thì $2w + w_2 = 2$ và $2w \cdot \frac35 = \frac23$. Vậy $w = \frac59$ và $w_2 = \frac89$.

Đa thức $q$ không phải là mới. Đa thức Legendre $P_3(x) = \frac12(5x^3 - 3x)$ của @def:frob-legendre-poly bằng $\frac52 q$, và @thm:frob-legendre-orthogonal nói rằng đa thức này trực giao với $P_0$, $P_1$ và $P_2$. Các nút tốt là các không điểm của $P_3$.

## Các câu hỏi

Ý tưởng này để lại nhiều câu hỏi. Nếu tích phân có một hàm trọng, chẳng hạn $\int e^{-x^2} f(x) \, dx$, hoặc nếu thay cho tích phân ta có một tổng trên vô hạn điểm, thì đa thức nào thay cho $P_3$? Các không điểm có luôn thực và phân biệt hay không, và chúng có nằm ở nơi có trọng hay không? Các trọng số có dương hay không? Sai số lớn bao nhiêu? Làm thế nào để tìm 100 nút mà không mất chữ số nào?

Tất cả các câu hỏi này có chung một câu trả lời. Với mỗi độ đo dương có các mômen hữu hạn, có một dãy đa thức $p_0, p_1, p_2, \dots$ đôi một trực giao. Chúng thỏa mãn một hệ thức truy hồi ba số hạng, và các số trong hệ thức này lập thành một ma trận. Ma trận này biết tất cả: các trị riêng của ma trận là các nút, các vectơ riêng cho các trọng số, và nếu các phần tử của ma trận bị chặn thì ma trận xác định độ đo, không kể một thừa số hằng. Các đa thức cổ điển Legendre, Hermite, Laguerre và Jacobi là những trường hợp mà ta còn có công thức cho tất cả các số.

::: check chk:opol-opening
1. Quy tắc Simpson và quy tắc @eq:opol-three-point cho các giá trị nào của $\int_{-1}^1 x^4 \, dx$? Quy tắc thứ hai cho giá trị nào của $\int_{-1}^1 x^6 \, dx$?
2. Các nút và các trọng số của một quy tắc ba nút trên $[0, 2]$ chính xác đến bậc 5 là gì?
3. Vì sao không quy tắc ba nút nào có thể chính xác với mọi đa thức bậc 6 trên $[-1, 1]$?
:::
