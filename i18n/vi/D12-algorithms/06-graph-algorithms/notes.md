---
title: "Ghi chú"
source: content/D12-algorithms/06-graph-algorithms/notes.md
source_hash: "b9017669"
translator: agent
reviewed_by: ""
---

## Lịch sử

E. F. Moore tìm đường trong một mê cung bằng tìm kiếm theo chiều rộng năm 1959 [@moore1959], và E. W. Dijkstra công bố thuật toán của mình trong cùng năm đó [@dijkstra1959]. A. Schrijver lần ngược phương pháp nới lỏng lặp lại về L. R. Ford năm 1956, về R. Bellman năm 1958 [@bellman1958] và về Moore [@schrijver2005]. A. B. Kahn sắp xếp các mạng công việc lớn bằng cách bỏ đi các nguồn năm 1962 [@kahn1962]. Cùng năm đó, R. W. Floyd công bố thủ tục ngắn của mình cho mọi cặp đỉnh [@floyd1962], và S. Warshall chứng minh định lý về các ma trận Boole làm nền cho bao đóng bắc cầu [@warshall1962]. R. E. Tarjan biến tìm kiếm theo chiều sâu thành một công cụ chung năm 1972 [@tarjan1972], với các thuật toán tuyến tính cho các thành phần liên thông mạnh và các thành phần song liên thông. Cormen và các đồng tác giả ghi công thuật toán hai lượt cho S. R. Kosaraju, người không công bố nó, và cho M. Sharir [@cormen2022; @sharir1981]. D. B. Johnson đưa ra phép đổi trọng số cho các đồ thị thưa năm 1977 [@johnson1977]. B. Aspvall, M. F. Plass và R. E. Tarjan giải bài toán 2-thỏa được bằng các thành phần liên thông mạnh năm 1979 [@aspvall1979]. R. M. Karp tìm ra thành phần liên thông mạnh khổng lồ của một đồ thị có hướng ngẫu nhiên năm 1990 [@karp1990].

## Đi tiếp từ đây

Chương 8 đọc Bellman-Ford và Floyd-Warshall như các quy hoạch động, và các đường đi trong một đồ thị không chu trình là ví dụ đầu tiên của nó. Chương 9 tìm các đường tăng trong các mạng thặng dư bằng tìm kiếm theo chiều rộng trên các đồ thị có hướng. Chương 11 hỏi một đồ thị có đường đi qua mọi đỉnh của nó không, câu hỏi mà các đường đi dài nhất dẫn tới. Chương 12 chứng minh rằng 3-SAT là NP-đầy đủ, trong khi 2-SAT có thuật toán tuyến tính của chương này. D3 xử lý sâu các đồ thị có hướng, các giải đấu và các thứ tự của chúng.

## Sách khác

T. H. Cormen, C. E. Leiserson, R. L. Rivest và C. Stein [@cormen2022, Chapters 20, 22 and 23] trình bày tìm kiếm theo chiều sâu, các thành phần liên thông mạnh, đường đi ngắn nhất từ một nguồn và giữa mọi cặp đỉnh, và các ràng buộc hiệu ở khoảng cùng mức độ. D. E. Knuth [@knuth1968, Section 2.2.3] trình bày sắp xếp tôpô bằng danh sách liên kết, bằng cách đếm các phần tử đứng trước của mỗi mục.
