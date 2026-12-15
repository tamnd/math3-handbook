---
title: Ghi chú
source: content/N2-multivariable-calculus/13-green/notes.md
source_hash: "5466531d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Định lý của chương này mang tên George Green, nhưng bài luận năm 1828 của ông không chứa nó [@green1828]. Green chứng minh một đẳng thức trong không gian cho hai hàm $u$ và $v$ và các toán tử Laplace của chúng, dạng không gian của @exr:green-identities, và ông dùng nó để nghiên cứu các thế điện và thế từ. Bài luận được in riêng ở Nottingham và gần như không ai biết đến cho đến khi William Thomson tìm thấy nó năm 1845. Định lý trong mặt phẳng xuất hiện lần đầu trong một ghi chú ngắn của Cauchy năm 1846, không có chứng minh, như một công cụ cho định lý của ông về tích phân của các hàm phức quanh các đường cong đóng [@cauchy1846]. Riemann chứng minh nó trong luận án tiến sĩ năm 1851 của ông, bằng phương pháp của chương này: ông lấy tích phân dọc theo các đường thẳng song song với một trục bằng định lý cơ bản của giải tích [@riemann1851]. Katz kể lại lịch sử này và lịch sử của các định lý Gauss và Stokes của Chương 15 [@katz1979].

Jordan phát biểu và chứng minh định lý đường cong trong giáo trình giải tích năm 1887 của ông [@jordan1887]. Trong một thời gian dài, người ta cho rằng chứng minh của ông có lỗ hổng, và chứng minh của Veblen năm 1905 được xem là chứng minh đầy đủ đầu tiên [@veblen1905]. Năm 2005, Hales kiểm tra một chứng minh đầy đủ bằng máy tính, trong trợ lý chứng minh HOL Light [@hales2007]. Pick tìm ra công thức của @exr:green-pick năm 1899 [@pick1899].

## Đi tiếp từ đây

Chương 14 định nghĩa mặt và tích phân trên mặt. Chương 15 chứng minh hai dạng của định lý Green trong không gian: dạng lưu số trở thành định lý Stokes và dạng thông lượng trở thành định lý Gauss. Chương 16 viết tất cả chúng thành một phát biểu, $\int_{\partial M} \omega = \int_M d\omega$, cho các dạng vi phân. Trong giải tích phức, định lý Green cho định lý Cauchy: tích phân của một hàm chỉnh hình quanh một đường cong đóng bằng 0. Các công thức Green của @exr:green-identities là điểm khởi đầu của lý thuyết phương trình Laplace.

## Sách khác

[@spivak1965, Chapter 4] chứng minh định lý Stokes cho các xích hình lập phương, trong đó có định lý Green cho một hình chữ nhật và cho các miền là ảnh của hình chữ nhật. [@hubbard2015, Chapter 6] chứng minh một định lý Stokes tổng quát cho các mảnh có biên của đa tạp, bao gồm các miền của @thm:green-general. Trong Mathlib, định lý phân kỳ trên một hình chữ nhật của mặt phẳng là `MeasureTheory.integral2_divergence_prod_of_hasFDerivAt` [@mathlib2026]; đó là dạng thông lượng của @thm:green-rectangle. Mathlib chưa có định lý đường cong Jordan.
