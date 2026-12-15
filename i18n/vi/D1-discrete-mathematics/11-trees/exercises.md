---
title: Bài tập
source: content/D1-discrete-mathematics/11-trees/exercises.md
source_hash: "3007d776"
translator: agent
reviewed_by: ""
---

::: exercise exr:tree-check-examples {level=1}
Trong các đồ thị sau, đồ thị nào là cây, đồ thị nào là rừng, và đồ thị nào không phải cả hai? Với mỗi rừng, hãy cho biết số thành phần liên thông.

1. Các đỉnh $1, \dots, 7$ và các cạnh $12$, $13$, $24$, $25$, $36$, $37$.
2. Các đỉnh $1, \dots, 6$ và các cạnh $12$, $23$, $13$, $45$, $46$.
3. Các đỉnh $1, \dots, 8$ và các cạnh $12$, $23$, $34$, $56$, $67$, $78$, $18$.
4. Các đỉnh $1, \dots, 9$ và các cạnh $12$, $34$, $35$, $67$, $68$, $69$.
:::

::: exercise exr:tree-forest-count {level=1}
1. Một rừng có 40 đỉnh và 33 cạnh. Rừng đó có bao nhiêu thành phần liên thông?
2. Một rừng có $n$ đỉnh và $c$ thành phần liên thông, và không có đỉnh nào bậc 0. Chứng minh rằng nó có ít nhất $2c$ lá.
3. Một đồ thị có 12 đỉnh, 11 cạnh và một chu trình. Chứng minh rằng nó không liên thông.
:::

::: exercise exr:tree-mst-change {level=1}
Trong đồ thị có trọng số của @fig:cut-property, trọng số của cạnh $ac$ đổi từ 7 thành 12.

1. Chạy thuật toán Kruskal, và cho biết cây khung nhỏ nhất mới cùng trọng số của nó.
2. Với những trọng số nào của $ac$ thì $ac$ nằm trong cây khung nhỏ nhất, nếu các trọng số khác giữ nguyên như trong hình?
:::

::: exercise exr:tree-pruefer-hand {level=1}
1. Tìm mã Prüfer của cây trên $\{1, \dots, 6\}$ có các cạnh $12$, $13$, $14$, $45$, $46$.
2. Tìm cây trên $\{1, \dots, 6\}$ có mã Prüfer $(1, 1, 2, 2)$.
3. Kiểm tra @prop:tree-code-degree trên cả hai cây.
:::

::: exercise exr:tree-degree-k {level=2}
Cho $T$ là một cây có một đỉnh bậc $k \ge 1$.

1. Chứng minh rằng $T$ có ít nhất $k$ lá. (Gợi ý: từ đỉnh đó, bắt đầu một đường đi theo mỗi cạnh.)
2. Chứng minh rằng cận này là tốt nhất có thể với mỗi $k$.
3. Cho $\Delta$ là bậc lớn nhất của $T$ và $n_3$ là số đỉnh có bậc ít nhất 3. Chứng minh rằng $T$ có ít nhất $\Delta + n_3 - 1$ lá khi $\Delta \ge 3$.
:::

::: exercise exr:tree-cycles-count {level=2}
Cho $G$ là một đồ thị có $n$ đỉnh, $m$ cạnh và $c$ thành phần liên thông.

1. Chứng minh rằng $G$ có ít nhất $m - n + c$ chu trình khác nhau. (Gợi ý: lấy một rừng khung, và thêm từng cạnh nằm ngoài nó.)
2. Chứng minh rằng $K_4$ có nhiều hơn $m - n + c$ chu trình.
3. Chứng minh rằng đẳng thức xảy ra khi không có hai chu trình nào của $G$ có chung một cạnh.
:::

::: exercise exr:tree-centre {level=2}
Độ lệch tâm của một đỉnh $v$ của một đồ thị liên thông là khoảng cách $d(v, u)$ lớn nhất trên mọi đỉnh $u$. Tâm là tập các đỉnh có độ lệch tâm nhỏ nhất.

1. Cho $T$ là một cây có ít nhất 3 đỉnh, và cho $T'$ là $T$ bỏ đi mọi lá của nó. Chứng minh rằng $T$ và $T'$ có cùng tâm.
2. Suy ra rằng tâm của một cây là một đỉnh hoặc hai đỉnh kề nhau.
3. Hãy cho một đồ thị liên thông có tâm gồm ba đỉnh.
:::

