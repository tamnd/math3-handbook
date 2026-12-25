---
title: "Vì sao việc tìm kiếm là khó"
source: content/C6-signal-processing/09-sparse-representations/06-sprs-hardness.md
source_hash: "65e6d81b"
translator: agent
reviewed_by: ""
---

Bài toán @eq:sprs-l0 có một cách giải trực tiếp. Thử mỗi tập $S$ gồm $1$ cột, rồi mỗi tập gồm $2$ cột, cứ thế tiếp tục, và dùng bình phương tối thiểu để kiểm tra xem $y$ có nằm trong bao tuyến tính của các cột của $A_S$ hay không. Với $N = 128$ và $k = 10$ có $\binom{128}{10} = 226\,846\,154\,180\,800$ tập. Với tốc độ một triệu tập mỗi giây, việc này mất hơn bảy năm.

Một phương pháp nhanh hơn cho mọi ma trận cũng sẽ giải được một câu đố về các tập hợp mà chưa ai biết cách giải nhanh.

Câu đố như sau. Cho một tập $M$ có $m = 3q$ phần tử và một danh sách các tập con $T_1, \dots, T_N$, mỗi tập có ba phần tử. Có $q$ tập nào trong số đó rời nhau từng đôi và có hợp là $M$ không? Một cách chọn như vậy là một *phép phủ đúng một lần* bằng các bộ ba.

Cho $B$ là ma trận $m \times N$ với $b_{ij} = 1$ nếu phần tử $i$ thuộc $T_j$, và $b_{ij} = 0$ trong trường hợp còn lại. Cho $\mathbf{1}$ là vectơ gồm $m$ số một.

::: proposition prop:sprs-exact-cover (Các phép phủ đúng một lần là các nghiệm thưa) {lean="none: the reduction from exact cover by triples to sparse solutions is a combinatorial construction of a matrix, and Mathlib has no exact cover problem to state it with"}
Mọi nghiệm của $Bx = \mathbf{1}$ có $\lVert x \rVert_0 \ge q$. Có một nghiệm với $\lVert x \rVert_0 = q$ khi và chỉ khi $M$ có một phép phủ đúng một lần bằng các bộ ba của danh sách.
:::

::: proof
Cho $Bx = \mathbf{1}$ và $S = \operatorname{supp} x$. Mỗi hàng $i$ có một phần tử $b_{ij} \ne 0$ với $j \in S$, vì nếu không thì $(Bx)_i = 0$. Vậy các bộ ba $T_j$ với $j \in S$ phủ $M$. Gộp lại chúng có nhiều nhất $3 |S|$ phần tử, do đó $3|S| \ge 3q$. Nếu $|S| = q$ thì $q$ bộ ba phủ $3q$ phần tử, nên không phần tử nào được phủ hai lần. Các bộ ba rời nhau và lập thành một phép phủ đúng một lần.

Đảo lại, cho $T_j$, $j \in S$, là một phép phủ đúng một lần. Đặt $x_j = 1$ với $j \in S$ và $x_j = 0$ với các chỉ số khác. Khi đó mỗi thành phần của $Bx$ có giá trị $1$, và $\lVert x \rVert_0 = |S| = q$.
:::

Các cột của $B$ có chuẩn $\sqrt3$. Chia $B$ cho $\sqrt3$ và nhân $x$ với $\sqrt3$ thì được các cột đơn vị và cùng các giá. Vậy một chương trình tìm được nghiệm thưa nhất cho mọi ma trận cũng quyết định được mọi câu đố loại này.

::: example ex:sprs-cover (Hai danh sách bộ ba)
Cho $M = \{1, \dots, 6\}$, nên $q = 2$.

Danh sách $\{1,2,3\}, \{1,2,4\}, \{3,5,6\}, \{4,5,6\}$ có phép phủ đúng một lần $\{1,2,3\}, \{4,5,6\}$, và cả $\{1,2,4\}, \{3,5,6\}$. Cả hai cho các nghiệm có $2$ thành phần khác không.

Danh sách $\{1,2,3\}, \{1,4,5\}, \{2,4,6\}, \{3,5,6\}$ không có phép phủ đúng một lần nào, vì hai bộ ba bất kỳ của nó có chung một phần tử. Ở đây các cột của $B$ độc lập tuyến tính, và mỗi phần tử nằm trong hai bộ ba. Vậy $x = (\frac12, \frac12, \frac12, \frac12)$ là nghiệm duy nhất, và nó có $4$ thành phần khác không.
:::

Mệnh đề nói về các ma trận có các phần tử $0$ và $1$ với ba số một trong mỗi cột. Nó không nói rằng bài toán là khó đối với các từ điển của @sec:sprs-dictionary. Nếu $\mu$ nhỏ và $y$ có một biểu diễn đủ thưa, hai phương pháp nhanh tìm được nó. Hai mục tiếp theo chứng minh điều này. Mục Liên kết ở cuối chương trở lại với độ khó.

::: check chk:sprs-hardness
1. Số các tập gồm $k$ cột tăng thế nào nếu ta tăng gấp đôi $N$ và giữ $k = 2$?
2. Với danh sách thứ nhất của @ex:sprs-cover, hãy tìm một nghiệm của $Bx = \mathbf{1}$ có $4$ thành phần khác không.
3. $\sum_j x_j$ bằng bao nhiêu với mọi nghiệm của $Bx = \mathbf{1}$?
:::
