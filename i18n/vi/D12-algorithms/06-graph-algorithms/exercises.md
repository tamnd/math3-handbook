---
title: "Bài tập"
source: content/D12-algorithms/06-graph-algorithms/exercises.md
source_hash: "0b34e66a"
translator: agent
reviewed_by: ""
---

::: exercise exr:gra-classify-hand {level=1}
Chạy @alg:gra-dfs-times trên các đỉnh $1, \dots, 6$ với các cung $13, 14, 16, 21, 26, 32, 42, 45, 65$, với các danh sách theo thứ tự tăng dần. Cho khoảng của mỗi đỉnh, phân loại chín cung, và tìm các thành phần liên thông mạnh.
:::

::: exercise exr:gra-topo-hand {level=1}
Đồ thị có các đỉnh $a, \dots, g$ và các cung $ac, bc, bd, ce, de, df, eg, fg$. Tìm một thứ tự tô pô theo thời điểm kết thúc, với các danh sách và các đỉnh theo thứ tự bảng chữ cái, và một thứ tự khác bằng @alg:gra-kahn.
:::

::: exercise exr:gra-bellman-ford-hand {level=1}
Chạy @alg:gra-bellman-ford từ $s$ trên các cung $sa, sb, ba, ac, bc, cb$ có các trọng số $4, 2, -3, 2, 5, 1$, với các danh sách của $s, a, b, c$ theo thứ tự này. Cho các ước lượng sau mỗi lượt và cây các cha. Với những trọng số nào của $cb$ thì có một chu trình âm?
:::

::: exercise exr:gra-count-orders {level=2}
1. Đếm các thứ tự tô pô của đồ thị có các cung $ab, ac, bd, cd, de, df$.
2. Đếm các thứ tự tô pô của hai đường đi rời nhau có $k$ và $\ell$ đỉnh.
3. Chứng minh rằng đồ thị của @exr:gra-topo-hand có 14 thứ tự.
:::

::: exercise exr:gra-acyclic-induction {level=2}
Chứng minh mà không dùng tìm kiếm theo chiều sâu rằng một đồ thị có hướng không chu trình khi và chỉ khi nó có một thứ tự tô pô. Trước hết chứng minh rằng một đồ thị không chu trình có một đích, tức một đỉnh có bậc ra 0, và dùng quy nạp theo $n$.
:::

::: exercise exr:gra-one-source {level=2}
Chứng minh rằng một đỉnh nào đó của một đồ thị có hướng tới được mọi đỉnh khi và chỉ khi đồ thị thành phần của nó (@prop:gra-component-graph) có đúng một nguồn. Chứng minh rằng khi đó đỉnh có thời điểm kết thúc lớn nhất của một lần tìm kiếm theo chiều sâu là một đỉnh như vậy, và cho một phép kiểm tra trong $O(n + m)$ bước.
:::

::: exercise exr:gra-fw-negative {level=2}
Chạy @alg:gra-floyd-warshall trên chu trình $1, 2, 3, 1$ với các trọng số $1, 1, -3$, và cho bảng sau mỗi vòng. Tại sao các ô cuối cùng có thể nhỏ hơn trọng số của mọi đường đi? Chứng minh rằng một hành trình đóng có trọng số âm chứa một chu trình âm.
:::

::: exercise exr:gra-longest-path {level=2}
Một dự án có các công việc $A, B, C, D, E$ kéo dài $3, 2, 4, 1, 2$ ngày. $C$ cần $A$ và $B$, $D$ cần $B$, và $E$ cần $C$ và $D$. Các công việc không có quy tắc như vậy có thể chạy cùng lúc. Chuyển độ dài nhỏ nhất của dự án thành một đường đi dài nhất của một đồ thị không chu trình, giải nó bằng @alg:gra-dag-paths, và nêu tên các công việc mà sự chậm trễ của chúng làm chậm dự án.
:::

::: exercise exr:gra-shortest-cycle {level=2}
Giả sử các trọng số ít nhất là 0. Tìm trọng số nhỏ nhất của một chu trình đi qua một đỉnh $v$ cho trước trong $O((n + m) \log n)$ bước. Tìm trọng số nhỏ nhất của một chu trình bất kỳ, và một phương pháp nhanh hơn khi mọi trọng số bằng 1.
:::

::: exercise exr:gra-white-path {level=3}
1. Chứng minh rằng tại mọi thời điểm của @alg:gra-dfs-times, các đỉnh xám tạo thành một đường đi của rừng tìm kiếm từ một gốc tới đỉnh hiện tại.
2. Chứng minh rằng @thm:gra-white-path sai nếu thay “trắng” bằng “không đen”. (Thử các cung $wu, uw, wv$ và một lần tìm kiếm từ $w$.)
:::

::: exercise exr:gra-kosaraju-variants {level=3}
1. Chỉ ra bằng một ví dụ rằng lượt thứ hai của @alg:gra-kosaraju thất bại trên $G$ thay vì $G^R$.
2. Chỉ ra bằng một ví dụ rằng một lượt thứ hai trên $G$ theo thứ tự tăng dần của thời điểm kết thúc cũng thất bại.
3. Chứng minh rằng lượt thứ nhất có thể chạy trên $G^R$ và lượt thứ hai trên $G$.
:::

