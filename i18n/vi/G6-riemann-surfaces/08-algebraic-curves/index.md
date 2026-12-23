---
title: "Mặt Riemann compact là đường cong đại số"
source: content/G6-riemann-surfaces/08-algebraic-curves/index.md
source_hash: "0657043b"
translator: agent
reviewed_by: ""
---

Một đường cong xạ ảnh trơn là một mặt Riemann compact. Chương này chứng minh chiều ngược lại. Định lý Riemann-Roch cho đủ nhiều hàm phân hình để nhúng một mặt compact vào một không gian xạ ảnh (@fig:acrv-opening), và ảnh là tập các không điểm chung của một họ đa thức. Trường các hàm phân hình cũng xác định mặt. Vậy các mặt Riemann compact, các đường cong xạ ảnh trơn trên $\mathbb{C}$ và một lớp trường nhất định là ba dạng của cùng một lý thuyết.

::: figure fig:acrv-opening {fig=g6-acrv-opening width=1}
Một mặt giống $2$ và một phần ảnh của nó. (a) Mặt, xem như một đối tượng tôpô. (b) Các điểm thực của ảnh của $y^2 = x^5 - 1$ qua $(1 : x : x^2 : y)$, một đường cong trong không gian. Đường cong màu xám là hình chiếu của nó xuống mặt phẳng đáy, một cung của parabol gồm các điểm $(x, x^2)$.
:::

Mục 8.1 xem xét ba đường cong quen thuộc. Mục 8.2 nghiên cứu trường các hàm phân hình. Mục 8.3 nhúng $X$ bằng một ước có bậc lớn, và Mục 8.4 chứng minh rằng ảnh là một đường cong đại số trơn. Mục 8.5 cho thấy các mặt và các trường hàm xác định lẫn nhau. Mục 8.6 nghiên cứu ánh xạ chính tắc và giống của các đường cong phẳng, Mục 8.7 nghiên cứu luật nhóm trên các đường bậc ba. Các Mục 8.8 và 8.9 là các liên kết tới lý thuyết Galois và tới các đường cong eliptic.

## Mục tiêu

Sau chương này bạn có thể:

- tìm một phương trình đa thức giữa hai hàm phân hình, bằng tay và bằng gói Go `curves`;
- dùng số chiều để quyết định một ước có cho một phép nhúng hay không;
- giải thích vì sao ảnh của một mặt Riemann compact trong $\mathbb{P}^n$ được cho bởi các đa thức;
- chuyển từ các ánh xạ giữa các mặt sang các đồng cấu giữa các trường hàm và ngược lại;
- mô tả ánh xạ chính tắc của một mặt có giống ít nhất $2$, và phân biệt trường hợp siêu eliptic với các trường hợp còn lại;
- tìm giống của một đường cong phẳng từ bậc của nó và các số $\delta$ tại các điểm kỳ dị của nó;
- cộng các điểm trên một đường bậc ba trơn.

## Kiến thức cần có

Bạn cần các đường cong phẳng trơn (@def:rsurf-projective-curve), bậc của một ánh xạ (@thm:brc-degree), các mặt siêu eliptic (@def:brc-hyperelliptic) và mặt của một hàm đại số (@thm:brc-algebraic-function). Bạn cũng cần bậc của một vi phân (@thm:sdf-degree), ánh xạ của một hệ tuyến tính (@thm:divl-linear-system-map) và định lý Riemann-Roch cùng các hệ quả của nó (@thm:rroc-riemann-roch). Chỉ Mục 8.7 dùng Chương 7, cụ thể là định lý Abel (@thm:ajac-abel) và @thm:ajac-genus-one. Từ A2, bạn cần bậc của một mở rộng trường và công thức tháp (@thm:fld-tower), và từ A4 là các đa thức bất khả quy trên một trường các thương (@prop:pring-irreducible-over-fraction-field).
