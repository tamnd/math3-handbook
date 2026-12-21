---
title: Cực trị
source: content/N2-multivariable-calculus/07-extrema/index.md
source_hash: "fc8f9d0a"
translator: agent
reviewed_by: ""
---

Một hàm nhiều biến đạt giá trị lớn nhất và nhỏ nhất của nó ở đâu? Với một biến, ta tìm các điểm có $f' = 0$, và dấu của $f''$ phân biệt cực tiểu với cực đại. Với nhiều biến, gradient thay cho $f'$, và ma trận Hesse của Chương 6 thay cho $f''$. Điều mới là điểm yên ngựa: một điểm tại đó mặt đất bằng phẳng, nhưng hàm số tăng theo một số hướng và giảm theo các hướng khác. @fig:ext-critical-points cho thấy một cực tiểu, một cực đại và hai điểm yên ngựa trên cùng một mặt.

::: figure fig:ext-critical-points {fig=n2-critical-points width=0.95}
Hàm $x^3 - 3x + y^3 - 3y$ trên $[-2, 2]^2$. (a) Đồ thị, co theo chiều cao với tỉ lệ $1/4$, cùng bốn điểm tới hạn. (b) Các đường mức. Gần cực tiểu $(1, 1)$ và cực đại $(-1, -1)$ chúng là các đường cong đóng bao quanh điểm đó. Qua hai điểm tới hạn còn lại có đường mức $f = 0$ đi qua, và đường mức này tự cắt tại đó.
:::

Trước hết chương này tìm các ứng viên: tại một cực trị nằm ở điểm trong, gradient bằng không. Sau đó dạng toàn phương của ma trận Hesse, mà tính xác định là một chủ đề của A1, trong phần lớn các trường hợp quyết định đó là cực tiểu, cực đại hay điểm yên ngựa, và ta xét các trường hợp suy biến bằng tay. Trên một tập compact, ta tìm giá trị lớn nhất và giá trị nhỏ nhất trong số các điểm tới hạn và trên biên. Hai ứng dụng kết thúc chương: bình phương tối thiểu, nơi giải tích lại cho ta hệ phương trình chuẩn, và các hàm lồi, mà phương pháp hạ gradient cực tiểu hóa từng bước một.

## Mục tiêu

Sau chương này bạn có thể:

- tìm các điểm tới hạn của một hàm nhiều biến;
- xác định một ma trận đối xứng là xác định dương, xác định âm, không xác định dấu hay nửa xác định;
- phân loại các điểm tới hạn bằng tiêu chuẩn đạo hàm cấp hai, và bằng tiêu chuẩn định thức khi có hai biến;
- nhận ra các điểm yên ngựa và các điểm tới hạn suy biến, và xét các điểm suy biến bằng tay;
- tìm giá trị lớn nhất và nhỏ nhất toàn cục của một hàm liên tục trên một tập compact;
- suy ra hệ phương trình chuẩn của bình phương tối thiểu bằng giải tích;
- nhận ra các hàm lồi, và cực tiểu hóa chúng bằng phương pháp hạ gradient.

## Kiến thức cần có

Từ Chương 2 bạn cần các tập compact và định lý giá trị lớn nhất nhỏ nhất (@def:compact-rn, @thm:extreme-value-rn) cùng các tập lồi (@sec:top-connected). Từ Chương 4 bạn cần gradient và hướng tăng nhanh nhất của nó (@def:gradient, @thm:gradient-steepest). Từ Chương 6 bạn cần ma trận Hesse và công thức Taylor cấp hai (@def:hessian, @thm:taylor-second-order-rn). Từ N1 bạn cần các cực trị địa phương và quy tắc Fermat (@def:local-maximum, @thm:fermat-extremum), tiêu chuẩn đạo hàm cấp hai (@thm:second-derivative-test) và các hàm lồi (@def:convex-function). Từ A1 bạn cần các ma trận xác định dương (@def:positive-definite, @thm:positive-definite-tests) và hệ phương trình chuẩn (@thm:normal-equations).