::: exercise exr:gra-tarjan-correct {level=3}
Chứng minh rằng @alg:gra-tarjan-scc tìm ra các thành phần liên thông mạnh. Chứng minh bất biến của @sec:gra-strong, và chứng minh rằng một đỉnh còn ở lại trên ngăn xếp sau khi lời gọi của nó kết thúc khi và chỉ khi nó tới được một đỉnh xám có số nhỏ hơn.
:::

::: exercise exr:gra-two-sat {level=3}
Cho một công thức 2-thỏa được có đồ thị kéo theo $H$.

1. Chứng minh rằng $H$ có một đường đi từ $a$ tới $b$ khi và chỉ khi nó có một đường đi từ $\lnot b$ tới $\lnot a$.
2. Chứng minh rằng công thức không có nghiệm nếu $x_i$ và $\lnot x_i$ nằm trong cùng một thành phần liên thông mạnh.
3. Trong trường hợp ngược lại, chứng minh rằng quy tắc của @sec:gra-strong cho một nghiệm.
:::

::: exercise exr:gra-johnson-potential {level=3}
Một hàm thế của một đồ thị có trọng số là một hàm $h$ với $w(u, v) + h(u) - h(v) \ge 0$ với mọi cung. Chứng minh bằng @prop:gra-difference-constraints rằng một hàm thế tồn tại khi và chỉ khi không có chu trình âm. Chứng minh rằng một cây đường đi ngắn nhất theo $w_h$ cũng là một cây đường đi ngắn nhất theo $w$, nên phép đổi trọng số của Johnson giữ nguyên các đường đi ngắn nhất.
:::

::: exercise exr:gra-tarjan-paper {level=4 source=tarjan1972}
Tarjan [@tarjan1972] cũng tìm các thành phần song liên thông của một đồ thị vô hướng bằng tìm kiếm theo chiều sâu, với một số LOWPT. Đọc phương pháp đó, và chạy nó trên hai tam giác có chung một đỉnh. So sánh LOWPT với LOWLINK, tên ông đặt cho $\mathrm{low}$ của @alg:gra-tarjan-scc.
:::

::: exercise exr:gra-sharir-paper {level=4 source=sharir1981}
Sharir [@sharir1981] đưa ra thuật toán hai lượt cho các chương trình. Đọc nó và so sánh với @alg:gra-kosaraju. Trong đồ thị luồng của một chương trình, các đỉnh là các khối mã và các cung là các bước nhảy. Chứng minh rằng mọi vòng lặp nằm bên trong một thành phần liên thông mạnh. Tìm các thành phần của một chương trình có hai vòng lặp lồng nhau.
:::

::: exercise exr:gra-bellman-routing {level=4 source=bellman1958}
Bellman [@bellman1958] viết các thời gian $f_i$ từ thành phố $i$ tới thành phố $N$ như nghiệm của $f_i = \min_{j \ne i} (t_{ij} + f_j)$, $f_N = 0$, với $t_{ij} \ge 0$. Đọc phương pháp xấp xỉ liên tiếp của ông. Chứng minh rằng xấp xỉ thứ $k$ là thời gian nhỏ nhất với nhiều nhất $k + 1$ cung, và nghiệm là duy nhất nếu mọi chu trình có thời gian dương.
:::

::: exercise exr:gra-floyd-warshall-paper {level=4 source=floyd1962}
Thủ tục của Floyd [@floyd1962] có vài dòng, và định lý của Warshall [@warshall1962] cho phiên bản Boole. Dịch thủ tục đó sang ký hiệu của @alg:gra-floyd-warshall. Sau đó đặt vòng lặp theo $k$ ở trong cùng và chứng minh rằng kết quả sai với các cung $12, 24, 43$ có trọng số 1.
:::

::: exercise exr:gra-aspvall-paper {level=4 source=aspvall1979}
Aspvall, Plass và Tarjan [@aspvall1979] quyết định bài toán 2-thỏa được trong thời gian tuyến tính. Giải $(x_1 \lor x_2) \land (\lnot x_1 \lor x_3) \land (\lnot x_2 \lor \lnot x_3) \land (x_1 \lor \lnot x_3)$ bằng phương pháp của họ. Sau đó đọc cách họ xử lý các công thức có lượng từ.
:::

::: exercise exr:gra-giant-compute {level=2 compute=true}
Dựng một đồ thị có hướng ngẫu nhiên trên $n = 10^4$ đỉnh, trong đó mỗi cung $(u, v)$, $u \ne v$, có mặt với xác suất $c/(n - 1)$, với $c = 0.5, 0.8, 1, 1.2, 1.5, 2, 3$. Tìm kích thước của thành phần liên thông mạnh lớn nhất bằng `TarjanSCC` hoặc `Kosaraju`. So sánh nó với $\theta^2 n$, trong đó $\theta > 0$ là nghiệm của $\theta = 1 - e^{-c\theta}$ với $c > 1$ [@karp1990].
:::
