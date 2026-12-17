---
title: Tóm tắt
source: content/G3-curves-and-surfaces/10-global-gauss-bonnet/summary.md
source_hash: "989f4cc3"
translator: agent
reviewed_by: ""
---

- Một miền chính quy là một tập compact có biên gồm hữu hạn đa giác cong rời nhau (@def:ggb-regular-region). Một phép tam giác phân cắt nó thành các tam giác chỉ gặp nhau tại một đỉnh hoặc một cạnh trọn vẹn, và mỗi cạnh trong nằm trong hai tam giác (@def:ggb-triangulation). Phép tam giác phân luôn tồn tại (@thm:ggb-triangulations-exist). Mặt xuyến có một phép tam giác phân dạng lưới với $m, n \ge 3$ và một phép tam giác phân với $7$ đỉnh.
- Đặc trưng Euler của một phép tam giác phân là $\chi = V - E + F$ (@def:ggb-euler-characteristic). Thêm một đỉnh bên trong một tam giác hoặc một cạnh không làm thay đổi nó (@thm:ggb-refinement). Một khối đa diện lồi có $V - E + F = 2$, theo chứng minh của Legendre bằng diện tích các đa giác cầu (@thm:ggb-euler-polyhedra).
- Với một miền chính quy, $\sum \int_{C_i} \kappa_g\,ds + \iint_R K\,dA + \sum \theta_l = 2\pi\chi(\mathcal{T})$ (@thm:ggb-gauss-bonnet-region). Với một mặt định hướng compact, $\iint_S K\,dA = 2\pi\chi(S)$ (@thm:ggb-gauss-bonnet). Vậy $\chi$ không phụ thuộc vào phép tam giác phân, và một vi phôi giữ nguyên nó (@thm:ggb-chi-invariant).
- Mỗi mặt vi phôi với mặt cầu có độ cong toàn phần $4\pi$, và mỗi mặt vi phôi với mặt xuyến có độ cong toàn phần $0$ và có những điểm với $K < 0$ (@prop:ggb-torus-total). Các miền được dán dọc theo các đường tròn trơn có đặc trưng Euler cộng lại (@lem:ggb-gluing), và mặt cầu có $k$ lỗ có $\chi = 2 - k$.
- Một mặt compact liên thông giống $g$, tức một mặt cầu có $g$ quai (@def:ggb-genus), có $\chi = 2 - 2g$ và $\iint K\,dA = 4\pi(1 - g)$ (@prop:ggb-genus-chi). Giống xác định mặt sai khác một vi phôi (@thm:ggb-classification). Nếu $K > 0$, thì $S$ vi phôi với mặt cầu (@prop:ggb-positive-sphere), và hai đường trắc địa đóng đơn bất kỳ cắt nhau (@prop:ggb-closed-geodesics-meet).
- Chỉ số của một không điểm cô lập của một trường vectơ là số vòng quấn của trường dọc theo một đường tròn nhỏ trong một bản đồ (@def:ggb-index), và nó không phụ thuộc vào đường tròn hay bản đồ (@prop:ggb-index-independent). Các chỉ số của một trường trên một mặt định hướng compact cộng lại bằng $\chi(S)$ (@thm:ggb-poincare-hopf). Vậy mỗi trường trên một mặt có $\chi \ne 0$, chẳng hạn mặt cầu, đều có một không điểm (@thm:ggb-hairy-ball), trong khi mặt xuyến có những trường không có không điểm nào.
- Các khuyết góc của một khối đa diện lồi cộng lại bằng $4\pi$ (@thm:ggb-descartes). Trên một lưới đóng chúng cộng lại bằng $2\pi(V - E + F)$ (@thm:ggb-discrete-gauss-bonnet). @alg:ggb-discrete đếm $V$, $E$, $F$ và các khuyết góc, và trên các lưới giống $0$ tới $3$ nó tìm được $\chi = 2, 0, -2, -4$ và các tổng $2\pi\chi$ sai khác sai số làm tròn.
