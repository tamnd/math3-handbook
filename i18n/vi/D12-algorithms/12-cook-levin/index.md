---
title: "Định lý Cook-Levin và các phép quy dẫn của Karp"
source: content/D12-algorithms/12-cook-levin/index.md
source_hash: "09875624"
translator: agent
reviewed_by: ""
---

Chương 11 đã định nghĩa các bài toán NP-đầy đủ, những bài toán khó nhất trong NP, nhưng chưa chỉ ra rằng có bài toán nào như vậy tồn tại. Một phép quy dẫn từ một bài toán NP-đầy đủ đã biết chứng minh rằng một bài toán mới là NP-đầy đủ, nên phương pháp này cần một bài toán đầu tiên được chứng minh là NP-đầy đủ trực tiếp từ định nghĩa. Chương này chứng minh rằng tính thỏa được của các công thức Boole là một bài toán như vậy. Đây là định lý Cook-Levin. Chứng minh của nó viết lần chạy của một bộ kiểm chứng, từng bước một, thành một công thức.

Từ tính thỏa được, các phép quy dẫn đi tới các bài toán của những chương trước. @fig:ckl-opening cho thấy cây của chương này. Tập độc lập, clique và phủ đỉnh đến từ một phép quy dẫn và các phép quy dẫn của Chương 11. Tô màu với ba màu, chu trình Hamilton và tổng tập con mỗi bài toán cần một phép dựng mới từ các mảnh nhỏ, gọi là khối ghép. Cuối cùng, bài toán người du lịch của Chương 8 và bài toán cái túi là NP-khó. Vì vậy các bảng của chúng trong thời gian mũ và giả đa thức là điều nên trông đợi, trừ khi $\mathrm{P} = \mathrm{NP}$.

::: figure fig:ckl-opening {fig=d12-ckl-opening width=0.95}
Các phép quy dẫn của chương này. Một mũi tên từ $A$ tới $B$ là một phép quy dẫn $A \le_p B$, nên $B$ là NP-khó khi $A$ là NP-khó. Định lý Cook-Levin cho mũi tên đầu tiên, từ mọi bài toán trong NP tới CNF-SAT.
:::

Gói Go `examples/D12/sat` chứa hai bộ giải cho tính thỏa được, công thức của định lý Cook-Levin cho một máy nhỏ, và các phép quy dẫn của chương. Các phép kiểm thử của nó kiểm tra mỗi phép quy dẫn trên các công thức ngẫu nhiên, đối chiếu với một bộ giải thử mọi phép gán.

## Mục tiêu

Học xong chương này, bạn có thể:

- viết một công thức ở dạng chuẩn hội, quyết định nó bằng cách thử mọi phép gán hoặc bằng quay lui, và chứng minh rằng CNF-SAT thuộc NP;
- chứng minh định lý Cook-Levin: dựng bảng cấu hình của một lần chạy, viết công thức của nó, và chứng minh rằng công thức thỏa được khi và chỉ khi bộ kiểm chứng chấp nhận một chứng chỉ nào đó;
- quy dẫn CNF-SAT về 3-SAT, và quyết định 2-SAT trong thời gian đa thức;
- quy dẫn 3-SAT về tập độc lập, tô màu với ba màu, chu trình Hamilton có hướng và vô hướng, và tổng tập con, và chứng minh mỗi phép quy dẫn theo cả hai chiều;
- suy ra rằng clique, phủ đỉnh, bài toán người du lịch, cái túi và phân hoạch là NP-khó;
- nêu các cách chính để xử lý một bài toán NP-khó.

## Kiến thức cần có

Bạn cần toàn bộ Chương 11: máy Turing (@def:npc-turing-machine), bộ kiểm chứng (@def:npc-verifier), phép quy dẫn (@def:npc-reduction) và các bài toán NP-đầy đủ (@def:npc-complete). Từ D1, bạn cần [[coloring|phép tô màu]] (@def:coloring), [[bipartite-graph|đồ thị hai phía]] (@def:bipartite-graph) và [[hamiltonian-cycle|chu trình Hamilton]] (@def:hamiltonian-cycle). Từ tập này, bạn cần các thành phần liên thông mạnh của Chương 6 cho @sec:ckl-three-sat, và các bảng của Chương 8 cho tổng tập con (@def:dyp-pseudo-polynomial) và bài toán người du lịch (@thm:dyp-held-karp).
