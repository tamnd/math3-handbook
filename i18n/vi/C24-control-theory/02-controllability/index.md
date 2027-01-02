---
title: "Tính điều khiển được và điều kiện hạng Kalman"
source: content/C24-control-theory/02-controllability/index.md
source_hash: "4a569319"
translator: agent
reviewed_by: ""
---

Chương 1 đã hỏi một điều khiển có thể tới được những trạng thái nào. Với hệ tuyến tính $x' = Ax + Bu$ có $n$ biến trạng thái và $m$ đầu vào, chương này cho câu trả lời đầy đủ. Khi không có cận cho điều khiển, câu trả lời không phụ thuộc vào thời gian mà ta cho phép. Nó chỉ phụ thuộc vào hạng của một ma trận cỡ $n \times nm$, và ta có thể tính hạng này bằng tay hoặc bằng số học chính xác. Ví dụ mở đầu là một chiếc xe mang hai con lắc, và tiêu chuẩn hạng cho biết khi nào một lực đẩy duy nhất giữ thăng bằng được cả hai con lắc.

::: figure fig:ctrb-two-pendulums {fig=c24-ctrb-two-pendulums width=0.6}
Một chiếc xe với hai con lắc ngược có độ dài $\ell_1$ và $\ell_2$. Điều khiển $u$ là gia tốc của xe, còn $\theta_1$ và $\theta_2$ là góc của các thanh so với phương thẳng đứng.
:::

Trước hết chương tìm tập tới được bằng một ma trận Gram, tức là một tích phân của các ma trận, và tìm điều khiển có năng lượng nhỏ nhất. Sau đó chương chứng minh điều kiện hạng của Kalman và tiêu chuẩn vectơ riêng của Hautus. Chương tách mỗi hệ thành một phần mà ta điều khiển được và một phần mà ta không điều khiển được, và biến đổi một hệ có một đầu vào về một dạng chuẩn. Tiếp theo chương xét các hệ số thay đổi theo thời gian, các hệ phi tuyến gần một nghiệm, các điều khiển có cận, và cái giá của một thời gian ngắn.

## Mục tiêu

Sau chương này bạn có thể:

- tính tập tới được của một hệ tuyến tính, và tính điều khiển có năng lượng nhỏ nhất đưa một trạng thái tới một trạng thái khác;
- quyết định tính điều khiển được bằng hạng của $[B, AB, \dots, A^{n-1} B]$ và bằng hạng của $[\lambda I - A, B]$ tại các trị riêng;
- tách một cặp $(A, B)$ thành một phần điều khiển được và một phần mà không điều khiển nào tới được, và biến đổi một cặp điều khiển được có một đầu vào về dạng điều khiển được của nó;
- chứng minh tính điều khiển được trên một khoảng cho các hệ số thay đổi theo thời gian, và tính điều khiển được địa phương của một hệ phi tuyến gần một nghiệm;
- quyết định khi nào các điều khiển với $|u_i| \le 1$ đưa được mọi trạng thái về trạng thái đứng yên, và ước lượng năng lượng mà một thời gian ngắn đòi hỏi.

## Kiến thức cần có

Từ Chương 1 bạn cần các hệ điều khiển và các điều khiển chấp nhận được (@def:fbck-control-system, @def:fbck-admissible), các phương trình tuyến tính với dữ liệu khả tích và ma trận nghiệm chính (@prop:fbck-linear), và, cho @sec:ctrb-time-varying, ánh xạ điểm cuối (@thm:fbck-variational). Từ A1 và A2 bạn cần hạng, định lý Cayley-Hamilton (@thm:minp-cayley-hamilton), các không gian con cyclic và các ma trận đồng hành (@thm:rcf-cyclic-companion, @cor:rcf-cyclic-test), và dạng Jordan (@thm:jor-existence). Từ N4 bạn cần hàm mũ ma trận (@prop:lsys-exp-derivative) và các nghiệm dạng chuỗi lũy thừa của phương trình tuyến tính (@thm:frob-analytic). Từ N2 và N6 bạn cần định lý hàm ngược (@thm:inverse-function) và không gian $L^2$ (@thm:lsp-projection). @sec:ctrb-bounded tách các tập lồi như trong C4 (@prop:cvxs-disjoint-separation, @thm:cvxs-separation). @sec:ctrb-cost dùng phương trình Sylvester từ A2 (@cor:tp-sylvester), và một bài tập dùng định lý Weierstrass từ N1 (@thm:weierstrass-approximation).
