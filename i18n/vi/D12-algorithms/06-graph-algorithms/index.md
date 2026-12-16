---
title: "Thuật toán đồ thị: thành phần liên thông mạnh, thứ tự tô pô và đường đi ngắn nhất"
source: content/D12-algorithms/06-graph-algorithms/index.md
source_hash: "c6bc8b29"
translator: agent
reviewed_by: ""
---

Mỗi chương của tập này dùng một số chương trước. @fig:gra-opening vẽ mười hai chương thành các đỉnh của một đồ thị có hướng, với một cung từ $i$ tới $j$ khi Chương $j$ dùng Chương $i$. Người đọc phải đọc các chương theo một thứ tự trong đó mỗi cung đi về phía trước. Thứ tự $1, 2, \dots, 12$ là một thứ tự như vậy, nhưng không phải là thứ tự duy nhất. Đồ thị có 24 cung và 7200 thứ tự tốt, và một chương trình tìm ra một trong số chúng trong thời gian tỉ lệ với kích thước của đồ thị. Dây cung dài nhất, $1, 2, 4, 6, 8, 11, 12$, có bảy chương, nên không kế hoạch nào có thể đọc Chương 12 trước sáu chương khác.

::: figure fig:gra-opening {fig=d12-gra-opening width=0.95}
Mười hai chương của tập này theo thứ tự $1, 2, 3, 4, 10, 5, 6, 7, 8, 9, 11, 12$, thứ tự mà thuật toán Kahn (@alg:gra-kahn) cho ra. Một cung từ $i$ tới $j$ có nghĩa là Chương $j$ dùng Chương $i$, và mọi cung đều đi từ trái sang phải. Các cung của dây dài nhất $1, 2, 4, 6, 8, 11, 12$ có màu nhấn.
:::

Chương này trình bày các đồ thị có hướng. Mỗi cung có một hướng, và một đường đi phải đi theo các hướng. Tìm kiếm theo chiều sâu cho mỗi đỉnh hai thời điểm, và các thời điểm này chứa phần lớn thông tin mà chương cần. Chúng quyết định đồ thị có chu trình không, chúng cho một thứ tự trong đó mọi cung đi về phía trước, và hai lần tìm kiếm tìm ra các thành phần liên thông mạnh, các lớp đỉnh tới được lẫn nhau. Sau đó các cung nhận trọng số, có thể âm. Thuật toán của Bellman và Ford tìm các đường đi ngắn nhất từ một đỉnh trong $O(n(n + m))$ bước và phát hiện các chu trình có trọng số âm. Thuật toán của Floyd và Warshall tìm mọi đường đi ngắn nhất trong $O(n^3)$ bước, và phương pháp của Johnson làm điều tương tự với $n$ lần chạy thuật toán Dijkstra. Cuối cùng, các hệ bất đẳng thức $x_j - x_i \le b$ trở thành các bài toán đường đi ngắn nhất.

Gói Go `examples/D12/graphs` chứa một kiểu `Digraph` với các danh sách cung có trọng số và mọi thuật toán của chương. Các Chương 9, 11 và 12 dùng nó.

## Mục tiêu

Học xong chương này, bạn có thể:

- lưu một đồ thị có hướng bằng các danh sách cung, và tìm các đỉnh mà một đỉnh tới được bằng tìm kiếm theo chiều rộng;
- cho các thời điểm phát hiện và kết thúc của một lần tìm kiếm theo chiều sâu, chứng minh bổ đề dấu ngoặc và định lý đường đi trắng, và phân loại các cung;
- quyết định một đồ thị có hướng có chu trình không, và tìm một thứ tự các đỉnh của nó trong đó mọi cung đi về phía trước, bằng các thời điểm kết thúc hoặc bằng thuật toán Kahn;
- đếm các đường đi và tìm các đường đi dài nhất của một đồ thị không chu trình trong $O(n + m)$ bước;
- tìm các thành phần liên thông mạnh bằng thuật toán của Kosaraju và Sharir và chứng minh nó đúng, chạy thuật toán Tarjan, và quyết định bài toán 2-thỏa được bằng chúng;
- tìm các đường đi ngắn nhất từ một đỉnh với các cung âm bằng thuật toán Bellman-Ford, và phát hiện một chu trình có trọng số âm;
- tìm mọi đường đi ngắn nhất bằng thuật toán Floyd-Warshall hoặc bằng phép đổi trọng số của Johnson, và bao đóng bắc cầu bằng thuật toán Warshall;
- giải một hệ ràng buộc hiệu, hoặc chỉ ra rằng nó vô nghiệm.

## Kiến thức cần có

Từ D1, bạn cần [[walk|hành trình]] và đường đi (@def:walk, @def:path, @prop:walk-contains-path), [[adjacency-list|danh sách kề]], tìm kiếm theo chiều rộng (@alg:bfs, @thm:bfs-distance), tìm kiếm theo chiều sâu (@alg:dfs, @prop:conn-dfs-ancestor) và thuật toán Dijkstra (@alg:dijkstra, @thm:dijkstra-correct). Từ F1, bạn cần [[equivalence-relation|quan hệ tương đương]] (@def:equivalence-relation) và [[partial-order|thứ tự bộ phận]]. Từ Chương 1, bạn cần máy RAM theo từ (@def:amz-word-ram) và bất biến vòng lặp (@sec:amz-invariants), và từ Chương 4, đống nhị phân với DecreaseKey (@alg:dst-decrease-key, @prop:dst-heap-ops).
