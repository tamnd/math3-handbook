---
title: "Dòng và ánh xạ: quỹ đạo, điểm bất động và điểm tuần hoàn"
source: content/N10-dynamical-systems/01-orbits/index.md
source_hash: "5bee4422"
translator: agent
reviewed_by: ""
---

Lấy một quần thể côn trùng sinh sản mỗi năm một lần, và gọi $x_n$ là kích thước của nó trong năm $n$, tính theo tỉ lệ của kích thước lớn nhất mà môi trường sống cho phép. Một mô hình đơn giản nói rằng $x_{n+1} = \mu x_n (1 - x_n)$, với một tốc độ tăng trưởng $\mu$. Trong @fig:orb-opening, tốc độ $2.8$ cho một quần thể ổn định dần, và tốc độ $3.3$ cho một quần thể luân phiên giữa một năm tốt và một năm xấu. Tốc độ $3.9$ cho một quần thể không bao giờ ổn định và không thể dự đoán được xa về sau, dù quy tắc không chứa yếu tố ngẫu nhiên nào. Làm sao một công thức lại làm được cả ba điều đó?

::: figure fig:orb-opening {fig=n10-orb-opening panels=3 width=1.0}
Các quỹ đạo của ánh xạ logistic $f_\mu(x) = \mu x (1 - x)$ từ $x_0 = 0.2$, vẽ thành các điểm $(n, x_n)$ với $0 \le n \le 40$. (a) Với $\mu = 2.8$, quỹ đạo dần tới điểm bất động $9/14 = 0.6429$. (b) Với $\mu = 3.3$, nó dần tới chu trình $2$ điểm $\{0.4794, 0.8236\}$. (c) Với $\mu = 3.9$, nó không có quy luật nào, và quỹ đạo của $0.2 + 10^{-10}$ cách nó hơn $0.3$ tại một bước $n \le 40$ nào đó.
:::

Chương này dựng ngôn ngữ để đặt được câu hỏi đó. Một ánh xạ $f$ được áp dụng lặp đi lặp lại, và quỹ đạo của một điểm là dãy các ảnh của nó. Ta tìm các điểm bất động và các điểm tuần hoàn, quyết định từ đạo hàm xem các quỹ đạo gần đó có tiến lại gần chúng không, và vẽ các quỹ đạo trên đồ thị của ánh xạ. Hai ánh xạ khác nhau bởi một phép đổi tọa độ là liên hợp, và chúng có cùng các quỹ đạo; vì vậy ánh xạ lều, ánh xạ logistic với $\mu = 4$ và ánh xạ nhân đôi có chung các điểm tuần hoàn. Trên đường tròn, các phép quay cho thấy những quỹ đạo trù mật đầu tiên. Mục cuối nối các ánh xạ với các dòng của N4 qua ánh xạ Poincaré, và trình bày kế hoạch của cuốn sách.

## Mục tiêu

Sau chương này bạn có thể:

- lặp một ánh xạ, và mô tả các quỹ đạo thuận và quỹ đạo ngược, các tập bất biến và các tập giới hạn $\omega$ của nó;
- tìm các điểm tuần hoàn của một ánh xạ và chu kỳ nguyên tố của chúng, và đếm các điểm tuần hoàn của ánh xạ nhân đôi và của ánh xạ lều từ đồ thị của chúng;
- vẽ biểu đồ mạng nhện, và quyết định từ $|f'(p)|$ xem một điểm bất động hay một chu trình là hút hay đẩy, có chứng minh;
- xử lý các điểm bất động trung hòa bằng khai triển Taylor, như với $x + x^2$ và $\sin x$;
- chứng minh rằng một phép liên hợp giữ nguyên các quỹ đạo, các chu kỳ, các tập giới hạn và các điểm hút, và dùng phép liên hợp giữa ánh xạ lều và ánh xạ logistic;
- nâng một ánh xạ đường tròn, tính bậc của nó, và chứng minh rằng mọi quỹ đạo của một phép quay vô tỉ đều trù mật;
- dựng ánh xạ Poincaré của một quỹ đạo tuần hoàn trong $\mathbb{R}^n$, và phép treo của một phép đồng phôi.

## Kiến thức cần có

Từ N1 bạn cần các điểm bất động của một phép lặp (@cor:num-local-fixed-point) và phương pháp Newton. Từ N4 bạn cần dòng, quỹ đạo và tập bất biến (@def:exu-flow, @def:exu-orbit, @def:exu-invariant), tính khả vi của dòng (@thm:dep-differentiable), góc liên tục (@lem:phpl-lift), tập giới hạn (@def:pbt-omega-limit, @thm:pbt-limit-set) và ánh xạ Poincaré trong mặt phẳng (@def:pbt-poincare-map). Từ N3 bạn cần không gian mêtric và định lý hàm ẩn (@thm:bder-implicit-function). Các phép lặp của một hàm là các phép lặp của S17.
