---
title: "Thời gian ở đâu?"
source: content/N16-ergodic-theory/12-amenable-groups/01-flr-opening.md
source_hash: "c26c0b85"
translator: agent
reviewed_by: ""
---

Một ánh xạ $T$ cho một đường thời gian. Bây giờ cho $S$ và $T$ là các ánh xạ khả nghịch của $X$ với $ST = TS$. Các điểm $S^iT^jx$ với $i, j \in \mathbb{Z}$ tạo thành một lưới, và không có điểm nào là điểm tiếp theo. Để lấy một trung bình, ta phải chọn các tập hữu hạn các cặp $(i, j)$, chẳng hạn các hình vuông:
$$ A_n f(x) = \frac{1}{n^2} \sum_{0 \le i, j < n} f(S^iT^jx) . $$ {#eq:flr-square-average}

Trong Chương 3, các trung bình tại $x$ và tại $Tx$ chỉ khác nhau hai số hạng. Với hình vuông, một bước theo $S$ dịch tập chỉ số đi $(1, 0)$. Một cột gồm $n$ điểm rời khỏi tập, và một cột mới đi vào. Tỉ lệ của $2n$ điểm này là $\frac2n$. Tỉ lệ đó dần tới $0$, nên ta có thể hy vọng có một giới hạn bất biến.

## Một nhóm có biên lớn

Bây giờ cho $S$ và $T$ là các ánh xạ khả nghịch không có hệ thức nào giữa chúng. Các thời điểm là các từ theo $S$, $T$ và các nghịch đảo của chúng. Chúng tạo thành nhóm tự do $F$ trên hai chữ cái $a, b$, trong đó $a$ là $S$ và $b$ là $T$ (@fig:riem-free-group). Một tập hữu hạn tự nhiên là hình cầu $B_n$ gồm các từ rút gọn có không quá $n$ chữ cái.

::: example ex:flr-free-balls (Các hình cầu của nhóm tự do)
Với $n \ge 1$ có $4 \cdot 3^{n-1}$ từ rút gọn có đúng $n$ chữ cái. Vậy $\lvert B_n \rvert = 1 + 4(1 + 3 + \dots + 3^{n-1}) = 2 \cdot 3^n - 1$. Nhân mọi từ của $B_n$ với $a$ ở bên trái. Một từ rời khỏi hình cầu nếu nó có $n$ chữ cái và không bắt đầu bằng $a^{-1}$. Với $n \ge 1$ đó là ba phần tư các từ có $n$ chữ cái, tức là $3^n$ từ. Số từ mới trong $aB_n$ cũng bằng như vậy. Gọi $A \triangle B$ là tập các điểm thuộc đúng một trong hai tập $A$ và $B$. Khi đó $\lvert aB_n \triangle B_n \rvert / \lvert B_n \rvert = 2 \cdot 3^n / (2 \cdot 3^n - 1)$. Với $n = 1, 2, 3$ tỉ lệ này là $\frac65$, $\frac{18}{17}$ và $\frac{54}{53}$. Nó dần tới $1$ chứ không dần tới $0$.
:::

Trong hình cầu của nhóm tự do, hầu hết các điểm nằm trên biên (@fig:flr-opening). Vì thế các trung bình của $f$ và của $f \circ S$ trên $B_n$ không nhất thiết gần nhau. Ta sẽ thấy rằng không có dãy tập hữu hạn các từ nào có biên trở nên nhỏ đối với cả hai bước.

Với những nhóm nào ta lấy được trung bình? Ta đưa ra ba câu trả lời. Đó là các tập hữu hạn với biên nhỏ, một trung bình trên mọi hàm bị chặn mà không bước nào làm thay đổi, và các xác suất trên nhóm gần như bất biến. Chúng xác định cùng một lớp nhóm (@thm:flr-folner). Sau đó ta hỏi điều gì còn lại của các Chương 3 và 5.

::: check chk:flr-opening
1. Trong @eq:flr-square-average, thay hình vuông bằng $0 \le i < n$, $0 \le j < k$. Tỉ lệ bị thay đổi bởi bước $S$ và bởi bước $T$ là bao nhiêu?
2. Liệt kê các từ của $B_1$ và của $aB_1$. Những từ nào thuộc cả hai?
:::
