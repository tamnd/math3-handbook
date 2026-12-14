---
title: Công thức và bảng
source: content/S11-expressions-and-equations/11-formulas/04-formulas-and-tables.md
source_hash: "c5c31a3e"
translator: agent
reviewed_by: ""
---

Một số người đổi độ C sang độ F trong đầu bằng một quy tắc ước lượng: nhân đôi, rồi cộng $30$. Quy tắc đó tốt đến mức nào? @fig:for-temp-table lập một [[table-of-values]] của công thức đúng $1.8C + 32$ và của quy tắc ước lượng $2C + 30$.

::: figure fig:for-temp-table {fig=s11-for-temp-table width=0.9}
Các giá trị của $1.8C + 32$ và của $2C + 30$ với tám nhiệt độ $C$. Hai hàng chỉ khớp nhau ở cột được đánh dấu, $C = 10$. Càng xa $10$, chúng càng cách xa nhau.
:::

Gần $C = 10$, quy tắc ước lượng khá sát: tại $C = 20$ nó cho $70$ thay vì $68$. Với cơn sốt $37$ độ, nó cho $104$ thay vì $98.6$, và với nước sôi, nó cho $230$ thay vì $212$. Mỗi bước tăng $10$ của $C$ cộng thêm $18$ vào hàng đúng và $20$ vào hàng ước lượng. Vậy khoảng chênh lệch tăng thêm $2$ cho mỗi bước $10$ đi xa khỏi $C = 10$.

::: pitfall pit:for-rough-rule (Một quy tắc khớp tại một giá trị có thể sai tại các giá trị khác)
Quy tắc ước lượng và công thức khớp nhau tại $C = 10$. Điều đó không làm cho quy tắc đúng. Một công thức phải cho giá trị đúng với mọi số trong phạm vi của nó. Hãy thử một quy tắc tại nhiều hơn một giá trị, và ở xa giá trị đầu tiên.
:::

## Đọc bảng theo chiều ngược lại

Một bảng giá trị của $F = 1.8C + 32$ cho $F$ ứng với mỗi $C$ ở hàng trên. Bạn cũng có thể đọc bảng theo chiều ngược lại. Hãy tìm $F = 86$ ở hàng thứ hai, rồi đọc $C$ ở phía trên nó: $C = 30$. Đọc ngược chính là đổi biến chính. Công thức $C = \frac{F - 32}{1.8}$ cho cùng đáp số: $\frac{86 - 32}{1.8} = \frac{54}{1.8} = 30$.

::: remark rem:for-same-table (Một bảng, hai công thức)
Các công thức $F = 1.8C + 32$ và $C = \frac{F - 32}{1.8}$ có cùng một bảng. Công thức thứ nhất đọc bảng từ $C$ sang $F$, công thức thứ hai đọc từ $F$ sang $C$. Đây là ý nghĩa của @prop:for-linear-subject: hai phương trình đúng với cùng những cặp số.
:::

## Đọc đồ thị theo chiều ngược lại

Mỗi cột của bảng là một cặp số $C$ và $F$. Hãy vẽ mỗi cặp thành một điểm, với $C$ theo chiều sang phải và $F$ theo chiều lên trên. Các điểm nằm trên một đường thẳng, là đồ thị của công thức trong @fig:for-temp-graph.

::: figure fig:for-temp-graph {fig=s11-for-temp-graph width=0.7}
Đồ thị của $F = 1.8C + 32$. Để đọc ngược từ $F = 86$, hãy đi ngang tới đường thẳng, rồi đi xuống trục $C$. Bạn tới $C = 30$.
:::

Đồ thị cũng cho thấy mọi giá trị nằm giữa các cột của bảng. Để tìm $C$ ứng với một $F$ cho trước, bạn đi ngang từ $F$ tới đường thẳng, rồi đi xuống. Đây cũng chính là phép đổi biến chính, làm bằng thước kẻ.

::: example ex:for-taxi-backward (Đi được bao xa với 19 euro)
Một chuyến taxi tốn $19$ euro với $C = 3 + 2k$. Chuyến đi dài bao nhiêu ki-lô-mét?

Từ đồ thị. Trong @fig:for-taxi-graph, đi ngang từ $19$ tới một điểm, rồi đi xuống. Điểm đó nằm phía trên $k = 8$.

Từ công thức. Lấy $k$ làm biến chính: $C - 3 = 2k$, nên $k = \frac{C - 3}{2}$. Khi đó $k = \frac{19 - 3}{2} = 8$.

Thử lại: $3 + 2 \cdot 8 = 19$. Chuyến đi dài $8$ km.
:::

::: figure fig:for-taxi-graph {fig=s11-for-taxi-graph width=0.6}
Giá tiền $C = 3 + 2k$ của các chuyến đi dài từ $k = 0$ đến $10$ km. Đọc ngược từ $C = 19$: đi ngang tới điểm, rồi đi xuống tới $k = 8$.
:::

Đồ thị cho một đáp số gần đúng: bạn đọc nó với sai số bằng bề dày của một nét vẽ. Công thức cho đáp số chính xác. Hãy dùng đồ thị để thấy đáp số và để kiểm tra công thức, và dùng công thức để tính.

::: check chk:for-tables
1. Dùng @fig:for-temp-table. Giá trị $C$ nào cho $F = 68$?
2. Lập bảng của $C = 3 + 2k$ với $k = 0$ đến $4$. Giá trị $k$ nào cho $C = 9$?
3. Với quy tắc ước lượng $2C + 30$, $C = 0$ đổi sang độ F là bao nhiêu? Kết quả đó cách giá trị đúng bao xa?
:::
