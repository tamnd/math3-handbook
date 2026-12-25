---
title: "Hai đường conic"
source: content/G7-algebraic-varieties/07-bezout-theorem/01-bzt-opening.md
source_hash: "1bfc3341"
translator: agent
reviewed_by: ""
---


## Phép thế

Vì sao phép thế đếm tốt đến vậy với parabol? Đường conic xạ ảnh $yz = x^2$ là tập các điểm $[st : t^2 : s^2]$ với $[s : t] \in \mathbb{P}^1$. Cho $G$ là một dạng bậc $e$ không triệt tiêu trên toàn bộ đường conic. Khi đó $G(st, t^2, s^2)$ là một dạng khác không bậc $2e$ theo $s$ và $t$. Nó có đúng $2e$ không điểm, nếu ta đếm từng nhân tử tuyến tính (@prop:pvar-line-hypersurface). Vậy đường conic gặp một đường cong bậc $e$ tại $2e$ điểm, đếm theo cách này.

Với một đường thẳng ta làm giống như vậy, và phép đếm cho $1 \cdot e$. Điều này gợi ý rằng hai đường cong bậc $d$ và $e$ gặp nhau tại $de$ điểm. Nhưng hầu hết các đường cong không có tham số hóa. Đường bậc ba $y^2 = x^3 - x$ không có tham số hóa nào nếu $\operatorname{char} k \ne 2$ (@prop:mrat-cubic-not-rational). Vì vậy với mỗi điểm chung ta cần một số không dùng đến tham số hóa.

## Bốn điều chỉnh

Con số $de$ là sai nếu ta đếm một cách ngây thơ. Có bốn điều không ổn.

*Các thành phần chung.* Các đường cong $xy = 0$ và $xz = 0$ có chung một đường thẳng. Ta phải loại trừ những cặp như vậy.

*Các điểm nằm ngoài mặt phẳng thực.* Đường thẳng $y = -1$ và parabol $y = x^2$ có các điểm chung $(\pm i, -1)$. Vậy trường phải đóng đại số.

*Các điểm ở vô cực.* Hai đường tròn $x^2 + y^2 + ax + by + c = 0$ gặp nhau tại nhiều nhất hai điểm của mặt phẳng afin, vì hiệu của hai phương trình là tuyến tính. Hai điểm còn lại là $[1 : i : 0]$ và $[1 : -i : 0]$, và chúng nằm trên mọi đường tròn. Vậy ta đếm trong $\mathbb{P}^2$.

*Tiếp xúc.* Một đường thẳng di chuyển về phía một tiếp tuyến có hai điểm chung với đường cong, và hai điểm này chập vào nhau (@fig:bzt-move). Tiếp điểm phải được đếm hai lần.

::: figure fig:bzt-move {fig=g7-bzt-move width=0.62}
Parabol $y = x^2$ và bốn đường thẳng song song $y = x + c$. Hai điểm chung chập vào nhau khi $c$ giảm đến $-\frac{1}{4}$, khi đó đường thẳng là một tiếp tuyến. Với $c$ nhỏ hơn các điểm này không thực.
:::

Ba điều chỉnh đầu chọn đúng khung cảnh: các dạng không có nhân tử chung trên một trường đóng đại số, trong $\mathbb{P}^2$. Điều chỉnh cuối cần một định nghĩa. Với một đường thẳng và một đường cong, Chương 6 có cấp của một không điểm trên đường thẳng (@prop:pcrv-lines). Nhưng cả hai đường cong có thể kỳ dị tại điểm đó, như điểm lùi $y^2 = x^3$ và điểm nút $y^2 = x^3 + x^2$ tại gốc tọa độ. Ta muốn một định nghĩa cho mọi trường hợp, và đại số cho ta định nghĩa đó.

::: check chk:bzt-opening
1. Tìm bốn điểm chung của các đường tròn $x^2 + y^2 = 1$ và $(x - 1)^2 + y^2 = 1$ trên $\mathbb{C}$.
2. Thay tham số hóa của đường conic $yz = x^2$ vào $y^2 = z^2$, và đếm các không điểm. Những điểm chung nào không thực?
3. Đường thẳng $y = 0$ gặp đường cong $y = x^3 - x^2$ tại gốc tọa độ bao nhiêu lần?
:::
