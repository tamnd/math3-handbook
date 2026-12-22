---
title: Chứng minh rằng không có chu trình
source: content/D3-graph-theory/04-hamiltonicity/05-ham-obstructions.md
source_hash: "afb2dad3"
translator: agent
reviewed_by: ""
---

Các định lý cho tới giờ cho các điều kiện đủ. Để chỉ ra rằng một đồ thị không có chu trình Hamilton, ta cần một lập luận loại bỏ mọi chu trình. Mục này đưa ra ba lập luận như vậy: một phép đếm hai phía của một đồ thị hai phía, một phân tích trường hợp, và một công thức cho đồ thị phẳng đã vẽ.

## Đồ thị hai phía

Một chu trình trong một đồ thị hai phía luân phiên giữa hai phía, nên nó có cùng số đỉnh ở mỗi phía. Một đường đi có các số đỉnh chênh nhau nhiều nhất là một.

::: proposition prop:ham-bipartite-count
Cho $G$ là đồ thị hai phía với các phía có kích thước $a$ và $b$. Nếu $G$ là đồ thị Hamilton, thì $a = b$. Nếu $G$ có đường đi Hamilton, thì $\lvert a - b \rvert \le 1$.
:::

::: lean prop:ham-bipartite-count
:::

Mệnh đề này là một trường hợp đặc biệt của @thm:ham-tough-necessary. Nếu $a < b$, bỏ phía có $a$ đỉnh để lại $b$ đỉnh cô lập, nên $t(G) \le a/b < 1$. Đồ thị Herschel của @fig:ham-opening là ví dụ tiêu chuẩn. Nó có 11 đỉnh, 18 cạnh và các phía có 5 và 6 đỉnh, nên nó không có chu trình Hamilton. Nó phẳng và 3-liên thông, nên nó là đồ thị của một khối đa diện. Nó có một đường đi Hamilton, phù hợp với mệnh đề.

## Đồ thị Petersen

Đồ thị Petersen không hai phía, và nó $4/3$-bền. Các phép thử cho tới giờ không áp dụng được, và ta dùng một phân tích trường hợp. Đánh số các đỉnh của nó như trong @fig:ham-petersen: chu trình ngoài là $u_0 u_1 u_2 u_3 u_4$, các đỉnh trong có $v_i$ kề với $v_{i+2}$, và các nan hoa là các cạnh $u_i v_i$. Mọi chỉ số đều lấy modulo 5.

::: theorem thm:ham-petersen {lean="none: D1 has the Petersen graph, but a check with decide is too slow and a proof by hand is long"}
Đồ thị Petersen không là đồ thị Hamilton.
:::

::: proof
Giả sử $C$ là một chu trình Hamilton. Năm nan hoa là tất cả các cạnh giữa các đỉnh ngoài và các đỉnh trong. Một chu trình đi qua lại giữa hai tập một số chẵn lần, và nó phải đi qua lại, nên $C$ chứa hai hoặc bốn nan hoa.

Giả sử $C$ chứa hai nan hoa. Khi đó các đỉnh ngoài tạo thành một đường đi của $C$, và đường đi này là chu trình ngoài bỏ đi một cạnh $u_j u_{j+1}$. Các đầu mút của nó là $u_j$ và $u_{j+1}$, nên $C$ chứa các nan hoa $u_j v_j$ và $u_{j+1} v_{j+1}$. Khi đó các đỉnh trong tạo thành một đường đi từ $v_j$ tới $v_{j+1}$ qua cả năm đỉnh. Đồ thị trong là chu trình 5 đỉnh $v_0 v_2 v_4 v_1 v_3$, và một đường đi qua mọi đỉnh của nó có hai đầu mút kề nhau. Nhưng $v_j$ và $v_{j+1}$ không kề nhau. Đây là một mâu thuẫn.

Giả sử $C$ chứa bốn nan hoa. Đồ thị có một phép quay đưa $u_i$ tới $u_{i+1}$ và $v_i$ tới $v_{i+1}$, nên ta có thể lấy $u_0 v_0$ là nan hoa không nằm trên $C$. Mỗi đỉnh có bậc 3 và bậc 2 trên $C$. Vậy $C$ chứa các cạnh $u_0 u_1$, $u_0 u_4$, $v_0 v_2$ và $v_0 v_3$. Đỉnh $u_1$ có nan hoa $u_1 v_1$ và cạnh $u_0 u_1$, nên $u_1 u_2$ không nằm trên $C$. Tương tự, $v_3$ có nan hoa của nó và $v_0 v_3$, nên $v_1 v_3$ không nằm trên $C$. Khi đó $v_1$ phải dùng cạnh còn lại của nó là $v_1 v_4$. Bây giờ $C$ chứa các cạnh $u_0 u_1$, $u_1 v_1$, $v_1 v_4$, $v_4 u_4$ và $u_4 u_0$, một chu trình độ dài 5. Một chu trình Hamilton không thể chứa một chu trình ngắn hơn. Đây là một mâu thuẫn.
:::

