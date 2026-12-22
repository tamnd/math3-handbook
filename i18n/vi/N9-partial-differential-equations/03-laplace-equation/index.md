---
title: "Phương trình Laplace: giá trị trung bình và nguyên lý cực đại"
source: content/N9-partial-differential-equations/03-laplace-equation/index.md
source_hash: "672a0a2e"
translator: agent
reviewed_by: ""
---

Một tấm kim loại hình vuông có một cạnh được giữ ở nhiệt độ $1$ và ba cạnh kia ở nhiệt độ $0$. Sau một thời gian dài, nhiệt độ không còn thay đổi nữa. Nhiệt độ ở tâm tấm là bao nhiêu? Không cần tính toán gì với chuỗi: nó bằng $\frac14$. @fig:plp-opening cho thấy toàn bộ tấm.

::: figure fig:plp-opening {fig=n9-plp-opening width=0.55}
Nhiệt độ dừng của một hình vuông có cạnh trên ở nhiệt độ $1$ và các cạnh kia ở nhiệt độ $0$. Các đường cong nối các điểm có cùng nhiệt độ. Ở tâm, nhiệt độ bằng $\frac14$, và không điểm nào bên trong nóng bằng cạnh trên hay lạnh bằng các cạnh kia.
:::

Nhiệt độ dừng là một nghiệm của phương trình Laplace. Các nghiệm của phương trình này là các hàm điều hòa. Chúng có một tính chất mà gần như mọi tính chất khác đều suy ra từ đó: giá trị tại một điểm bằng trung bình các giá trị trên mỗi mặt cầu quanh điểm đó. Vì vậy một hàm điều hòa không có điểm nóng nào bên trong. Nó được xác định bởi các giá trị trên biên. Nó có đạo hàm mọi cấp, và nó không thể dao động nhanh.

N5 đã chứng minh phần lớn các điều này trong mặt phẳng bằng các hàm chỉnh hình. Trong $\mathbb{R}^n$, tính chất giá trị trung bình thay thế vai trò của chúng. Phần lớn các chứng minh chỉ dùng trung bình và tập liên thông, nên chúng cũng đúng trên một lưới.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh tính chất giá trị trung bình trong $\mathbb{R}^n$, và dùng nó theo cả hai chiều;
- áp dụng nguyên lý cực đại trên các tập liên thông và trên các tập không liên thông;
- chứng tỏ rằng bài toán Dirichlet có nhiều nhất một nghiệm, và chặn nghiệm bằng các hàm bậc hai;
- chứng minh bổ đề Hopf, và dùng nó cho bài toán Neumann;
- đánh giá các đạo hàm của một hàm điều hòa qua độ lớn của hàm;
- so sánh các giá trị của một hàm điều hòa dương bằng bất đẳng thức Harnack;
- nhận ra một hàm điều hòa từ một đẳng thức tích phân;
- làm việc với các hàm điều hòa dưới và các nâng điều hòa của chúng;
- giải phương trình Laplace trên một lưới, với một chặn cho sai số.

## Kiến thức cần có

Từ N2 bạn cần công thức Taylor, thể tích $\omega_n$ của hình cầu đơn vị và định lý divergence (@thm:taylor-higher-order-rn, @thm:volume-ball, @thm:gauss-general). Từ N3 bạn cần các tập compact và các tập liên thông trong $\mathbb{R}^n$ (@thm:mcon-open-path-connected). Từ N6 bạn cần tọa độ cực, định lý hội tụ bị trội và các hàm làm trơn (@thm:cvar-polar, @thm:mct-dominated, @prop:lsp-mollify). N5 có các kết quả trong mặt phẳng (@thm:harm-mean-value, @thm:harm-dirichlet-disc). Chúng được dùng làm ví dụ, và không chứng minh nào dựa vào chúng, trừ khi văn bản nói rõ.

Trong chương này, $U$ là một tập mở trong $\mathbb{R}^n$ với $n \ge 2$, $\partial U$ là biên của nó, và $\nu$ là pháp tuyến đơn vị hướng ra ngoài. Ta viết $B(x, r)$ cho hình cầu mở và $\bar B(x, r)$ cho hình cầu đóng. Các hàm đều là hàm thực, trừ khi văn bản nói khác.
