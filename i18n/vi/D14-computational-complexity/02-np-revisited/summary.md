---
title: "Tóm tắt"
source: content/D14-computational-complexity/02-np-revisited/summary.md
source_hash: "a92622ad"
translator: agent
reviewed_by: ""
---

- Cho $T$ là một hàm dựng được theo thời gian và cho $N$ quyết định $A$ trong thời gian không tất định $c \, T$. Với mỗi $x$ có độ dài $n$ có một công thức $\varphi_x$ ở dạng chuẩn hội với $O(T(n) \log T(n))$ mệnh đề tuyển, mỗi mệnh đề có không quá ba literal (@thm:npcr-short-cook-levin). Các phép gán thỏa mãn của công thức này tương ứng một một với các nhánh chấp nhận của $N$ trên $x$. Công thức gồm một công thức $\Phi_n$, chỉ phụ thuộc vào $n$, và $n$ mệnh đề tuyển có một literal để cố định $x$. Nếu $\operatorname{bin}(T(n))$ tính được từ $\operatorname{bin}(n)$ trong thời gian đa thức theo $\log T(n)$, thì mệnh đề tuyển thứ $j$ của $\Phi_n$ tính được từ $\operatorname{bin}(n)$ và $\operatorname{bin}(j)$ trong thời gian như vậy.
- Ta có $\mathrm{E} = \mathrm{NE}$ khi và chỉ khi mỗi tập đơn ký hiệu trong $\mathrm{NP}$ đều thuộc $\mathrm{P}$ (@thm:npcr-tally).
- Nếu $\mathrm{P} \neq \mathrm{NP}$, thì có một tập trong $\mathrm{NP}$ không thuộc $\mathrm{P}$ và cũng không phải là NP-đầy đủ (@thm:npcr-ladner).
- Hai tập chèn được mà mỗi tập quy dẫn được về tập kia thì đẳng cấu trong thời gian đa thức (@thm:npcr-berman-hartmanis). Các tập $\mathrm{SAT}$, $\mathrm{3SAT}$ và $\mathrm{CLIQUE}$ là chèn được (@prop:npcr-sat-paddable).
- Nếu $\mathrm{P} \neq \mathrm{NP}$, thì không tập thưa nào là NP-khó (@thm:npcr-mahaney).
- Một máy duy nhất tìm ra một phép gán thỏa mãn của mỗi công thức thỏa được $\varphi$ trong không quá $c_A (t \log t + q(|\varphi|))$ bước, nếu một máy $A$ tìm ra một phép gán như vậy trong $t \geq 2$ bước (@thm:npcr-levin-search). Ở đây $q$ là một đa thức cố định, và hằng số $c_A$ chỉ phụ thuộc vào $A$.
- Ta có $\mathrm{FACTOR} \in \mathrm{NP} \cap \mathrm{coNP}$ (@prop:npcr-factoring). Nếu một bài toán trong $\mathrm{TFNP}$ là NP-khó, thì $\mathrm{NP} = \mathrm{coNP}$ (@prop:npcr-tfnp).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathrm{SAT}$, $\mathrm{3SAT}$ | các mã của các công thức thỏa được ở dạng chuẩn hội, và của các công thức như vậy có ba literal trong mỗi mệnh đề tuyển | @sec:npcr-opening |
| $\Phi_n$, $\varphi_x$ | công thức cho mọi đầu vào có độ dài $n$, và công thức cho đầu vào $x$ | @sec:npcr-short |
| $U_A$ | tập đơn ký hiệu ứng với $A$ | @sec:npcr-tally |
| $H(n)$, $S$ | hàm tăng chậm và tập trong chứng minh của định lý Ladner | @sec:npcr-ladner |
| $\mathrm{pad}$, $\mathrm{dec}$ | hàm chèn của một tập và hàm giải mã của nó | @sec:npcr-isomorphism |
| $\mathrm{Left}$, $a^*$ | tập trái của $\mathrm{SAT}$, và phép gán thỏa mãn ngoài cùng bên trái | @sec:npcr-sparse |
| $\mathrm{FACTOR}$ | các cặp $\langle N, d \rangle$ mà $N$ có một ước $e$ với $1 < e \leq d$ | @sec:npcr-tfnp |
| $\mathrm{TFNP}$ | các bài toán tìm kiếm luôn có một nghiệm với độ dài đa thức, và nghiệm này kiểm tra được trong thời gian đa thức | @sec:npcr-tfnp |
| $\mathrm{PPAD}$ | các bài toán tìm kiếm quy dẫn được về bài toán sau: cho điểm xuất phát của một đường đi trong một đồ thị có hướng mà mỗi đỉnh có không quá một cạnh đi vào và không quá một cạnh đi ra, tìm một đầu khác | @sec:npcr-tfnp |
