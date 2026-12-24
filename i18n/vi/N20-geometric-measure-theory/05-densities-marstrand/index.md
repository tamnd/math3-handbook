---
title: "Mật độ và định lý Marstrand"
source: content/N20-geometric-measure-theory/05-densities-marstrand/index.md
source_hash: "00a5f1bc"
translator: agent
reviewed_by: ""
---

Một hình cầu nhỏ quanh một điểm của một đường cong trơn chứa gần đúng độ dài $2r$. Một hình cầu nhỏ quanh một điểm của tập Cantor không tuân theo quy luật nào như vậy. @fig:mdns-opening cho thấy khối lượng của hình cầu chia cho $(2r)^s$, trong đó $s$ là số chiều của tập. Số này dao động mãi giữa hai giá trị. Không tập nào có số chiều này và có độ đo dương hữu hạn lại có giới hạn tại hầu hết mọi điểm.

::: figure fig:mdns-opening {fig=n20-mdns-opening width=0.95}
Thương $q(0, r) = \nu(\overline{B}(0, r))/(2r)^s$ của độ đo Cantor $\nu$ theo $\log r$. Trong mỗi chu kỳ, nó chạy giữa $4^{-s}$ và $2^{-s}$.
:::

Công cụ là một chiếc kính lúp cho các độ đo. Ở nửa sau, chính các cận cho khối lượng của các hình cầu cho biết một tập lớn đến đâu, và các hình chiếu của nó lớn đến đâu.

## Mục tiêu

Sau chương này bạn có thể:

- tính mật độ của các tập và độ đo tiếp xúc của các độ đo;
- chứng minh rằng một mật độ dương hữu hạn làm cho các độ đo tiếp xúc trở thành độ đo đều;
- chứng minh rằng một mật độ như vậy chỉ tồn tại khi số chiều là số nguyên;
- đưa ra một độ đo đều không phải là một mặt phẳng, và phát biểu định lý Preiss;
- dựng một độ đo có khối lượng nhỏ trên các hình cầu nhỏ, bằng bổ đề Frostman;
- tìm số chiều của một tập bằng năng lượng, và chứng minh rằng hầu hết mọi phép chiếu bảo toàn số chiều đó;
- nói được những gì đã biết về các hướng ngoại lệ và các tập Furstenberg.

## Kiến thức cần có

Từ N3: các tập của Hutchinson (@thm:cmap-hutchinson) và các không gian hàm khả li (@cor:sw-separable). Từ N6: định lý Tonelli và định lý Riesz (@thm:fub-tonelli, @thm:rmk-riesz), công thức bánh nhiều tầng (@prop:fub-layer-cake), và các độ đo sinh bởi hàm phân phối (@thm:omeas-stieltjes). Cũng từ N6: độ đo Hausdorff (@prop:haus-scaling, @prop:haus-countable-stability), các tập tự đồng dạng (@thm:haus-self-similar, @exr:haus-hausdorff) và nguyên lý phân bố khối lượng (@thm:haus-mass-distribution).

Từ Chương 1: mật độ (@def:hcov-density, @thm:hcov-density-comparison, @cor:hcov-density-bounds) với tập Cantor làm ví dụ (@ex:hcov-cantor-value, @exr:hcov-different-densities, @exr:hcov-cantor-densities). Cũng từ Chương 1: đạo hàm của các độ đo (@lem:hcov-derivative-bounds, @thm:hcov-differentiation, @cor:hcov-lebesgue-points) và giới hạn yếu-sao (@prop:hcov-weak-limits, @thm:hcov-weak-compactness). Từ Chương 3: diện tích của một đồ thị (@prop:arco-surfaces). Từ Chương 4, để làm ví dụ và để so sánh: @thm:rcfb-tangent, @pit:rcfb-factor, và tập bốn góc (@def:rcfb-four-corner, @thm:rcfb-four-corner).

Cách viết “Mục 5.4” và tương tự chỉ các mục của chương này, còn “Mục 4.6” chỉ một mục của Chương 4. Độ đo $\mathcal{H}^s$ và dung tích $\mathcal{H}^s_\infty$ có hằng số $\omega_s 2^{-s}$ của Chương 1. Hình cầu đóng là $\overline{B}(x, r)$, hình cầu mở là $B(x, r)$, và $\dim_H$ là số chiều Hausdorff. Giá $\operatorname{supp} \mu$ là tập các $x$ có $\mu(B(x, r)) > 0$ với mọi $r > 0$.
