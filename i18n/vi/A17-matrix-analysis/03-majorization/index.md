---
title: Tính trội và ma trận ngẫu nhiên kép
source: content/A17-matrix-analysis/03-majorization/index.md
source_hash: "61c43b40"
translator: agent
reviewed_by: ""
---

Bốn người chia nhau $12$ đơn vị tiền. Trong một cách chia, họ nhận $7$, $3$, $2$ và $0$ đơn vị, và trong một cách chia khác, họ nhận $4$, $4$, $2$ và $2$. Cách chia thứ hai đều hơn. Một cách nói chính xác điều này là sắp mỗi danh sách theo thứ tự giảm dần và cộng các phần tử lớn nhất. Phần tử lớn nhất của danh sách thứ hai nhỏ hơn, tổng của hai phần tử lớn nhất của nó nhỏ hơn, và cứ thế, trong khi các tổng toàn bộ bằng nhau. @fig:majz-opening vẽ các tổng riêng này.

::: figure fig:majz-opening {fig=a17-majz-opening width=0.95}
Các tổng riêng $S_k$ của $y = (7, 3, 2, 0)$ và của $x = (4, 4, 2, 2)$ với $k = 0, 1, 2, 3, 4$, được nối bằng các đoạn thẳng. Cả hai đường gấp khúc đều bắt đầu tại $(0, 0)$ và kết thúc tại $(4, 12)$, và đường gấp khúc của $x$ nằm dưới đường gấp khúc của $y$. Đường nét đứt là đường gấp khúc của danh sách đều $(3, 3, 3, 3)$, và nó nằm dưới cả hai.
:::

Quan hệ này giữa các danh sách là tính trội. Theo công trình của G. H. Hardy, J. E. Littlewood và G. Pólya, nó có ba dạng khác. Danh sách đều hơn nhận được từ danh sách kia bằng các phép chuyển từ một người giàu hơn sang một người nghèo hơn. Nó là $Dy$ với một ma trận $D$ có các phần tử $\ge 0$ mà mọi hàng và mọi cột đều có tổng $1$. Và $\sum_i \varphi(x_i) \le \sum_i \varphi(y_i)$ với mỗi hàm lồi $\varphi$. Trên đường đi, ta chứng minh định lý của P. Hall về các đại diện và định lý của G. Birkhoff về các ma trận này. Cuối chương là các hàm giữ đúng thứ tự này, các dạng yếu của thứ tự, và bất đẳng thức Muirhead cho các tổng đối xứng.

## Mục tiêu

Học xong chương này, bạn có thể:

- quyết định xem một danh sách có bị trội bởi một danh sách khác hay không, và tìm các phép chuyển giữa chúng;
- viết một ma trận ngẫu nhiên kép thành một trung bình của các ma trận hoán vị;
- chứng minh sự tương đương của các tổng riêng, các phép chuyển, các trung bình và các hàm lồi;
- kiểm tra một hàm bằng tiêu chuẩn Schur và Ostrowski;
- làm việc với thứ tự yếu và thứ tự của các tích, mà các chương sau dùng cho các giá trị kỳ dị.

## Kiến thức cần có

Từ A1 bạn cần các [[permutation-matrix|ma trận hoán vị]] (@def:permutation-matrix) và tích của các ma trận. Từ N1 bạn cần các [[convex-function|hàm lồi]] (@def:convex-function), độ dốc của các dây cung (@lem:mvt-three-chords), phép kiểm tra bằng đạo hàm (@prop:convex-second-derivative), và bất đẳng thức Jensen cho các tổng hữu hạn (@prop:jensen-finite). Từ N1 bạn cũng cần định lý giá trị trung gian (@thm:intermediate-value) và dấu của đạo hàm (@prop:derivative-sign-monotone). Từ N3 bạn cần quy tắc dây chuyền cho các ánh xạ giữa các không gian định chuẩn (@thm:bder-chain-rule).

Chương này không dùng kết quả nào của Chương 1 và Chương 2. Mục 3.2, 3.3, 3.5 và 3.7 là phần lõi, và Chương 4 và Chương 5 dùng chúng nhiều nhất, cùng với định lý Birkhoff của Mục 3.4.
