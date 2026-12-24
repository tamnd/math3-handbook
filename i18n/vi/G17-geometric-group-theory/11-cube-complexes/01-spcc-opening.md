---
title: "Các hình vuông và các chữ cái giao hoán"
source: content/G17-geometric-group-theory/11-cube-complexes/01-spcc-opening.md
source_hash: "a7284060"
translator: agent
reviewed_by: ""
---

Cho bốn đường tròn $a, b, c, d$ gặp nhau tại một điểm. Ta dán ba hình vuông vào chúng, theo các từ $[a, b]$, $[b, c]$ và $[c, d]$. Không gian mới $S$ có nhóm cơ bản
$$ A = \langle a, b, c, d \mid [a, b], \ [b, c], \ [c, d] \rangle $$
theo @prop:cw-presentation. Bốn chữ cái và ba cặp tạo thành đồ thị trong @fig:spcc-opening (a), một đường đi có bốn đỉnh. Vậy đồ thị xác định cả $S$ lẫn $A$.

::: example ex:spcc-two-words (Hai từ)
1. Từ $c\,a\,b\,a^{-1}c^{-1}b^{-1}$ bằng $1$ trong $A$. Vì $a$ giao hoán với $b$, ta có thể đổi chỗ $b$ và $a^{-1}$. Ta được $c\,a\,a^{-1}b\,c^{-1}b^{-1}$, và sau một phép giản ước ta được $c\,b\,c^{-1}b^{-1}$. Từ này là nghịch đảo của hệ thức $[b, c]$.
2. Từ $a\,d\,a^{-1}d^{-1}$ không bằng $1$ trong $A$. Cho $F_2$ là nhóm tự do trên $x, y$. Ánh xạ $a \mapsto x$, $d \mapsto y$, $b \mapsto 1$, $c \mapsto 1$ biến ba hệ thức thành $1$, nên nó mở rộng thành một đồng cấu $A \to F_2$ (@thm:pres-dyck). Ảnh của từ này là $[x, y] \neq 1$.
:::

Trong trường hợp thứ nhất ta đã dùng hai phép biến đổi: đổi chỗ hai chữ cái đứng cạnh nhau mà giao hoán với nhau, và giản ước. Trong trường hợp thứ hai ta cần một ý tưởng mới chỉ cho một từ. Ta muốn biết rằng hai phép biến đổi này quyết định được mọi trường hợp.

Không gian $S$ chứa nhiều thông tin hơn phép trình bày. Trong một hình vuông, xét đường thẳng đi qua tâm và bắt đầu tại trung điểm của một cạnh $b$. Nó kết thúc tại trung điểm của cạnh đối, và cạnh này cũng là $b$. Vậy các đường này khép kín. Trong $S$ có bốn đường như vậy, một đường cho mỗi chữ cái, và hai đường cắt nhau khi và chỉ khi hai chữ cái giao hoán với nhau. Cách các đường cắt nhau cho lại đồ thị ban đầu. Nhận xét này có một chiều ngược lại, và chiều đó biến nhiều phức gồm các hình vuông thành các phức con của những phủ hữu hạn của các không gian như $S$.

Ta đặt ba câu hỏi:

1. Làm thế nào để quyết định một từ có bằng $1$ hay không, và ta đọc được những nhóm con nào từ đồ thị?
2. Những nhóm khác nào là nhóm con của một nhóm như vậy?
3. Các thương hữu hạn của nhóm có tách được các phần tử của nó, và có tách được một phần tử khỏi một nhóm con hay không?

Các câu trả lời nằm trong các Mục 11.4, 11.5 và 11.6. Trước đó ta cần các khối lập phương có số chiều tùy ý, vì ba chữ cái đôi một giao hoán với nhau thì lấp đầy một khối lập phương.

::: check chk:spcc-opening
1. Từ $b\,d\,b^{-1}d^{-1}$ có bằng $1$ trong $A$ không?
2. Tìm hai chữ cái sinh ra một nhóm con $\mathbb{Z}^2$, và hai chữ cái sinh ra một nhóm tự do hạng $2$. Với cặp thứ nhất, chứng tỏ rằng không có thêm hệ thức nào: tìm một đồng cấu $A \to \mathbb{Z}^2$.
:::
