---
title: "Độ đo Radon và định lý biểu diễn Riesz"
source: content/N6-measure/12-riesz-representation/index.md
source_hash: "a8b5d2d9"
translator: agent
reviewed_by: ""
---

Một độ đo $\mu$ trên $\mathbb{R}$, hữu hạn trên các tập bị chặn, biến mỗi hàm liên tục $f$ bằng không ở ngoài một tập bị chặn thành một số $\int f \, d\mu$. Ánh xạ này tuyến tính, và nó $\ge 0$ trên các hàm $f \ge 0$. Chương này chứng minh điều ngược lại: mỗi ánh xạ như vậy đến từ đúng một độ đo thuộc một loại chính quy. Chứng minh tìm độ đo của một tập từ các giá trị của ánh xạ trên các hàm gần hàm chỉ thị của tập đó. @fig:rmk-opening làm điều này cho khoảng $[1, 2]$.

::: figure fig:rmk-opening {fig=n6-rmk-opening width=0.95}
Ánh xạ $\Lambda f = \int_0^3 f(x) \, dx + \frac12 f(2)$, là độ đo Lebesgue trên $[0, 3]$ cộng một khối lượng điểm $\frac12$ tại $2$ (vạch đứng). Bên trái: các hàm lều $T_h$ bằng $1$ trên $[1, 2]$ và bằng $0$ ở ngoài $(1 - h, 2 + h)$, với $h = \frac12, \frac14, \frac18$, và các hàm lều $t_h$ (nét đứt) bằng $0$ ở ngoài $[1 + h, 2 - h]$ và bằng $1$ trên $[1 + 2h, 2 - 2h]$, với $h = \frac18, \frac1{16}$. Bên phải: $\Lambda T_h = \frac32 + h$ và $\Lambda t_h = 1 - 3h$ với $h = 2^{-k}$, $k = 2, \dots, 10$. Chúng dần tới $\mu([1, 2]) = \frac32$ từ trên xuống và tới $\mu((1, 2)) = 1$ từ dưới lên.
:::

Các tập nằm trong một không gian Hausdorff compact địa phương, và các độ đo là các độ đo Radon (@sec:rmk-radon). Các hàm thử là các hàm liên tục có giá compact, chúng tồn tại nhờ bổ đề Urysohn (@sec:rmk-cc). Các ánh xạ là các phiếm hàm tuyến tính dương (@sec:rmk-functionals), và @sec:rmk-theorem chứng minh định lý. Trên $\mathbb{R}^n$ mọi độ đo hữu hạn trên các tập compact là một độ đo Radon, và các hàm liên tục trù mật trong $L^p$ (@sec:rmk-regularity). Hai mục cuối tìm đối ngẫu của không gian các hàm liên tục triệt tiêu tại vô cùng, cùng với sự hội tụ yếu của độ đo (@sec:rmk-dual), và các độ đo bất biến trên các nhóm (@sec:rmk-haar).

## Mục tiêu

Sau chương này bạn có thể:

- nói khi nào một độ đo Borel là một độ đo Radon, và kiểm tra định nghĩa trên các ví dụ;
- dựng các hàm liên tục có giá compact nằm giữa một tập compact và một tập mở, và các phân hoạch đơn vị;
- chứng minh định lý biểu diễn Riesz cho các phiếm hàm tuyến tính dương, và tìm độ đo của một phiếm hàm;
- chứng tỏ rằng một độ đo trên $\mathbb{R}^n$ hữu hạn trên các tập compact là chính quy, và xấp xỉ các hàm $L^p$ bằng các hàm liên tục;
- phát biểu đối ngẫu của $C_0(X)$, kiểm tra sự hội tụ yếu của độ đo, và tìm các độ đo bất biến trên các nhóm.

## Kiến thức cần có

Từ G1 bạn cần các không gian compact địa phương, compact hóa một điểm, các không gian chuẩn tắc, bổ đề Urysohn và các phân hoạch đơn vị (@def:tcpt-locally-compact, @thm:tcpt-one-point, @thm:sax-compact-normal, @thm:ury-urysohn, @thm:ury-partition). Từ N3 bạn cần định lý biểu diễn Riesz trên $C[a, b]$ (@thm:bv-riesz). Từ tập này bạn cần định lý Carathéodory, tính chính quy của độ đo Lebesgue, các định lý hội tụ, các không gian $L^p$ và các độ đo có dấu (@thm:omeas-caratheodory, @thm:omeas-regularity, @thm:mct-monotone, @thm:mct-dominated, @thm:lsp-dense, @def:radn-signed).
