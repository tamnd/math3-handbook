---
title: "Đồng nhất thức dẫn đến đâu"
source: content/A14-lattices-universal-algebra/07-free-algebras-hsp/09-hsp-next.md
source_hash: "fcdf9992"
translator: agent
reviewed_by: ""
---

Mục này nêu các kết quả và các liên hệ mà không chứng minh.

Một *tựa đồng nhất thức* là một phép kéo theo $s_1 \approx t_1 \wedge \dots \wedge s_n \approx t_n \to s \approx t$. Các nhóm không xoắn là các nhóm thỏa mãn các tựa đồng nhất thức $x^n \approx 1 \to x \approx 1$ với $n \geq 1$, trong đó $x^n$ là tích của $n$ bản sao của $x$. Một *tựa đa tạp* là một lớp đóng với các bản sao đẳng cấu, các đại số con và các tích rút gọn, và chứa các đại số một phần tử. Một lớp là lớp các mô hình của một tập các tựa đồng nhất thức khi và chỉ khi nó là một tựa đa tạp [@burrissankappanavar1981, Chapter V, Definition 2.24 and Theorem 2.25, pp. 219-220]. F8 trình bày các tích rút gọn và các siêu tích.

Trong đoạn này, mọi ngôn ngữ đều hữu hạn. Một lớp có một *cơ sở hữu hạn* khi có một tập hữu hạn các đồng nhất thức có cùng các mô hình với lý thuyết đẳng thức của lớp đó. Cho $A$ là một đại số, và cho $X$ là một tập hữu hạn các biến. Một cơ sở hữu hạn của các đồng nhất thức của $A$ trên $X$ là một tập hữu hạn $\Sigma$ các đồng nhất thức đó sao cho $\operatorname{Mod} \Sigma$ thỏa mãn mọi đồng nhất thức của $A$ trên $X$. Birkhoff chứng minh rằng một đại số hữu hạn có một cơ sở như vậy với mỗi $X$ hữu hạn [@burrissankappanavar1981, Chapter V, Theorem 4.2, pp. 227-228]. Năm 1951, Lyndon chứng tỏ rằng mỗi đại số hai phần tử đều có một cơ sở hữu hạn. Năm 1954, ông đưa ra một đại số bảy phần tử không có cơ sở hữu hạn nào [@lyndon1954b; @burrissankappanavar1981, Chapter V, Section 4, p. 227; @drensky2026, p. 11]. Năm 1964, Oates và Powell chứng minh rằng mỗi nhóm hữu hạn đều có một cơ sở hữu hạn [@oatespowell1964], theo Drensky [@drensky2026, p. 16]. Tarski hỏi có hay không một thuật toán quyết định một đại số hữu hạn có cơ sở hữu hạn hay không. McKenzie chứng minh rằng không có thuật toán nào như vậy [@mckenzie1996], theo Drensky [@drensky2026, p. 6].

Chương 8 hỏi những đồng nhất thức nào của một đa tạp làm cho các tương đẳng của các đại số trong đa tạp đó có tính chất tốt, chẳng hạn giao hoán với nhau. Các đại số tự do của chương này là công cụ chính của chương đó.

Tại commit fc4f59e577f, Mathlib có các hạng thức của một ngôn ngữ bậc nhất cùng với giá trị của chúng, các mô hình của một lý thuyết, và các nhóm tự do và các nhóm abel tự do cùng với tính chất phổ dụng của chúng. Các ghi chú `lean=` của chương này nêu các tên đó. Ngày 29 tháng 12 năm 2026, sách này không tìm thấy đa tạp đại số nào, định lý HSP nào hay logic đẳng thức nào trong Mathlib [@mathlib2026].

::: check chk:hsp-next

1. Lớp các nhóm không xoắn có đóng với tích không? Với nhóm con thì sao?
2. Dùng @ex:hsp-exponent-two, hãy cho một cơ sở hữu hạn của các đồng nhất thức của nhóm $\mathbb{Z}/2$.
:::
