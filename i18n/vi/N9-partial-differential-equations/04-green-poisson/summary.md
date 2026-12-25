---
title: "Tóm tắt"
source: content/N9-partial-differential-equations/04-green-poisson/summary.md
source_hash: "4a8cf3d4"
translator: agent
reviewed_by: ""
---

- Hàm $\Phi$ là thế của một điện tích điểm $1$, với thông lượng $-1$ của $\nabla\Phi$ qua mỗi mặt cầu bao quanh điện tích đó (@def:pgn-phi, @ex:pgn-flux).
- Với $f$ thuộc lớp $C^1$ và triệt tiêu ở ngoài một hình cầu, thế vị Newton thuộc lớp $C^2$ và giải $-\Delta u = f$ (@thm:pgn-newtonian).
- Một hàm trơn được xác định bởi toán tử Laplace của nó trong $U$, cùng với các giá trị và các đạo hàm pháp tuyến của nó trên $\partial U$ (@thm:pgn-representation). Với hàm Green thì không cần các đạo hàm pháp tuyến (@def:pgn-green, @eq:pgn-green-solution).
- Hàm Green là duy nhất và không âm. Nó dương nếu $U$ liên thông, và nó đối xứng nếu nó trơn đến tận một biên trơn (@prop:pgn-symmetry).
- Các điện tích ảnh cho hàm Green của nửa không gian, của góc phần tư và của hình cầu (@prop:pgn-half-space, @ex:pgn-quarter-plane, @eq:pgn-ball-green).
- Tích phân Poisson giải bài toán Dirichlet trong một hình cầu với mỗi hàm biên liên tục (@thm:pgn-poisson-ball). Nghiệm là duy nhất và phụ thuộc liên tục vào dữ kiện (@thm:pgn-dirichlet-ball).
- Công thức này cho bất đẳng thức Harnack với các hằng số tốt nhất (@prop:pgn-harnack) và nguyên lý phản xạ (@prop:pgn-reflection). Phép biến đổi Kelvin hoán đổi phần trong và phần ngoài của một mặt cầu (@prop:pgn-kelvin).
- Cận trên đúng của mọi hàm điều hòa dưới nằm dưới dữ kiện là một hàm điều hòa (@thm:pgn-perron). Một hàm chắn làm cho một điểm biên trở thành chính quy (@lem:pgn-barrier).
- Bài toán Dirichlet có nghiệm với mọi dữ kiện liên tục khi và chỉ khi mọi điểm biên đều chính quy. Chỉ cần có một hình cầu ngoài tại mỗi điểm biên là đủ (@thm:pgn-regular).
- Một điểm biên cô lập và đầu mút của một cái gai mảnh không chính quy (@ex:pgn-punctured-ball, @ex:pgn-spine). Với $n \ge 3$, tiêu chuẩn Wiener quyết định mọi trường hợp (@rem:pgn-wiener).
- Các điện tích ở ngoài một miền cho một hàm điều hòa chính xác, và sai số trên biên chặn sai số ở bên trong (@alg:pgn-charges, @eq:pgn-error-bound).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Phi$ | thế của một điện tích điểm 1 tại gốc tọa độ | @sec:pgn-opening |
| $G(x, y)$ | hàm Green của một miền, với cực $x$ | @sec:pgn-representation |
| $h_x$ | hàm điều hòa có các giá trị của thế trên biên | @sec:pgn-representation |
| $\mathbb{R}^n_+$ | các điểm có tọa độ cuối cùng dương | @sec:pgn-half-space |
| $x^*$ | ảnh gương của $x$ qua mặt phẳng nơi tọa độ cuối cùng bằng 0 | @sec:pgn-half-space |
| $P(x, y)$ | nhân Poisson của nửa không gian | @sec:pgn-half-space |
| $\tilde x$ | điểm ảnh của $x$ qua một mặt cầu | @sec:pgn-ball |
| $K(x, y)$ | nhân Poisson của một hình cầu | @sec:pgn-ball |
| $\mathcal{K}u$ | biến đổi Kelvin của $u$ | @sec:pgn-consequences |
| $S_g$ | các hàm điều hòa dưới không vượt quá $g$ trên biên | @sec:pgn-perron |
| $u_g$ | nghiệm Perron ứng với dữ kiện $g$ | @sec:pgn-perron |
| $\operatorname{cap}(E)$ | điện dung của một tập compact $E$ | @sec:pgn-irregular |
