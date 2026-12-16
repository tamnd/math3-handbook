---
title: Các hệ số như những tập hợp
source: content/F3-set-theory/02-relations-naturals/07-zrel-number-sets.md
source_hash: "c13d5626"
translator: agent
reviewed_by: ""
---

F1, Chương 11, đã dựng $\mathbb{Z}$ từ $\mathbb{N}$ và $\mathbb{Q}$ từ $\mathbb{Z}$, mỗi lần như một tập thương của một tập các cặp, và mô tả $\mathbb{R}$ như một tập các lát cắt của $\mathbb{Q}$. Mỗi bước chỉ dùng tích, tập thương, tập lũy thừa và tiên đề tách. Mục 2.2 và 2.3 đã chỉ ra rằng các phép toán này cho ra tập. Vậy với $\mathbb{N} = \omega$, mỗi hệ số của F1 là một tập của ZF. Mục này đi qua các bước và nêu tên tiên đề mà mỗi bước dùng. @fig:zrel-number-tower cho kế hoạch.

::: figure fig:zrel-number-tower {fig=f3-zrel-number-tower width=1.0}
Các hệ số được dựng lần lượt. Tiên đề vô hạn cho $\omega$, chính là $\mathbb{N}$. Một tập thương của $\omega \times \omega$ cho $\mathbb{Z}$, và một tập thương của $\mathbb{Z} \times \mathbb{Z}^{*}$ cho $\mathbb{Q}$, trong đó $\mathbb{Z}^{*}$ là $\mathbb{Z}$ bỏ đi $0$. Tiên đề tách từ $\mathcal{P}(\mathbb{Q})$ cho tập $\mathbb{R}$ các lát cắt. Dưới mỗi mũi tên là quan hệ hoặc tiên đề của bước đó.
:::

## Các số nguyên

Trên $\omega \times \omega$, cho $(a, b) \sim (c, d)$ nghĩa là $a + d = b + c$. Đây là một quan hệ tương đương (F1, @def:int-pair), và nó là một tập: nó được tiên đề tách cắt ra từ $(\omega \times \omega) \times (\omega \times \omega)$. Các số nguyên là các lớp:
$$ \mathbb{Z} = (\omega \times \omega)/{\sim} , $$
một tập con của $\mathcal{P}(\omega \times \omega)$, như trong Mục 2.2. Lớp của $(a, b)$ đại diện cho $a - b$. Phép cộng, phép nhân và thứ tự được định nghĩa trên các lớp bằng các công thức của F1, Mục 11.3 (@sec:integer-pairs), và F1 đã chứng minh rằng chúng được định nghĩa đúng đắn. Mỗi phép toán là một tập các cặp, được cắt ra từ một tích của các tập đã biết.

::: example ex:zrel-minus-three (Số nguyên -3 như một tập hợp)
Số nguyên $-3$ là lớp $[(0, 3)] = \{(0, 3), (1, 4), (2, 5), \dots\}$, tập các cặp $(a, a + 3)$ với $a \in \omega$. Nó là một tập vô hạn các cặp Kuratowski của các số tự nhiên von Neumann. Vậy $-3$ là một tập các tập các tập các số tự nhiên.
:::

## Các số hữu tỉ

Gọi $\mathbb{Z}^{*}$ là tập các số nguyên khác $0$. Trên $\mathbb{Z} \times \mathbb{Z}^{*}$, cho $(a, b) \sim (c, d)$ nghĩa là $ad = bc$. F1 đã chứng minh rằng đây là một quan hệ tương đương (@def:rat-pair), và
$$ \mathbb{Q} = (\mathbb{Z} \times \mathbb{Z}^{*})/{\sim} $$
là một tập theo cùng các bước như trước. Các phép toán trường và thứ tự của F1, Mục 11.4, lại là các tập các cặp.

## Các số thực, một phác thảo

F1, Mục 11.6 (@sec:reals-preview), đã mô tả hai cách dựng $\mathbb{R}$ từ $\mathbb{Q}$. Ta đi theo cách dùng lát cắt. Một *lát cắt* là một tập con $C$ của $\mathbb{Q}$ sao cho:

1. $C \ne \emptyset$ và $C \ne \mathbb{Q}$;
2. nếu $q \in C$ và $r < q$ thì $r \in C$;
3. $C$ không có phần tử lớn nhất.

