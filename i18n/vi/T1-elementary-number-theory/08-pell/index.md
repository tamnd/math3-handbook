---
title: Phương trình Pell
source: content/T1-elementary-number-theory/08-pell/index.md
source_hash: "f865dca1"
translator: agent
reviewed_by: ""
---

Những số chính phương nào lớn hơn hai lần một số chính phương đúng một đơn vị? Thử các số nhỏ cho $3^2 = 2 \cdot 2^2 + 1$ và $17^2 = 2 \cdot 12^2 + 1$, và giữa chúng $7^2 = 2 \cdot 5^2 - 1$ lệch một đơn vị theo hướng ngược lại. Các cặp $(x, y)$ là các điểm nguyên trên các hypebol $x^2 - 2y^2 = \pm 1$ trong @fig:pell-opening. Các phân số $1/1$, $3/2$, $7/5$, $17/12$ là các phân số hội tụ của $\sqrt 2$.

::: figure fig:pell-opening {fig=t1-pell-opening width=0.8}
Các hypebol $x^2 - 2y^2 = 1$ (xanh) và $x^2 - 2y^2 = -1$ (cam) cùng các điểm nguyên đầu tiên của chúng. Cả hai tiến gần đến đường nét đứt $y = x/\sqrt 2$, và các điểm nằm luân phiên trên hai hypebol: $(1, 1)$, $(3, 2)$, $(7, 5)$, rồi $(17, 12)$ ở ngoài hình.
:::

Phương trình $x^2 - d y^2 = 1$ là phương trình Pell. Nó có lịch sử hơn một nghìn năm, từ Brahmagupta và Bhaskara II ở Ấn Độ đến Fermat, Euler và Lagrange. Nghiệm nhỏ nhất của nó có thể rất lớn: với $d = 61$ nó là $x = 1766319049$. Chương này chứng tỏ rằng phương trình luôn có nghiệm, tìm nghiệm nhỏ nhất từ liên phân số của $\sqrt d$, và dựng mọi nghiệm khác từ nó.

## Mục tiêu

Sau chương này, bạn có thể:

- hợp thành hai nghiệm của $x^2 - d y^2 = 1$ thành một nghiệm thứ ba, và xem các nghiệm như các số $x + y\sqrt d$ có chuẩn 1;
- tìm nghiệm cơ bản từ chu kỳ của $\sqrt d$, và chứng minh rằng nó tồn tại;
- viết mọi nghiệm dưới dạng một lũy thừa của nghiệm cơ bản, và tính các nghiệm bằng một hệ thức truy hồi;
- thực hiện phương pháp chakravala của Bhaskara bằng tay;
- quyết định khi nào $x^2 - d y^2 = -1$ có nghiệm, và mô tả các nghiệm của $x^2 - d y^2 = N$.

## Kiến thức cần có

Chương 7 là kiến thức cần có chính: [[cf-convergent|các phân số hội tụ]] và hệ thức truy hồi của chúng (@thm:cfr-recurrence), tiêu chuẩn Legendre (@thm:cfr-legendre-criterion), và khai triển bằng số nguyên của $\sqrt d$ cùng chu kỳ của nó (@prop:cfr-sqrt-algorithm, @prop:cfr-galois). Từ F1, bạn cần [[bezout-identity|đẳng thức Bézout]] và [[proof-by-induction|quy nạp]]. @sec:pell-general dùng luật bổ sung cho $-1$ từ Chương 3 (@thm:qres-supplements).
