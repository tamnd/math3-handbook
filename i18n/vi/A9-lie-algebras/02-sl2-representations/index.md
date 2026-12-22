---
title: "Các biểu diễn của sl_2"
source: content/A9-lie-algebras/02-sl2-representations/index.md
source_hash: "16f3673e"
translator: agent
reviewed_by: ""
---

Toán tử $y\, \partial/\partial x$ đưa $x^3$ đến $3x^2y$, rồi đến $6xy^2$, rồi đến $6y^3$ và cuối cùng đến $0$. Toán tử $x\, \partial/\partial y$ đi ngược lên, và hoán tử của hai toán tử này nhân mỗi đơn thức với một số (@fig:sltw-opening). Ba toán tử này thỏa mãn các quy tắc của các ma trận $f$, $e$ và $h$ của $\mathfrak{sl}_2$. Vậy các đa thức bậc $3$ tạo thành một môđun có số chiều $4$.

::: figure fig:sltw-opening {fig=a9-sltw-opening width=0.95}
Chiếc thang gồm các đơn thức bậc $3$. Toán tử $f = y\, \partial/\partial x$ đi một bước sang phải và $e = x\, \partial/\partial y$ đi một bước sang trái, với các hệ số ghi trên các mũi tên. Số dưới mỗi đơn thức là trị riêng của nó đối với $h = x\, \partial/\partial x - y\, \partial/\partial y$.
:::

Chương này chỉ ra rằng trên $\mathbb{C}$ không có môđun bất khả quy hữu hạn chiều nào khác: mỗi bậc $m \ge 0$ cho một chiếc thang. Mọi môđun hữu hạn chiều là một tổng trực tiếp của các thang, và việc đếm các trị riêng tìm ra chúng.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm các trọng và các vectơ nguyên thủy của một môđun của $\mathfrak{sl}_2$, và dùng quy tắc cho $[e, f^k]$;
- chứng minh rằng các môđun bất khả quy hữu hạn chiều trên $\mathbb{C}$ là các môđun $V(m)$, mỗi số nguyên $m \ge 0$ một môđun, và viết ra các ma trận của chúng;
- đọc các hạng tử bất khả quy của một môđun từ bội của các trọng của nó;
- nhận ra một bộ ba sl2 trong một đại số Lie, và phân tích môđun phụ hợp của $\mathfrak{sl}_3$ dưới hai bộ ba như vậy;
- phân tích các tích tensor $V(m) \otimes V(n)$ và các lũy thừa đối xứng của $V(1)$;
- chứng minh, bằng toán tử trung tâm $ef + fe + \tfrac12 h^2$, rằng mọi môđun hữu hạn chiều trên $\mathbb{C}$ là nửa đơn;
- chỉ ra bằng ví dụ điều gì không còn đúng trong đặc số $3$, trong số chiều vô hạn và trên $\mathbb{R}$.

## Kiến thức cần có

Từ Chương 1 bạn cần cơ sở $e, h, f$ của $\mathfrak{sl}_2$ cùng các móc của nó, [[lie-module|môđun Lie]] và [[irreducible-lie-module|môđun Lie bất khả quy]], [[adjoint-representation|biểu diễn phụ hợp]], và các môđun thương, tổng trực tiếp và tích tensor của các môđun. Từ A1 bạn cần [[eigenvector|vectơ riêng]] và đa thức đặc trưng. Từ A2 bạn cần [[tensor-product|tích tensor]] (Chương 11), [[symmetric-power|lũy thừa đối xứng]] và [[exterior-power|lũy thừa ngoài]] (Chương 12), và cách phân tích một không gian thành các [[generalized-eigenspace|không gian riêng suy rộng]] (Chương 6). Từ A6, Chương 10, bạn cần [[schur-lemma|bổ đề Schur]] và [[semisimple-module|môđun nửa đơn]]. Chỉ Mục 2.9 dùng D2, Chương 4.
