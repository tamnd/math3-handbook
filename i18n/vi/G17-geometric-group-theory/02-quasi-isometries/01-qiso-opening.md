---
title: "Cùng một hình dạng khi nhìn từ xa"
source: content/G17-geometric-group-theory/02-quasi-isometries/01-qiso-opening.md
source_hash: "555aa047"
translator: agent
reviewed_by: ""
---

Ta hãy so sánh ba cặp không gian, và chỉ nhìn vào các khoảng cách lớn.

Các số nguyên $\mathbb{Z}$ nằm trong đường thẳng $\mathbb{R}$. Không có ánh xạ $\mathbb{R} \to \mathbb{Z}$ nào bảo toàn mọi khoảng cách, vì ánh xạ đó không thể là đơn ánh. Nhưng ánh xạ làm tròn xuống làm thay đổi mỗi khoảng cách không quá $1$. Nếu $|x - y| = 1000$, thì một sai số như thế không quan trọng.

Nhóm $\mathbb{Z}^2$ nằm trong mặt phẳng. Mêtric từ của nó đối với các phần tử sinh $(1, 0)$ và $(0, 1)$ là $|x| + |y|$, còn mặt phẳng có khoảng cách $\sqrt{x^2 + y^2}$. Từ $(0, 0)$ đến $(n, n)$ hai khoảng cách này là $2n$ và $\sqrt2 \, n$. Hiệu của chúng tăng theo $n$, nhưng nhân tử không bao giờ lớn hơn $\sqrt2$.

Trong cặp thứ ba, cả hai không gian đều là cây. Cho $T_k$ là cây trong đó mỗi đỉnh có bậc $k$. Ở khoảng cách $n \geq 1$ từ một đỉnh, $T_3$ có $3 \cdot 2^{n-1}$ đỉnh và $T_4$ có $4 \cdot 3^{n-1}$ đỉnh. Các hình cầu lớn trong $T_4$ có nhiều đỉnh hơn hẳn, nên không có ánh xạ nào từ $T_4$ đến $T_3$ làm thay đổi mọi khoảng cách không quá một hằng số. Nhưng Mục 2.2 tìm được một ánh xạ từ $T_3$ đến $T_4$ làm thay đổi chúng với một nhân tử không quá $2$ và một sai số không quá $1$, và đạt tới mọi đỉnh của $T_4$.

Vậy ta cho phép cả một nhân tử lẫn một sai số. Ta không đòi hỏi gì ở các khoảng cách nhỏ: ánh xạ không cần liên tục và không cần là đơn ánh. Mục 2.5 liệt kê những gì vẫn được giữ lại.

::: check chk:qiso-opening
1. Ánh xạ $\mathbb{R} \to \mathbb{Z}$ làm tròn đến số nguyên gần nhất có thể làm thay đổi một khoảng cách nhiều nhất là bao nhiêu?
2. Có ánh xạ $\mathbb{Z}^2 \to \mathbb{R}^2$ nào có dạng $(x, y) \mapsto (ax, by)$ và làm thay đổi mọi khoảng cách, từ $|x| + |y|$ thành $\sqrt{x^2 + y^2}$, không quá một hằng số không?
:::
