---
title: Ghi chú
source: content/N2-multivariable-calculus/15-stokes-gauss/notes.md
source_hash: "1e003ee6"
translator: agent
reviewed_by: ""
---

## Lịch sử

Gauss dùng các trường hợp riêng của định lý divergence năm 1813, trong công trình của ông về lực hút của một khối ellipsoid [@gauss1813]. Ông biến các tích phân trên khối thành các tích phân trên mặt biên của nó, mỗi lần theo một tọa độ, như trong chứng minh của @thm:gauss-elementary. Ostrogradsky trình bày định lý cho một khối tổng quát tại Viện Hàn lâm Paris năm 1826 và 1827. Ông đọc một chứng minh tại Viện Hàn lâm St. Petersburg năm 1828, trong một ghi chú về lý thuyết nhiệt [@ostrogradsky1831]. Trong các sách tiếng Nga, định lý vẫn mang tên ông. Cùng năm đó, Green chứng minh các công thức của @exr:sg-green-identities cho lý thuyết thế điện của ông [@green1828].

Định lý Stokes có một lịch sử khác. William Thomson phát biểu nó trong một lá thư gửi Stokes ngày 2 tháng 7 năm 1850. Stokes đưa nó vào làm câu hỏi số 8 của kỳ thi giải thưởng Smith tại Cambridge vào tháng 2 năm 1854, không kèm chứng minh [@stokes1905]. Chứng minh được công bố đầu tiên nằm trong một tiểu luận dự giải năm 1861 của Hankel về chuyển động của chất lưu, cho một mặt là đồ thị của một hàm [@hankel1861], đó là con đường của @exr:sg-stokes-graph. Maxwell phát biểu định lý trong chuyên luận năm 1873 của ông, có dẫn đến kỳ thi đó, và tên của Stokes gắn liền với định lý từ đó [@maxwell1873]. Katz kể lại lịch sử này một cách chi tiết [@katz1979].

Maxwell cũng đặt tên cho rot (curl); với độ phân kỳ, ông dùng độ hội tụ (convergence), là số đối của nó [@maxwell1873]. Ký hiệu với $\nabla$, dấu chấm và dấu nhân chéo đến muộn hơn, từ giải tích vectơ của Gibbs và Heaviside, mà Crowe mô tả [@crowe1967].

## Đi tiếp từ đây

Chương 16 viết các định lý Green, Stokes và Gauss, cùng với định lý gradient, thành một công thức $\int_{\partial M} \omega = \int_M d\omega$ cho các dạng vi phân. Các đồng nhất thức $\operatorname{curl} \nabla f = \mathbf{0}$ và $\operatorname{div} \operatorname{curl} \mathbf{F} = 0$ trở thành một đồng nhất thức, $d(d\omega) = 0$. Tập G4 Đa tạp chứng minh công thức tổng quát, và đối đồng điều de Rham của nó đo các lỗ ngăn các trường có rot bằng không trở thành gradient. Trong vật lý, bốn phương trình Maxwell liên hệ rot và độ phân kỳ của điện trường và từ trường, và định luật Gauss là một trong số đó. Phương trình truyền nhiệt và phương trình Laplace mở đầu lý thuyết phương trình đạo hàm riêng.

## Sách khác

[@spivak1965, Chapter 5] chứng minh định lý Stokes cho các đa tạp có biên và suy ra định lý divergence và định lý Stokes cổ điển từ nó ở cuối chương. [@hubbard2015, Chapter 6] chứng minh một định lý Stokes tổng quát cho các mảnh có biên của đa tạp và chuyển nó sang ngôn ngữ của giải tích vectơ. Trong Mathlib, định lý divergence trên một hình hộp là `MeasureTheory.integral_divergence_of_hasFDerivAt_off_countable` [@mathlib2026]. Nó cho phép một tập đếm được các điểm mà tại đó trường không có đạo hàm, nhiều hơn những gì @thm:gauss-box cho phép. Chúng tôi không tìm thấy định lý Stokes cho mặt trong Mathlib.
