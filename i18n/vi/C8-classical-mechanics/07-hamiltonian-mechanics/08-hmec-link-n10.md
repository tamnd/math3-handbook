---
title: "Các ánh xạ bảo toàn diện tích của N10"
source: content/C8-classical-mechanics/07-hamiltonian-mechanics/08-hmec-link-n10.md
source_hash: "7df9d873"
translator: agent
reviewed_by: ""
---

N10 nghiên cứu các ánh xạ của mặt phẳng giữ nguyên diện tích. Mục này cho thấy các dòng của chương này cho những ánh xạ như vậy như thế nào.

## Các ánh xạ bảo toàn diện tích {#sec:hmec-link-n10-maps link=N10}

Với một bậc tự do, dòng $\Phi_t$ trong một thời gian cố định là một ánh xạ bảo toàn diện tích theo nghĩa của @def:apm-area-preserving. @lem:apm-flow-omega là phần 1 của @thm:hmec-liouville trong $\mathbb{R}^{2n}$ cho một $H$ không chứa $t$. Các ma trận $X$ với $X^{\mathsf T}JX = J$ là [[symplectic-matrix|các ma trận symplectic]] của @def:apm-symplectic-matrix. Nếu $H$ phụ thuộc $t$ với chu kỳ $\tau$, thì ánh xạ $\Phi_{\tau,0}$ cũng giữ nguyên diện tích, và các lần lặp của nó cho trạng thái sau mỗi chu kỳ.

Một nguồn quan trọng hơn là một hệ có hai bậc tự do. Không gian pha của nó có số chiều $4$, và mỗi mức của $H$ có số chiều $3$. Một mặt trong mức này mà các chuyển động cắt qua cho một ánh xạ: đi theo một chuyển động từ một lần cắt đến lần cắt tiếp theo. Theo @thm:apm-poincare-section ánh xạ này giữ nguyên diện tích $dq_2\,dp_2$. Vậy một bức tranh trong mặt phẳng cho thấy toàn bộ hệ ở một năng lượng. Với con lắc cầu, hằng số $p_\varphi$ đặt các điểm của ánh xạ này lên những đường cong. Với phần lớn các hệ có hai bậc tự do không có hằng số thứ hai, và các điểm có thể lấp đầy các miền.

N10 chứng minh @thm:apm-recurrence cho các ánh xạ như vậy, theo cùng cách như ở đây, và @prop:apm-no-attractor: không điểm nào có thể hút các điểm lân cận của nó. Chương của N10 về các trung bình đòi hỏi nhiều hơn một lần quay lại. Nó hỏi một trạng thái ở trong mỗi miền bao nhiêu phần của thời gian (@sec:erg-recurrence và các mục trước nó). Câu hỏi này là điểm khởi đầu của cơ học thống kê.
