---
title: "Dữ liệu dưới dạng ma trận"
source: content/C5-data-analysis/01-data-as-matrices/index.md
source_hash: "844d4f65"
translator: agent
reviewed_by: ""
---

Các số đo của một con chim có cho biết loài của nó không? @fig:dmx-opening vẽ 342 con chim cánh cụt thuộc ba loài theo chiều dài mỏ và chiều dài vây. Ba nhóm hiện ra, và hai con số cho mỗi con chim gần như tách được chúng. Để dùng cả bốn số đo, và dùng chúng cho tốt, trước hết ta phải biến các con chim thành một ma trận và quyết định cách so sánh các hàng của nó.

::: figure fig:dmx-opening {fig=c5-dmx-opening width=0.85}
342 con chim cánh cụt Palmer có đủ cả bốn số đo cơ thể, trong mặt phẳng chiều dài mỏ và chiều dài vây. Chim Adelie (151 con, chấm đặc) có mỏ ngắn, chim Chinstrap (68 con, chấm rỗng) có mỏ dài và vây ngắn, còn chim Gentoo (123 con, dấu chéo) có mỏ dài và vây dài.
:::

Chương này chuẩn bị một bảng dữ liệu cho các phương pháp của cuốn sách. Một hàng là một đối tượng và một cột là một biến. Ta nhắc lại ma trận dữ liệu, dữ liệu đã quy tâm và ma trận hiệp phương sai mẫu từ A1, và làm quen với chín tập dữ liệu của tập sách. Các biến phân loại trở thành các cột chỉ thị, và quá nhiều cột chỉ thị làm cho một ma trận thiết kế bị thiếu hạng. Phép co giãn làm thay đổi các thành phần chính, còn ma trận tương quan thì không nhận ra điều đó. Tiếp theo là khoảng cách giữa các hàng: khoảng cách Euclid, khoảng cách Manhattan và khoảng cách Mahalanobis, cùng ma trận các bình phương khoảng cách, mà ma trận Gram $X X^{\mathsf T}$ cho ta. Sau đó ta xử lý các giá trị bị thiếu, hình học kỳ lạ của nhiều chiều, và ba cách nhìn một bảng. Các chương trình nằm trong `examples/C5/dataset` và `examples/C5/describe`.

## Mục tiêu

Sau chương này, bạn có thể:

- nạp chín tập dữ liệu của tập sách, và nói một hàng và một cột của mỗi tập có nghĩa là gì;
- mã hóa các biến phân loại bằng các biến chỉ thị, và chứng minh khi nào một ma trận thiết kế có hệ số chặn bị mất hạng;
- chuẩn hóa dữ liệu, tính ma trận tương quan mẫu, và nói khi nào phép co giãn làm thay đổi các thành phần chính;
- tính các khoảng cách Euclid, Manhattan, cosin và Mahalanobis, làm trắng dữ liệu, và nhận mọi bình phương khoảng cách từ ma trận Gram;
- gọi tên các cơ chế của dữ liệu bị thiếu, và tính ảnh hưởng của phép điền khuyết bằng trung bình lên phương sai;
- chứng minh rằng các khoảng cách tập trung lại khi số chiều cao, và đọc một ma trận biểu đồ phân tán, một biểu đồ tọa độ song song và một bản đồ nhiệt tương quan.

## Kiến thức cần có

Từ A1 Chương 14: [[data-matrix|ma trận dữ liệu]], [[centred-data|dữ liệu đã quy tâm]] và [[sample-covariance|ma trận hiệp phương sai mẫu]] (@def:centred-data, @def:sample-covariance). Cũng từ đó: định lý nói rằng $S$ nửa xác định dương (@thm:covariance-psd), và các thành phần chính (@thm:pca-variance). Từ P1: [[correlation|hệ số tương quan]] và bất đẳng thức Chebyshev (@thm:chebyshev-inequality). Từ P2 Chương 1: [[median-absolute-deviation|độ lệch tuyệt đối trung vị]] (@def:desc-mad) và hệ số tương quan mẫu $r$. Từ P2 Chương 2: [[covariance-matrix|ma trận hiệp phương sai]] của một vectơ ngẫu nhiên (@sec:sdist-mvn). Từ P2 Chương 10: [[design-matrix|ma trận thiết kế]] (@def:ols-design-matrix) và cái bẫy thừa một biến chỉ thị (@pit:ols-dummy-trap).
