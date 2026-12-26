---
title: "Gần 25 cạnh"
source: content/D7-extremal-combinatorics/01-turan-stability/01-tstb-opening.md
source_hash: "e6c1e66c"
translator: agent
reviewed_by: ""
---

Cho $G$ là một đồ thị trên 10 đỉnh không có tam giác. Theo @thm:tur-mantel, nó có nhiều nhất 25 cạnh, và với 25 cạnh thì nó là $K_{5,5}$. Giả sử có người đếm các cạnh và được 24, hoặc 21, hoặc 18. Khi đó $G$ có thể cách $K_{5,5}$ bao xa?

Trước hết ta cần các ví dụ. Nếu xóa $k$ cạnh của $K_{5,5}$, ta được một đồ thị hai phía có $25 - k$ cạnh. Đồ thị $K_{4,6}$ có 24 cạnh và cũng là đồ thị hai phía, nhưng nó không phải là đồ thị con của $K_{5,5}$. Đồ thị thứ hai trong @fig:tstb-opening có 20 cạnh và không phải là đồ thị hai phía.

## Đồ thị thổi phồng của chu trình 5 đỉnh

Cho $a \ge 1$. Lấy một chu trình 5 đỉnh và thay mỗi đỉnh bằng một tập độc lập gồm $a$ đỉnh. Nối mỗi đỉnh của một tập với mọi đỉnh của tập kế tiếp quanh chu trình. Đây là đồ thị thổi phồng của chu trình 5 đỉnh với các phần kích thước $a$. Theo @prop:tur-blowup, nó có $n = 5a$ đỉnh, không có tam giác, và mọi bậc của nó đều là $2a$. Vậy nó có $5a^2 = n^2/5$ cạnh.

::: example ex:tstb-pentagon (Phải xóa bao nhiêu cạnh?)
Cho $a = 2$, vậy $G$ có 10 đỉnh và 20 cạnh. Bốn cạnh giữa hai tập liên tiếp được vẽ đậm trong @fig:tstb-opening. Không có chúng thì đồ thị không có chu trình lẻ, nên xóa 4 cạnh là đủ. Xóa 3 cạnh có thể đủ không?

Cho $V_1, \dots, V_5$ là các tập này, và viết các đỉnh của $V_i$ là $(i, 0)$ và $(i, 1)$. Với $x, y \in \{0, 1\}$, cho $C_{x,y}$ là chu trình 5 đỉnh đi qua
$$ (1, x), \quad (2, y), \quad (3, x), \quad (4, y), \quad (5, x + y) , $$
trong đó $x + y$ được lấy theo modulo 2. Một cạnh giữa hai tập liên tiếp xác định tọa độ thứ hai của hai đầu mút của nó. Mỗi cặp tọa độ như vậy, dưới dạng $(x, y)$, $(y, x)$, $(y, x + y)$ hoặc $(x + y, x)$, xác định $x$ và $y$. Vậy bốn chu trình $C_{x,y}$ không có cạnh chung, và $4 \cdot 5 = 20$ cho thấy chúng dùng mọi cạnh của $G$. Một đồ thị hai phía không có chu trình 5 đỉnh, nên ta phải xóa ít nhất một cạnh của mỗi $C_{x,y}$. Vậy phải xóa ít nhất 4 cạnh.
:::

Cùng lập luận đó với $x, y$ theo modulo $a$ cho thấy với đồ thị thổi phồng có các phần kích thước $a$, số cạnh phải xóa là đúng $a^2 = n^2/25$.

## Một đồ thị có 21 cạnh

Lấy $K_{4,5}$ với một cạnh $xy$. Xóa cạnh này, thêm một đỉnh mới $w$, và nối $w$ với $x$ và với $y$. Đồ thị mới có 10 đỉnh và $20 - 1 + 2 = 21$ cạnh. Nó không có tam giác, vì hai láng giềng của $w$ không kề nhau. Nó không phải là đồ thị hai phía: cùng với một cạnh $x'y'$ của $K_{4,5}$ có $x' \neq x$ và $y' \neq y$, ta được chu trình 5 đỉnh $w\,x\,y'\,x'\,y$. Xóa một cạnh làm nó trở thành đồ thị hai phía, chẳng hạn cạnh $wx$.

