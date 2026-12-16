---
title: Ghi chú
source: content/N3-real-analysis/11-banach-derivatives/notes.md
source_hash: "63a5e24f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Đạo hàm như một xấp xỉ tuyến tính của số gia xuất hiện trước tiên cho các hàm nhiều biến. Otto Stolz năm 1893 và James Pierpont năm 1905 đã định nghĩa vi phân toàn phần theo cách này trong các giáo trình của họ [@stolz1893; @pierpont1905]. William Henry Young biến nó thành khái niệm cơ bản trong cuốn chuyên khảo Cambridge năm 1910 của ông [@young1910]. Maurice Fréchet đưa ra cùng định nghĩa đó trong hai ghi chú năm 1911 [@frechet1911]. Năm 1912 ông so sánh kỹ nó với vi phân xây dựng từ các đạo hàm riêng, và ghi công cho Stolz, Pierpont và Young [@frechet1912]. Định nghĩa không dùng tọa độ, nên nó áp dụng được không cần thay đổi cho các ánh xạ giữa các không gian định chuẩn. Đó là lý do đạo hàm của @def:bder-frechet mang tên Fréchet.

René Gâteaux nghiên cứu các hàm của vô hạn biến, mà Volterra đã gọi là hàm của đường. Ông viết một bài báo về chúng vào tháng Ba năm 1914, và hy sinh trong những tháng đầu của chiến tranh, vào tháng Mười năm 1914. Paul Lévy chuẩn bị bài báo để in, và nó ra đời năm 1919 [@gateaux1919]. Trong đó Gâteaux định nghĩa biến phân của một phiếm hàm $F$ tại $x$ theo hướng $h$ là đạo hàm của $F(x + \lambda h)$ theo $\lambda$ tại $\lambda = 0$, tức đạo hàm theo hướng của @sec:bder-gateaux.

Theophil Hildebrandt và Lawrence Graves chứng minh định lý hàm ẩn cho các ánh xạ giữa các không gian định chuẩn đầy đủ năm 1927. Họ dùng vi phân Fréchet, và giải phương trình bằng các xấp xỉ liên tiếp, phương pháp của @thm:bder-inverse-function [@hildebrandtgraves1927]. Năm 1950 Graves chứng minh rằng một ánh xạ có đạo hàm toàn ánh biến mỗi lân cận của một điểm thành một lân cận của ảnh của điểm đó, mà không cần nghịch đảo của đạo hàm. Cùng với một định lý trước đó của Lyusternik, kết quả này ngày nay là định lý Lyusternik-Graves của @exr:bder-lyusternik-graves [@graves1950].

Leonid Kantorovich viết một bài tổng quan dài năm 1948 trình bày các phương pháp số của giải tích bằng ngôn ngữ của giải tích hàm. Bài đó chứa định lý của ông về phương pháp Newton trong không gian Banach, @thm:bder-kantorovich, chứng minh rằng nghiệm tồn tại từ dữ liệu tại điểm xuất phát [@kantorovich1948]. Jean Dieudonné xây dựng phép tính vi phân trong không gian Banach dựa trên bất đẳng thức giá trị trung bình trong cuốn sách năm 1960 của ông, và chương này đi theo cách tiếp cận của ông [@dieudonne1960].

## Đi tiếp từ đây

N4 dùng các định lý hàm ngược và hàm ẩn cho sự phụ thuộc của nghiệm phương trình vi phân vào giá trị ban đầu và vào tham số, và cho các dòng. N7 chứng minh định lý ánh xạ mở, cho thấy một song ánh tuyến tính bị chặn giữa các không gian Banach có nghịch đảo bị chặn, nên ở đó từ "khả nghịch" trong @thm:bder-inverse-function chỉ cần nghĩa là song ánh. Phép tính biến phân, N17, tìm các điểm tới hạn của các phiếm hàm như năng lượng của @ex:bder-energy, và viết điều kiện $DE(\gamma) = 0$ thành phương trình Euler-Lagrange. Các tập về hình học dùng định lý hàm ẩn để chứng minh rằng các tập mức của một ánh xạ có đạo hàm toàn ánh là các đa tạp. Các tập về tính toán dùng phương pháp Newton cho các hệ phương trình lớn, với các bộ giải lặp thay cho phép khử của @alg:bder-newton.

## Sách khác

[@rudin1976, Chapter 9] định nghĩa đạo hàm của một ánh xạ của $\mathbb{R}^n$ là một ánh xạ tuyến tính, chứng minh định lý hàm ngược bằng nguyên lý ánh xạ co, và suy ra định lý hàm ẩn. [@pugh2015, Chapter 5] chứng minh cùng các định lý đó trong $\mathbb{R}^n$ với nhiều hình vẽ. [@dieudonne1960, Chapter VIII] phát triển đạo hàm, bất đẳng thức giá trị trung bình và các định lý hàm ngược và hàm ẩn trong không gian Banach, gần với chương này. [@ortega2000] trình bày phương pháp Newton và các biến thể của nó trong $\mathbb{R}^n$, cùng định lý Kantorovich và chứng minh của nó. Trong Mathlib, đạo hàm Fréchet là `HasFDerivAt` và `fderiv`, với `hasFDerivAt_iff_tendsto` cho @eq:bder-frechet. Các ánh xạ song tuyến tính bị chặn khả vi theo `IsBoundedBilinearMap.hasFDerivAt`. Đạo hàm theo hướng là `HasLineDerivAt`, và `HasFDerivAt.hasLineDerivAt` là @prop:bder-frechet-gateaux. Quy tắc dây chuyền là `HasFDerivAt.comp` và `fderiv_comp`. Bất đẳng thức giá trị trung bình là `Convex.norm_image_sub_le_of_norm_fderiv_le`, và @prop:bder-zero-derivative là `IsOpen.exists_is_const_of_fderiv_eq_zero`. Đạo hàm chặt là `HasStrictFDerivAt`, các ánh xạ $C^1$ là `ContDiff` với cấp $1$, và `ContDiffAt.hasStrictFDerivAt` là @prop:bder-c1-strict. Định lý hàm ngược là `HasStrictFDerivAt.toOpenPartialHomeomorph`, với nghịch đảo địa phương `HasStrictFDerivAt.localInverse` và đạo hàm của nó `HasStrictFDerivAt.to_localInverse`. Định lý hàm ẩn là `HasStrictFDerivAt.implicitFunction`. Các toán tử khả nghịch tạo thành một tập mở theo `ContinuousLinearEquiv.isOpen`, và đạo hàm của phép nghịch đảo trong một đại số Banach là `hasFDerivAt_ringInverse`. Mathlib không có dạng nào của @thm:bder-newton [@mathlib2026].