::: exercise exr:tree-dyck {level=2}
Với một cây nhị phân $T$, cho $w(T)$ là từ của @sec:rooted-trees: cây rỗng cho từ rỗng, và một cây có cây con trái $L$ và cây con phải $R$ cho $U \, w(L) \, D \, w(R)$.

1. Vẽ năm cây nhị phân có 3 đỉnh và viết các từ của chúng.
2. Chứng minh bằng quy nạp mạnh rằng $w(T)$ có $n$ chữ $U$ và $n$ chữ $D$ khi $T$ có $n$ đỉnh, và không tiền tố nào của $w(T)$ có nhiều chữ $D$ hơn chữ $U$.
3. Chứng minh rằng $w$ là một song ánh từ các cây nhị phân có $n$ đỉnh tới các từ có các tính chất này. (Gợi ý: một từ khác rỗng loại này bắt đầu bằng $U$; hãy xét chỗ đầu tiên mà tiền tố của nó có số chữ $D$ bằng số chữ $U$.)
:::

::: exercise exr:tree-degree-sequence {level=2}
Cho $n \ge 2$ và cho $d_1, \dots, d_n \ge 1$ là các số có tổng bằng $2n - 2$.

1. Dùng @prop:tree-code-degree để chứng minh rằng có đúng
$$ \frac{(n-2)!}{(d_1 - 1)! \, (d_2 - 1)! \cdots (d_n - 1)!} $$
cây trên $\{1, \dots, n\}$ có $\deg i = d_i$ với mỗi $i$.
2. Có bao nhiêu cây trên $\{1, \dots, 6\}$ có các đỉnh 1 và 2 bậc 3, và mọi đỉnh khác bậc 1?
3. Có bao nhiêu cây trên $\{1, \dots, n\}$ có $\deg 1 = k$?
:::

::: exercise exr:tree-k2n {level=2}
Đồ thị $K_{2,n}$ có hai đỉnh $a$, $b$ ở một phía và $n$ đỉnh ở phía kia.

1. Chứng minh rằng trong mỗi cây khung của $K_{2,n}$, đúng một trong $n$ đỉnh có bậc 2.
2. Suy ra rằng $\tau(K_{2,n}) = n \, 2^{n-1}$.
:::

::: exercise exr:tree-union-height {level=2}
Dùng union-find với hợp theo cỡ và không nén đường đi trên các phần tử $0, \dots, 2^k - 1$.

1. Hãy cho một danh sách $2^k - 1$ phép hợp mà sau đó có một phần tử cách gốc của nó $k$ bước.
2. Dùng @prop:tree-union-size để chứng minh rằng không danh sách phép hợp nào cho kết quả tệ hơn.
3. Bây giờ dùng thêm nén đường đi. Sau các phép hợp của bạn, chạy `Find` một lần trên mỗi phần tử, theo thứ tự bất kỳ. Chứng minh rằng sau đó mỗi phần tử cách gốc của nó nhiều nhất một bước.
:::

::: exercise exr:tree-kruskal-prim-compute {level=2 compute=true}
Dùng `Kruskal` và `Prim` từ `examples/D1/mst`.

1. Gán cho các cạnh của $K_n$ các trọng số ngẫu nhiên, phân bố đều giữa 0 và 1. Tính cây khung nhỏ nhất bằng cả hai hàm, với $n = 50, 100, 200, 400$ và 20 đồ thị cho mỗi $n$, và so sánh các tổng.
2. Tính tổng trung bình với mỗi $n$. Nó có vẻ tiến tới giá trị nào?
3. Hai hàm có luôn cho cùng một tập cạnh không? Khi nào chúng có thể khác nhau?
:::

::: exercise exr:tree-cycle-property {level=3}
Cho $G$ là một đồ thị có trọng số liên thông, trong đó mọi trọng số đều khác nhau.

