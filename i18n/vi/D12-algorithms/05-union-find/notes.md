---
title: "Ghi chú"
source: content/D12-algorithms/05-union-find/notes.md
source_hash: "419301d1"
translator: agent
reviewed_by: ""
---

## Lịch sử

B. A. Galler và M. J. Fischer giữ các lớp của một quan hệ tương đương dưới dạng các cây năm 1964, cho các tên mà một trình biên dịch phải coi là một biến [@galler1964]. J. E. Hopcroft và J. D. Ullman chứng minh cận $O(m \log^{*} n)$ năm 1973 [@hopcroft1973b]. R. E. Tarjan chứng minh cận với $\alpha$ năm 1975 [@tarjan1975], và năm 1979 ông chỉ ra rằng một lớp rộng các thuật toán con trỏ không thể làm tốt hơn [@tarjan1979]. Tarjan và J. van Leeuwen phân tích chia đôi đường đi, tách đường đi và nhiều biến thể khác năm 1984 [@tarjan1984]. M. L. Fredman và M. E. Saks chứng minh cận dưới trong mô hình dò ô nhớ năm 1989 [@fredman1989]. R. Seidel và M. Sharir đưa ra phép phân tích từ trên xuống năm 2005 [@seidel2005].

W. Ackermann công bố hàm của ông năm 1928, trong một bài báo về cách dựng các số thực của Hilbert [@ackermann1928]. J. B. Kruskal công bố thuật toán của ông cho cây khung nhỏ nhất năm 1956 [@kruskal1956]. A. V. Aho, J. E. Hopcroft và J. D. Ullman nghiên cứu tổ tiên chung thấp nhất năm 1976 [@aho1976]. S. R. Broadbent và J. M. Hammersley đưa ra sự thấm năm 1957 [@broadbent1957], và M. E. J. Newman và R. M. Ziff tính ngưỡng của nó bằng union-find năm 2000 [@newman2000].

## Đi tiếp từ đây

Các Chương 6, 7 và 9 nhập gói `unionfind`. Chương 7 dùng nó cho thuật toán Kruskal và cho thuật toán Borůvka. F5 trình bày đệ quy nguyên thủy và chứng minh rằng hàm Ackermann tính được nhưng không đệ quy nguyên thủy.

## Sách khác

T. H. Cormen, C. E. Leiserson, R. L. Rivest và C. Stein [@cormen2022, Chapter 19] trình bày rừng các tập rời nhau, và chứng minh của họ cho cận với $\alpha(n)$ là chứng minh của @sec:dsu-alpha. D. E. Knuth [@knuth1997, Section 2.3.3] trình bày thuật toán của Galler và Fischer cho các quan hệ tương đương.
