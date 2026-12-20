---
title: "Phân cụm k-means và phân cụm phân cấp"
source: content/C5-data-analysis/07-k-means/index.md
source_hash: "3f9fce72"
translator: agent
reviewed_by: ""
---

@fig:kmc-opening vẽ 342 con chim cánh cụt của Chương 1 theo chiều dài và chiều sâu của mỏ, trước hết với loài bị ẩn đi và sau đó chia thành ba nhóm. Một chương trình tìm ra các nhóm từ bốn số đo đã chuẩn hóa, và nó không hề thấy loài.

::: figure fig:kmc-opening {fig=c5-kmc-opening width=0.95}
342 con chim cánh cụt theo chiều dài mỏ và chiều sâu mỏ tính bằng mm. Trái: loài bị ẩn đi. Phải: ba cụm của k-means trên bốn số đo đã chuẩn hóa, mỗi cụm mang ký hiệu của loài mà nó khớp nhất: Adelie là điểm đặc, Chinstrap là điểm rỗng, Gentoo là dấu chéo. Một vòng tròn đánh dấu mỗi con trong 29 con chim có cụm không khớp với loài của nó. Các cụm chứa 132, 87 và 123 con.
:::

Ba nhóm khớp với ba loài ở 313 trong số 342 con chim. Chương trình tìm ba nhóm điểm nằm gần tâm của chính chúng, và các loài tình cờ tạo thành những nhóm như vậy. Chương này nghiên cứu các chương trình như thế.

Chương có hai họ phương pháp. Bài toán k-means tìm $k$ tâm có tổng bình phương khoảng cách nhỏ nhất, và thuật toán Lloyd giải quyết nó. Phân cụm phân cấp gộp hai cụm gần nhất mỗi lần, và liên kết đơn chính là cây khung nhỏ nhất của D1 dưới một dạng khác.

Các chương trình nằm trong `examples/C5/cluster/`.

## Mục tiêu

Sau chương này, bạn có thể:

- phát biểu bài toán k-means, chứng minh rằng các trung bình và phân hoạch Voronoi giải hai nửa của nó, và giải thích vì sao bài toán đầy đủ là khó;
- chạy thuật toán Lloyd, chứng minh rằng nó dừng tại một cực tiểu địa phương, và dùng khởi động lại cùng khởi tạo k-means++;
- phân cụm bằng liên kết đơn, liên kết đầy đủ, liên kết trung bình và liên kết Ward với phép cập nhật Lance-Williams, đọc một biểu đồ cây, và nhận liên kết đơn từ cây khung nhỏ nhất;
- chọn số cụm bằng phương pháp khuỷu, silhouette và thống kê khoảng cách, và so sánh một phép phân cụm với các lớp đã biết bằng chỉ số Rand hiệu chỉnh;
- phát biểu định lý bất khả của Kleinberg, và kể tên các hình dạng cụm mà k-means không thể tìm ra.

## Kiến thức cần có

Từ Chương 1 của tập này, bạn cần [[standardized-data|dữ liệu chuẩn hóa]] (@def:dmx-standardized) và bình phương khoảng cách từ ma trận Gram (@def:dmx-gram, @thm:dmx-gram-distance). Từ A1, bạn cần [[centred-data|dữ liệu đã quy tâm]] và [[sample-covariance|ma trận hiệp phương sai mẫu]] (@def:centred-data, @def:sample-covariance). Từ D1, bạn cần [[stirling-second-kind|các số Stirling loại hai]] (@def:stirling-second), [[minimum-spanning-tree|cây khung nhỏ nhất]] (@def:minimum-spanning-tree) và thuật toán Kruskal (@alg:kruskal, @thm:kruskal-correct). Bạn cũng cần [[euclidean-distance|khoảng cách Euclid]] của N2, một [[local-minimum|cực tiểu địa phương]] (@def:local-minimum), ở đây là của một hàm theo nhiều tâm, và [[expected-value|giá trị kỳ vọng]] của một biến ngẫu nhiên.
