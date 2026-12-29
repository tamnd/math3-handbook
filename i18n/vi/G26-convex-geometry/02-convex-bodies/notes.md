---
title: "Ghi chú"
source: content/G26-convex-geometry/02-convex-bodies/notes.md
source_hash: "9c87729a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Định lý chọn mang tên W. Blaschke. Cuốn sách *Kreis und Kugel* của ông ra đời năm 1916 [@blaschke1916]. Định lý về điểm lộ được đặt theo tên S. Straszewicz, và bài báo năm 1935 của ông viết về các điểm lộ của các tập đóng [@straszewicz1935]. T. Bonnesen và W. Fenchel xuất bản cuốn sách *Theorie der konvexen Körper* năm 1934 [@bonnesenfenchel1934]. Định lý của @exr:cbod-blaschke-lebesgue mang tên W. Blaschke và H. Lebesgue, và E. M. Harrell nêu tên họ là những người đầu tiên chứng minh nó [@harrell2002]. Chứng minh của chính Harrell nghiên cứu bài toán biến phân cho bán kính cong. Chứng minh đó cũng cho thấy rằng tam giác Reuleaux là hình duy nhất đạt giá trị nhỏ nhất, sai khác một phép dời hình.

## Đi tiếp từ đây

Chương 5 và Chương 6 cộng các vật thể bằng @prop:cbod-support-rules và chuyển qua giới hạn bằng @thm:cbod-blaschke và @prop:cbod-volume. Trong Chương 6, diện tích $1 + 4r + \pi r^2$ của @ex:cbod-square-disc trở thành công thức Steiner. Chương 7 và Chương 11 làm việc với các vật thể thuộc lớp $C^\infty_+$ và với @prop:cbod-differences.

Trong Mathlib [@mathlib2026], một vật thể lồi là `ConvexBody`, và `ConvexBody.hausdorffDist_coe` cho khoảng cách Hausdorff của nó. Điểm lộ và mặt lộ là `Set.exposedPoints` và `IsExposed`, và @thm:cbod-lipschitz là `ConvexOn.locallyLipschitzOn`. Mathlib không có hàm tựa của vật thể lồi.

## Sách khác

Rockafellar trình bày các hàm lồi, các đạo hàm theo hướng và các dưới gradient của chúng trong các Phần I, II và V [@rockafellar1970]. Hug và Weil viết một giáo trình nhập môn về vật thể lồi, với hàm tựa, mêtric Hausdorff và định lý chọn [@hugweil2020].
