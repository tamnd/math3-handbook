---
title: "Biến phân bậc hai và định lý Bonnet-Myers"
source: content/../../../../../private/tmp/m3w-g3a-e7f2/g8c5/i18n/vi/G8-riemannian-geometry/07-second-variation/index.md
source_hash: "7b1e2125"
translator: agent
reviewed_by: ""
---

Trong chương này $R(X, Y)Z = \nabla_X \nabla_Y Z - \nabla_Y \nabla_X Z - \nabla_{[X, Y]} Z$, nên mặt cầu đơn vị có độ cong $+1$. Mỗi cung của một đường tròn lớn là một đường trắc địa. Nhưng nếu nó dài hơn nửa đường tròn, ta có thể đẩy phần giữa của nó sang một bên, và nó ngắn đi (@fig:svar-opening).

::: figure fig:svar-opening {fig=g8-svar-opening width=1.0}
(a) Một cung có độ dài $L = 4$ trên mặt cầu đơn vị, và ba đường cong có cùng hai đầu mút. Độ cao của mỗi đường cong so với cung là $\varepsilon \sin\frac{\pi t}{L}$, với $\varepsilon = 0.2$, $0.4$ và $0.6$. (b) Độ dài của chúng là $3.985$, $3.941$ và $3.872$, đánh dấu trên đồ thị của độ dài theo $\varepsilon$. Đường parabol nét đứt là phần khai triển đến cấp hai $4 - 0.383 \, \varepsilon^2$.
:::

Biến phân bậc nhất của độ dài bằng $0$ với mỗi đường trắc địa. Biến phân bậc hai thấy được sự khác nhau, và độ cong dương làm cho nó âm. Vậy độ cong dương giới hạn độ dài của các đường cong ngắn nhất, và cùng với đó là kích thước của không gian. Chương này chứng minh định lý của Bonnet và Myers: một đa tạp đầy đủ với $\operatorname{Ric} \ge (n-1)k > 0$ là compact, đường kính của nó không quá $\pi/\sqrt{k}$, và nhóm cơ bản của nó hữu hạn.

## Mục tiêu

Sau chương này, bạn có thể:

- tính biến phân bậc hai của năng lượng và của độ dài, kể cả khi hai đầu mút nằm trên các đa tạp con;
- dùng các điểm liên hợp để xác định xem đến đâu thì một đường trắc địa còn ngắn nhất so với các đường cong ở gần;
- tìm chỉ số của một đường trắc địa từ các điểm liên hợp của nó;
- tìm quỹ tích cắt của một điểm trong các không gian đơn giản, và dùng nó để mô tả đa tạp;
- chứng minh định lý của Bonnet và Myers, và dùng nó để loại trừ các mêtric;
- chứng minh các định lý của Synge và Frankel cho độ cong thiết diện dương;
- tính chỉ số và các điểm cắt bằng một chương trình.

## Kiến thức cần có

Từ Chương 2, bạn cần [[parallel-transport|phép vận chuyển song song]]. Từ Chương 3, bạn cần biến phân bậc nhất (@thm:rgeo-first-variation) và bổ đề Gauss (@thm:rgeo-gauss-lemma). Từ Chương 4, bạn cần [[sectional-curvature|độ cong thiết diện]], [[ricci-curvature|độ cong Ricci]] và dạng cơ bản thứ hai (@def:rcur-second-form). Từ Chương 5, bạn cần các [[jacobi-field|trường Jacobi]] và các [[conjugate-point-geodesic|điểm liên hợp]]. Từ Chương 6, bạn cần [[hopf-rinow-theorem|định lý của Hopf và Rinow]] (@thm:hori-hopf-rinow), các phủ, và vòng kín ngắn nhất của một lớp (@thm:hori-closed-geodesic). Từ G5, bạn cần nhóm cơ bản và phủ phổ dụng.
