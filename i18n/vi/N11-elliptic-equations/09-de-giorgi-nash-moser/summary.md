---
title: "Tóm tắt"
source: content/N11-elliptic-equations/09-de-giorgi-nash-moser/summary.md
source_hash: "387c3bef"
translator: agent
reviewed_by: ""
---

- Với một ma trận $A$ chỉ bị chặn, đo được và eliptic, một nghiệm có thể thô như $r^\alpha \cos \theta$ với $\alpha = \sqrt{a_0 / a_1}$ (@prop:edg-sharp-exponent). Không có số mũ nào đúng cho mọi $A$ cùng một lúc.
- Bất đẳng thức Caccioppoli đúng cho $(u - k)_+$ tại mọi độ cao $k$ (@lem:edg-caccioppoli). Cùng với bất đẳng thức Sobolev, nó cho một hệ thức truy hồi $y_{j+1} \le K b^j y_j^{1+\beta}$, và $y_j \to 0$ nếu $y_0$ nhỏ (@lem:edg-fast-convergence). Vậy một nghiệm dưới bị chặn trên bởi một hằng số nhân với trung bình cấp $2$ của nó (@thm:edg-bounded).
- Một hàm có năng lượng hữu hạn phải trả giá cho mỗi bước từ mức này sang mức khác (@lem:edg-isoperimetric). Vậy nếu một nghiệm dưới $w$ thỏa mãn $w \le 1$, và $w \le 0$ trên một phần không quá nhỏ, thì $w \le 1 - \eta$ trong hình cầu nhỏ hơn (@lem:edg-oscillation).
- Mọi nghiệm yếu đều liên tục Hölder, và số mũ chỉ phụ thuộc vào $n$, $q$, $a_0$ và $a_1$ (@thm:edg-holder). Dao độ mất đi một phần cố định từ hình cầu này sang hình cầu tiếp theo.
- Một nghiệm trên $u \ge 0$ thỏa mãn $m_p(u, B_{R/2}) \le C \inf_{B_{R/2}} u$ với $0 < p < \frac{n}{n-2}$ (@thm:edg-weak-harnack), và một nghiệm $u \ge 0$ thỏa mãn $\max_K u \le C \min_K u$ (@thm:edg-harnack). Một nghiệm trên $\mathbb{R}^n$ bị chặn dưới là hằng số (@cor:edg-liouville).
- Nếu phần bù của $U$ chiếm một phần cố định của mỗi hình cầu nhỏ quanh mỗi điểm biên, thì các nghiệm có giá trị biên liên tục Hölder là liên tục Hölder trên $\bar U$ (@thm:edg-boundary). Các hàm riêng bị chặn trong mọi miền bị chặn (@prop:edg-eigenfunctions).
- Các nghiệm yếu của $\operatorname{div} \nabla G(\nabla u) = 0$ là trơn khi $G$ trơn và $a_0 I \le D^2 G \le a_1 I$ (@thm:edg-smooth).
- Hàm Green của mỗi $A$ nằm giữa hai bội của $|x - y|^{2-n}$, và các điểm biên chính quy trùng với các điểm biên chính quy của $\Delta$ (được phát biểu trong @sec:edg-green).
- Một hỗn hợp tuần hoàn ở quy mô nhỏ hoạt động như một ma trận hằng $\bar A$ (@prop:edg-homogenization). Nó nằm giữa trung bình điều hòa và trung bình cộng, và một bàn cờ của $a$ và $b$ cho $\sqrt{ab}$ (@prop:edg-checkerboard).
- Một chương trình giải cân bằng nhiệt với trung bình điều hòa trên các mặt hoạt động tốt với mọi cấu trúc (@alg:edg-oscillation, @alg:edg-cell).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $m_p(v, E)$ | trung bình cấp $p$ của một hàm $v$ trên tập $E$ | @eq:edg-mean |
| $\delta$ | số $1 - n/q$, trong đó $q$ là số mũ của dữ liệu | @sec:edg-bounded |
| $N_R$ | độ lớn của vế phải $f - \operatorname{div} F$ trên hình cầu bán kính $R$, không phụ thuộc vào tỉ lệ | @sec:edg-bounded |
| $\omega(r)$ | dao độ của một hàm trong hình cầu bán kính $r$, tức là cận trên đúng trừ đi cận dưới đúng của nó | @sec:edg-oscillation |
| $\chi$ | thừa số $n/(n - 2)$ giữa hai số mũ trong phép lặp Moser, là một số bất kỳ lớn hơn 1 khi $n = 2$ | @sec:edg-harnack |
| $\Phi_A$ | nghiệm cơ bản của $-\operatorname{div}(A \nabla u)$ với một ma trận hằng đối xứng $A$ | @sec:edg-green |
| $G_A(x, y)$ | hàm Green của toán tử $-\operatorname{div}(A \nabla u)$ | @sec:edg-green |
| $\operatorname{cap}_A(E)$ | điện dung của tập compact $E$ ứng với ma trận $A$, năng lượng nhỏ nhất của một hàm không nhỏ hơn 1 trên $E$ | @sec:edg-green |
| $p_t(x, y)$ | nhân nhiệt của toán tử $\operatorname{div}(A \nabla u)$ | @sec:edg-green |
| $H_{\mathrm{per}}^1$ | các hàm có chu kỳ 1 theo mỗi biến và thuộc $H^1$ của mỗi hình cầu | @sec:edg-homogenization |
| $\chi_e$ | phần hiệu chỉnh tuần hoàn của hàm tuyến tính $e \cdot y$ trong một ô của một hỗn hợp | @sec:edg-homogenization |
| $\bar A$ | hệ số thuần nhất hóa của một ma trận tuần hoàn $A$ | @sec:edg-homogenization |
