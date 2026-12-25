---
title: "Giữa P và NP-đầy đủ"
source: content/D14-computational-complexity/02-np-revisited/01-npcr-opening.md
source_hash: "159c154c"
translator: agent
reviewed_by: ""
---

Một tập $A$ thuộc $\mathrm{NP}$ nếu mỗi $x \in A$ có một chứng chỉ mà một bộ kiểm chứng kiểm tra được trong thời gian đa thức (@def:npc-verifier). Ký hiệu $A \le_p B$ có nghĩa là có một hàm $f$ mà một máy tính được trong thời gian đa thức, sao cho $x \in A$ khi và chỉ khi $f(x) \in B$ (@def:npc-reduction). Một tập $B$ là NP-khó nếu $A \le_p B$ với mỗi $A \in \mathrm{NP}$, và là NP-đầy đủ nếu ngoài ra nó còn thuộc $\mathrm{NP}$ (@def:npc-complete). Nếu một tập NP-đầy đủ thuộc $\mathrm{P}$, thì $\mathrm{P} = \mathrm{NP}$ (@thm:npc-complete-in-p).

## D12 đã chứng minh những gì

Các bài toán sau là NP-đầy đủ.

| Bài toán | Chứng minh |
| --- | --- |
| CNF-SAT: thỏa mãn một công thức ở dạng chuẩn hội | @thm:ckl-cook-levin |
| 3-SAT: cùng bài toán, với ba biến khác nhau trong mỗi mệnh đề tuyển | @thm:ckl-three-sat |
| INDEPENDENT-SET, CLIQUE, VERTEX-COVER | @prop:ckl-independent-set, @cor:ckl-clique-cover |
| Tô màu với ba màu | @thm:ckl-colouring |
| Chu trình và đường đi Hamilton, mà D3 còn để ngỏ | @thm:ckl-hamiltonian, @prop:ckl-undirected, @exr:ckl-ham-path |
| SUBSET-SUM, KNAPSACK | @thm:ckl-subset-sum, @cor:ckl-knapsack-partition |

Chứng minh thứ nhất viết lần chạy của một bộ kiểm chứng thành một công thức. Các chứng minh còn lại là các phép quy dẫn từ bài toán này về bài toán tiếp theo.

Ta viết $\mathrm{SAT}$ cho tập các mã của mọi công thức CNF thỏa được, và $\mathrm{3SAT}$ cho tập của bài toán 3-SAT. Nếu có $m$ biến xuất hiện trong $\varphi$, thì $m \leq |\varphi|$. Một phép gán là một từ $a \in \{0, 1\}^m$, và chữ cái thứ $i$ của từ này là giá trị của biến thứ $i$ trong các biến xuất hiện.

## Còn lại những gì

Với phần lớn các bài toán tự nhiên trong $\mathrm{NP}$, người ta đã biết rằng bài toán thuộc $\mathrm{P}$ hoặc là NP-đầy đủ. Với hai bài toán sau đây, vào ngày 24 tháng 12 năm 2026, người ta chưa biết điều nào trong hai điều ấy.

- *Phân tích thừa số.* Cho $N$ và $d$, số $N$ có ước $e$ nào với $1 < e \leq d$ không? Trong @sec:npcr-tfnp ta chỉ ra rằng bài toán này thuộc $\mathrm{NP} \cap \mathrm{coNP}$. Vậy nó không phải là NP-đầy đủ, trừ khi $\mathrm{NP} = \mathrm{coNP}$.
- *Đẳng cấu đồ thị.* Hai đồ thị cho trước có như nhau, không kể tên của các đỉnh, hay không? Một chứng chỉ là phép đổi tên các đỉnh.

Có bắt buộc phải có những tập nằm ở giữa không? Nếu $\mathrm{P} \neq \mathrm{NP}$, thì định lý Ladner trả lời là có (@sec:npcr-ladner). Tập mà Ladner dựng là nhân tạo, và nó không cho biết gì về bài toán phân tích thừa số.

Câu hỏi thứ hai là về kích thước. Công thức của D12 cho một lần chạy có $T$ bước có nhiều hơn $T^2$ mệnh đề tuyển. Công thức này có thể ngắn đến đâu? Ta trả lời câu hỏi này trước, vì ba chương sau cần câu trả lời.

::: check chk:npcr-opening
1. Giả sử $\mathrm{P} = \mathrm{NP}$. Những tập nào là NP-đầy đủ?
2. Giả sử ai đó tìm được một phép quy dẫn từ $\mathrm{3SAT}$ về bài toán phân tích thừa số trong thời gian đa thức. Từ đó suy ra điều gì cho $\mathrm{NP}$ và $\mathrm{coNP}$?
3. Công thức $(x_2 \vee \neg x_7) \wedge (x_7)$ có các biến $x_2$ và $x_7$. Những từ $a$ nào là phép gán thỏa mãn?
:::
