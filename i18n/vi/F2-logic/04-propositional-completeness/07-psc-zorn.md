---
title: Cây và bổ đề Zorn
source: content/F2-logic/04-propositional-completeness/07-psc-zorn.md
source_hash: "2df9a1f2"
translator: agent
reviewed_by: ""
---

## Bổ đề König cho đồ thị và bổ đề Lindenbaum cho tập bất kỳ {#sec:psc-zorn-link link=D1,A2}

Mục này nối chương với các cây của D1 và với [[zorns-lemma|bổ đề Zorn]] của A2. Phần còn lại của cuốn sách không phụ thuộc vào nó, trừ Chương 7, chương dùng phần thứ hai cho các ngôn ngữ có kích thước bất kỳ.

Bổ đề König đúng cho các [[rooted-tree|cây có gốc]] của D1 (@def:rooted-tree) thay cho các cây xâu nhị phân. Cho $T$ là một cây có gốc có vô hạn đỉnh trong đó mỗi đỉnh có hữu hạn con. Gọi một đỉnh là lớn nếu có vô hạn đỉnh nằm bên dưới nó, tức là có nó trên đường đi của chúng tới gốc. Gốc là lớn. Một đỉnh lớn $u$ có hữu hạn con, và mỗi đỉnh bên dưới $u$ khác $u$ đều nằm bên dưới một con. Một hợp hữu hạn của các tập hữu hạn là hữu hạn, nên có một con của $u$ là lớn. Bắt đầu từ gốc và chọn một con lớn ở mỗi bước ta được một đường đi vô hạn. Khi các đỉnh là đếm được, ta chọn con lớn đầu tiên trong một danh sách cố định các đỉnh, như chứng minh của @thm:psc-konig đã chọn $0$ trước $1$. Với các cây lớn hơn, việc chọn ở mỗi bước dùng tiên đề chọn.

Không thể bỏ điều kiện về các con. Cho gốc có các con $c_1, c_2, \dots$, và cho một đường đi gồm $n$ đỉnh treo từ $c_n$. Cây này vô hạn, và mỗi đường đi từ gốc đều hữu hạn. Một cây xâu nhị phân là trường hợp có nhiều nhất hai con. Trong cây các cách lát ở cuối @sec:psc-konig, một tập $k$ viên gạch cho mỗi nút nhiều nhất $k^N$ con, trong đó $N$ là số ô mới của hình vuông tiếp theo.

Bổ đề Lindenbaum đúng cho một tập biến bất kỳ, đếm được hay không. Các công thức được dựng như trong Chương 1, từ một tập biến $V$ có kích thước bất kỳ, và các quy tắc và các định nghĩa của chương này không thay đổi.

::: theorem thm:psc-lindenbaum-zorn (Bổ đề Lindenbaum cho một tập biến bất kỳ)
Cho các biến tạo thành một tập $V$ bất kỳ. Mỗi tập công thức phi mâu thuẫn đều nằm trong một tập phi mâu thuẫn tối đại.
:::

::: proof
Cho $\Gamma$ phi mâu thuẫn, và cho $P$ là tập các tập phi mâu thuẫn chứa $\Gamma$, sắp thứ tự bởi $\subseteq$. Nó khác rỗng, vì $\Gamma \in P$. Cho $C$ là một [[chain-in-order|xích]] khác rỗng trong $P$ (@def:fld-chain), và cho $U$ là hợp các phần tử của nó. Nếu $U \vdash \bot$ thì một tập con hữu hạn $\{\psi_1, \dots, \psi_k\}$ của $U$ suy dẫn được $\bot$. Mỗi $\psi_i$ nằm trong một phần tử $C_i$ của $C$, và vì $C$ là một xích, một trong các tập $C_1, \dots, C_k$ chứa các tập còn lại. Phần tử đó suy dẫn được $\bot$ theo phép làm yếu, điều này sai. Vậy $U$ phi mâu thuẫn, $U \in P$, và $U$ là một cận trên của $C$. Theo bổ đề Zorn (@thm:fld-zorn), $P$ có một phần tử tối đại $\Gamma^*$. Nếu $\Gamma^* \cup \{\varphi\}$ phi mâu thuẫn với một $\varphi \notin \Gamma^*$ nào đó, nó sẽ là một phần tử lớn hơn của $P$. Vậy $\Gamma^*$ là phi mâu thuẫn tối đại.
:::

::: lean thm:psc-lindenbaum-zorn
:::

Các chứng minh của bổ đề chân trị, của tính đầy đủ và của tính compact không dùng việc $V$ đếm được. Với @thm:psc-lindenbaum-zorn thay cho @thm:psc-lindenbaum, chúng đúng với một tập biến bất kỳ. Khi đó bản đồ của @ex:psc-four-colors có thể có số nước bất kỳ, và một đồ thị vô hạn tô được bằng $k$ màu khi mỗi đồ thị con hữu hạn của nó tô được (@exr:psc-three-colors). Chương 7 dùng cùng chứng minh đó cho các ngôn ngữ bậc nhất có kích thước bất kỳ.
