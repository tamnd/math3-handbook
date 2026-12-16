---
title: Bài tập
source: content/D11-olympiad-combinatorics/09-olympiad-graphs/exercises.md
source_hash: "ad1d8251"
translator: agent
reviewed_by: ""
---

::: exercise exr:ogr-regular-count {level=1}
(a) Với những $n$ nào thì có một đồ thị có $n$ đỉnh trong đó mọi bậc đều bằng 3? (b) Bảy người, mỗi người bắt tay với một số người khác. Có thể nào mỗi người bắt tay với đúng 5 người khác không? Với đúng 4 người thì sao?
:::

::: exercise exr:ogr-insert-run {level=1}
Trong giải đấu của @fig:ogr-opening, người chơi $u$ thắng $v$ khi $v - u \bmod 6$ bằng 1 hoặc 2, hoặc khi nó bằng 3 và $u \le 2$. Chạy @alg:ogr-insertion với các người chơi theo thứ tự $0, 1, 4, 2, 5, 3$. Phép tìm kiếm ở bước 4 xem xét những ván nào, và kết quả là đường đi nào?
:::

::: exercise exr:ogr-transitive {level=1}
Cho một giải đấu bắc cầu. (a) Chứng minh rằng có một người chơi thắng mọi người chơi khác. (b) Chứng minh rằng các người chơi có thể được liệt kê sao cho mỗi người thắng mọi người đứng sau, và các điểm số là $0, 1, \dots, n - 1$. (c) Chứng minh chiều ngược lại: nếu các điểm số là $0, 1, \dots, n - 1$, thì giải đấu là bắc cầu.
:::

::: exercise exr:ogr-label-small {level=1}
Gán nhãn các cạnh của $K_4$ và của chu trình $C_5$ bằng các hành trình trong chứng minh của @prop:ogr-imo1991. Kiểm tra điều kiện tại mỗi đỉnh.
:::

::: exercise exr:ogr-goodman-values {level=1}
Tính cận @eq:ogr-goodman với $n = 10$, $11$ và $12$, và làm tròn lên thành số nguyên. Với $n = 12$, số này bằng bao nhiêu phần của tổng số tam giác?
:::

::: exercise exr:ogr-cards-three {level=1}
Trong một trò ảo thuật nhỏ hơn, khán giả chọn ba lá bài từ một bộ $N$ lá, và trợ lý cho xem hai lá theo thứ tự. (a) Tìm bậc của các tay bài và của các danh sách trong đồ thị của @prop:ogr-card-trick. (b) Chứng minh rằng một chiến lược tồn tại với $N = 8$, và khi đó mỗi danh sách hai lá được dùng bởi đúng một tay bài. (c) Chứng minh rằng không có chiến lược nào với $N = 9$.
:::

::: exercise exr:ogr-complement-connected {level=2}
Chứng minh rằng với mỗi đồ thị $G$, đồ thị $G$ hoặc [[complement-graph|đồ thị bù]] của nó là liên thông. (Nếu $G$ không liên thông, lấy $u$ và $v$ và xét xem chúng có nằm trong cùng một thành phần của $G$ hay không.)
:::

::: exercise exr:ogr-three-cycle {level=2}
Chứng minh rằng một giải đấu có một chu trình, $v_1 \to v_2 \to \dots \to v_k \to v_1$ với $k \ge 3$ người chơi khác nhau, cũng có một chu trình ba người chơi. Suy ra rằng một giải đấu không có chu trình ba người chơi là bắc cầu.
:::

::: exercise exr:ogr-king-source {level=2}
Trong một giải đấu, không có người chơi nào thắng mọi người chơi khác. (a) Cho $x$ là một vua, và gọi $W$ là tập các người chơi thắng $x$. Chứng minh rằng một vua của giải đấu trên các người chơi của $W$ là một vua của toàn bộ giải đấu. (b) Suy ra rằng có ít nhất ba vua.
:::

::: exercise exr:ogr-rademacher {level=2}
Cho $n$ chẵn, và cho một đồ thị có $n$ đỉnh có $n^2/4 + 1$ cạnh. (a) Chứng minh bằng @prop:ogr-many-triangles rằng nó có nhiều hơn $n/3$ tam giác. (b) Với $n = 4$, tìm một đồ thị có 5 cạnh và có đúng số tam giác mà cận hứa hẹn.
:::

::: exercise exr:ogr-landau-necessary {level=2}
Một giải đấu có $n$ người chơi có các điểm số $s_1 \le s_2 \le \dots \le s_n$. Chứng minh rằng $s_1 + \dots + s_k \ge \binom{k}{2}$ với mỗi $k$, với dấu bằng khi $k = n$. (Xét các ván giữa $k$ người chơi có điểm số nhỏ nhất.)
:::

::: exercise exr:ogr-gallai-odd {level=2}
Cho $G$ là một đồ thị. Thêm một đỉnh mới $w$ và nối nó với mọi đỉnh của $G$. Áp dụng @thm:ogr-gallai-even cho đồ thị mới, và suy ra rằng các đỉnh của $G$ chia được thành hai tập $A$ và $B$ sao cho mọi bậc bên trong $A$ đều lẻ và mọi bậc bên trong $B$ đều chẵn.
:::

