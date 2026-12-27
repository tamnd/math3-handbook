---
title: "Đường đi ngắn nhất và cây khung"
source: content/C7-combinatorial-optimization/03-paths-trees/index.md
source_hash: "79d9912a"
translator: agent
reviewed_by: ""
---

Hãy dựng bản đồ của tám thị trấn bằng dây. Mỗi thị trấn là một nút dây, và mỗi con đường là một sợi dây dài đúng bằng con đường, tính bằng xentimét. Một tay cầm nút A, tay kia cầm nút G, rồi kéo cho đến khi tấm lưới không giãn thêm được nữa. Hai tay cách nhau bao xa? @fig:spst-opening cho câu trả lời: 15 xentimét, đúng bằng độ dài của một đường đi ngắn nhất từ A đến G. Những sợi dây căng chỉ ra chính đường đi đó.

::: figure fig:spst-opening {fig=c7-spst-opening width=0.95}
Bản đồ dưới dạng một tấm lưới dây. Vị trí theo chiều dọc của một nút là độ sâu của nó, tính bằng xentimét, còn vị trí theo chiều ngang không có ý nghĩa gì. Các dây nét liền đậm là dây căng, các dây nét đứt mảnh là dây chùng. Bên trái: nút A được giữ cố định, và mọi nút khác treo bên dưới nó. Bên phải: A và G được kéo ra đến độ chênh 15, và mỗi nút khác nằm ở vị trí cao nhất mà các dây của nó cho phép. Các dây AC, CD và DG căng trong cả hai hình.
:::

Tấm lưới giải hai bài toán cùng một lúc. Các dây căng là một đường đi ngắn nhất. Độ sâu của các nút chứng minh rằng không đường đi nào ngắn hơn, vì mỗi sợi dây chỉ có thể nối một khoảng bằng độ dài của chính nó. Đó là tính đối ngẫu của quy hoạch tuyến tính, nằm ngay trong tay bạn. Chương này tìm một bài toán thứ hai như thế cho đường đi, chu trình, cây và cây có hướng. Lần nào cũng có một thuật toán cho nghiệm và chứng minh cùng một lúc.

Mục 3.1 làm cho lập luận với các sợi dây trở nên chính xác. Mục 3.2 biến các độ sâu thành thế. Các thế chứng minh rằng một đường đi là ngắn nhất, và chúng dẫn hướng cho việc tìm kiếm. Mục 3.3 đọc cũng con số ấy như một phép xếp các lát cắt. Mục 3.4 tìm một chu trình có chi phí trung bình nhỏ nhất. Mục 3.5 tìm các bất đẳng thức của đa diện cây khung, và nghiệm đối ngẫu có được từ chính lần chạy của thuật toán Kruskal. Mục 3.6 xét một bài toán nới lỏng yếu hơn và đo xem nó làm mất bao nhiêu. Mục 3.7 và 3.8 cho các cạnh một hướng: một cây có hướng từ gốc rẻ nhất, rồi nhiều cây như vậy không có cung chung. Mục 3.9 kiểm tra mọi chứng chỉ bằng các chương trình riêng.

## Mục tiêu

Sau chương này, bạn có thể:

- chứng minh bằng một thế chấp nhận được, hoặc bằng một phép xếp các lát cắt, rằng một đường đi là ngắn nhất;
- dẫn hướng cho phép tìm kiếm của Dijkstra bằng một ước đoán về khoảng cách còn lại, và nói được nó tránh được những đỉnh nào;
- tìm một chu trình có chi phí trung bình nhỏ nhất bằng công thức Karp;
- viết ra đa diện cây khung, và đọc được một nghiệm đối ngẫu từ thuật toán Kruskal;
- so sánh bài toán nới lỏng theo lát cắt với bài toán nới lỏng theo phân hoạch, và dùng hệ số $2(1 - 1/n)$;
- tìm một cây có hướng từ gốc rẻ nhất bằng phép co (contraction), với một phép xếp các lát cắt làm chứng minh, và quyết định bằng cách đếm cung xem một đồ thị có hướng có $k$ cây có hướng từ gốc không có cung chung hay không.

## Kiến thức cần có

Từ D1, bạn cần thuật toán Dijkstra (@alg:dijkstra), thuật toán Kruskal (@alg:kruskal) và các tính chất của [[spanning-tree|cây khung]]. Từ D12, bạn cần [[directed-graph|đồ thị có hướng]] có trọng số, thuật toán Bellman-Ford (@thm:gra-bellman-ford) và phép đổi trọng số của Johnson (@prop:gra-johnson). Từ Chương 2, bạn cần vectơ liên thuộc (@def:pldy-incidence-vector), tính đối ngẫu cho mọi dạng (@prop:pldy-duality) và điều kiện bù (@prop:pldy-slackness).
