---
title: "Dạng cơ bản thứ nhất: độ dài, góc và diện tích"
source: content/G3-curves-and-surfaces/04-first-fundamental-form/index.md
source_hash: "667a4d2b"
translator: agent
reviewed_by: ""
---

Một con kiến trên một mặt có thể đo độ dài của các đường cong, góc giữa các đường cong và diện tích của các miền mà không cần rời khỏi mặt. Mọi phép đo này đều đến từ một đối tượng duy nhất, đó là tích trong của $\mathbb{R}^3$ thu hẹp lên mỗi mặt phẳng tiếp xúc. Trong một bản đồ, nó là một ma trận đối xứng $2 \times 2$ gồm các hàm với các phần tử $E$, $F$, $G$, gọi là dạng cơ bản thứ nhất. @fig:ffm-opening cho thấy lưới kinh tuyến và vĩ tuyến trên mặt cầu và ảnh của nó trên bản đồ Mercator, bản đồ giữ nguyên mọi góc nhưng không giữ độ dài.

::: figure fig:ffm-opening {fig=g3-ffm-opening width=1.0}
Bên trái: các kinh tuyến và vĩ tuyến cách nhau $15^\circ$ trên mặt cầu, và một đường tà hành, tức một đường đi theo hướng la bàn cố định. Bên phải: ảnh của chúng trên bản đồ Mercator, nơi đường tà hành là một đường thẳng và các ô lưới lớn dần về phía hai cực.
:::

Chương này tính dạng cơ bản thứ nhất của mặt phẳng, mặt trụ, mặt cầu, các mặt tròn xoay, mặt dây xích và mặt đinh ốc. Với nó, ta đo độ dài và góc, lần theo các đường tà hành của người đi biển, và tính các diện tích không phụ thuộc vào bản đồ. Các ánh xạ giữ nguyên dạng cơ bản thứ nhất là các phép đẳng cự. Mặt phẳng cuộn lên được mặt trụ, và mặt dây xích uốn thành mặt đinh ốc qua một họ các mặt có cùng một dạng. Các ánh xạ giữ nguyên góc là bảo giác, và các ánh xạ giữ nguyên diện tích là bảo toàn diện tích. Phép chiếu nổi và bản đồ Mercator là bảo giác, và phép chiếu Archimedes lên một mặt trụ giữ nguyên diện tích. Một ánh xạ có cả hai tính chất thì giữ nguyên độ dài, nên mọi bản đồ Trái Đất đều phải hy sinh một điều gì đó. Các giá trị kỳ dị của vi phân, được vẽ thành các elip Tissot, đo phần bị hy sinh đó.

## Mục tiêu

Sau chương này bạn có thể:

- tính các hệ số $E$, $F$, $G$ của dạng cơ bản thứ nhất trong một bản đồ, và dùng chúng để tìm độ dài của đường cong, góc giữa các đường cong và diện tích của các miền;
- chứng minh rằng diện tích của một miền không phụ thuộc vào bản đồ;
- phát biểu và sử dụng tiêu chuẩn cho phép đẳng cự địa phương trong các bản đồ, và chứng minh rằng mặt phẳng và mặt trụ, cũng như mặt dây xích và mặt đinh ốc, là đẳng cự địa phương;
- chứng minh rằng phép chiếu nổi và phép chiếu Mercator là bảo giác và phép chiếu Archimedes giữ nguyên diện tích, và chứng minh rằng một ánh xạ có cả hai tính chất là một phép đẳng cự địa phương;
- tìm các giá trị kỳ dị của vi phân của một ánh xạ trong các bản đồ, và đọc ra từ chúng ánh xạ có giữ nguyên góc, diện tích hay độ dài hay không;
- tính các hệ số, độ dài và diện tích bằng máy tính, và so sánh công thức trung điểm với một lưới.

## Kiến thức cần có

Bạn cần các mặt chính quy của Chương 3, với các bản đồ, mặt phẳng tiếp xúc (@def:rsf-tangent-plane), vi phân và định lý hàm ngược trên mặt (@thm:rsf-inverse-function). Từ cuốn N2 bạn cần [[arc-length|độ dài cung]] của một đường cong, [[jacobian-matrix|ma trận Jacobi]], định lý đổi biến (@thm:change-of-variables) và [[surface-area|diện tích mặt]] của một mảnh (@def:surface-area). Từ cuốn A1 bạn cần [[inner-product|tích trong]], [[orthogonal-matrix|các ma trận trực giao]], các ma trận [[positive-definite|xác định dương]] và [[singular-value|các giá trị kỳ dị]] của một ma trận cùng với ảnh của đường tròn đơn vị (@prop:ellipse).
