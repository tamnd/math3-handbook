---
title: "Đường cong phẳng toàn cục: chỉ số quay, bất đẳng thức đẳng chu và định lý bốn đỉnh"
source: content/G3-curves-and-surfaces/02-global-plane-curves/index.md
source_hash: "ead557b9"
translator: agent
reviewed_by: ""
---

Ba đường cong đóng của @fig:gpc-opening là một đường elip, một đường hình số tám và một đường limaçon có một vòng trong. Hãy đi một vòng quanh mỗi đường và theo dõi phương của tiếp tuyến. Trên đường elip nó quay một vòng, trên đường hình số tám nó quay sang trái rồi sang phải một lượng bằng nhau, và trên đường limaçon nó quay hai vòng. Số vòng quay là chỉ số quay của đường cong. Nó là một số nguyên, nó không đổi khi đường cong biến dạng qua các đường cong đóng chính quy, và với một đường cong đóng đơn nó bằng $\pm 1$.

::: figure fig:gpc-opening {fig=g3-gpc-opening width=1.0}
Một đường elip, một đường hình số tám và đường limaçon $r = \frac12 + \cos t$, mỗi đường với vectơ tiếp tuyến đơn vị của nó tại một số điểm. Bên dưới mỗi đường cong, cùng các vectơ tiếp tuyến đó xuất phát từ một điểm, với độ dài tăng dần dọc theo đường cong, và một đường xoắn ốc nhạt nối đầu mút của mọi vectơ tiếp tuyến của nó. Vectơ tiếp tuyến quay một vòng trên đường elip, tổng cộng không quay vòng nào trên đường hình số tám, và quay hai vòng trên đường limaçon.
:::

Chương 1 xét một đường cong gần một điểm. Chương này xét một đường cong phẳng đóng như một tổng thể. Một đường cong phẳng có độ cong có dấu, và tích phân của nó trên một đường cong đóng đếm số vòng quay của tiếp tuyến. Với nó ta chứng minh định lý quay tiếp tuyến của Hopf và một dấu hiệu nhận biết tính lồi bằng dấu của độ cong. Sau đó là cận của Fenchel cho độ cong toàn phần của một đường cong trong không gian, bất đẳng thức đẳng chu và định lý bốn đỉnh. Mục cuối cùng tính chỉ số quay và tỉ số đẳng chu từ các điểm lấy mẫu.

## Mục tiêu

Sau chương này bạn có thể:

- tính độ cong có dấu của một đường cong phẳng với tham số bất kỳ, và dựng lại một đường cong từ độ cong có dấu của nó;
- chứng minh rằng một trường vectơ đơn vị liên tục dọc theo một đường cong có một hàm góc liên tục;
- định nghĩa và tính chỉ số quay của một đường cong đóng, và chứng minh rằng nó là một số nguyên;
- chứng minh định lý quay tiếp tuyến bằng ánh xạ cát tuyến, kể cả cho các đường cong có góc;
- chứng minh rằng một đường cong đóng đơn là lồi đúng khi độ cong có dấu của nó không đổi dấu, và rằng độ cong toàn phần của một đường cong đóng trong không gian ít nhất bằng $2\pi$;
- chứng minh bất đẳng thức đẳng chu $L^2 \ge 4\pi A$ và tìm các đường cong cho dấu bằng;
- chứng minh định lý bốn đỉnh cho các đường oval;
- tính chỉ số quay, diện tích và tỉ số đẳng chu từ các điểm lấy mẫu, và cho biết khi nào phép tính thất bại.

## Kiến thức cần có

Từ Chương 1 bạn cần [[curvature|độ cong]] của một đường cong cùng công thức của nó với tham số bất kỳ (@eq:scv-kappa-tau-any), các phép dời hình (@def:scv-rigid-motion) và cách dựng lại một đường cong từ độ cong của nó. Từ N2 bạn cần [[regular-curve|các đường cong chính quy]], [[arc-length|độ dài cung]] và các đường cong [[unit-speed|tốc độ đơn vị]], cùng độ cong có dấu của một đường cong phẳng (@eq:cur-signed-curvature). Bạn cũng cần [[closed-curve|các đường cong đóng]] và [[simple-closed-curve|các đường cong đóng đơn]], [[winding-number|số vòng quấn]] (@thm:winding-integer), [[jordan-curve-theorem|định lý đường cong Jordan]] (@thm:jordan-curve), [[greens-theorem|định lý Green]] và diện tích dưới dạng tích phân đường (@prop:area-line-integral), cùng [[convex-set|tập lồi]]. Từ N1 bạn cần định lý giá trị trung gian (@thm:intermediate-value) và [[uniform-continuity|tính liên tục đều]]. Từ A1 bạn cần [[orthogonal-matrix|các ma trận trực giao]].
