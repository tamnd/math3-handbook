---
title: Ghi chú
source: content/N2-multivariable-calculus/01-rn/notes.md
source_hash: "8dd2e774"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các điểm có ba tọa độ đã có từ thời Descartes và Fermat, nhưng các không gian nhiều chiều hơn xuất hiện muộn. Năm 1844, Hermann Grassmann xây dựng một lý thuyết về các đại lượng có số chiều tùy ý từ các tổng và các bội [@grassmann1844]. Thời đó ít người đọc hiểu được nó. Trong nửa sau thế kỷ mười chín, cơ học của nhiều hạt và lý thuyết dạng toàn phương đã biến các bộ $n$ số thành một đối tượng thông dụng, và độ dài $\sqrt{x_1^2 + \dots + x_n^2}$ đi kèm với chúng.

Bất đẳng thức của @prop:rn-cauchy-schwarz-sums có ba tên. Augustin-Louis Cauchy chứng minh nó cho các tổng trong giáo trình năm 1821 của ông [@cauchy1821]. Viktor Bunyakovsky chứng minh dạng cho tích phân năm 1859, và Hermann Amandus Schwarz tìm lại nó năm 1888 cho tích phân kép. Lịch sử và nhiều chứng minh có trong [@steele2004, Chapter 1].

Các chuẩn khác chuẩn Euclid đến từ hình học các số. Năm 1896, Hermann Minkowski nhận ra rằng mỗi vật lồi có tâm xác định một độ lớn của vectơ, với hình cầu đơn vị riêng của nó, và bất đẳng thức tam giác chính là tính lồi của hình cầu đó [@minkowski1896]. Năm 1906, Maurice Fréchet định nghĩa một khoảng cách trên một tập trừu tượng qua các tính chất của nó, các quy tắc của @prop:rn-distance-rules [@frechet1906]. Điều này mở đầu lý thuyết không gian mêtric. Stefan Banach và Norbert Wiener đưa ra các tiên đề của không gian định chuẩn vào khoảng năm 1920, và chuẩn toán tử của một ánh xạ tuyến tính trở thành một công cụ chuẩn mực trong thập kỷ tiếp theo.

## Đi tiếp từ đây

Chương 2 định nghĩa các hình cầu mở bằng chuẩn, và với chúng là tập mở và tập đóng, giới hạn và tính liên tục. @thm:norms-equivalent chứng tỏ rằng mọi chuẩn cho cùng các tập mở, cùng các giới hạn và cùng các hàm liên tục. Chương 4 định nghĩa đạo hàm của một ánh xạ $f$ là một ánh xạ tuyến tính $Df(\mathbf{a})$ với $\lVert f(\mathbf{a} + \mathbf{h}) - f(\mathbf{a}) - Df(\mathbf{a})\mathbf{h} \rVert$ nhỏ so với $\lVert \mathbf{h} \rVert$. Chuẩn toán tử đo xem $Df(\mathbf{a})$ có thể kéo dãn bao nhiêu, và nó cho bất đẳng thức giá trị trung bình và chứng minh định lý hàm ngược trong Chương 8. Siêu phẳng trở lại dưới dạng tiếp diện của đồ thị và của tập mức. Trong các tập sau về giải tích, các chuẩn trên không gian hàm của @rem:rn-infinite-dimension chính là đối tượng nghiên cứu.

## Sách khác

[@spivak1965, Chapter 1] trình bày $\mathbb{R}^n$, chuẩn của nó và bất đẳng thức Cauchy-Schwarz trong vài trang, với các bài tập hay. [@rudin1976, Chapters 1 and 9] định nghĩa không gian Euclid ở cuối Chapter 1 và chuẩn của một ánh xạ tuyến tính ở đầu Chapter 9. [@lebl2023, Chapter 8] miễn phí và bao quát cùng nội dung với chương này, gồm chuẩn toán tử và sự tương đương của các chuẩn. Mathlib gọi không gian Euclid là `EuclideanSpace ℝ (Fin n)` và phát biểu các kết quả của chương này cho mọi không gian định chuẩn [@mathlib2026].
