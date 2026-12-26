---
title: "Đúng bằng k"
source: content/D14-computational-complexity/04-polynomial-hierarchy/01-phie-opening.md
source_hash: "b611436a"
translator: agent
reviewed_by: ""
---

Một đồ thị $G$ và một số $k$ cho ba câu hỏi, và mỗi câu hỏi cần một loại chứng minh khác. Một *tập độc lập* của $G$ là một tập đỉnh mà giữa hai đỉnh bất kỳ của tập không có cạnh nào. *Số độc lập* $\alpha(G)$ là kích thước lớn nhất của một tập độc lập.

1. *Có phải $\alpha(G) \geq k$?* Một chứng minh là một tập gồm $k$ đỉnh mà giữa hai đỉnh bất kỳ của tập không có cạnh nào. Đây là bài toán INDEPENDENT-SET của D12, một bài toán NP-đầy đủ (@prop:ckl-independent-set).
2. *Có phải $\alpha(G) \leq k$?* Lần này phát biểu nói về mọi tập gồm $k + 1$ đỉnh: không tập nào trong số đó là độc lập. Đây là phần bù của một bài toán trong $\mathrm{NP}$, nên bài toán này thuộc $\mathrm{coNP}$ (@def:npc-class-conp).
3. *Có phải $\alpha(G) = k$?* Phát biểu này là hội của hai phát biểu đầu.

::: example ex:phie-five-cycle (Chu trình 5 đỉnh)
Cho $C_5$ có các đỉnh $0, 1, 2, 3, 4$ và các cạnh $\{i, i + 1\}$, trong đó $i + 1$ được lấy theo modulo $5$. Tập $\{1, 3\}$ là độc lập, nên $\alpha(C_5) \geq 2$. Mỗi đỉnh nằm trên $2$ cạnh trong $5$ cạnh. Vậy $3$ đỉnh có $6$ đầu mút của các cạnh, và có một cạnh có cả hai đầu mút trong ba đỉnh ấy. Do đó $\alpha(C_5) = 2$ (@fig:phie-exact).
:::

Mỗi câu hỏi dùng các lượng từ trên những từ có độ dài đa thức, sau đó là một phép kiểm tra trong thời gian đa thức. Câu hỏi thứ ba dùng “có một” và “với mọi” đứng cạnh nhau.

Các lượng từ cũng có thể đứng nối tiếp nhau. Một *mạch* tính một hàm Boole của các đầu vào bằng các cổng $\wedge$, $\vee$ và $\neg$ (Chương 6). Một máy Turing tính được giá trị của một mạch trong thời gian đa thức. Hãy xét câu hỏi:

4. *Mạch $C$ có phải là mạch nhỏ nhất cho hàm của nó không?* Câu này nói: với mỗi mạch $D$ có ít cổng hơn, có một đầu vào $a$ với $D(a) \neq C(a)$.

Ở đây “với mọi $D$” đứng trước, và “có một $a$” phụ thuộc vào $D$. Vào ngày 25 tháng 12 năm 2026, chưa ai biết cách viết câu hỏi này với một lượng từ, hoặc với hai lượng từ đứng cạnh nhau. Thứ tự là quan trọng (@sec:spcx-tqbf).

F5 sắp xếp các tập số theo số các lượng từ luân phiên đứng trước một quan hệ quyết định được (@def:ahier-sigma-n), và chứng minh rằng các mức khác nhau (@thm:ahier-proper). Trong chương này, các từ đứng sau lượng từ có độ dài đa thức, và quan hệ quyết định được trong thời gian đa thức. Vào ngày 25 tháng 12 năm 2026, chưa ai biết trong các mức này có hai mức nào khác nhau hay không.

::: check chk:phie-opening
1. Trong ba câu hỏi về số độc lập, câu nào thuộc $\mathrm{NP}$, và câu nào thuộc $\mathrm{coNP}$? Nêu các lượng từ của mỗi câu.
2. Một đồ thị $G$ có $6$ đỉnh, và các tập $\{0, 2, 4\}$ và $\{1, 3, 5\}$ là độc lập. Ngoài một trong hai tập này, một chứng minh của $\alpha(G) = 3$ còn phải chứa gì?
3. Viết câu hỏi 4 với các lượng từ theo thứ tự “có một, với mọi”. Khi đó câu này nói gì?
:::
