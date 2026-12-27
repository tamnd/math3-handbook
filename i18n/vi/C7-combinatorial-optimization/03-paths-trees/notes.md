---
title: "Ghi chú"
source: content/C7-combinatorial-optimization/03-paths-trees/notes.md
source_hash: "b550780e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Tấm lưới dây có từ một bức thư của George Minty năm 1957 [@minty1957]. Ông đề nghị dựng mạng đường đi bằng dây, với các nút là các thành phố, một tay cầm nút Los Angeles, tay kia cầm nút Boston, rồi kéo chúng ra xa nhau. Schrijver kể chuyện này trong bài viết của ông về lịch sử của đề tài [@schrijver2005], cùng với các công trình về đường đi ngắn nhất của Ford, Bellman, Dijkstra và những người khác trong cùng những năm ấy. Bài báo năm 1959 của Dijkstra [@dijkstra1959] chỉ có ba trang, và nó xét đường đi ngắn nhất cùng với mạng đường rẻ nhất.

Hart, Nilsson và Raphael công bố phép tìm kiếm có ước đoán năm 1968 [@hart1968]. Họ gọi thuật toán là A\*. Công thức cho trung bình nhỏ nhất của một chu trình là của Karp [@karp1978].

Kruskal chứng minh thuật toán của mình năm 1956 [@kruskal1956]. Các bất đẳng thức của đa diện cây khung là một trường hợp riêng của một định lý của Edmonds về matroid. Nghiệm đối ngẫu của @sec:spst-tree-polytope là lập luận của ông trong bài báo về matroid và thuật toán tham lam [@edmonds1971].

Thuật toán tìm cây có hướng từ gốc rẻ nhất đã được tìm ra ba lần. Chu và Liu công bố nó năm 1965 [@chuliu1965], Edmonds năm 1967 [@edmonds1967a] và Bock năm 1971 [@bock1971]. Fulkerson chứng minh định lý về phép xếp các lát cắt có gốc năm 1974 [@fulkerson1974]. Edmonds chứng minh định lý về các cây có hướng từ gốc rời nhau năm 1973 [@edmonds1973], và chứng minh ngắn trong @sec:spst-disjoint là của Lovász [@lovasz1976]. Frank nghiên cứu khi nào các rừng có hướng từ gốc phủ mọi cung của một đồ thị có hướng [@frank1979], như trong @exr:spst-frank.

## Đi tiếp từ đây

Các thế chính là các giá trong Chương 4, nơi luồng có chi phí nhỏ nhất dùng chúng làm chứng chỉ. Ở đó người ta cũng triệt tiêu các chu trình có trung bình nhỏ nhất. Trong Chương 5, các số trên các đỉnh, và trên các tập có số lẻ đỉnh, chứng minh rằng một cặp ghép là tốt nhất. Chương 8 thay các rừng bằng các tập độc lập của một matroid, và @thm:spst-tree-polytope trở thành một trường hợp riêng. Cách các thành phần lớn dần trong @sec:spst-cut-relaxation trở lại trong Chương 10, cho những mạng nối các cặp đỉnh cho trước. Trong Chương 12, lộ trình nhận một cận từ đa diện cây khung.

## Sách khác

[@schrijver2003, Chapters 6 to 8] trình bày đường đi ngắn nhất với các lát cắt và thế, còn các Chương 50 đến 53 của sách đó trình bày cây khung và cây có hướng từ gốc cùng các tập đa diện của chúng. [@kortevygen2018, Chapter 6] có cây khung, cây có hướng từ gốc và phép xếp chúng, còn [@kortevygen2018, Chapter 7] có đường đi ngắn nhất và trung bình nhỏ nhất.

Mathlib có các hành trình dưới tên `SimpleGraph.Walk` và cây dưới tên `SimpleGraph.IsTree` [@mathlib2026]. Chúng tôi không tìm thấy các định lý của chương này ở đó.
