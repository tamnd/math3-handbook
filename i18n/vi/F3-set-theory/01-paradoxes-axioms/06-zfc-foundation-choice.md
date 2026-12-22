---
title: Tiên đề chính quy và tiên đề chọn
source: content/F3-set-theory/01-paradoxes-axioms/06-zfc-foundation-choice.md
source_hash: "8c47770a"
translator: agent
reviewed_by: ""
---

Còn lại hai tiên đề. Tiên đề chính quy nói rằng quan hệ thuộc không có xích giảm vô hạn, dưới một dạng mà một công thức duy nhất phát biểu được. Tiên đề chọn nói rằng một họ các tập khác rỗng có một hàm chọn ra một phần tử từ mỗi tập. Với chúng, danh sách các tiên đề của ZFC là đầy đủ.

## Tiên đề chính quy

Cho $x$ là một tập khác rỗng. Một phần tử $y \in x$ là *$\in$-tối tiểu* trong $x$ nếu không phần tử nào của $x$ là phần tử của $y$, tức là nếu $y \cap x = \emptyset$. Chẳng hạn, $\emptyset$ là $\in$-tối tiểu trong mỗi tập chứa nó, và $\{\emptyset\}$ là $\in$-tối tiểu trong $\{\{\emptyset\}, \{\{\emptyset\}\}\}$.

::: definition def:zfc-foundation (Tiên đề chính quy)
**Tiên đề chính quy** phát biểu rằng mỗi tập khác rỗng có một phần tử $\in$-tối tiểu:
$$ \forall x \, \bigl( x \ne \emptyset \to \exists y \, (y \in x \wedge y \cap x = \emptyset) \bigr) . $$
Nó cũng được gọi là tiên đề nền tảng.
:::

::: lean def:zfc-foundation
:::

Điều này giống nguyên lý sắp thứ tự tốt của F1 (@thm:well-ordering), với $\in$ thay cho $<$: mỗi tập khác rỗng có một phần tử mà không có gì nằm dưới nó trong tập. @fig:zfc-foundation cho thấy một tập và các phần tử $\in$-tối tiểu của nó. Tiên đề chính quy không nói rằng phần tử $\in$-tối tiểu là duy nhất. Một tập có thể có nhiều phần tử như vậy.

::: figure fig:zfc-foundation {fig=f3-zfc-foundation width=0.9}
Tiên đề chính quy. Bên trái, tập $x = \{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}\}$ với một mũi tên từ $a$ tới $b$ khi $a \in b$. Phần tử $\emptyset$ không có mũi tên nào từ $x$ đi vào, nên nó là $\in$-tối tiểu. Bên phải, một vòng $a \in b \in a$, điều mà tiên đề chính quy cấm: tập $\{a, b\}$ không có phần tử $\in$-tối tiểu nào.
:::

::: theorem thm:zfc-no-self-member (Không tập nào là phần tử của chính nó)
Giả sử có tiên đề chính quy. Khi đó:

1. không tập $a$ nào thỏa $a \in a$;
2. không có các tập $a, b$ nào thỏa $a \in b$ và $b \in a$.
:::

::: proof
1. Cho $a$ là một tập với $a \in a$. Tập $\{a\}$ khác rỗng, nên theo tiên đề chính quy nó có một phần tử $y$ với $y \cap \{a\} = \emptyset$. Phần tử duy nhất là $y = a$. Nhưng $a \in a \cap \{a\}$, nên $a \cap \{a\} \ne \emptyset$, một mâu thuẫn.
2. Cho $a \in b$ và $b \in a$. Áp dụng tiên đề chính quy cho $\{a, b\}$, và cho $y$ là một phần tử $\in$-tối tiểu. Nếu $y = a$, thì $b \in a \cap \{a, b\}$. Nếu $y = b$, thì $a \in b \cap \{a, b\}$. Cả hai đều là mâu thuẫn.
:::

::: lean thm:zfc-no-self-member
:::

Cùng lập luận đó cấm mỗi vòng hữu hạn $a_1 \in a_2 \in \dots \in a_n \in a_1$ (@exr:zfc-no-loops). Nó cũng cấm một xích giảm vô hạn $\dots \in a_2 \in a_1 \in a_0$: tập $\{a_0, a_1, a_2, \dots\}$ là một tập theo tiên đề thay thế trên $\omega$, và nó không có phần tử $\in$-tối tiểu nào. Theo chiều ngược lại, với tiên đề chọn, một tập không có xích giảm vô hạn nào có một phần tử $\in$-tối tiểu. Vậy tiên đề chính quy nói rằng mỗi lần đi xuống theo $\in$ đều dừng sau hữu hạn bước. Chương 4 làm cho điều này chính xác thành một định lý về các quan hệ bị chặn dưới tốt, và Chương 10 chứng minh rằng mỗi tập nằm trong một tầng $V_\alpha$ nào đó của phân cấp tích lũy.

