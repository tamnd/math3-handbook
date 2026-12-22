---
title: "Một điểm kép quên đi những gì"
source: content/G13-schemes/01-locally-ringed-spaces/01-lrs-opening.md
source_hash: "843a32e1"
translator: agent
reviewed_by: ""
---

## Hai đường thẳng cắt một parabol

Cho $k$ là một trường và $c \in k$. Parabol $y = x^2$ có vành các hàm $k[x, y]/(y - x^2) \cong k[x]$, vì ta có thể viết $x^2$ thay cho $y$. Các điểm nằm trên đường thẳng $y = c$ thỏa mãn cả hai phương trình, nên vành tự nhiên cho chúng là
$$ k[x, y]/(y - x^2, \ y - c) \cong k[x]/(x^2 - c) . $$ {#eq:lrs-parabola}
Phép chia cho $x^2 - c$ để lại phần dư $a + bx$. Vậy các lớp của $1$ và $x$ là một cơ sở, và số chiều là $2$ với mọi $k$ và mọi $c$.

::: example ex:lrs-parabola (Bốn phép giao với một parabol)
1. *Đường thẳng $y = 1$, với $1 + 1 \ne 0$ trong $k$.* Ở đây $x^2 - 1 = (x - 1)(x + 1)$ với hai nhân tử khác nhau. Theo định lý phần dư Trung Hoa (@thm:rcrt-crt), ánh xạ $p \mapsto (p(1), p(-1))$ cho một đẳng cấu đến $k \times k$. Có hai điểm, và một hàm là một cặp giá trị.
2. *Đường thẳng $y = 0$.* Vành là $k[x]/(x^2)$. Ta viết $\varepsilon$ cho lớp của $x$. Khi đó $\varepsilon \ne 0$ và $\varepsilon^2 = 0$. Có một điểm.
3. *Đường thẳng $y = 1$, với $1 + 1 = 0$ trong $k$.* Bây giờ $x^2 - 1 = (x - 1)^2$, và với $u = x - 1$, vành là $k[u]/(u^2)$. Đường thẳng này là tiếp tuyến của parabol, và quả thật đạo hàm $2x$ bằng $0$ tại mọi điểm.
4. *Đường thẳng $y = -1$ trên $k = \mathbb{R}$.* Vành là $\mathbb{R}[x]/(x^2 + 1) \cong \mathbb{C}$. Hình vẽ cho thấy một đường thẳng không cắt parabol. Nhưng vành này khác $0$, và số chiều của nó vẫn là $2$.
:::

G7 chỉ giữ lại tập các không điểm, và ở đó $k$ đóng đại số. Nó thấy hai điểm trong trường hợp thứ nhất và một điểm trong các trường hợp thứ hai và thứ ba, còn trường hợp thứ tư thì nó không biết đến. Vành giữ được số $2$ trong mọi trường hợp.

## Một hàm có giá trị không ở khắp nơi

Một đa thức $p$ là một hàm trên parabol. Thu hẹp của nó lên điểm kép là lớp của nó trong $k[\varepsilon] = k[x]/(x^2)$, và theo khai triển của $p$ theo các lũy thừa của $x$, lớp này là
$$ p(\varepsilon) = p(0) + p'(0) \, \varepsilon . $$ {#eq:lrs-derivative}
Vậy điểm kép nhớ giá trị tại gốc tọa độ và đạo hàm dọc theo tiếp tuyến. Tập $\{0\}$ chỉ nhớ giá trị.

Một hàm trên điểm kép có những giá trị nào? Một giá trị trong $k$ tại một điểm là ảnh của hàm qua một đồng cấu $k$-đại số đến $k$. Với $k[x]/(x^2 - 1)$ có hai đồng cấu như vậy, $x \mapsto 1$ và $x \mapsto -1$. Với $k[\varepsilon]$ chỉ có $a + b\varepsilon \mapsto a$, vì ảnh của $\varepsilon$ có bình phương bằng $0$. Vậy hàm $\varepsilon$ có giá trị $0$ tại điểm duy nhất, mà $\varepsilon \ne 0$.

::: pitfall pit:lrs-values (Các giá trị không xác định một hàm)
Trong G7, một hàm chính quy bằng $0$ khi mọi giá trị của nó bằng $0$. Trong cuốn sách này, một hàm là một phần tử của một vành, và điều đó có thể sai. Để chứng tỏ hai hàm bằng nhau, hãy so sánh các mầm của chúng, đừng so sánh các giá trị.
:::

## Những gì ta phải dựng

Điểm kép không phải là một không gian với các hàm theo nghĩa của G7 (@def:vspc-space). Ta cần ba thứ để thay vào đó.

- *Một vành cho mỗi tập mở.* Ta dựng các bó vành từ một cơ sở (@sec:lrs-basis) và từ các mảnh của một phủ (@sec:lrs-gluing), và ta chuyển chúng dọc theo các ánh xạ (@sec:lrs-images). Một không gian cùng với một bó như vậy là một không gian vành (@sec:lrs-ringed).
- *Một chỗ cho các giá trị.* Ta đòi hỏi mỗi thớ của bó có đúng một iđêan tối đại (@sec:lrs-local). Khi đó một hàm có một giá trị tại mỗi điểm, trong một trường có thể thay đổi theo điểm (@sec:lrs-values).
- *Các ánh xạ đúng loại.* Một ánh xạ phải tôn trọng các giá trị. Với các hàm không phải là ánh xạ, đây là một điều kiện riêng (@prop:lrs-vanish).

::: check chk:lrs-opening
1. Cắt đường cong $y = x^3$ bằng đường thẳng $y = 0$. Số chiều của vành trên $k$ là bao nhiêu, và vành này nhớ gì về một đa thức $p(x)$?
2. Cho $1 + 1 \ne 0$ trong $k$. Phần tử nào của $k[x]/(x^2 - 1)$ có giá trị $1$ tại $x = 1$ và giá trị $0$ tại $x = -1$?
3. Cắt parabol bằng đường thẳng $y = 2$ trên $k = \mathbb{Q}$. Bạn được vành nào, và vành đó có bao nhiêu đồng cấu $\mathbb{Q}$-đại số đến $\mathbb{Q}$?
:::