::: exercise exr:ogr-even-half {level=2}
(a) Chứng minh rằng mọi đồ thị có $n$ đỉnh có một đồ thị con cảm sinh trên ít nhất $n/2$ đỉnh trong đó mọi bậc đều chẵn. (b) Tìm một đồ thị con cảm sinh như vậy trên 3 đỉnh của đường đi có 5 đỉnh. Những đồ thị con cảm sinh nào của tam giác có mọi bậc đều chẵn?
:::

::: exercise exr:ogr-timetable-run {level=2}
Giáo viên $t_1$ dạy các lớp $c_1, c_2, c_3$, mỗi lớp một tiết. Giáo viên $t_2$ dạy $c_1, c_2, c_4$, mỗi lớp một tiết. Giáo viên $t_3$ dạy $c_3$ một tiết và $c_4$ hai tiết. Vẽ đa đồ thị hai phía, tìm bậc lớn nhất của nó, và viết một thời khóa biểu với số tiết bằng số đó.
:::

::: exercise exr:ogr-cheney-run {level=2}
Dùng quy tắc của @ex:ogr-cheney. (a) Tay bài là 2♠, 9♦, K♠, 5♥, 10♣. Trợ lý cho xem bốn lá nào, và theo thứ tự nào? (b) Nhà ảo thuật thấy 6♦, 8♣, 3♥, Q♠ theo thứ tự này. Lá nào bị giấu?
:::

::: exercise exr:ogr-piles {level=2}
52 lá của một bộ bài được chia thành 13 chồng, mỗi chồng 4 lá. (a) Chứng minh rằng có thể chọn một lá từ mỗi chồng sao cho 13 lá được chọn có 13 hạng khác nhau. (b) Chứng minh rằng toàn bộ bộ bài chia được thành 4 lựa chọn như vậy.
:::

::: exercise exr:ogr-random {level=2 compute=true}
Mở rộng chương trình examples/D11/tournament để đếm các đường đi qua mọi người chơi. Với cả $2^{10}$ giải đấu trên 5 người chơi được đánh số, tìm các số đếm xuất hiện và số đếm lớn nhất, và kiểm tra rằng mọi số đếm đều lẻ. Có bao nhiêu giải đấu có đúng một đường đi như vậy?
:::

::: exercise exr:ogr-camion {level=3}
Một giải đấu có $n \ge 3$ người chơi, và mỗi người chơi tới được mỗi người chơi khác dọc theo một đường đi. Chứng minh rằng có một chu trình đi qua mọi người chơi. Đây là một định lý của P. Camion [@camion1959].
:::

::: exercise exr:ogr-k4-free {level=3}
Chứng minh rằng một đồ thị có $n$ đỉnh không chứa $K_4$ có nhiều nhất $n^2/3$ cạnh. (Bỏ ba đỉnh của một tam giác và quy nạp theo $n$, mỗi bước tăng ba.) Với $n$ chia hết cho 3, tìm một đồ thị đạt cận.
:::

::: exercise exr:ogr-cards-general {level=3}
Trong trò ảo thuật với tay bài $k \ge 2$ lá, trợ lý cho xem $k - 1$ lá theo thứ tự. Chứng minh rằng một chiến lược tồn tại khi và chỉ khi $N \le k! + k - 1$.
:::

::: exercise exr:ogr-goodman-sharp {level=3}
Cho $n = 2k$. Tô màu các cạnh của $K_n$ như sau: chia các đỉnh thành hai tập gồm $k$ đỉnh, tô các cạnh bên trong mỗi tập màu đỏ và các cạnh giữa hai tập màu xanh. Đếm các tam giác đơn sắc, và chứng minh rằng số đếm bằng cận @eq:ogr-goodman.
:::

::: exercise exr:ogr-friendship {level=4 source=erdos1966}
Trong một nhóm hữu hạn người, hai người bất kỳ có đúng một người bạn chung. Chứng minh rằng có một người là bạn của tất cả mọi người. Đây là định lý tình bạn của P. Erdős, A. Rényi và V. T. Sós.
:::

::: exercise exr:ogr-two-rooms {level=4 source=imo2007}
Trong một cuộc thi toán, một số thí sinh là bạn của nhau, và tình bạn là hai chiều. Một clique là một nhóm thí sinh trong đó hai người bất kỳ là bạn; một nhóm ít hơn hai thí sinh cũng là một clique. Kích thước lớn nhất của một clique là số chẵn. Chứng minh rằng có thể xếp các thí sinh vào hai phòng sao cho kích thước lớn nhất của một clique trong phòng này bằng kích thước lớn nhất của một clique trong phòng kia. Đây là Bài 3 của kỳ thi Olympic Toán học Quốc tế lần thứ 48, tổ chức tại Hà Nội năm 2007.
:::

## Cùng trao đổi

- Mỗi bài toán của chương này bắt đầu bằng việc chọn các đỉnh và các cạnh. Hãy cùng một người bạn thảo luận về các lựa chọn khác cho @ex:ogr-committees và @ex:ogr-knights, và vì sao chúng làm bài toán khó hơn.
- Hãy dạy trò ảo thuật năm lá bài cho một người bạn với một bộ bài thật. Biểu diễn nó bằng quy tắc của @ex:ogr-cheney, để bạn của bạn đoán phương pháp, rồi giải thích vì sao một bộ 124 lá là có thể nhưng bộ 125 lá thì không.
- Một dự án nhỏ: mở rộng chương trình `examples/D11/tournament` để liệt kê mọi vua của một giải đấu. Chạy nó trên nhiều giải đấu ngẫu nhiên, và tìm các giải đấu trong đó mọi người chơi đều là vua.
