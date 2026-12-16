---
title: "Tóm tắt"
source: content/D12-algorithms/06-graph-algorithms/summary.md
source_hash: "f8969915"
translator: agent
reviewed_by: ""
---

- Một đồ thị có hướng được lưu trữ bằng các danh sách láng giềng ra trong $O(n + m)$ bộ nhớ, và đồ thị ngược của nó được dựng trong $O(n + m)$ bước (@def:gra-digraph). Tìm kiếm theo chiều rộng tìm ra các đỉnh mà một đỉnh tới được.
- Tìm kiếm theo chiều sâu cho mỗi đỉnh một khoảng $[d(u), f(u)]$ (@def:gra-dfs-times). Các khoảng lồng nhau hoặc rời nhau (@lem:gra-parenthesis), và $v$ trở thành một hậu duệ của $u$ khi và chỉ khi một đường đi trắng nối chúng tại thời điểm $d(u)$ (@thm:gra-white-path). Các cung chia thành cung cây, cung ngược, cung xuôi và cung chéo, và đồ thị có một chu trình khi và chỉ khi có một cung ngược (@prop:gra-back-arc).
- Một đồ thị không chu trình có một thứ tự tô pô, và thứ tự giảm dần của thời điểm kết thúc là một thứ tự như vậy (@def:gra-topological, @thm:gra-topological-sort). Thuật toán Kahn bỏ đi các nguồn và báo một chu trình khi nó bị kẹt (@alg:gra-kahn, @prop:gra-kahn). Dọc theo một thứ tự tô pô, các đường đi từ $s$ được đếm và các trọng số nhỏ nhất và lớn nhất được tìm ra trong $O(n + m)$ bước (@alg:gra-dag-paths).
- Quan hệ tới được lẫn nhau là một quan hệ tương đương, các lớp của nó là các thành phần liên thông mạnh, và đồ thị thành phần không chu trình (@def:gra-strong-component, @prop:gra-component-graph). Thuật toán Kosaraju-Sharir tìm ra chúng bằng một lần tìm kiếm trên $G$ và một lần trên $G^R$ (@alg:gra-kosaraju, @thm:gra-kosaraju-sharir), và thuật toán Tarjan bằng một lần tìm kiếm và các liên kết thấp (@alg:gra-tarjan-scc). Bài toán 2-thỏa được được quyết định bằng các thành phần của đồ thị kéo theo.
- Trọng số đường đi ngắn nhất $\delta(u, v)$ bằng $-\infty$ khi một chu trình âm nằm trên một hành trình từ $u$ tới $v$ (@def:gra-shortest-weight). Phép nới lỏng giữ mỗi ước lượng ít nhất bằng $\delta$ (@def:gra-relax, @prop:gra-relaxation). Thuật toán Dijkstra có thể thất bại với một cung âm (@pit:gra-dijkstra-negative). Thuật toán Bellman-Ford tìm ra $\delta(s, \cdot)$ hoặc một chu trình âm trong $O(n(n + m))$ bước (@alg:gra-bellman-ford, @thm:gra-bellman-ford).
- Floyd-Warshall cho phép các đỉnh trong $1, \dots, k$ ở vòng $k$ và tìm ra mọi khoảng cách trong $O(n^3)$ bước (@alg:gra-floyd-warshall, @thm:gra-floyd-warshall). Phép đổi trọng số của Johnson $w(u, v) + h(u) - h(v)$ giữ nguyên các đường đi ngắn nhất và làm các trọng số không âm, nên tiếp theo có thể chạy thuật toán Dijkstra $n$ lần (@prop:gra-johnson, @alg:gra-johnson).
- Một hệ ràng buộc hiệu $x_j - x_i \le b$ có nghiệm khi và chỉ khi đồ thị ràng buộc của nó không có chu trình âm, và khi đó $x_i = \delta(v_0, v_i)$ là một nghiệm (@prop:gra-difference-constraints).
- Trong Lean, tính tới được trong một `Digraph` là `Relation.ReflTransGen G.Adj`, và việc tới được lẫn nhau là một quan hệ tương đương được chứng minh trong vài dòng. `extend_partialOrder` là dạng thứ tự của sắp xếp tô pô.
