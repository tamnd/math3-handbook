---
title: "Lập luận chuồng bồ câu ở trình độ Olympic"
source: content/D11-olympiad-combinatorics/05-pigeonhole-arguments/index.md
source_hash: "d04bfecd"
translator: agent
reviewed_by: ""
---

Lấy mười số 12, 23, 31, 38, 45, 57, 64, 71, 86 và 99. Chúng có $2^{10} - 1 = 1023$ tập con khác rỗng, và @fig:php-opening phân loại các tập con theo tổng của chúng. Các tổng nằm giữa 12 và 526, nên 1023 tập con chia nhau nhiều nhất 515 giá trị, và nhiều giá trị được lấy nhiều hơn một lần. Mười số có hai chữ số bất kỳ có tổng của các tập con nhiều nhất là $90 + 91 + \dots + 99 = 945$. Vậy luôn có hai tập con khác nhau có cùng tổng. Đây là Bài 1 của kỳ thi Olympic năm 1972, và phép đếm là toàn bộ chứng minh.

::: figure fig:php-opening {fig=d11-php-opening}
1023 tập con khác rỗng của 12, 23, 31, 38, 45, 57, 64, 71, 86, 99, đếm theo tổng của chúng. Mỗi cột đứng tại một tổng, và chiều cao của nó là số tập con có tổng đó. Chỉ có 354 tổng khác nhau xuất hiện, tất cả nhiều nhất là 526, và 249 tổng trong số đó thuộc về hai tập con trở lên.
:::

Bản thân nguyên lý là nguyên lý của D1 Chương 4. Nếu nhiều đối tượng hơn số hộp được bỏ vào các hộp, một hộp nào đó nhận hai đối tượng. Ở trình độ Olympic nguyên lý không thay đổi. Điều thay đổi là việc chọn các đối tượng và các hộp. Một lựa chọn tốt thường bị che giấu: các hộp là các số dư, hoặc các mảnh của một hình vuông, hoặc các màu của các cạnh của một đồ thị. Đôi khi không có hộp nào cả, chỉ có một giá trị trung bình.

Mục 1 nhắc lại nguyên lý và giải bài toán các tập con, với một chương trình chạy chứng minh. Mục 2 lấy các giá trị trung bình, quanh một đường tròn, dọc theo một đường đi trên một bàn cờ, và trong một bảng gồm 21 bạn nữ và 21 bạn nam. Mục 3 cắt mặt phẳng thành các hình vuông, và chứng minh bổ đề Blichfeldt và định lý Minkowski về các điểm có tọa độ nguyên. Mục 4 dùng các số dư, và chứng minh định lý Erdős, Ginzburg và Ziv với $n$ nhỏ. Mục 5 tô màu các số và các cạnh, cho hội của IMO 1978. Mục 6 tìm các mẫu đơn điệu trong các dãy và trong các điểm của mặt phẳng.

## Mục tiêu

Học xong chương này, bạn có thể:

- gọi tên các đối tượng và các hộp của một lập luận chuồng bồ câu, và đếm cả hai;
- giải IMO 1972, Bài 1 và nói vì sao cùng phép đếm đó thất bại với chín số;
- dùng các giá trị trung bình quanh một đường tròn, dọc theo một đường đi và trên các hàng và cột của một bảng, như trong IMO 2001, Bài 3;
- chứng minh bổ đề Blichfeldt và định lý Minkowski bằng cách cắt mặt phẳng thành các hình vuông đơn vị;
- chứng minh định lý Erdős-Ginzburg-Ziv với $n = 2, 3, 4$, và dùng cùng cách ghép cặp đó cho IMO 1985, Bài 4;
- giải IMO 1978, Bài 6 bằng cách tô màu các cạnh của một đồ thị đầy đủ;
- tìm các chén và nắp trong các điểm của mặt phẳng, và chứng minh rằng năm điểm ở vị trí tổng quát chứa một tứ giác lồi.

## Kiến thức cần có

Bạn cần [[pigeonhole-principle|nguyên lý chuồng bồ câu]] của F1 Chương 10, và từ D1 Chương 4 [[general-pigeonhole|nguyên lý chuồng bồ câu tổng quát]] và [[erdos-szekeres-theorem|định lý Erdős-Szekeres]]. Mục 4 dùng [[congruence|đồng dư]] và các [[residue-class|lớp đồng dư]] theo môđun $n$, từ F1 Chương 9. Mục 5 dùng [[complete-graph|đồ thị đầy đủ]], [[edge-coloring|các cách tô màu cạnh]], [[ramsey-number|số Ramsey]] và [[sum-free-set|tập không chứa tổng]] từ D1 các Chương 9, 13 và 14. Mục 3 dùng diện tích của một miền trong mặt phẳng.
