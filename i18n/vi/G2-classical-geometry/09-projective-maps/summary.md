---
title: Tóm tắt
source: content/G2-classical-geometry/09-projective-maps/summary.md
source_hash: "17feee60"
translator: agent
reviewed_by: ""
---

- Một phép biến đổi xạ ảnh là ánh xạ $[v] \mapsto [Av]$ của một ma trận khả nghịch (@def:pmap-projective-transformation). Hai ma trận cho cùng một ánh xạ khi và chỉ khi ma trận này là một bội của ma trận kia (@prop:pmap-pgl-kernel), nên các ánh xạ tạo thành $\mathrm{PGL}_3(F)$ (@def:pmap-pgl). Các ánh xạ afin là các ánh xạ xạ ảnh giữ nguyên đường thẳng ở vô cực (@prop:pmap-affine-maps).
- Bốn điểm, không có ba điểm nào nằm trên một đường thẳng, tạo thành một mục tiêu, và có đúng một ánh xạ xạ ảnh đưa một mục tiêu đến một mục tiêu khác (@thm:pmap-frame). Trên $\mathbb{R}$ mọi phép cộng tuyến đều là ánh xạ xạ ảnh (@thm:pmap-fundamental). Trên các trường khác, một tự đẳng cấu của trường có thể tham gia (@rem:pmap-semilinear).
- Tỉ số kép $(A, B; C, D)$ của bốn điểm trên một đường thẳng được các ánh xạ xạ ảnh giữ nguyên (@def:pmap-cross-ratio, @thm:pmap-cross-ratio-invariant). $24$ thứ tự cho sáu giá trị (@thm:pmap-six-values). Giá trị $-1$ định nghĩa hàng điểm điều hòa (@def:pmap-harmonic), và một tứ đỉnh toàn phần dựng được hàng điểm điều hòa (@prop:pmap-complete-quadrilateral).
- Các phép phối cảnh là ánh xạ xạ ảnh (@prop:pmap-perspectivity-projective). Ba điểm xác định một ánh xạ xạ ảnh giữa các đường thẳng (@thm:pmap-three-points), và mọi ánh xạ như vậy là tích của hai hoặc ba phép phối cảnh (@thm:pmap-perspectivity-product).
- Một cônic xạ ảnh là tập không điểm của một ma trận đối xứng khả nghịch (@def:pmap-projective-conic). Về mặt xạ ảnh, mọi cônic đều như nhau (@thm:pmap-conic-normal-form), và $[s : t] \mapsto [s^2 : st : t^2]$ tham số hóa một cônic (@prop:pmap-conic-parametrization). Hai chùm đường thẳng xạ ảnh vẽ nên một cônic (@thm:pmap-steiner).
- Đường đối cực của $[p]$ là $[Sp]$, và với điểm nằm trên cônic, nó là tiếp tuyến (@def:pmap-polar, @prop:pmap-polar-symmetry). Định lý Pascal đúng với sáu điểm của một cônic (@thm:pmap-pascal), và đối ngẫu của nó là định lý Brianchon (@thm:pmap-brianchon).
- @alg:pmap-four-points và @alg:pmap-cross-ratio tính toán trên $\mathbb{F}_p$, và các phép kiểm thử kiểm tra định lý Pascal trên mọi hình lục giác của cônic với $p = 7$ và $11$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathrm{PGL}_n(F)$ | nhóm tuyến tính xạ ảnh, $\mathrm{GL}_n(F)$ modulo các ma trận vô hướng | @sec:pmap-transformations |
| $(A, B; C, D)$ | tỉ số kép của bốn điểm trên một đường thẳng | @sec:pmap-cross-ratio |
| $\lvert x\, y \rvert$ | định thức của hai vectơ của một mặt phẳng trong một cơ sở | @sec:pmap-cross-ratio |
| $C_S$ | cônic $x^{\mathsf T} S x = 0$ | @sec:pmap-conics |
| $\operatorname{adj}(P)$ | ma trận phụ hợp, với $P \operatorname{adj}(P) = (\det P) I$ | @sec:pmap-compute |