1. Chứng minh tính chất chu trình: cạnh nặng nhất của một chu trình của $G$ không nằm trong cây khung nhỏ nhất nào.
2. Thuật toán xóa ngược đi qua các cạnh từ nặng nhất tới nhẹ nhất, và xóa một cạnh khi đồ thị vẫn liên thông khi không có cạnh đó. Chứng minh rằng thuật toán kết thúc với cây khung nhỏ nhất.
3. Chứng minh rằng cây khung nhỏ nhất là duy nhất, bằng tính chất lát cắt hoặc tính chất chu trình.
:::

::: exercise exr:tree-bottleneck {level=3}
Cho $T$ là một cây khung nhỏ nhất của một đồ thị có trọng số liên thông $G$. Với một đường đi $P$, cho $\max P$ là trọng số lớn nhất của một cạnh của $P$.

1. Chứng minh rằng với mỗi hai đỉnh $u$ và $v$, đường đi $P$ từ $u$ tới $v$ trong $T$ có giá trị $\max P$ nhỏ nhất trong mọi đường đi từ $u$ tới $v$ trong $G$.
2. Một cây khung có nút cổ chai nhỏ nhất là một cây khung có cạnh nặng nhất nhẹ nhất có thể. Chứng minh rằng mỗi cây khung nhỏ nhất là một cây như vậy, và cho một ví dụ về một cây khung có nút cổ chai nhỏ nhất mà không phải là cây khung nhỏ nhất.
:::

::: exercise exr:tree-rooted-labelled {level=3}
Một cây có gốc có nhãn là một cây trên $\{1, \dots, n\}$ với một đỉnh được chọn làm gốc.

1. Chứng minh rằng có $n^{n-1}$ cây có gốc có nhãn.
2. Một rừng có gốc là một rừng trong đó mỗi thành phần liên thông có một gốc được chọn. Dựng một cây trên $\{0, 1, \dots, n\}$ từ một rừng có gốc trên $\{1, \dots, n\}$ bằng cách nối 0 với mỗi gốc. Chứng minh rằng đây là một song ánh, và có $(n+1)^{n-1}$ rừng có gốc trên $\{1, \dots, n\}$.
3. Có bao nhiêu rừng có gốc trên $\{1, \dots, n\}$ có đúng $k$ thành phần liên thông? (Gợi ý: dùng phần 3 của @exr:tree-degree-sequence.)
:::

::: exercise exr:tree-pruefer-compute {level=3 compute=true}
Dùng `Encode` và `Decode` từ `examples/D1/pruefer`. Một từ ngẫu nhiên có độ dài $n - 2$ cho một cây ngẫu nhiên, với mỗi cây trong $n^{n-2}$ cây có cùng xác suất.

1. Kiểm tra với 2000 từ ngẫu nhiên với $n = 1000$ rằng `Encode` của `Decode` trả lại đúng từ ban đầu.
2. Tìm số lá trung bình của một cây ngẫu nhiên có $n = 10, 100, 1000$ đỉnh.
3. Dùng @prop:tree-code-degree để chứng minh rằng kỳ vọng của số lá là $n (1 - 1/n)^{n-2}$, và so sánh nó với $n / e$.
:::

::: exercise exr:tree-kirchhoff-cayley {level=4}
Bài tập này dùng định thức và giá trị riêng từ A1, và bạn có thể bỏ qua nó. Ma trận Laplace của một đồ thị có các đỉnh $1, \dots, n$ có $\deg v$ ở vị trí $(v, v)$, $-1$ ở vị trí $(u, v)$ khi $u$ và $v$ kề nhau, và 0 ở các vị trí khác. Kirchhoff [@kirchhoff1847] đã chứng minh rằng $\tau(G)$ là định thức của ma trận còn lại khi xóa một hàng và cột cùng chỉ số khỏi ma trận Laplace.

1. Chứng minh rằng với $K_n$, ma trận này là $n I - J$, cấp $n - 1$, trong đó mọi phần tử của $J$ đều bằng 1.
2. Tìm các giá trị riêng của $J$ và của $n I - J$, và suy ra công thức Cayley $\tau(K_n) = n^{n-2}$ [@cayley1889].
3. Dùng cùng phương pháp đó cho đồ thị $K_n$ bỏ đi một cạnh, và chứng minh rằng nó có $(n - 2) \, n^{n-3}$ cây khung. Kiểm tra điều này với $n = 4$.
:::
