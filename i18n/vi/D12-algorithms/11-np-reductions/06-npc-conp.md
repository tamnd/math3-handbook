---
title: "coNP và những gì còn mở"
source: content/D12-algorithms/11-np-reductions/06-npc-conp.md
source_hash: "5d94dcdd"
translator: agent
reviewed_by: ""
---

## Lớp coNP

Một chứng chỉ chứng minh một câu trả lời có. Với CLIQUE, một câu trả lời không, “$G$ không có clique nào gồm $k$ đỉnh”, không có chứng minh ngắn hiển nhiên nào. Một danh sách mọi tập $k$ đỉnh, mỗi tập với một cạnh bị thiếu, thì quá dài. Các câu trả lời không tạo thành một lớp riêng. Với một bài toán $L$, cho $\overline L = \{0, 1\}^* \setminus L$ là phần bù của nó.

::: definition def:npc-class-conp (Lớp coNP)
**Lớp coNP** là tập các bài toán quyết định $L$ sao cho $\overline L \in \mathrm{NP}$.
:::

::: lean def:npc-class-conp
:::

Vậy $L \in \mathrm{coNP}$ khi các thể hiện không của nó có chứng chỉ mà một bộ kiểm chứng kiểm tra được trong thời gian đa thức. Các đồ thị không có chu trình Hamilton tạo thành một bài toán trong coNP. Các số nguyên tố cũng vậy, vì phần bù của chúng, gồm các hợp số và các xâu không phải là số ở đúng dạng, thuộc NP. Một bài toán là coNP-đầy đủ nếu nó thuộc coNP và mọi bài toán trong coNP đều quy dẫn được về nó. Vì $x \in A \iff f(x) \in B$ cũng chính là $x \in \overline A \iff f(x) \in \overline B$, một phép quy dẫn từ $A$ tới $B$ cũng là một phép quy dẫn từ $\overline A$ tới $\overline B$. Vậy phần bù của một bài toán NP-đầy đủ là coNP-đầy đủ. Các đồ thị không có chu trình Hamilton là một ví dụ, một khi Chương 12 chỉ ra rằng HAM-CYCLE là NP-đầy đủ.

P đóng dưới phép lấy phần bù: một máy cho $L$ với các câu trả lời đổi chỗ cho nhau quyết định $\overline L$. Vậy $\mathrm{P} = \mathrm{coP} \subseteq \mathrm{coNP}$, và
$$
\mathrm{P} \subseteq \mathrm{NP} \cap \mathrm{coNP} .
$$
Nếu $\mathrm{P} = \mathrm{NP}$, thì $\mathrm{NP} = \mathrm{coNP}$ (@exr:npc-p-np-conp). Câu hỏi liệu $\mathrm{NP} = \mathrm{coNP}$ hay không cũng còn mở. Nếu một bài toán NP-đầy đủ thuộc coNP, thì $\mathrm{NP} = \mathrm{coNP}$. Vậy một bài toán trong $\mathrm{NP} \cap \mathrm{coNP}$ không được trông đợi là NP-đầy đủ.

@fig:npc-landscape vẽ các lớp như người ta tin rằng chúng là. Một số bài toán trong $\mathrm{NP} \cap \mathrm{coNP}$ có các thuật toán thời gian đa thức khó tìm ra. Các số nguyên tố là một trong số đó, như phần tiếp theo cho thấy. Một bài toán trong $\mathrm{NP} \cap \mathrm{coNP}$ mà chưa có thuật toán như vậy được biết là bài toán phân tích thừa số, ở dạng quyết định “$x$ có một ước nguyên tố nhiều nhất là $d$ không?”. Một chứng chỉ có là một ước như vậy, và một chứng chỉ không là phân tích thừa số đầy đủ của $x$ cùng với các chứng chỉ rằng các thừa số là nguyên tố, như trong mục Liên kết ở cuối chương.

::: figure fig:npc-landscape {fig=d12-npc-landscape width=1.0}
Các lớp P, NP và coNP, vẽ theo phỏng đoán rằng $\mathrm{P} \ne \mathrm{NP}$. Các dải tô bóng chứa các bài toán NP-đầy đủ và các bài toán coNP-đầy đủ. P nằm trong $\mathrm{NP} \cap \mathrm{coNP}$. Bài toán phân tích thừa số thuộc $\mathrm{NP} \cap \mathrm{coNP}$, và chưa biết liệu nó có thuộc P không.
:::

## Bài toán mở

Câu hỏi liệu $\mathrm{P} = \mathrm{NP}$ hay không là **bài toán P và NP**. S. A. Cook phát biểu nó năm 1971 [@cook1971], và nó là một trong những câu hỏi mở trung tâm của toán học. Một chứng minh rằng $\mathrm{P} \ne \mathrm{NP}$ sẽ cho thấy các bài toán NP-đầy đủ không có thuật toán thời gian đa thức. Một chứng minh rằng $\mathrm{P} = \mathrm{NP}$ sẽ làm mọi chứng chỉ dễ tìm như dễ kiểm tra, sai khác một đa thức. L. Fortnow khảo sát câu hỏi này và các nỗ lực giải quyết nó [@fortnow2009]. @fig:npc-landscape cho thấy bức tranh mà hầu hết các nhà nghiên cứu trông đợi.

Ba kết quả giới hạn những gì có thể.

- R. E. Ladner chứng minh năm 1975: nếu $\mathrm{P} \ne \mathrm{NP}$, thì có các bài toán trong NP không thuộc P cũng không NP-đầy đủ [@ladner1975]. Vậy $\mathrm{P} \ne \mathrm{NP}$ sẽ không chia NP thành hai phần.
- T. Baker, J. Gill và R. Solovay chứng minh năm 1975 rằng có các oracle $A$ và $B$ với $\mathrm{P}^A = \mathrm{NP}^A$ và $\mathrm{P}^B \ne \mathrm{NP}^B$ [@baker1975]. Ở đây một máy với oracle $A$ có thể hỏi trong một bước liệu một xâu có thuộc $A$ không. Một chứng minh đúng cho các máy với mọi oracle không thể giải quyết câu hỏi này. Hầu hết các chứng minh của chương này, như các phép mô phỏng và phép tìm kiếm qua mọi chứng chỉ, đúng với mọi oracle.
- M. Agrawal, N. Kayal và N. Saxena chứng minh năm 2004 rằng các số nguyên tố thuộc P [@agrawal2004]. Các số nguyên tố đã được biết là thuộc $\mathrm{NP} \cap \mathrm{coNP}$ từ năm 1975, và chứng minh rằng chúng thuộc P mất gần 30 năm nữa.

Kết quả thứ ba cho thấy một bài toán trong $\mathrm{NP} \cap \mathrm{coNP}$ có thể hóa ra thuộc P. Kết quả thứ nhất cho thấy nếu $\mathrm{P} \ne \mathrm{NP}$, thì một số bài toán nằm thực sự giữa P và các bài toán NP-đầy đủ. Chưa biết những bài toán tự nhiên nào nằm ở đó.

::: check chk:npc-conp
1. Đưa ra một chứng chỉ ngắn cho câu trả lời không của thể hiện $(2, 4, 6;\ 5)$ của SUBSET-SUM. Vì sao điều này không cho thấy SUBSET-SUM thuộc coNP?
2. Chỉ ra rằng một bài toán $L$ thuộc coNP khi và chỉ khi $\overline L \le_p \text{CLIQUE}$, một khi đã biết CLIQUE là NP-đầy đủ.
3. Bài toán “$G$ không có clique nào gồm $k$ đỉnh” được biết là thuộc lớp nào trong các lớp P, NP và coNP?
:::