@prop:tstb-nonbipartite sẽ cho thấy 21 là số cạnh lớn nhất ở đây. Một đồ thị trên 10 đỉnh không có tam giác và có từ 22 cạnh trở lên là đồ thị hai phía.

::: example ex:tstb-24 (24, 21 và 18 cạnh)
Với 24 cạnh, $G$ là đồ thị hai phía. Nếu các phía của nó có $k$ và $10 - k$ đỉnh thì $k(10 - k) \ge 24$ cho $4 \le k \le 6$. Vậy $G$ là $K_{5,5}$ bỏ đi một cạnh, hoặc nó là $K_{4,6}$.

Với 21 cạnh, $G$ có thể là đồ thị hai phía, hoặc có thể phải xóa vài cạnh. @thm:tstb-furedi sẽ cho cận $25 - 21 = 4$ của số cạnh phải xóa. Cận của @thm:tstb-efps là $21 - \frac{4 \cdot 21^2}{100} = 3.36$, nên xóa 3 cạnh luôn đủ. Một phép tìm kiếm bằng máy tính trên mọi đồ thị có 21 cạnh cho thấy xóa 1 cạnh là đủ.

Với 18 cạnh, cận thứ nhất là 7 và cận thứ hai là $18 - 12.96 = 5.04$. Phép tìm kiếm tìm được một đồ thị phải xóa 3 cạnh, và không tìm thấy đồ thị nào phải xóa nhiều hơn.
:::

## Bản đồ của mọi trường hợp

@fig:tstb-landscape có một điểm cho mỗi số cạnh. Hình này cho thấy số cạnh lớn nhất có thể phải xóa ở một đồ thị có 10 đỉnh, $m$ cạnh và không có tam giác, cùng với hai cận của chương này. Cận thứ nhất là một đường thẳng giảm về 0 tại số cạnh Turán. Nó nói rằng chỉ phải xóa ít cạnh *khi ở gần giá trị lớn nhất*. Cận thứ hai cũng có ích khi ở xa giá trị lớn nhất.

::: figure fig:tstb-landscape {fig=d7-tstb-landscape width=0.95}
Các đồ thị có 10 đỉnh, $m$ cạnh và không có tam giác. Các chấm cho thấy số cạnh lớn nhất $D$ mà một đồ thị như vậy phải xóa để trở thành đồ thị hai phía. Các số này được tìm bằng một phép tìm kiếm trên tất cả 12172 đồ thị không có tam giác, sai khác một đẳng cấu. Đường thẳng là cận $25 - m$ của @thm:tstb-furedi, và đường cong là cận $\min(m/2,\, m - m^2/25)$ của @thm:tstb-efps. Ba đồ thị được đánh dấu. Điểm (A) là đồ thị thổi phồng của chu trình 5 đỉnh với $m = 20$ và $D = 4$. Điểm (B) là đồ thị với $m = 21$ và $D = 1$ đã dựng ở trên. Điểm (C) là $K_{5,5}$ với $m = 25$ và $D = 0$.
:::

Cần làm rõ thêm một điều trước khi bắt đầu các chứng minh. Định lý Mantel hoàn toàn không kiểm soát các đồ thị có ít cạnh. Một đồ thị không có tam giác và có $m$ nhỏ hơn nhiều so với $n^2$ có thể có sắc số lớn (@cor:vcol-triangle-free). Vậy một định lý cho biết một đồ thị như vậy là hai phía, hoặc gần như hai phía, cần một đồ thị dày. Hoặc số cạnh hoặc bậc nhỏ nhất phải lớn.

::: check chk:tstb-opening
1. Những đồ thị nào trên 6 đỉnh không có tam giác có 9 cạnh, và những đồ thị nào có 8 cạnh?
2. Phải xóa bao nhiêu cạnh để đồ thị thổi phồng của chu trình 5 đỉnh với các phần kích thước 3 trở thành đồ thị hai phía? Đồ thị này có bao nhiêu cạnh, và $\lfloor n^2/4 \rfloor$ bằng bao nhiêu?
3. Dựng một đồ thị trên 7 đỉnh có 10 cạnh, không có tam giác và không phải là đồ thị hai phía.
:::
