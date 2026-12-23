---
title: "Đại số giải được và lũy linh, định lý Engel và định lý Lie"
source: content/A9-lie-algebras/03-nilpotent-solvable/index.md
source_hash: "5de6f8ae"
translator: agent
reviewed_by: ""
---

Móc của hai ma trận $3 \times 3$ tam giác trên có các số 0 trên đường chéo. Các móc tiếp theo đẩy các phần tử khác không lên trên, và sau ba bước ta đến $0$ (@fig:nsol-opening). Chương này biến khuôn mẫu ấy thành hai định nghĩa, và hỏi liệu nó có luôn đến từ các ma trận tam giác hay không.

::: figure fig:nsol-opening {fig=a9-nsol-opening width=0.95}
Hình dạng của $\mathfrak{b}_3$ và của các số hạng trong dãy dẫn xuất của nó. Các ô tô đậm là các phần tử có thể khác không. Có $6$ ô cho $\mathfrak{b}_3$, $3$ ô phía trên đường chéo cho $[\mathfrak{b}_3, \mathfrak{b}_3]$, ô ở góc cho số hạng kế tiếp, và không còn ô nào ở cuối.
:::

Định lý Engel nói rằng một đại số Lie gồm các ma trận lũy linh là tam giác trên ngặt trong một cơ sở thích hợp. Định lý Lie nói rằng trên $\mathbb{C}$ một đại số Lie giải được gồm các ma trận là tam giác trên trong một cơ sở thích hợp.

## Mục tiêu

Sau chương này, bạn có thể:

- tính dãy dẫn xuất và dãy tâm dưới của một đại số Lie các ma trận, và quyết định nó có giải được hay lũy linh không;
- chứng minh rằng các đại số Lie giải được đóng với đại số con, thương và mở rộng, và một đại số Lie hữu hạn chiều có căn;
- chứng minh định lý Engel và dùng nó để chỉ ra rằng một đại số Lie gồm các ma trận lũy linh là tam giác trên ngặt trong một cơ sở nào đó;
- chứng minh định lý Lie trên $\mathbb{C}$ bằng bổ đề bất biến, và tìm một vectơ riêng chung của một đại số giải được theo các bước của chứng minh;
- đưa ra các ví dụ cho thấy định lý Lie không còn đúng ở đâu trong đặc số $p$ và trên $\mathbb{R}$;
- liệt kê các đại số Lie có số chiều $3$ trên $\mathbb{C}$ theo số chiều của đại số dẫn xuất;
- chứng minh rằng $L/\operatorname{Rad} L$ nửa đơn và một đại số Lie nửa đơn không có iđêan abel khác không.

## Kiến thức cần có

Từ Chương 1 bạn cần iđêan, thương và đồng cấu, tâm $Z(L)$, đại số dẫn xuất $[L, L]$, ánh xạ $\operatorname{ad} x$ và môđun. Bạn cũng cần các đại số $\mathfrak{gl}(V)$, $\mathfrak{sl}_2$, $\mathfrak{b}_n$ và $\mathfrak{n}_n$, các đại số Lie có số chiều $2$, và tính đơn của $\mathfrak{sl}_2$. Từ A3, Chương 10, bạn cần [[derived-series|dãy dẫn xuất]], [[solvable-group|nhóm giải được]], [[lower-central-series|dãy tâm dưới]] và [[nilpotent-group|nhóm lũy linh]]. Từ A2 bạn cần [[flag|cờ]], [[invariant-subspace|không gian con bất biến]] và toán tử [[triangularizable|tam giác hóa được]] (Chương 4), [[quotient-space|không gian thương]] (Chương 2) và [[nilpotent-operator|toán tử lũy linh]] (Chương 5). Từ A1 bạn cần [[eigenvector|vectơ riêng]] và [[trace|vết]].
