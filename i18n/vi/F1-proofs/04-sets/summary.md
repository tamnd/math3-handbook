---
title: Tóm tắt
source: content/F1-proofs/04-sets/summary.md
source_hash: "1cfa4563"
translator: agent
reviewed_by: ""
---

- Một tập hợp là một bộ sưu tập các đối tượng, gọi là các phần tử của nó; $x \in A$ nói rằng $x$ là một phần tử của $A$ (@def:set). Ta cho một tập hợp bằng cách liệt kê các phần tử của nó hoặc bằng một tính chất, như $\{x \in A \mid P(x)\}$. Tập rỗng $\varnothing$ không có phần tử nào.
- $A \subseteq B$ khi mỗi phần tử của $A$ đều thuộc $B$ (@def:subset). Để chứng minh điều này, hãy lấy một $x \in A$ tùy ý và chỉ ra $x \in B$. Một phần tử của $A$ nằm ngoài $B$ là đủ để bác bỏ nó. Tập rỗng là tập con của mọi tập hợp.
- Hai tập hợp bằng nhau khi chúng có cùng các phần tử. Vậy $A = B$ khi và chỉ khi $A \subseteq B$ và $B \subseteq A$ (@prop:extensionality), và thứ tự cùng sự lặp lại không làm thay đổi một tập hợp.
- Hợp $A \cup B$, giao $A \cap B$ và hiệu $A \setminus B$ ứng với “hoặc”, “và” và “và không”. Phần bù $A^{c}$ là $U \setminus A$ với một tập vũ trụ $U$. Biểu đồ Venn vẽ chúng thành các miền.
- Các luật của tập hợp đến từ các luật của logic: các luật giao hoán, kết hợp và phân phối (@prop:distributive-sets) và các luật De Morgan (@thm:de-morgan-sets). Ta chứng minh chúng bằng cách đuổi theo phần tử hoặc bằng một chuỗi các phép tương đương. Một phản ví dụ bác bỏ một luật sai.
- Hợp của một họ $(A_i)_{i \in I}$ chứa các phần tử thuộc một $A_i$ nào đó, còn giao của họ chứa các phần tử thuộc mọi $A_i$. Với các khoảng, $\bigcup_{n \geq 2} (\tfrac1n, 1] = (0, 1]$ và $\bigcap_{n \geq 1} (0, \tfrac1n) = \varnothing$.
- Tập lũy thừa $\mathcal{P}(A)$ là tập hợp các tập con của $A$; một tập hợp có $n$ phần tử thì có $2^n$ tập con. Tích Descartes $A \times B$ là tập hợp các cặp có thứ tự $(a, b)$, và $\lvert A \times B \rvert = \lvert A \rvert \cdot \lvert B \rvert$.
- Không phải tính chất nào cũng cho một tập hợp: không có tập hợp nào chứa đúng các tập $x$ với $x \notin x$ (@thm:russell). Ta chỉ tạo $\{x \in A \mid P(x)\}$ bên trong một tập hợp $A$ đã có, như trong các tiên đề của Zermelo, hoặc ta gán cho mỗi đối tượng một kiểu, như Lean làm.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\in$ | là phần tử của, như trong $x \in A$ | @sec:sets-and-elements |
| $\notin$ | không là phần tử của, như trong $x \notin A$ | @sec:sets-and-elements |
| $\{x \in A \mid P(x)\}$ | tập hợp các phần tử $x$ của $A$ có tính chất $P$ | @sec:sets-and-elements |
| $\varnothing$ | tập rỗng, tập hợp không có phần tử nào | @sec:sets-and-elements |
| $\lvert A \rvert$ | số phần tử của một tập hữu hạn $A$ | @sec:sets-and-elements |
| $\subseteq$ | là tập con của, như trong $A \subseteq B$ khi mỗi phần tử của $A$ đều thuộc $B$ | @sec:subsets-and-equality |
| $\subsetneq$ | là tập con thực sự của, như trong $A \subsetneq B$ | @sec:subsets-and-equality |
| $A \cup B$ | hợp của $A$ và $B$ | @sec:set-operations |
| $A \cap B$ | giao của $A$ và $B$ | @sec:set-operations |
| $A \setminus B$ | hiệu của $A$ và $B$, các phần tử của $A$ không thuộc $B$ | @sec:set-operations |
| $A^{c}$ | phần bù của $A$ trong tập vũ trụ | @sec:set-operations |
| $\bigcup_{i} A_i$ | hợp của một họ các tập hợp được đánh chỉ số | @sec:indexed-families |
| $\bigcap_{i} A_i$ | giao của một họ các tập hợp được đánh chỉ số | @sec:indexed-families |
| $\mathcal{P}(A)$ | tập lũy thừa của $A$, tập hợp các tập con của nó | @sec:power-sets-and-products |
| $A \times B$ | tích Descartes của $A$ và $B$, tập hợp các cặp có thứ tự | @sec:power-sets-and-products |
