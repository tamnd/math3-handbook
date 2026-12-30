---
title: "Một tổng dựng bằng thước"
source: content/G25-incidence-geometry-and-buildings/02-desargues-coordinates/01-dsrg-opening.md
source_hash: "5a3aa308"
translator: agent
reviewed_by: ""
---

Bạn có một tờ giấy với một đường thẳng $m$ và hai điểm $O$ và $I$ trên đó. Hai điểm này biểu diễn các số $0$ và $1$. Hai điểm khác $A$ và $B$ của $m$ biểu diễn các số $a$ và $b$. Bạn được vẽ các đường thẳng, và được vẽ qua một điểm đường song song với một đường thẳng. Điểm biểu diễn $a + b$ nằm ở đâu?

Một đường song song với một đường thẳng $k$ đi qua điểm mà tại đó $k$ cắt đường thẳng ở vô cực. Vậy theo ngôn ngữ của các mặt phẳng, bạn có một đường thẳng $l$, là đường thẳng ở vô cực, và bạn nối các điểm và tìm giao điểm của các đường thẳng. Đường thẳng $m$ cắt $l$ tại một điểm $X$. Đây là các bước.

1. Chọn một điểm phụ $P$ không nằm trên $m$ và không nằm trên $l$.
2. Cho $Y = OP \cap l$. Các đường thẳng $PX$ và $AY$ cắt nhau tại một điểm $Q$.
3. Cho $Z = PB \cap l$. Các đường thẳng $QZ$ và $m$ cắt nhau tại điểm $S$.

Trên giấy, $OPQA$ là một hình bình hành, và $BPQS$ cũng vậy. Hai cạnh đối diện nằm trên $m$ có cùng độ dài và cùng hướng, nên $S$ là điểm biểu diễn $a + b$. Bạn cần năm đường thẳng ngoài $m$ và $l$. Điểm $I$ không được dùng. Điểm này cần cho một tích, trong @sec:dsrg-drawing.

Tờ giấy biết độ dài, nhưng các bước thì không. Các bước có nghĩa trong mỗi mặt phẳng có một đường thẳng $l$ và một đường thẳng $m \ne l$. Ở đó $S$ có còn là một tổng không? Phép thử đầu tiên là cách chọn $P$. Một người bạn có thể chọn một điểm phụ khác. Người bạn đó có được cùng điểm $S$ không?

::: example ex:dsrg-moulton-sum (Hai điểm phụ)
Cho $m$ là trục $y$ với $O = (0, 0)$, $A = (0, 2)$ và $B = (0, -1)$. Bạn chọn $P = (1, 0)$, và người bạn chọn $P' = (-1, 0)$.

Trước hết lấy mặt phẳng thông thường. Với $P$, điểm $Q$ là $(1, 2)$, vì $OP$ nằm ngang và $PX$ là đường thẳng đứng qua $P$. Đường thẳng $PB$ có hệ số góc $1$. Đường thẳng có hệ số góc $1$ qua $Q$ là $y = x + 1$, và nó cắt $m$ tại $S = (0, 1)$. Với $P'$, điểm $Q'$ là $(-1, 2)$, và $P'B$ có hệ số góc $-1$. Đường thẳng qua $Q'$ là $y = 1 - x$, và nó cũng cắt $m$ tại $(0, 1)$. Kết quả là $2 + (-1) = 1$ trong cả hai trường hợp.

Bây giờ lấy mặt phẳng Moulton của @sec:plax-moulton. Với $P$, không có gì thay đổi, vì hai đường thẳng có hệ số góc $1$ không gãy. Với $P'$, đường thẳng qua $P' = (-1, 0)$ và $B = (0, -1)$ là một đường gãy. Nửa dưới của nó có hệ số góc $-1$, nên nửa trên của nó có hệ số góc $-2$. Đường song song qua $Q' = (-1, 2)$ là $y = -2x$ với $y \ge 0$. Nó cắt $m$ tại điểm $(0, 0)$. Vậy bạn tìm được $2 + (-1) = 1$, còn người bạn tìm được $2 + (-1) = 0$. @fig:dsrg-sum cho thấy cả hai mặt phẳng.
:::

Trên giấy, điều gì làm cho tổng được xác định tốt? Dời tờ giấy dọc theo $m$ sao cho $O$ tới $A$. Phép tịnh tiến này dời $P$ tới $Q$ và $B$ tới $S$. Nó không biết điểm phụ nào đã được chọn, nên $S$ không thể phụ thuộc vào $P$. Trong mặt phẳng Moulton, không có phép tịnh tiến như vậy. Nếu có một phép như vậy, thì bạn và người bạn sẽ được cùng một điểm, và @ex:dsrg-moulton-sum cho thấy rằng hai người không được cùng một điểm. Ở đó, phép dịch $2$ đơn vị theo hướng của trục $y$ không phải là một phép cộng tuyến (@ex:plax-moulton-elations).

Phép tịnh tiến là một [[elation|phép elation]] với trục $l$ và tâm $X$. Vậy câu hỏi là: khi nào một mặt phẳng có mọi phép cộng tuyến có tâm mà nó có thể có? Câu trả lời của chương này có ba phần.

- Một mặt phẳng có mọi phép cộng tuyến có tâm có thể có khi và chỉ khi định lý Desargues đúng trong mặt phẳng đó (@thm:dsrg-baer).
- Trong trường hợp này, các điểm của một đường thẳng có thể được cộng và nhân. Chúng tạo thành một vành chia $D$, và mặt phẳng là $\mathbf{P}^2(D)$ (@thm:dsrg-coordinates).
- Tích giao hoán khi và chỉ khi định lý Pappus đúng. Và định lý Pappus kéo theo định lý Desargues (@thm:dsrg-hessenberg).

::: check chk:dsrg-opening
1. Trong @ex:dsrg-moulton-sum, người bạn cộng theo thứ tự ngược lại: $A = (0, -1)$ và $B = (0, 2)$, với cùng $P' = (-1, 0)$. Trong mặt phẳng Moulton, người bạn tìm được điểm nào?
2. Chỉ ra rằng trong mỗi mặt phẳng, các bước cho $S = A$ với $B = O$, và cho $S = B$ với $A = O$.
3. Cho $m$ là trục $x$ của mặt phẳng Moulton. Vì sao ở đó kết quả không phụ thuộc vào điểm phụ?
:::
