---
title: "Giảm số chiều và tìm kiếm láng giềng gần nhất"
source: content/D15-randomized-algorithms/07-dimension-reduction-nns/index.md
source_hash: "8ee6d4e2"
translator: agent
reviewed_by: ""
---

Dữ liệu thường đến dưới dạng các điểm trong một không gian có số chiều cao. Một văn bản là tập các từ của nó, và một ảnh là một danh sách dài các điểm ảnh. Nhiều thuật toán chạy chậm đi khi số chiều tăng. Chương này đưa ra hai cách chữa, và cả hai đều ngẫu nhiên. Cách thứ nhất nhân các điểm với một ma trận ngẫu nhiên có ít hàng. Bổ đề của Johnson và Lindenstrauss nói rằng $O(\log n/\varepsilon^2)$ hàng giữ mọi bình phương khoảng cách giữa $n$ điểm trong phạm vi các thừa số $1 \pm \varepsilon$, dù số chiều là bao nhiêu. Cách thứ hai đặt các điểm vào các bảng băm, trong đó các điểm gần nhau chung một thùng thường xuyên hơn các điểm xa nhau. Khi đó, một truy vấn tìm điểm gần chỉ xem ít hơn $n$ điểm rất nhiều. Câu trả lời có thể là một điểm bất kỳ cách truy vấn không quá $c$ lần khoảng cách $r$ được hỏi, như @fig:dimr-ann cho thấy.

::: figure fig:dimr-ann {fig=d15-dimr-ann width=0.6}
Bài toán láng giềng gần xấp xỉ trong mặt phẳng, với $c = 2$. Điểm $p$ nằm trong khoảng cách $r$ tính từ truy vấn $q$, nên phải có một câu trả lời. Câu trả lời có thể là $p$ hoặc một trong ba điểm nằm giữa hai đường tròn, nhưng không bao giờ là một chấm rỗng nằm ngoài bán kính $cr$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh rằng một ma trận Gauss có $k \ge 4 \ln n/(\varepsilon^2/2 - \varepsilon^3/3)$ hàng giữ mọi bình phương khoảng cách giữa $n$ điểm trong phạm vi $1 \pm \varepsilon$, và tính $k$;
- chứng minh đuôi trên của cùng cận đó cho một ma trận gồm các dấu ngẫu nhiên, bằng một phép so sánh các mômen;
- chặn sự thay đổi của các tích trong và các góc dưới một ánh xạ như vậy;
- định nghĩa phép băm nhạy địa phương, và dựng các bảng trả lời một truy vấn láng giềng gần xấp xỉ với khoảng $n^\rho$ phép tính khoảng cách;
- dùng lấy mẫu bit, MinHash và SimHash cho khoảng cách Hamming, cho các tập và cho các góc.

## Kiến thức cần có

Từ P1, bạn cần [[normal-distribution|phân phối chuẩn]] (@thm:normal-affine), phân phối khi bình phương (@def:cl-chi-squared), tọa độ cực của một cặp số chuẩn tắc (@ex:jd-polar-normal) và [[moment-generating-function|hàm sinh mômen]] (@thm:mgf-sum-independent). Cũng từ P1, bạn cần cận hợp (@thm:union-bound), trung bình của phân phối hình học (@prop:dl-geometric-mean-variance), và các bất đẳng thức Markov và Chebyshev (@thm:markov-inequality, @thm:chebyshev-inequality). Từ P3, bạn cần sự kiện rằng ảnh tuyến tính của một vectơ Gauss là một vectơ Gauss (@prop:lind-gaussian-linear), và rằng các tọa độ không tương quan của một vectơ Gauss là độc lập (@prop:lind-uncorrelated-independent). Từ A1, bạn cần [[inner-product|tích trong]] và đẳng thức hình bình hành (@prop:parallelogram-law). Từ D12, bạn cần [[hash-table|bảng băm]], và từ N3, bạn cần [[hamming-distance|khoảng cách Hamming]]. Từ Chương 1, bạn cần máy RAM theo từ có số ngẫu nhiên (@def:mcut-random-ram) và phép khuếch đại (@prop:mcut-amplify), và từ Chương 3, bạn cần phép băm hoàn hảo (@thm:hash-fks). Các tập C5 Phân tích dữ liệu và P8 Xác suất nhiều chiều chỉ được nhắc tên bằng lời.
