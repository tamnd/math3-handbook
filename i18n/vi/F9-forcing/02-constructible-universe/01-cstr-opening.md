---
title: "Các tập mà một công thức có thể chỉ ra"
source: content/F9-forcing/02-constructible-universe/01-cstr-opening.md
source_hash: "8e5863dd"
translator: agent
reviewed_by: ""
---

Tập $V_3$ có bốn phần tử $0$, $1 = \{0\}$, $\{1\}$ và $2 = \{0, 1\}$. Ta tìm một công thức $\varphi(x)$ đúng trong $V_3$ với phần tử $1$ và không đúng với phần tử nào khác. Công thức được dùng $\in$, $=$, các ký hiệu logic và các biến chạy trên $V_3$. Nó không được dùng tên của bốn tập đó.

Hãy thử “mỗi tập là một phần tử của $x$, hoặc là chính $x$, hoặc chứa $x$ như một phần tử”. Với $x = 1$, điều này đúng: $0 \in 1$, và $1$ là một phần tử của $\{1\}$ và của $2$. Với $x = 0$ điều này sai, vì $0$ và $\{1\}$ không có quan hệ với nhau. Với $x = \{1\}$, điều này sai vì cùng lý do. Với $x = 2$, điều này sai, vì $\{1\}$ và $2$ không có quan hệ với nhau. Vậy công thức này chọn ra $1$. Sau đây là các công thức cho cả bốn phần tử, mỗi công thức có một cách đọc ngắn.

| phần tử | công thức $\varphi(x)$ | cách đọc |
|---|---|---|
| $0$ | $\neg \exists y\ y \in x$ | $x$ rỗng |
| $1$ | $\forall y\ (y \in x \vee y = x \vee x \in y)$ | $x$ có quan hệ với mỗi tập khác |
| $\{1\}$ | $\exists y\, \exists z\ (z \in y \wedge y \in x \wedge z \notin x)$ | $x$ không bắc cầu |
| $2$ | $\exists y\, \exists z\ (y \in z \wedge y \in x \wedge z \in x)$ | $x$ có hai phần tử, phần tử này thuộc phần tử kia |

Bây giờ mỗi tập trong 16 tập con của $V_3$ cũng có một công thức. Với $\{0, 2\}$ ta lấy “$x$ rỗng, hoặc $x$ có hai phần tử, phần tử này thuộc phần tử kia”. Nói chung, ta nối các công thức của các phần tử bằng “hoặc”. Với một số tập con có một công thức ngắn hơn: “$x \in y$ với một $y$ nào đó” chọn ra $\{0, 1\}$. @fig:cstr-opening ở đầu chương có những công thức như vậy cho các tập con.

Vậy một công thức có thể chỉ ra mỗi tập con của $V_3$. Điều này cũng đúng với $V_4$ và 65536 tập con của nó, và với mỗi $V_n$ có $n \in \omega$. Ta có thể nghĩ rằng tập lũy thừa của $A$ và “các tập con của $A$ mà một công thức chọn ra” là một.

## Tầng vô hạn đầu tiên

Bây giờ lấy $V_\omega$, tập các tập hữu hạn di truyền. Một công thức là một xâu hữu hạn các ký hiệu, và các ký hiệu có thể được đánh số. Vậy chỉ có đếm được công thức. Ta cũng có thể cho phép mỗi công thức nói về hữu hạn phần tử cố định của $V_\omega$. Điều này không thay đổi gì, vì $V_\omega$ đếm được và chỉ có đếm được danh sách hữu hạn các phần tử. Nhưng $V_\omega$ có không đếm được tập con (@cor:card-power-nat-uncountable). Vậy với hầu hết các tập con của $V_\omega$, không có công thức nào.

Ta còn có thể chỉ đích danh một tập con không có công thức. Cho $\varphi_0, \varphi_1, \varphi_2, \dots$ là một danh sách mọi công thức có một biến tự do, và đặt
$$ D = \{n \in \omega : \varphi_n \text{ sai trong } V_\omega \text{ với } x = n\} . $$
Nếu $\varphi_n$ chọn ra $D$ thì $n \in D$ khi và chỉ khi $\varphi_n$ sai với $n$, tức là khi và chỉ khi $n \notin D$. Đây là một mâu thuẫn, nên không công thức nào trong danh sách chọn ra $D$. Ta đã mô tả $D$ bằng lời, vậy mà không công thức nào trên $V_\omega$ nói được điều đó. Các từ “$\varphi_n$ sai trong $V_\omega$” nói về $V_\omega$ từ bên ngoài.

Tầng tiếp theo $V_{\omega + 1}$ chứa mọi tập con của $V_\omega$, cả có tên và không có tên. Tiên đề tập lũy thừa không nói các tập con này là gì. CH hỏi có bao nhiêu tập con như vậy, và ở đây các tiên đề im lặng. Kurt Gödel đề nghị một phép dựng cẩn thận hơn:

> Điều gì xảy ra nếu một tầng mới chỉ nhận những tập con mà một công thức chọn ra từ tầng trước?

Các tầng đầu tiên không thay đổi. Ở bước $\omega + 1$, tầng mới đếm được, còn $V_{\omega + 1}$ thì không. Ta tiếp tục chừng nào còn số thứ tự. Hợp của mọi tầng là một lớp được gọi là $\mathbf{L}$. Trong lớp này ta biết mỗi tập đã được tạo ra như thế nào, và vì vậy Chương 3 đếm được các số thực của nó.

Phần còn lại của chương này trả lời ba câu hỏi. Hợp đó có thỏa các tiên đề của ZF không? Phép dựng có phụ thuộc vào vũ trụ mà ta thực hiện nó không? Và làm thế nào một tập có thể biết rằng nó là một trong các tầng?

::: check chk:cstr-opening
1. Viết một công thức chọn ra $\{0, 1, 2\}$ trong $V_3$.
2. Công thức $\exists y\, (y \in x \wedge \neg \exists z\ z \in y)$ chọn ra tập con nào của $V_3$?
3. Đặt $A = \{0, \{1\}\}$. Trong hai phần tử này, không phần tử nào là một phần tử của phần tử kia. Có công thức nào chọn ra $\{0\}$ trong $A$ không?
:::
