---
title: "Các câu hỏi của cuốn sách này"
source: content/D6-algebraic-combinatorics/01-partitions-tableaux/08-ptab-map.md
source_hash: "c50cc9d3"
translator: agent
reviewed_by: ""
---

Chương này đã đếm các bảng Young và hầu như chỉ dùng biểu đồ và đường đi. Mười một chương còn lại đưa các bảng Young vào việc. Các chương đó trả lời năm câu hỏi, và ta có thể đặt mỗi câu hỏi ngay bây giờ, trước khi có bất kỳ công cụ nào. Mục này không chứng minh điều gì.

**Tích các đa thức.** Gán biến $x_i$ cho mỗi số $i$ trong một bảng Young, rồi nhân các biến này lại. Tổng các đơn thức này theo mọi bảng Young nửa chuẩn có hình dạng $\lambda$ là hàm Schur của $\lambda$. Theo @thm:ptab-bender-knuth, tổng này không đổi nếu các biến đổi chỗ cho nhau. Với hình dạng $(2, 1)$ và các biến $x_1, x_2$, hai bảng Young với các hàng $1\,1$, $2$ và $1\,2$, $2$ cho $x_1^2 x_2 + x_1 x_2^2$. Chương 2 và Chương 3 dựng vành các hàm đối xứng và một tích trong trên vành đó. Chương 4 tìm các hàm Schur trong vành này, dưới dạng tổng theo bảng Young và dưới dạng định thức. Chương 5 cắt chúng thành các phần nhỏ hơn nhờ các điểm giảm.

**Từ.** Viết các số từ 1 đến 9 theo một thứ tự nào đó. Dãy con tăng dài nhất dài bao nhiêu, và độ dài này phân bố thế nào trên mọi thứ tự? Theo @cor:ptab-sum-squares, số thứ tự của $1, \dots, n$ bằng số cặp bảng Young chuẩn có cùng một hình dạng với $n$ ô. Chương 6 dựng song ánh của Robinson, Schensted và Knuth. Song ánh này đọc độ dài của dãy con từ hàng đầu tiên của hình dạng. Chương 7 nhân các bảng Young bằng cách trượt các ô của chúng, như trong một trò chơi xếp hình có một chỗ trống.

**Đặc trưng.** A8 đã chỉ ra rằng $f^\lambda$ là bậc của một đặc trưng bất khả quy của $S_n$. Các giá trị khác của đặc trưng đó là gì? Chương 8 biến các đặc trưng của mọi nhóm đối xứng thành các hàm đối xứng, và các đặc trưng bất khả quy trở thành các hàm Schur. Chương 9 tính một giá trị bằng cách bỏ các dải biên ra khỏi biểu đồ. Chương 10 chuyển sang các nhóm $\mathrm{GL}_m(\mathbb{C})$. Ở đó, nếu $\lambda$ có nhiều nhất $m$ phần, hàm Schur của $\lambda$ theo $m$ biến là đặc trưng của một biểu diễn bất khả quy.

**Nhóm có cấp là lũy thừa của số nguyên tố.** Cho $p$ là một số nguyên tố. Nhóm $\mathbb{Z}/p^2 \times \mathbb{Z}/p$ có $p + 1$ nhóm con cấp $p$. Tổng quát, một $p$-nhóm abel hữu hạn có bao nhiêu nhóm con thuộc một kiểu cho trước? Kiểu là một phân hoạch, và số nhóm con là một đa thức theo $p$. Chương 11 tìm các đa thức này bằng một họ hàm đối xứng có một tham số $t$.

**Một quy tắc cho tất cả.** Nhân hai hàm Schur và viết tích thành một tổng các hàm Schur. Các hệ số của tổng này cũng đếm các thành phần khi ta cảm sinh các đặc trưng từ $S_k \times S_l$ lên $S_{k+l}$, và khi ta lấy tích tensor các biểu diễn của $\mathrm{GL}_m(\mathbb{C})$. Chúng là các hệ số của bậc cao nhất $n(\lambda) - n(\mu) - n(\nu)$ trong các đa thức đếm nhóm con, trong đó $n(\lambda) = \sum_i (i - 1) \lambda_i$. Chương 12 chứng minh rằng chúng là số các bảng Young lệch thuộc một loại nhất định. Đây là quy tắc Littlewood-Richardson.

Dãy lá phiếu của @sec:ptab-opening cũng trở lại ở đó. Các bảng Young lệch của quy tắc là các bảng Young lệch mà các số của chúng, đọc theo đúng thứ tự, lập thành một dãy lá phiếu.

::: check chk:ptab-map
1. Viết tổng các đơn thức cho hình dạng $(1, 1)$ và các biến $x_1, x_2, x_3$. Tổng này có đối xứng không?
2. Liệt kê các thứ tự của $1, 2, 3$ có dãy con tăng dài nhất với độ dài 2, và so sánh với $(f^{(2, 1)})^2$.
3. Với $p = 2$, liệt kê các nhóm con cấp 2 của $\mathbb{Z}/4 \times \mathbb{Z}/2$.
:::
