---
title: "Tóm tắt"
source: content/N9-partial-differential-equations/03-laplace-equation/summary.md
source_hash: "e6735815"
translator: agent
reviewed_by: ""
---

- Một hàm lớp $C^2$ điều hòa khi và chỉ khi giá trị tại mỗi điểm bằng trung bình trên mỗi mặt cầu quanh điểm đó có hình cầu đóng nằm trong tập (@thm:plp-mean-value). Một hàm liên tục có tính chất này thì điều hòa, và nó có đạo hàm mọi cấp (@thm:plp-converse).
- Các hàm điều hòa xuyên tâm là $A \log r + B$ khi $n = 2$ và $A r^{2-n} + B$ khi $n \ge 3$ (@prop:plp-radial). Các phép dời hình và phép co giãn biến hàm điều hòa thành hàm điều hòa (@prop:plp-rotation).
- Trên một tập mở liên thông, một hàm điều hòa có cực đại bên trong là hằng. Trên mỗi tập mở bị chặn, cực đại trên bao đóng nằm trên biên (@thm:plp-strong-maximum).
- Bài toán Dirichlet trên một tập bị chặn có nhiều nhất một nghiệm, và một sai số trong các giá trị biên không tăng lên (@cor:plp-uniqueness). Các hàm bậc hai chặn các nghiệm của $-\Delta u = f$ (@prop:plp-bound).
- Cho $u$ điều hòa, và cho một điểm biên có một hình cầu trong mà trên đó $u$ nhỏ hơn giá trị tại điểm này. Khi đó đạo hàm theo pháp tuyến hướng ra ngoài tại điểm đó dương, nếu nó tồn tại (@thm:plp-hopf). Vậy nghiệm của bài toán Neumann trên một tập liên thông là duy nhất sai khác một hằng số (@cor:plp-neumann).
- Các đạo hàm cấp $k$ của một hàm điều hòa $u$ tại $x$ không vượt quá $(nk/r)^k \max |u|$ (@prop:plp-gradient). Vậy các hàm điều hòa là giải tích (@prop:plp-analytic), các hàm điều hòa bị chặn trên $\mathbb{R}^n$ là hằng (@cor:plp-liouville), và giới hạn đều của các hàm điều hòa là điều hòa (@prop:plp-limits).
- Với $u \ge 0$ điều hòa, cực đại trên một tập con compact của một tập liên thông không vượt quá một hằng số nhân với cực tiểu (@thm:plp-harnack). Một dãy tăng hoặc hội tụ ở mọi nơi, hoặc không hội tụ ở đâu cả (@cor:plp-harnack-principle).
- Một hàm khả tích địa phương với $\int u \, \Delta\varphi \, dx = 0$ với mọi hàm thử là điều hòa, sau khi được sửa trên một tập có độ đo không (@thm:plp-weyl).
- Các hàm điều hòa dưới nằm dưới các trung bình của chúng (@def:plp-subharmonic). Cực đại của hai hàm điều hòa dưới và nâng trên một hình cầu lại là điều hòa dưới (@prop:plp-subharmonic-rules, @prop:plp-lift).
- Các phương trình năm điểm có một nguyên lý cực đại rời rạc, và sai số của chúng không vượt quá $M h^2/48$ nếu $|u_{xxxx}| \le M$ và $|u_{yyyy}| \le M$ (@prop:plp-five-point). Phương pháp giảm dư hội tụ khi $0 < \omega < 2$ (@prop:plp-relax).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $M_u(x, r)$ | trung bình của $u$ trên mặt cầu bán kính $r$ tâm $x$ | @sec:plp-mean-values |
| $\omega_n$ | thể tích của hình cầu đơn vị; mặt cầu đơn vị có diện tích bằng $n$ lần số này | @sec:plp-mean-values |
| $dS$ | độ đo mặt của một biên | @sec:plp-mean-values |
| $\partial_\nu u$ | đạo hàm theo hướng pháp tuyến đơn vị hướng ra ngoài | @sec:plp-hopf |
| $C_c^\infty(U)$ | các hàm trơn triệt tiêu ở ngoài một tập con compact của $U$ | @sec:plp-weyl |
| $r_x$ | một bán kính mà với mọi bán kính không vượt quá nó, $v(x)$ không vượt quá trung bình của $v$ | @sec:plp-subharmonic |
| $V$ | nâng điều hòa của $v$ trên một hình cầu | @sec:plp-subharmonic |
| $\Delta_h$ | toán tử Laplace năm điểm trên một lưới có bước $h$ | @sec:plp-discrete |
| $\omega$ | thừa số của phương pháp giảm dư | @sec:plp-discrete |