::: pitfall
Tiên đề chính quy không giúp chứng minh rằng các tập tồn tại. Công dụng của nó theo chiều ngược lại: nó loại trừ các tập như $a = \{a\}$. Không định lý nào của toán học thông thường bên ngoài lý thuyết tập hợp cần đến nó. Ta giữ nó vì nó làm cho vũ trụ các tập dễ mô tả: mỗi tập được dựng theo từng giai đoạn từ $\emptyset$. Không có tiên đề chính quy, các tiên đề khác cũng phi mâu thuẫn với các tập $a = \{a\}$; việc nghiên cứu các tập như vậy là một phần riêng của lý thuyết tập hợp.
:::

## Tiên đề chọn

::: definition def:zfc-choice (Tiên đề chọn)
**Tiên đề chọn** phát biểu rằng với mỗi tập $\mathcal{F}$ gồm các tập khác rỗng có một hàm $f$ với tập xác định $\mathcal{F}$ sao cho $f(X) \in X$ với mỗi $X \in \mathcal{F}$. Một $f$ như vậy là một *hàm chọn* cho $\mathcal{F}$.
:::

::: lean def:zfc-choice
:::

Nếu $\mathcal{F}$ hữu hạn, ta không cần tiên đề nào: mỗi tập một lần chọn, bằng quy nạp theo số các tập, cho ta hàm. Nếu mỗi tập trong $\mathcal{F}$ là một tập các số tự nhiên, ta cũng không cần tiên đề: đặt $f(X)$ là phần tử nhỏ nhất của $X$. Tiên đề là cần thiết cho các họ vô hạn không có quy tắc nào để chọn một phần tử. Một ví dụ tiêu chuẩn là chọn một chiếc tất từ mỗi đôi trong một tập vô hạn các đôi tất, trong đó hai chiếc của một đôi giống hệt nhau.

Tiên đề chọn khác các tiên đề khác ở một điểm. Các tiên đề khác cho tập đều nói tập đó là gì: tiên đề tách cho $\{x \in A : \varphi(x)\}$, tiên đề hợp cho $\bigcup A$, và vân vân. Tiên đề chọn nói rằng một hàm tồn tại, nhưng không nói đó là hàm nào. Điều này khiến nó trở thành chủ đề tranh luận sau khi Zermelo dùng nó năm 1904 để chứng minh rằng mỗi tập đều có thể được sắp thứ tự tốt [@zermelo1904]. Chương 7 chứng minh rằng tiên đề chọn tương đương với định lý sắp thứ tự tốt và với bổ đề Zorn, và đưa ra các kết quả trong đại số và giải tích phụ thuộc vào nó.

## Các tiên đề của ZFC

::: definition def:zfc-zfc (ZFC)
**ZFC** là lý thuyết trong ngôn ngữ $\{\in\}$ với các tiên đề sau: ngoại diên, tách (một sơ đồ), cặp, hợp, tập lũy thừa, vô hạn, thay thế (một sơ đồ), chính quy và chọn. Lý thuyết ZF là ZFC không có tiên đề chọn.
:::

::: lean def:zfc-zfc
:::

Các chữ cái ứng với Zermelo, Fraenkel và chọn (choice). Bảng liệt kê các tiên đề và những gì mỗi tiên đề cho.

| Tiên đề | Cho |
| --- | --- |
| Ngoại diên | Các tập có cùng các phần tử thì bằng nhau |
| Tách | $\{x \in A : \varphi(x)\}$ |
| Cặp | $\{a, b\}$ |
| Hợp | $\bigcup A$ |
| Tập lũy thừa | $\mathcal{P}(A)$ |
| Vô hạn | Một tập quy nạp, và do đó $\omega$ |
| Thay thế | $F[A]$ với một hàm lớp $F$ |
| Chính quy | Mỗi tập khác rỗng có một phần tử $\in$-tối tiểu |
| Chọn | Một hàm chọn cho mỗi tập gồm các tập khác rỗng |

ZFC là nền tảng thông thường của toán học. Phần còn lại của tập sách này dựng các hệ số, số thứ tự và bản số bên trong nó. Theo định lý bất toàn thứ hai của Gödel, nếu ZFC phi mâu thuẫn, thì ZFC không chứng minh được rằng nó phi mâu thuẫn. Vậy ta không thể chứng minh trong ZFC rằng ZFC không có mâu thuẫn. Điều ta làm được là chỉ ra rằng các nghịch lý của Mục 1.1 không xảy ra trong nó, và rằng các phần của nó phi mâu thuẫn tương đối với nhau. Mục 1.7 đưa ra một ví dụ: các tiên đề không có tiên đề vô hạn có một mô hình gồm các tập hữu hạn.

::: check chk:zfc-foundation-choice
1. Hãy tìm mọi phần tử $\in$-tối tiểu của $\{\emptyset, \{\emptyset\}, \{\{\emptyset\}\}, \{\emptyset, \{\emptyset\}\}\}$.
2. Vì sao $\{a, \{a\}\}$ không bao giờ bằng $a$ dưới tiên đề chính quy?
3. Hãy đưa ra một hàm chọn cho tập mọi tập con khác rỗng của $\omega$ mà không dùng tiên đề chọn.
:::
