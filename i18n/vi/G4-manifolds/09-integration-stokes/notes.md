---
title: Ghi chú
source: content/G4-manifolds/09-integration-stokes/notes.md
source_hash: "d61a85e1"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các định lý của @sec:stk-classical bắt nguồn từ vật lý. Năm 1813, Gauss chứng minh các trường hợp của định lý divergence để tính lực hút của một ellipsoid [@gauss1813]. Năm 1828, Green chứng minh các công thức của ông cho thế vị [@green1828], và Ostrogradsky chứng minh định lý divergence cho một khối tổng quát. Ông trình bày định lý ở Paris năm 1826 và 1827, đọc một bài báo về dòng nhiệt có chứa định lý này ở St Petersburg năm 1828, và công bố bài báo đó năm 1831 [@ostrogradsky1831]. Năm 1827, Gauss cũng định nghĩa độ cong của một mặt qua diện tích ảnh của nó trên mặt cầu [@gauss1827], bước đầu tiên dẫn tới @sec:stk-link-g3.

Định lý về một mặt và bờ của nó xuất hiện lần đầu trong một bức thư của Thomson gửi Stokes ngày 2 tháng 7 năm 1850. Stokes đặt nó thành câu hỏi 8 của kỳ thi Giải thưởng Smith ở Cambridge vào tháng 2 năm 1854 [@stokes1905], và tên của Stokes gắn liền với định lý từ đó (@exr:stk-katz1979). Katz kể lại chi tiết lịch sử này [@katz1979].

Volterra năm 1889 [@volterra1889] và Poincaré năm 1899 [@poincare1899] đã viết các tích phân bậc cao hơn trên các đa tạp $n$ chiều. Họ phát biểu rằng tích phân của một biểu thức đạo hàm trên một miền bằng tích phân trên biên của miền đó. Cartan cho công thức này dạng hiện nay, $\int_M d\omega = \int_{\partial M} \omega$, với đạo hàm ngoài của ông [@cartan1945]. Cuốn sách ngắn năm 1965 của Spivak đã biến phát biểu này thành mục tiêu của một giáo trình đầu tiên về giải tích nhiều biến [@spivak1965], và Munkres tiếp nối với một cách trình bày dài hơn [@munkres1991].

Năm 1887, Jordan phát biểu và chứng minh định lý tách cho các đường cong phẳng [@jordan1887], và năm 1911, Brouwer chứng minh nó cho các mặt cầu tôpô trong $\mathbb{R}^n$ [@brouwer1911c]. Ghi chú năm 1969 của Samelson chứng minh rằng mỗi siêu mặt là tập con đóng của $\mathbb{R}^n$ đều định hướng được [@samelson1969]; chương này chứng minh trường hợp compact theo ý tưởng của ông (@exr:stk-samelson1969).

## Đi tiếp từ đây

Chương 10 xây dựng đối đồng điều de Rham, gồm các dạng đóng theo modulo các dạng khớp. Định lý Stokes cho các bất biến đầu tiên của nó: tích phân $\int_{S^1} d\theta = 2\pi$ cho thấy $H^1(S^1) \ne 0$, và diện tích $4\pi$ cho thấy $H^2(S^2) \ne 0$. Tích phân trên một đa tạp compact liên thông định hướng cho đẳng cấu $H^n(M) \cong \mathbb{R}$, và bậc của một ánh xạ giữa các đa tạp như vậy trở thành một số nguyên. Chương 12 xây dựng các dạng thể tích được bảo toàn bởi các phép tịnh tiến trái của một nhóm Lie, như trong @exr:stk-lie-orientable, và dùng chúng để tích phân trên $SO(3)$. G8, hình học Riemann, dùng định lý divergence của @sec:stk-riemannian với toán tử Laplace-Beltrami, và chứng minh định lý Gauss-Bonnet cho các mặt compact bằng dạng liên thông của @sec:stk-link-g3.

## Sách khác

[@lee2013, Chapters 15 and 16] là nguồn gần nhất. Chương 15 trình bày định hướng, phủ kép định hướng và định hướng biên, còn Chương 16 tích phân các dạng và chứng minh định lý Stokes, kể cả trên các đa tạp có góc. [@spivak1965, Chapter 4] chứng minh định lý Stokes cho các xích kỳ dị, và Chương 5 chứng minh nó cho các đa tạp có biên trong $\mathbb{R}^n$. [@guillemin1974, Chapter 4] tích phân các dạng trên các đa tạp trong $\mathbb{R}^n$, và Chương 2 của sách này chứng minh định lý Jordan-Brouwer bằng bậc modulo $2$.

Mathlib có các định hướng của một môđun dưới tên `Orientation`, và định lý cơ bản của giải tích `intervalIntegral.integral_eq_sub_of_hasDerivAt` (@exr:stk-lean) [@mathlib2026]. Định lý divergence trên một hộp của $\mathbb{R}^{n+1}$ là `MeasureTheory.integral_divergence_of_hasFDerivAt_off_countable`. Mathlib chưa có định hướng của đa tạp, tích phân của một dạng trên một đa tạp, hay định lý Stokes cho đa tạp.
