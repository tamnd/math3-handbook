---
title: Ghi chú
source: content/N2-multivariable-calculus/16-differential-forms/notes.md
source_hash: "3c756a52"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1844, Grassmann đưa ra một phép nhân các đại lượng mở rộng đổi dấu khi hai thừa số đổi chỗ cho nhau [@grassmann1844]. Đó là đại số đứng sau tích ngoài của @def:wedge-product. Năm 1887, Poincaré lấy tích phân các biểu thức theo nhiều vi phân trên các mặt [@poincare1887]. Ông suy ra các điều kiện để một tích phân như vậy chỉ phụ thuộc vào đường cong biên của mặt. Trong ngôn ngữ của ta, các điều kiện này nói rằng $d\omega = 0$.

Trong hai ghi chú năm 1889, Volterra viết các định lý của Green, Gauss và Stokes thành một công thức trong số chiều bất kỳ, và ông nói rằng chứng minh không có khó khăn gì [@volterra1889]. Trong ghi chú thứ ba cùng năm, ông chứng minh rằng các điều kiện khả tích cũng là đủ để một dạng đến từ một dạng bậc thấp hơn [@volterra1889b]. Đây là phát biểu mà ta gọi là bổ đề Poincaré. Mười năm sau, Poincaré phát biểu nó mà không chứng minh [@poincare1899]. Samelson kể lại câu chuyện này và lập luận rằng bổ đề nên mang tên Volterra [@samelson2001].

Năm 1899, Cartan viết các tích của vi phân với quy tắc $dx \, dy = -dy \, dx$. Trong cùng bài báo đó, ông định nghĩa biểu thức dẫn xuất $dA_1 \, dx_1 + \dots + dA_n \, dx_n$ của một 1-dạng [@cartan1899]. Năm 1901, ông định nghĩa đạo hàm của các dạng mọi bậc [@cartan1901]. Công thức tổng quát $\int_{\partial M} \omega = \int_M d\omega$ xuất hiện trong cuốn sách năm 1945 của Cartan [@cartan1945]. Katz mô tả con đường từ các định lý cổ điển đến công thức này [@katz1979].

Trong luận án năm 1931, de Rham chứng minh rằng trên một đa tạp đóng, một dạng đóng có tích phân trên mọi chu trình bằng 0 là khớp [@derham1931]. Ông cũng chứng minh rằng các tích phân trên các chu trình độc lập có thể nhận bất kỳ giá trị cho trước nào. Ngày nay kết quả này được gọi là định lý de Rham, và nó được phát biểu bằng đối đồng điều, một từ mà de Rham không dùng.

## Đi tiếp từ đây

Tập G4 Đa tạp định nghĩa các dạng trên đa tạp, chứng minh định lý Stokes cho các đa tạp có biên, và xây dựng đối đồng điều de Rham. Trong lý thuyết này, các dạng đóng modulo các dạng khớp đo các lỗ của một không gian, như @exr:df-annulus và @exr:df-sphere-not-exact cho thấy với mặt phẳng bỏ đi gốc tọa độ và không gian bỏ đi gốc tọa độ. Trong vật lý, trường điện từ là một 2-dạng $F$ trên không thời gian, và hai trong các phương trình Maxwell trở thành một phương trình duy nhất $dF = 0$.

## Sách khác

[@spivak1965, Chapter 4] là nguồn của @sec:df-stokes-cubes: sách định nghĩa các hình lập phương kỳ dị, các xích và biên của chúng, và chứng minh định lý Stokes cho các xích với cùng các bước. Sách cũng chứng minh bổ đề Poincaré bằng toán tử nón. [@munkres1991] phát triển các dạng trên $\mathbb{R}^n$ bằng các tensor thay phiên trước khi chuyển sang đa tạp. [@hubbard2015, Chapter 6] định nghĩa các dạng như các hàm của hình bình hành và liên hệ chúng với công, thông lượng và khối lượng, như trong @eq:df-grad-curl-div.

Trong Mathlib, một $k$-dạng trên một không gian định chuẩn $E$ là một ánh xạ `E → E [⋀^Fin k]→L[𝕜] F`, và đạo hàm ngoài là `extDeriv`. Bổ đề `extDeriv_extDeriv` là @thm:d-squared-zero, và `extDeriv_pullback` là @thm:pullback-commutes-d [@mathlib2026]. Với các 1-dạng trên một tập lồi, bổ đề Poincaré là `Convex.exists_forall_hasFDerivAt_of_fderiv_symmetric`.
