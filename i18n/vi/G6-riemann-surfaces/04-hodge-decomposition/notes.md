---
title: "Ghi chú"
source: content/G6-riemann-surfaces/04-hodge-decomposition/notes.md
source_hash: "a4f254fc"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1828, Green lập luận từ vật lý rằng thế vị mà ông cần là tồn tại, vì một điện tích trên một vật dẫn phải tìm được trạng thái cân bằng [@green1828]. Riemann lấy năng lượng nhỏ nhất làm nền móng cho lý thuyết hàm của ông trong luận án năm 1851 và trong bài báo về các hàm Abel năm 1857 [@riemann1851; @riemann1857], và đặt tên nguyên lý theo Dirichlet. Ngày 14 tháng 7 năm 1870, Weierstrass trình bày phản bác của ông trước Viện Hàn lâm Berlin, với ví dụ của @ex:hodg-weierstrass [@weierstrass1870]. Cũng trong năm đó, Schwarz giải bài toán Dirichlet trên nhiều miền bằng một phương pháp luân phiên không dùng đến giá trị nhỏ nhất [@schwarz1870].

Năm 1900, Hilbert quay lại với giá trị nhỏ nhất [@hilbert1900]. Cuốn sách năm 1913 của Weyl xây dựng lý thuyết mặt Riemann dựa trên phương pháp của Hilbert [@weyl1913]. Năm 1940, Weyl thay giá trị nhỏ nhất bằng phép chiếu trực giao, và chứng minh bổ đề mang tên ông [@weyl1940]. Cuốn sách năm 1941 của Hodge nghiên cứu các dạng điều hòa ở mọi bậc trên các đa tạp ở mọi số chiều [@hodge1941]. Cuốn sách của Courant mô tả nguyên lý này và các ứng dụng của nó [@courant1950].

## Đi tiếp từ đây

Chương 5 dùng các hàm của @thm:hodg-functions-exist để tìm các ước và các phân thớ đường. Chương 6 chứng minh định lý Riemann-Roch từ @cor:hodg-dbar. Chương 7 nghiên cứu các chu kỳ của $g$ vi phân chỉnh hình và dùng các vi phân loại ba. Chương 8 chỉ ra rằng mỗi mặt Riemann compact là một đường cong đại số. Chương 9 bắt đầu từ lưỡng cực của @thm:hodg-singularities trên một mặt đơn liên.

Trong Mathlib [@mathlib2026], bổ sung đầy đủ của một không gian định chuẩn là `UniformSpace.Completion`. Định lý hình chiếu nằm trong các tệp về `Submodule.HasOrthogonalProjection`. Chúng tôi không tìm thấy bổ đề Weyl, toán tử sao trên một mặt Riemann hay phân tích Hodge trong đó.

## Sách khác

Donaldson [@donaldson2011] chứng minh sự tồn tại của các dạng điều hòa trên một mặt compact bằng định lý biểu diễn Riesz và bổ đề Weyl, theo cách mà Mục 4.8 phác thảo. Forster [@forster1981] giải phương trình $\bar\partial f = \eta$ trên các đĩa và thay vào đó dùng đối đồng điều của các bó.
