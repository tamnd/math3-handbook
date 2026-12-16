---
title: Hình học tổ hợp
source: content/D11-olympiad-combinatorics/10-combinatorial-geometry/index.md
source_hash: "aaf3d0cd"
translator: agent
reviewed_by: ""
---

Đặt bảy điểm trên mặt phẳng, không có ba điểm nào thẳng hàng. Vẽ một đường thẳng qua một trong các điểm đó, gọi là tâm quay, và quay đường thẳng theo chiều kim đồng hồ. Khi nó gặp một điểm thứ hai, điểm đó trở thành tâm quay mới, và đường thẳng tiếp tục quay quanh nó. @fig:cgeo-opening cho thấy một cối xay gió như vậy tại ba thời điểm. Ta có thể chọn tâm quay đầu tiên và đường thẳng đầu tiên sao cho mọi điểm đều trở thành tâm quay hết lần này đến lần khác không? Đây là Bài 2 của kỳ thi Olympic năm 2011, và câu trả lời là có. Chứng minh đếm các điểm ở mỗi phía của đường thẳng.

::: figure fig:cgeo-opening {fig=d11-cgeo-opening}
Cối xay gió trên bảy điểm, không có ba điểm nào thẳng hàng. Trái: đường thẳng quay theo chiều kim đồng hồ quanh tâm quay $P$, với ba điểm ở mỗi phía. Giữa: đường thẳng gặp điểm $Q$. Phải: $Q$ là tâm quay mới, và đường thẳng tiếp tục quay quanh nó, một lần nữa với ba điểm ở mỗi phía.
:::

Các bài toán của chương này nói về điểm, đường thẳng và đa giác, nhưng các lập luận của chúng đến từ các chương trước: một lựa chọn cực hạn, một bất biến, một phép đếm, một cách tô màu và quy nạp. Cần rất ít hình học. Ta dùng đường thẳng và hai phía của nó, góc, diện tích, và sự kiện rằng một tam giác và một nửa mặt phẳng chứa mọi đoạn thẳng nối hai điểm của chúng.

Mục 1 xác định những điểm nào của một tập hữu hạn là đỉnh của bao lồi của nó, và tính bao lồi bằng chuỗi đơn điệu. Mục 2 đếm các miền tạo bởi các đường thẳng và tách các điểm đỏ và xanh của kỳ thi Olympic năm 2013. Mục 3 quay các đường thẳng quanh các điểm: nó giải bài toán cối xay gió, và tìm một đường thẳng qua một điểm đỏ và một điểm xanh chia đôi cả hai màu. Mục 4 cắt các đa giác thành các tam giác, tô màu các đỉnh của chúng, và chứng minh định lý phòng tranh; mục này kết thúc với đa giác 2006 cạnh của kỳ thi Olympic năm 2006. Mục 5 chứng minh công thức Pick cho diện tích của một đa giác lưới bằng cách ghép các tam giác.

## Mục tiêu

Học xong chương này, bạn có thể:

- xác định những điểm nào của một tập hữu hạn là đỉnh của bao lồi của nó, và tính bao lồi bằng chuỗi đơn điệu;
- đếm các miền và các miền bị chặn tạo bởi các đường thẳng ở vị trí tổng quát, và tách các điểm hai màu bằng các đường thẳng;
- theo dõi một đường thẳng đang quay và dùng số điểm ở hai phía của nó làm một bất biến;
- cắt mọi đa giác thành các tam giác bằng các đường chéo, tô các đỉnh của nó bằng ba màu, và đặt người canh trong một phòng tranh;
- chứng minh công thức Pick, và xác định những điểm lưới nào nhìn thấy được từ gốc tọa độ.

## Kiến thức cần có

Bạn cần [[extremal-principle|nguyên lý cực hạn]] của Chương 4, [[pigeonhole-principle|nguyên lý chuồng bồ câu]] và năm điểm của @prop:php-klein từ Chương 5, và [[proof-by-induction|quy nạp]]. Từ D1 bạn cần các đường thẳng trên mặt phẳng của @prop:lines-regions, [[tree|cây]], và [[planar-graph|đồ thị phẳng]] cùng định lý đường cong Jordan cho đa giác (@thm:col-jordan). Mục 5 dùng [[greatest-common-divisor|ước chung lớn nhất]] và [[chinese-remainder-theorem|định lý phần dư Trung Hoa]]. Ta dùng đa giác lồi, bao lồi và vị trí tổng quát như những khái niệm làm việc, với các định nghĩa được cho trong bài.
