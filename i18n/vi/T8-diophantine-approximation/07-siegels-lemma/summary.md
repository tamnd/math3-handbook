---
title: "Tóm tắt"
source: content/T8-diophantine-approximation/07-siegels-lemma/summary.md
source_hash: "88af79f1"
translator: agent
reviewed_by: ""
---

- Với một số đại số $\alpha$ bậc $n$, các số mũ của Liouville, Thue, Siegel, Dyson và Roth là $n$, $\frac n2 + 1$, $\min_s(\frac n{s+1} + s)$, $\sqrt{2n}$ và $2$ (@prop:dsie-liouville, @thm:dsie-thue, @thm:dsie-dyson).
- Các nghiệm nguyên của $Ax = 0$ lập thành một dàn có đối thể tích $\sqrt{\det(AA^{\mathsf T})}/D$ (@prop:dsie-kernel-lattice). Có $N - M$ nghiệm độc lập mà tích các độ dài không quá $c(N)$ lần đối thể tích này (@thm:dsie-siegel). Bombieri và Vaaler thay $c(N)$ bằng $1$ (@thm:dsie-bombieri-vaaler).
- Chỉ số gán các trọng số khác nhau cho cấp theo $x$ và cấp theo $y$. Chỉ số của một tích là tổng các chỉ số (@prop:dsie-index-rules).
- Đa thức của Thue $P_0(x) - yP_1(x)$ có bậc khoảng $\frac n2m$ và các hệ số không quá $c^m$, và $P(x, \alpha)$ có không điểm cấp $m$ tại $\alpha$ (@prop:dsie-thue-polynomial).
- Định thức $P_0P_1' - P_0'P_1$ khác không. Vì vậy, theo bổ đề Gauss, một đạo hàm cấp thấp của $P$ khác không tại hai phân số (@lem:dsie-nonvanishing).
- Một nghiệm lớn loại trừ các nghiệm lớn hơn nó rất nhiều (@prop:dsie-two-solutions). Vì vậy, số nghiệm có một cận hữu hiệu, nhưng chứng minh không cho cận nào về độ lớn của chúng (@cor:dsie-count, @lem:dsie-gap).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $H(P)$ | giá trị tuyệt đối lớn nhất của một hệ số của đa thức $P$ có hệ số nguyên | @sec:dsie-opening |
| $c(\alpha)$ | hằng số trong cận Liouville cho một số đại số $\alpha$ | @sec:dsie-opening |
| $\lvert x\rvert_2$ | độ dài Euclid của một vectơ $x$ | @sec:dsie-siegel |
| $c(N)$ | hằng số trong bổ đề Siegel với các cực tiểu liên tiếp | @sec:dsie-siegel |
| $V_r$ | thể tích của hình cầu đơn vị trong $\mathbb{R}^r$ | @sec:dsie-siegel |
| $d_K$ | biệt thức của trường số $K$ | @sec:dsie-siegel |
| $\partial_{ij}P$ | đạo hàm chia cấp $(i, j)$ của một đa thức $P$ | @sec:dsie-index |
| $i_{(d;\beta)}(P)$ | chỉ số của một đa thức $P$ tại điểm $\beta$ với các trọng số $1/d_1$ và $1/d_2$ | @sec:dsie-index |
| $\operatorname{ind}P$ | chỉ số của một đa thức $P$ tại một điểm, với các trọng số cho trước của các biến | @sec:dsie-index |
| $W$ | định thức $P_0P_1' - P_0'P_1$ | @sec:dsie-wronskian |
| $V_m(t)$ | thể tích của phần của $[0, 1]^m$ trong đó tổng các tọa độ không quá $t$ | @sec:dsie-more |
