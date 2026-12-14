---
title: Ánh xạ tuyến tính
source: content/A1-linear-algebra/06-linear-maps/index.md
source_hash: "b65b289e"
translator: agent
reviewed_by: ""
---

Hãy vẽ một khuôn mặt trên giấy kẻ ô vuông rồi tác động một ma trận lên từng điểm của tờ giấy. Các ô vuông trở thành những hình bình hành cùng một hình dạng, và khuôn mặt cũng bị kéo giãn, xô nghiêng theo chúng. @fig:linear-maps-opening cho thấy kết quả. Các đường lưới vẫn thẳng, các đường song song vẫn song song, và gốc tọa độ vẫn nằm nguyên chỗ cũ. Chương 3 đã chỉ ra rằng ma trận tác động như vậy vì nó bảo toàn tổng và bội. Chương này xuất phát từ hai quy tắc đó và nghiên cứu mọi ánh xạ bảo toàn chúng, giữa hai không gian vectơ bất kỳ.

::: figure fig:linear-maps-opening {fig=a1-linear-maps-opening width=0.95}
Một khuôn mặt trước và sau ánh xạ tuyến tính có ma trận $A = \begin{bmatrix} 1.25 & 0.5 \\ -0.25 & 1 \end{bmatrix}$. (a) Khuôn mặt trên lưới ô vuông. (b) Ảnh của nó. Mỗi ô vuông đơn vị biến thành một bản sao của hình bình hành dựng trên các cột $(1.25, -0.25)$ và $(0.5, 1)$ của $A$, các đường lưới vẫn thẳng và song song, còn gốc tọa độ không dịch chuyển.
:::

Đối tượng của chương này là các ánh xạ tuyến tính. Ma trận cho ta các ánh xạ như vậy, và đạo hàm của đa thức, tích phân từ 0 đến $x$, phép dịch một dãy và phép chuyển vị ma trận cũng vậy. Mỗi ánh xạ tuyến tính có hai không gian con: hạt nhân, gồm các vectơ bị ánh xạ biến thành không, và ảnh, gồm các vectơ mà ánh xạ đạt tới. Định lý hạng và số khuyết liên kết số chiều của hai không gian con này. Khi chọn cơ sở, mỗi ánh xạ tuyến tính giữa các không gian hữu hạn chiều trở thành một ma trận, và khi đổi cơ sở, ma trận đó đổi thành một ma trận đồng dạng với nó. Cuối chương, một mẹo dùng thêm một tọa độ biến các phép biến đổi của đồ họa máy tính thành tích ma trận, kể cả những phép biến đổi không tuyến tính.

## Mục tiêu

Học xong chương này, bạn có thể:

- xác định một ánh xạ giữa các không gian vectơ có tuyến tính hay không, và đưa ra ví dụ trên không gian đa thức, không gian ma trận và không gian dãy;
- tìm hạt nhân và ảnh của một ánh xạ tuyến tính, và dựa vào hạt nhân để biết ánh xạ có là đơn ánh hay không;
- phát biểu và chứng minh định lý hạng và số khuyết, và dùng nó để xét một ánh xạ có thể là đơn ánh hay toàn ánh hay không;
- viết ma trận của một ánh xạ tuyến tính theo các cơ sở cho trước, từng cột một, và tìm ma trận của ánh xạ hợp;
- đổi cơ sở của một không gian và tính ma trận mới $P^{-1}AP$ của một toán tử;
- nhận biết những không gian nào đẳng cấu với nhau, và dùng định lý ma trận khả nghịch với bảy khẳng định tương đương của nó;
- viết phép tịnh tiến, phép quay quanh một điểm và phép chiếu phối cảnh của camera dưới dạng ma trận trong tọa độ thuần nhất.

## Kiến thức cần có

Bạn cần [[matrix|ma trận]] của Chương 3 được xem như ánh xạ, với [[matrix-product|tích]] là phép hợp và với [[inverse-matrix|ma trận nghịch đảo]]. Từ Chương 4, bạn cần [[vector-space|không gian vectơ]], trước hết là $\mathbb{R}^n$, các không gian đa thức $\mathcal{P}_n$ và các không gian ma trận $\mathbb{R}^{m \times n}$, các [[subspace|không gian con]], cùng [[column-space|không gian cột]] và [[null-space|không gian null]] của một ma trận. Từ Chương 5, bạn cần [[basis|cơ sở]], [[dimension]] và [[coordinate-vector|vectơ tọa độ]]. Các khái niệm đơn ánh và toàn ánh cho [[function>|hàm số]] lấy từ tập sách đi kèm về chứng minh, và chương này sẽ nhắc lại chúng ở chỗ cần dùng.
