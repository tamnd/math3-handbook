---
title: "Khi nào một cobordism là một hình trụ?"
source: content/G9-differential-topology/09-h-cobordism-theorem/01-hcob-opening.md
source_hash: "89d7584e"
translator: agent
reviewed_by: ""
---

Hình trụ $V \times [0, 1]$ là cobordism tẻ nhạt nhất từ $V$ đến $V$. Hãy thêm vào đó một số cặp quai chuẩn, trượt các quai qua nhau, và di chuyển các mặt cầu dán. Bạn vẫn có hình trụ đó, nhưng không ai còn nhìn ra nó, như trong @fig:hcob-opening. Bây giờ bạn nhận được một danh sách các quai như thế từ một người khác. Làm thế nào để biết đó có phải là một hình trụ hay không?

## Một phép thử dễ tính

Một hình trụ co về đầu dưới của nó, nên $H_*(V \times [0, 1], V \times 0) = 0$. Đây là một phép thử. Từ danh sách các quai ta có các ma trận $D_\lambda$, và các ma trận này cho $H_*(W, V)$ bằng một phép tính hữu hạn. Hãy xem một số cobordism $W$ từ $V$ đến $V'$, với số $c_\lambda$ các quai chỉ số $\lambda$.

| $W$ | $V$ và $V'$ | $c_0, c_1, c_2, \dots$ | $H_*(W, V)$ |
| --- | --- | --- | --- |
| hình vành khăn, xây như một hình trụ | các đường tròn | $0, 0, 0$ | $0$ |
| hình vành khăn, có một dải và một nắp | các đường tròn | $0, 1, 1$ | $0$ |
| mặt xuyến có hai lỗ | các đường tròn | $0, 2, 0$ | $H_1 = \mathbb{Z}^2$ |
| $S^2 \times D^4$ bỏ đi một quả cầu nhỏ ở phần trong | $S^5$ và $S^2 \times S^3$ | $0, 0, 1, 0, 0, 0, 0$ | $H_2 = \mathbb{Z}$ |

Trong hàng thứ ba và hàng thứ tư, nhóm này khác $0$, nên các cobordism đó không phải là hình trụ. Trong hai hàng đầu, nhóm này bằng $0$. Như thế đã đủ chưa? Trong số chiều $2$ thì đủ, theo sự phân loại các mặt. Trong trường hợp tổng quát thì câu trả lời là không: @sec:hcob-spheres có một cobordism có số chiều $6$ giữa hai mặt cầu; cobordism này vượt qua phép thử mà không phải là hình trụ. Nhóm cơ bản của nó không tầm thường. Điều bất ngờ là đây là trở ngại duy nhất. Nếu mọi nhóm cơ bản đều tầm thường và số chiều ít nhất là $6$ thì phép thử cho câu trả lời.

## Ta được lợi gì

Một định lý như thế biến đại số thành hình học. Các nhóm đồng điều không nói gì về các ánh xạ trơn, vậy mà chúng sẽ cho ta một vi phôi. Một hệ quả nói về các mặt cầu. Hãy lấy một đa tạp đóng đơn liên có đồng điều của $S^n$, và cắt bỏ hai đĩa nhỏ. Phần còn lại là một cobordism giữa hai mặt cầu, và nó vượt qua phép thử. Nếu nó là một hình trụ thì đa tạp ban đầu được ghép từ hai đĩa, và nó đồng phôi với mặt cầu.

## Kế hoạch

Ta bỏ các quai đi theo từng cặp cho đến khi không còn quai nào. @fig:hcob-plan cho thấy thứ tự.

::: figure fig:hcob-plan {fig=g9-hcob-plan width=1.0}
Bốn bước của chứng minh với $n = 8$. Mỗi hàng cho thấy các chỉ số còn lại trước một bước, và các mũi tên cho thấy bước đó. Đầu tiên các quai chỉ số $0$ và $n$ mất đi, sau đó đến các quai chỉ số $1$ và $n - 1$. Rồi các ma trận bỏ các chỉ số đi từ phía dưới, $2$ cùng với $3$, và cứ như thế. Hai chỉ số cuối cùng $n - 3$ và $n - 2$ mất đi sau khi ta lật ngược cobordism.
:::

1. Khi nào có thể bỏ đi hai quai cùng một lúc? Khi mặt cầu dán của quai trên gặp mặt cầu đai của quai dưới tại đúng một điểm. Đó là nội dung của @sec:hcob-first.
2. Ma trận chỉ biết số các điểm này có kèm dấu. Khi nào ta có thể bỏ đi hai điểm có dấu ngược nhau? Giữa hai điểm này có một đĩa, và số chiều phải đủ lớn để có đĩa đó. Đó là nội dung của @sec:hcob-whitney.
3. Còn các quai chỉ số $0$ và $1$ thì sao? Một vòng có thể chạy qua một 1-quai, và ta cần nhóm cơ bản (@sec:hcob-second).
4. Các số trong ma trận không nhất thiết là $\pm 1$. Các phép trượt đổi cơ sở, và khi đó ma trận trở thành một ma trận đơn vị (@sec:hcob-matrix).

Sau chứng minh là các hệ quả cho các đĩa và các mặt cầu (@sec:hcob-spheres), các giới hạn của định lý (@sec:hcob-limits) và một chương trình cho các ma trận (@sec:hcob-computing).

::: check chk:hcob-opening
1. Với hình vành khăn có một dải và một nắp, hãy viết ra ma trận $D_2$.
2. Tại sao $H_2(W, V) = \mathbb{Z}$ trong hàng cuối của bảng?
3. Từ $H_*(W, V) = 0$ có suy ra $V$ và $V'$ có cùng đặc trưng Euler không?
:::
