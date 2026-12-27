---
title: "Bài toán người du lịch"
source: content/C7-combinatorial-optimization/12-travelling-salesman/index.md
source_hash: "0fd2b5e1"
translator: agent
reviewed_by: ""
---

Một người lái xe đưa thư đến tám thị trấn và muốn về nhà kịp bữa tối. Cô xuất phát ở A và luôn đi đến thị trấn gần nhất mà cô chưa ghé. Cách này cho một chuyến đi vòng dài 42 km. Buổi tối, một đồng nghiệp ngồi nghịch với tấm bản đồ và tìm được một chuyến dài 38 km. Cả hai chuyến ở trong @fig:trsp-opening. Có chuyến nào dài 37 km không? Cô có thể thử hết 2520 chuyến đi vòng. Với tám mươi thị trấn thì không ai làm được việc đó.

::: figure fig:trsp-opening {fig=c7-trsp-opening width=0.98}
Bản đồ đường với tám thị trấn từ A đến H và độ dài của các con đường tính bằng kilômét. (a) Đường đậm là chuyến đi vòng A, B, E, D, G, F, C, H, A dài 42 km. Đường đi từ C đến H dùng các con đường CB và BH, nên nó qua B lần thứ hai. (b) Chuyến đi vòng A, B, C, F, G, D, E, H, A dài 38 km.
:::

Đây là bài toán người du lịch, bài toán nổi tiếng nhất của tập này. Nó là NP-khó, nên ta không chờ đợi một thuật toán nhanh luôn tìm được lộ trình ngắn nhất. Có hai việc làm được, và chương này làm cả hai.

Việc thứ nhất là một mức bảo đảm. Một thuật toán năm 1976 tìm một lộ trình không bao giờ dài hơn một lần rưỡi lộ trình ngắn nhất. Nó dùng ba công cụ mà bạn đã có: một cây khung rẻ nhất, một cặp ghép hoàn hảo rẻ nhất, và một chu trình Euler. Trong hơn bốn mươi năm, không ai chứng minh được một con số tốt hơn cho mọi bảng khoảng cách.

Việc thứ hai là một chứng minh cho một bản đồ. Ta tìm một con số, một cận dưới, và một lộ trình có độ dài đúng bằng số đó. Khi đó lộ trình này là tốt nhất, và ai cũng kiểm tra được. Những cận như vậy đến từ một bài toán quy hoạch tuyến tính có một bất đẳng thức cho mỗi tập thị trấn, hoặc từ các cây khung với các giá đặt trên các thị trấn. Cả hai cách dẫn đến cùng một cận.

Hai việc này gặp nhau ở cột mốc của tập này. Lộ trình của thuật toán năm 1976 có chi phí nhiều nhất bằng $\frac32 - \frac1n$ lần giá trị của bài toán quy hoạch tuyến tính. Chứng minh đặt một điểm vào hai tập đa diện: đa diện cây khung của Chương 3 và tập đa diện $T$-nối của Chương 6.

## Mục tiêu

Học xong chương này, bạn có thể:

- giải thích vì sao không thể có mức bảo đảm nào tốt khi một đường vòng có thể rẻ hơn đường đi thẳng;
- tìm một lộ trình từ một cây khung, và cải thiện nó bằng một cặp ghép trên các đỉnh bậc lẻ;
- viết bài toán quy hoạch tuyến tính với các bất đẳng thức lát cắt, và tìm một bất đẳng thức bị vi phạm bằng một lát cắt nhỏ nhất;
- chứng minh rằng lộ trình có chi phí nhiều nhất bằng $\frac32 - \frac1n$ lần giá trị của bài toán quy hoạch này;
- tính cận của Held và Karp bằng các cây khung và các giá, và chỉ ra vì sao đó là cùng một số;
- vẽ các ví dụ mà ở đó bài toán quy hoạch hoặc thuật toán cho kết quả kém nhất trong những gì ta biết;
- tìm một đường đi giữa hai thị trấn cho trước, và một lộ trình khi chi phí phụ thuộc vào chiều đi;
- nói những gì đã biết ở dưới $\frac32$, và chứng minh bằng máy tính rằng một lộ trình qua 40 thị trấn là tốt nhất.

## Kiến thức cần có

Từ tập này, bạn cần tỉ số và bài toán nới lỏng (@def:gopt-ratio, @def:gopt-relaxation), hành trình khép kín và lộ trình (@prop:gopt-metric-closure), bài toán tách cho các bất đẳng thức (@def:pldy-separation-problem) và lát cắt nhỏ nhất của một đồ thị (@thm:fcut-stoer-wagner). Cột mốc dùng đa diện cây khung (@thm:spst-tree-polytope), các cặp ghép hoàn hảo rẻ nhất và các $T$-nối (@thm:wmat-edmonds-weighted, @thm:wmat-t-join) và tập đa diện $T$-nối (@thm:mpol-t-join). Mục 12.6 dùng các giá cho các phương trình (@thm:tuni-geoffrion). Từ D1, bạn cần định lý Euler (@thm:euler-trail), và từ D12 là các bài toán [[np-hard|NP-khó]] (@thm:ckl-hamiltonian).
