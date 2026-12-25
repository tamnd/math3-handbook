---
title: "Tóm tắt"
source: content/T8-diophantine-approximation/04-lindemann-weierstrass/summary.md
source_hash: "b090b0e8"
translator: agent
reviewed_by: ""
---

- Với các $\alpha_i$ đại số phân biệt, các số $e^{\alpha_i}$ độc lập tuyến tính trên $\overline{\mathbb{Q}}$ (@thm:dlwt-linear). Với các $\alpha_i$ đại số độc lập tuyến tính trên $\mathbb{Q}$, chúng độc lập đại số (@thm:dlwt-independence). Hai cách phát biểu tương đương (@prop:dlwt-equivalent).
- Các tổng hình thức của các hàm mũ tạo thành một vành không có ước của không (@lem:dlwt-no-zero-divisors), nhờ một thứ tự trên $\mathbb{C}$ tương thích với phép cộng (@lem:dlwt-order).
- Hai tích trên các liên hợp biến một hệ thức thành một hệ thức đầy đủ, với các hệ số nguyên bằng nhau trên các số mũ liên hợp (@prop:dlwt-reduction).
- Các tích phân Hermite cho các số $J_i$ nhỏ (@lem:dlwt-small). Khi có một hệ thức, tích của chúng là một số nguyên chia hết cho $((p-1)!)^n$, và nó khác không với một số nguyên tố $p$ lớn (@prop:dlwt-product).
- Một tổng các hàm mũ với dữ kiện đại số chỉ là số đại số khi không còn số mũ nào ngoài $0$ (@prop:dlwt-decide). Vậy $\exp$, $\sin$, $\cos$, $\tan$ và $\log$ có giá trị siêu việt tại các điểm đại số, trừ các ngoại lệ $0$ và $1$ (@cor:dlwt-functions).
- Định lý của Siegel và Shidlovskii, ở đây chỉ được phát biểu, làm điều tương tự với các hàm $E$ (@thm:dlwt-siegel-shidlovskii).
- Giả thuyết Schanuel (@rem:dlwt-schanuel) chứa định lý. Nó sẽ cho sự độc lập đại số của $e$ và $\pi$ (@prop:dlwt-conditional).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $[\alpha]$ | hàm mũ hình thức với số mũ $\alpha$ | @sec:dlwt-ring |
| $\mathcal{E}$ | vành các tổng hình thức $\sum\beta_i[\alpha_i]$ | @sec:dlwt-ring |
| $\operatorname{ev}$ | giá trị $\operatorname{ev}(A) = \sum\beta_ie^{\alpha_i}$ của một tổng hình thức $A$ | @sec:dlwt-ring |
| $z \prec w$ | thứ tự trên $\mathbb{C}$ theo phần thực, rồi theo phần ảo | @sec:dlwt-ring |
| $A^\sigma$, $B_\rho$ | một tự đẳng cấu tác động lên các hệ số của $A$, một tự đẳng cấu tác động lên các số mũ của $B$ | @sec:dlwt-reduction |
| $f_i$, $F_i$ | đa thức phụ trợ của $\alpha_i$ và tổng các đạo hàm của nó | @sec:dlwt-integrals |
| $I_i(t)$, $J_i$ | tích phân Hermite của $f_i$, và $\sum_k\beta_kI_i(\alpha_k)$ | @sec:dlwt-integrals |
| $D_i$, $D$ | tích của $l\alpha_i - l\alpha_k$ trên $k \neq i$, và tích của mọi $D_i$ | @sec:dlwt-integrals |
