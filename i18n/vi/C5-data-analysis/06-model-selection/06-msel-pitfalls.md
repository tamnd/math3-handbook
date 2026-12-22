---
title: "Những cạm bẫy"
source: content/C5-data-analysis/06-model-selection/06-msel-pitfalls.md
source_hash: "d6894ac1"
translator: agent
reviewed_by: ""
---

Kiểm định chéo chỉ trung thực nếu mọi bước có nhìn vào biến đáp ứng đều được lặp lại bên trong mỗi phần. Mục này cho thấy trên nhiễu mô phỏng rằng sai số của một lối tắt có thể lớn đến đâu, và kiểm định chéo lồng nhau sửa nó như thế nào.

## Chọn bên ngoài các phần

Một phân tích thường gặp có nhiều phép đo và ít hàng. Trước hết nó giữ lại các phép đo khác nhau nhiều nhất giữa các lớp, rồi kiểm định chéo một bộ phân loại trên các phép đo đã giữ. Việc chọn đã dùng nhãn của mọi hàng, kể cả các hàng mà về sau mỗi phần sẽ để riêng.

Ta mô phỏng dữ liệu không có tín hiệu nào. Mỗi tập trong 50 tập dữ liệu, với các hạt giống 1 đến 50, có 50 hàng. Bộ sinh SplitMix64 với hạt giống của tập đó rút ba thứ theo thứ tự sau. Đầu tiên là một nhãn 0 hoặc 1 cho mỗi hàng bằng một đồng xu cân đối, sau đó là 1000 đặc trưng có phân phối chuẩn tắc cho mỗi hàng, rồi đến 10 phần của @alg:msel-kfold. Các đặc trưng độc lập với các nhãn, nên mọi bộ phân loại đều có tỉ lệ sai thật bằng 1/2.

Bộ phân loại là quy tắc tâm gần nhất: nó gán một hàng vào lớp có trung bình của các đặc trưng đã giữ gần hàng đó hơn. Nó giữ $m$ đặc trưng có hiệu hai trung bình lớp lớn nhất. Ta kiểm định chéo nó theo hai cách (@fig:msel-pitfall).

- Bên ngoài: chọn $m$ đặc trưng một lần trên cả 50 hàng, rồi chạy kiểm định chéo 10 phần của quy tắc trên các đặc trưng này.
- Bên trong: trong mỗi phần, chọn $m$ đặc trưng trên 45 hàng huấn luyện của phần đó, và đo quy tắc trên 5 hàng để riêng.

::: figure fig:msel-pitfall {fig=c5-msel-pitfall width=0.85}
Tỉ lệ sai kiểm định chéo 10 phần của quy tắc tâm gần nhất trên nhiễu mô phỏng, theo số đặc trưng được giữ $m$ trên một thang lôgarit. Mỗi điểm là trung bình trên 50 tập dữ liệu, mỗi tập có 50 hàng và 1000 đặc trưng. Khi các đặc trưng được chọn bên trong các phần, ước lượng nằm gần sai số thật 1/2 (chấm chấm). Khi các đặc trưng được chọn một lần trên mọi hàng, nó giảm dần về 0.
:::

Khi chọn bên trong các phần, tỉ lệ sai trung bình nằm giữa 0.47 và 0.52 với mọi $m$, đúng như mong đợi. Khi chọn bên ngoài, nó bằng 0.307 với $m = 1$ và 0.010 với $m = 100$. Phân tích thứ hai sẽ báo cáo một bộ phân loại gần như hoàn hảo cho nhiễu thuần túy. Trong 1000 đặc trưng nhiễu, có những đặc trưng tình cờ khác nhau giữa hai lớp của 50 hàng đã cho, và việc chọn tìm ra chúng nhờ chính các hàng mà về sau nó sẽ dự đoán.

::: pitfall pit:msel-select-outside (Chọn trước khi kiểm định chéo)
Mọi lựa chọn được thực hiện bằng biến đáp ứng đều phải nằm bên trong các phần: việc chọn các phép đo, chọn bậc, chọn một trọng số, và cả phép chuẩn hóa hay phép điền giá trị thiếu có dùng dữ liệu. Nếu một lựa chọn được thực hiện một lần trên mọi hàng, kiểm định chéo đo xem lựa chọn đó khớp với các hàng này tốt đến đâu, chứ không đo xem phương pháp dự đoán các hàng mới tốt đến đâu. P2 đã đưa ra cùng lời cảnh báo này cho các khoảng tin cậy sau một lựa chọn (@pit:ols-select-then-test).
:::

## Kiểm định chéo lồng nhau

Sai số của mô hình được chọn là cái bẫy thứ hai. Trong @sec:msel-cv, sai số kiểm định chéo nhỏ nhất của lasso, 0.422, là số nhỏ nhất trong 100 giá trị có nhiễu, nên nó bị chệch xuống khi dùng làm ước lượng cho sai số của phép khớp được chọn. Việc chọn và việc ước lượng cần những dữ liệu khác nhau.

Cả hai có thể diễn ra trong cùng một tập dữ liệu, bằng **kiểm định chéo lồng nhau**. Vòng lặp ngoài chia các hàng thành $K$ phần. Với mỗi phần ngoài, một kiểm định chéo trong trên các hàng còn lại chọn mô hình, mô hình được chọn được khớp trên các hàng này, và mất mát của nó được đo trên phần ngoài. Trung bình của các mất mát ngoài ước lượng sai số của toàn bộ quy trình, kể cả việc chọn. Với 10 phần ngoài, 10 phần trong và 100 trọng số, nó cần $10 \cdot 10 \cdot 100$ phép khớp cộng thêm 10 lần khớp lại.

Ước lượng ngoài đo một quy trình, không phải một mô hình khớp cụ thể. Mỗi phần ngoài có thể chọn một trọng số khác nhau. Mô hình cuối cùng là lựa chọn của quy trình trong trên mọi hàng, và ước lượng lồng nhau là sai số trung thực của nó.

## Các hàng không hoán đổi được

Kiểm định chéo giả định rằng các hàng là các lần rút độc lập, để một hàng để riêng giống như một hàng mới. Hai trường hợp thường gặp phá vỡ giả định này.

- Thứ tự thời gian. Nếu các hàng là các phép đo theo thời gian, một phần ngẫu nhiên cho phép mô hình khớp dùng tương lai để dự đoán quá khứ. Hãy để riêng các khối thời gian, và chỉ khớp trên các khối trước đó.
- Các nhóm. Nếu nhiều hàng đến từ một bệnh nhân, một mẫu xe hay một nhà làm rượu, một phần ngẫu nhiên đặt các hàng của một nhóm ở cả hai phía. Hãy gán nguyên cả nhóm vào các phần.

Trong cả hai trường hợp, một cách chia ngẫu nhiên cho một ước lượng quá nhỏ, vì mô hình khớp đã thấy những hàng gần với hàng mà nó dự đoán.

::: check chk:msel-pitfalls
1. Một chương trình chuẩn hóa toàn bộ 1199 mẫu rượu vang huấn luyện rồi chạy kiểm định chéo 10 phần. Những hàng nào đã tham gia vào phép chuẩn hóa của phần thứ nhất mà lẽ ra không được tham gia?
2. Vì sao sai số bên trong trong @fig:msel-pitfall không giảm xuống dưới 1/2 khi $m$ tăng?
3. Với 5 phần ngoài, 10 phần trong và một lưới 20 mô hình, kiểm định chéo lồng nhau cần bao nhiêu phép khớp?
:::
