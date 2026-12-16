---
title: "Tóm tắt"
source: content/D12-algorithms/11-np-reductions/summary.md
source_hash: "789875ed"
translator: agent
reviewed_by: ""
---

- Một bài toán quyết định là một tập các xâu nhị phân, và một mã hóa viết các thể hiện thành xâu. Các mã hóa chuyển được sang nhau trong thời gian đa thức cho cùng các lớp, nhưng các số đơn phân và nhị phân thì không (@def:npc-decision-problem, @def:npc-encoding, @def:npc-related, @prop:npc-encodings).
- Một máy Turing đọc và viết một ô của một băng mỗi bước. Các xâu đối xứng tốn của một máy một băng $(n + 1)(n + 2)/2$ bước trong trường hợp xấu nhất, và máy RAM theo từ và máy Turing mô phỏng lẫn nhau với một mức mất mát đa thức (@def:npc-turing-machine, @alg:npc-turing-run, @ex:npc-palindromes).
- P là lớp các bài toán mà một máy quyết định được trong thời gian đa thức. Nó không phụ thuộc vào mô hình hay vào các mã hóa liên hệ với nhau (@def:npc-class-p).
- NP là lớp các bài toán mà các thể hiện có của chúng có chứng chỉ độ dài đa thức mà một bộ kiểm chứng kiểm tra được trong thời gian đa thức. CLIQUE, HAM-CYCLE và SUBSET-SUM thuộc NP, và $\mathrm{P} \subseteq \mathrm{NP} \subseteq \mathrm{EXP}$ (@def:npc-verifier, @def:npc-class-np, @alg:npc-verify-clique, @alg:npc-verify-hamiltonian, @alg:npc-verify-subset-sum, @thm:npc-p-in-np, @thm:npc-np-in-exp).
- Một phép quy dẫn thời gian đa thức ánh xạ các thể hiện của một bài toán tới các thể hiện của một bài toán khác và giữ nguyên câu trả lời. Các phép quy dẫn hợp thành được, và P và NP đóng dưới chúng (@def:npc-reduction, @thm:npc-reduction-transitive, @prop:npc-p-closed).
- Đồ thị bù quy dẫn tập độc lập về clique, phần bù của một tập quy dẫn phủ đỉnh về tập độc lập, và một đỉnh mới quy dẫn đường đi Hamilton về chu trình Hamilton (@prop:npc-independent-clique, @prop:npc-cover-independent, @prop:npc-path-cycle).
- Một bài toán là NP-khó nếu mọi bài toán trong NP quy dẫn được về nó, và NP-đầy đủ nếu nó còn thuộc NP. Một bài toán NP-đầy đủ thuộc P sẽ cho $\mathrm{P} = \mathrm{NP}$. Với CLIQUE, một thủ tục quyết định cho một thủ tục tìm kiếm với $n + 1$ lần gọi (@def:npc-complete, @thm:npc-complete-in-p, @alg:npc-search-clique, @thm:npc-search-decision).
- coNP chứa phần bù của các bài toán trong NP. P nằm trong $\mathrm{NP} \cap \mathrm{coNP}$, và câu hỏi liệu $\mathrm{P} = \mathrm{NP}$ hay $\mathrm{NP} = \mathrm{coNP}$ vẫn còn mở (@def:npc-class-conp, @fig:npc-landscape).
- Trong Lean, một bài toán là một vị từ trên các thể hiện của nó, một bộ kiểm chứng là một hàm quyết định được, và đoạn mã định nghĩa các phép quy dẫn thời gian đa thức dựa trên các máy Turing với ngăn xếp của Mathlib.
- Các chứng chỉ Pratt đặt các số nguyên tố vào NP: một căn nguyên thủy và phân tích thừa số của $p - 1$, cùng các chứng chỉ cho các ước nguyên tố của nó, có $O((\log p)^2)$ bit.
