---
title: "Đường trắc địa"
source: content/G3-curves-and-surfaces/08-geodesics/index.md
source_hash: "85805326"
translator: agent
reviewed_by: ""
---

Trên mặt phẳng, các đường thẳng là những đường đi ngắn nhất, và một chiếc xe giữ thẳng tay lái sẽ chạy theo một đường thẳng. Trên một mặt cong không có đường thẳng, nhưng cách mô tả thứ hai vẫn có nghĩa. Một đường cong có gia tốc không có phần nào nằm dọc theo mặt thì không rẽ khi nhìn từ trên mặt. Một đường cong như vậy là một đường trắc địa. Các đường tròn lớn của mặt cầu là đường trắc địa, và các đường đinh ốc của mặt trụ cũng vậy. @fig:geo-opening cho thấy các đường trắc địa của một mặt xuyến, cùng xuất phát từ một điểm.

::: figure fig:geo-opening {fig=g3-geo-opening width=1.0}
Mười hai đường trắc địa của mặt xuyến với $A = 2$ và $R = 0.8$, có độ dài $4.5$, đi từ điểm $\mathbf{p} = \mathbf{x}(0, 0.6)$ theo các hướng cách đều nhau về góc. Có đường chạy qua đỉnh của ống, có đường vòng phía ngoài và có đường đi qua lỗ. Máy tính tìm chúng từ phương trình đường trắc địa, như trong @sec:geo-numeric.
:::

Phần tiếp xúc của đạo hàm của một trường vectơ dọc theo một đường cong là đạo hàm hiệp biến. Công thức của nó chỉ cần các ký hiệu Christoffel của Chương 7, nên nó là nội tại. Với nó ta mang một vectơ tiếp xúc dọc theo một đường cong mà không làm nó quay, và ta thấy rằng một vectơ được mang quanh một đường cong đóng không nhất thiết trở về chính nó. Đường trắc địa là những đường cong có vận tốc được mang theo cách này. Qua mỗi điểm có đúng một đường trắc địa theo mỗi hướng, và trên một mặt tròn xoay hệ thức Clairaut cho một tích phân đầu của phương trình của chúng. Các đường trắc địa đi từ một điểm cho ánh xạ mũ và tọa độ cực trắc địa, trong đó $E = 1$ và $F = 0$. Với chúng ta chứng minh rằng đường trắc địa là những đường cong ngắn nhất giữa các điểm gần nhau. Độ cong Gauss đo một đường tròn trắc địa nhỏ ngắn hơn một đường tròn của mặt phẳng bao nhiêu, và một mặt có $K = 0$ đẳng cự địa phương với mặt phẳng.

## Mục tiêu

Sau chương này bạn có thể:

- tính đạo hàm hiệp biến của một trường tiếp xúc dọc theo một đường cong bằng các ký hiệu Christoffel, và vận chuyển một vectơ dọc theo một đường cong;
- tách độ cong của một đường cong trên mặt thành độ cong trắc địa và độ cong pháp tuyến, và tính độ cong trắc địa bằng công thức Liouville;
- viết phương trình đường trắc địa trong một bản đồ, chứng minh rằng đường trắc địa tồn tại và duy nhất, và tìm các đường trắc địa của mặt phẳng, mặt cầu và mặt trụ;
- dùng hệ thức Clairaut để mô tả các đường trắc địa của một mặt tròn xoay;
- định nghĩa ánh xạ mũ và tọa độ cực trắc địa, và chứng minh bổ đề Gauss;
- chứng minh rằng đường trắc địa là những đường cong ngắn nhất một cách địa phương, và rằng các đường cong ngắn nhất là đường trắc địa;
- liên hệ độ cong Gauss với độ dài và diện tích của các đường tròn trắc địa nhỏ, và chứng minh rằng $K = 0$ làm cho một mặt đẳng cự địa phương với mặt phẳng;
- tính các đường trắc địa, bắn để tìm một đường trắc địa giữa hai điểm, và vận chuyển vectơ bằng phương pháp Runge-Kutta.

## Kiến thức cần có

Bạn cần dạng cơ bản thứ nhất, độ dài của đường cong và các phép đẳng cự địa phương (@def:ffm-first-fundamental-form, @def:ffm-length, @thm:ffm-isometry-criterion) từ Chương 4, và độ cong pháp tuyến (@def:gmap-normal-curvature) từ Chương 5. Từ Chương 7 bạn cần các ký hiệu Christoffel (@def:egr-christoffel, @prop:egr-christoffel-formulas), độ cong trong tọa độ trực giao (@thm:egr-orthogonal) và mặt trừu tượng (@def:egr-abstract-metric). Từ Chương 1 bạn cần định lý Picard và Lindelöf cho hệ phương trình (@thm:scv-picard-lindelof) và các hệ tuyến tính (@thm:scv-linear-ode), và từ Chương 3 định lý hàm ngược trên mặt (@thm:rsf-inverse-function). Từ N2 bạn cần [[surface-of-revolution|mặt tròn xoay]], [[arc-length|độ dài cung]] và [[frenet-frame|hệ khung Frenet]], và từ N1 [[newton-method|phương pháp Newton]].