::: figure fig:ham-petersen {fig=d3-ham-petersen width=0.5}
Trường hợp bốn nan hoa, với $u_0 v_0$ không nằm trên chu trình. Các cạnh nét liền là bắt buộc, và các cạnh có màu khép lại chu trình 5 đỉnh $u_0 u_1 v_1 v_4 u_4$. Các cạnh nét đứt không nằm trên chu trình.
:::

Đồ thị Petersen gần là đồ thị Hamilton. Bỏ đi một đỉnh bất kỳ để lại một đồ thị Hamilton, và nó có đường đi Hamilton (@exr:ham-petersen-minus và @exr:ham-petersen-path).

## Công thức Grinberg

Cho $G$ là một đồ thị phẳng đã vẽ có một chu trình Hamilton $C$. Chu trình là một đường cong đóng, và nó chia các mặt của $G$ thành các mặt bên trong $C$ và các mặt bên ngoài $C$. Gọi $f'_k$ và $f''_k$ là số mặt có độ dài $k$ ở bên trong và bên ngoài.

::: theorem thm:ham-grinberg (Grinberg) {lean="none: needs the faces of plane graphs, which Mathlib does not have"}
Nếu $C$ là một chu trình Hamilton của một đồ thị phẳng đã vẽ $G$, thì
$$ \sum_{k \ge 3} (k - 2) (f'_k - f''_k) = 0 . $$
:::

::: proof
Gọi $n$ là số đỉnh. Các cạnh của $G$ bên trong $C$ là các dây cung của $C$; gọi $d'$ là số của chúng. Các dây cung không cắt nhau, và mỗi dây cung chia một miền thành hai, nên bên trong $C$ có $d' + 1$ mặt. Mỗi cạnh của $C$ nằm trên một mặt bên trong, và mỗi dây cung nằm trên hai mặt. Vậy các mặt bên trong có độ dài cộng lại bằng $n + 2d'$. Điều này cho
$$ \sum_k (k - 2) f'_k = (n + 2d') - 2(d' + 1) = n - 2 . $$
Phép đếm tương tự áp dụng cho bên ngoài $C$, kể cả mặt ngoài, nên $\sum_k (k - 2) f''_k = n - 2$. Hiệu bằng 0.
:::

Ta gọi đẳng thức này là **công thức Grinberg** [@grinberg1968]. @fig:ham-grinberg kiểm tra nó trên lăng trụ ngũ giác. Công thức hữu ích như một phép thử: nếu không cách chia các mặt thành hai phía nào thỏa nó, thì $G$ không có chu trình Hamilton. Số học modulo một số nhỏ thường loại bỏ được mọi cách chia (@exr:ham-grinberg-mod3).

::: figure fig:ham-grinberg {fig=d3-ham-grinberg width=0.5}
Công thức Grinberg trên lăng trụ ngũ giác, với $n = 10$. Bên trong chu trình có màu có bốn mặt độ dài 4, và $4 \cdot 2 = 8$. Bên ngoài có một mặt độ dài 4 và hai mặt độ dài 5, và $2 + 3 + 3 = 8$.
:::

Công thức có một lịch sử gắn với một giả thuyết của Tait. Tait giả thuyết rằng mọi đồ thị phẳng 3-chính quy, 3-liên thông đều là đồ thị Hamilton; từ đó định lý bốn màu sẽ suy ra. Tutte tìm được một phản ví dụ với 46 đỉnh [@tutte1946]. Lập luận của ông là một phân tích trường hợp trên một phần của đồ thị mà không chu trình Hamilton nào có thể đi qua theo cách cần thiết. Công thức Grinberg cho các chứng minh ngắn cho các phản ví dụ khác loại này.

::: check chk:ham-obstructions
1. Chứng minh rằng lưới $3 \times 3$, đồ thị với các đỉnh $(i, j)$ với $1 \le i, j \le 3$ và các cạnh giữa các điểm cách nhau 1, không là đồ thị Hamilton.
2. Trong chứng minh của @thm:ham-petersen, vì sao $C$ không thể chứa đúng một nan hoa, hoặc cả năm?
3. Khối lập phương $Q_3$ là một đồ thị phẳng đã vẽ với sáu mặt độ dài 4. Có bao nhiêu mặt nằm bên trong một chu trình Hamilton?
:::