Lát cắt $\{q \in \mathbb{Q} : q < 0 \text{ hoặc } q^2 < 2\}$ đại diện cho $\sqrt{2}$. Mỗi điều kiện là một công thức về $C$ với các tham số $\mathbb{Q}$ và thứ tự của nó, nên tiên đề tách cho
$$ \mathbb{R} = \{C \in \mathcal{P}(\mathbb{Q}) : C \text{ là một lát cắt}\} . $$
Đây là bước cần tiên đề tập lũy thừa. Đây cũng là bước mà kích thước nhảy vọt. Các tập $\omega$, $\mathbb{Z}$ và $\mathbb{Q}$ là đếm được, nhưng $\mathbb{R}$ thì không, theo F1, Chương 10.

Thứ tự trên $\mathbb{R}$ là quan hệ bao hàm: $C \le D$ nghĩa là $C \subseteq D$. Cận trên nhỏ nhất của một tập khác rỗng bị chặn $\mathcal{S}$ các lát cắt là hợp $\bigcup \mathcal{S}$ của nó, và hợp này là một lát cắt. Vậy tính đầy đủ của $\mathbb{R}$ đến từ tiên đề hợp. Tổng của hai lát cắt là $C + D = \{q + r : q \in C, r \in D\}$, còn tích thì cần cẩn thận với dấu. Ta không đưa ra các chứng minh rằng $\mathbb{R}$ là một trường sắp thứ tự đầy đủ. Chúng là các chứng minh về các tập số hữu tỉ, và chúng không dùng tiên đề nào ngoài các tiên đề đã nêu ở đây.

## Bản sao, không phải tập con

Ở trường phổ thông, $\mathbb{N} \subseteq \mathbb{Z} \subseteq \mathbb{Q} \subseteq \mathbb{R}$. Với các tập của mục này, các bao hàm đó không đúng.

::: pitfall
Số tự nhiên $2$ là tập $\{0, 1\}$, còn số nguyên $2$ là lớp $[(2, 0)]$, một tập vô hạn các cặp. Hai tập này khác nhau, nên $\omega \not\subseteq \mathbb{Z}$. Điều đúng là ánh xạ $n \mapsto [(n, 0)]$ là một đơn ánh từ $\omega$ vào $\mathbb{Z}$ bảo toàn phép cộng, phép nhân và thứ tự (F1, @prop:int-from-pairs). Vậy $\mathbb{Z}$ chứa một bản sao của $\omega$, và tương tự $\mathbb{Q}$ chứa một bản sao của $\mathbb{Z}$, còn $\mathbb{R}$ chứa một bản sao của $\mathbb{Q}$. Toán học đồng nhất mỗi tập với bản sao của nó, và điều này không gây hại gì, vì các định lý chỉ dùng các phép toán và thứ tự.
:::

Cùng nhận xét đó trả lời một câu hỏi mà các phép dựng đặt ra: có phải $3 \in \pi$ không? Với các tập của chương này, $\pi$ là một lát cắt, một tập các lớp cặp số nguyên, còn $3 = \{0, 1, 2\}$. Việc $3 \in \pi$ hay không phụ thuộc vào cách chọn cặp, tập thương và lát cắt, và không định lý giải tích nào phụ thuộc vào nó. Một câu hỏi loại này có câu trả lời trong ZF, nhưng câu trả lời không có ý nghĩa gì ngoài cách mã hóa đã chọn.

Các số tự nhiên thì khác. Hai hệ Peano bất kỳ đều đẳng cấu, như Dedekind đã chứng minh [@dedekind1888], nên mỗi hệ Peano là $\omega$ với các tên gọi khác. Ta lấy các số tự nhiên von Neumann làm các số tự nhiên cho phần còn lại của cuốn sách này, và ta viết $\omega$ và $\mathbb{N}$ cho cùng một tập.

::: check chk:zrel-number-sets
1. Hãy viết số nguyên $0$ như một tập các cặp số tự nhiên, và nêu ba phần tử của nó.
2. Bước từ $\mathbb{Q}$ tới $\mathbb{R}$ dùng những tiên đề nào?
3. Chứng tỏ rằng tập $\{q \in \mathbb{Q} : q < 1\}$ là một lát cắt.
:::
