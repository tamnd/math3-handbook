---
title: "Tóm tắt"
source: content/T4-elliptic-curves/12-bsd-modularity/summary.md
source_hash: "f52edd05"
translator: agent
reviewed_by: ""
---

- Các tích $\prod_{p \le X} N_p/p$ tăng như $(\log X)^r$, với $r$ là hạng (@eq:bsdm-heuristic, @alg:bsdm-ap, @alg:bsdm-partial-product).
- Tại một số nguyên tố xấu, rút gọn là nhân tách, nhân không tách hoặc cộng, với $a_p = 1, -1, 0$. Độ dẫn ghi lại điều này (@def:bsdm-conductor).
- Các nhân tử địa phương cho một tích Euler $L(E, s)$ hội tụ khi $\operatorname{Re} s > 3/2$ (@prop:bsdm-local-factor, @def:bsdm-l-function, @prop:bsdm-convergence). Nó thác triển được, với một phương trình hàm có dấu $w(E)$ (@thm:bsdm-continuation).
- Hạng giải tích là cấp của không điểm tại $s = 1$, và $w(E) = (-1)^{r_{\mathrm{an}}}$ (@def:bsdm-analytic-rank). Giả thuyết nói rằng hạng bằng $r_{\mathrm{an}}$, và dự đoán $L^{(r)}(E, 1)/r!$ từ Ш, $\Omega_E$, $R_E$, các $c_p$ và phần xoắn (@eq:bsdm-strong).
- Các chuỗi hội tụ nhanh tính được $L^{(r)}(E, 1)/r!$ (@alg:bsdm-l-value). Với 37a, $L'(E, 1) = \Omega_E\hat{h}(P)$ chính xác đến mười chữ số (@prop:bsdm-37-check).
- Các dạng modula và các dạng cusp trọng số 2 cho $\Gamma_0(N)$ có các khai triển $q$ (@def:bsdm-modular-form, @def:bsdm-cusp-form). Dạng cusp mức 11 có các hệ số của $y^2 + y = x^3 - x^2$, được kiểm tra với $n < 100$ (@prop:bsdm-level-11).
- Mọi đường cong eliptic trên $\mathbb{Q}$ đều modula (@thm:bsdm-modularity). Đường cong Frey của một nghiệm của $a^p + b^p = c^p$ là nửa ổn định với biệt thức $16(abc)^{2p}$ (@prop:bsdm-frey-discriminant). Cùng với định lý Ribet, điều này chứng minh định lý lớn Fermat (@thm:bsdm-ribet, @thm:bsdm-flt).
- Với $r_{\mathrm{an}} \le 1$, dạng yếu đúng và Ш hữu hạn (@thm:bsdm-gross-zagier-kolyvagin). Với $r_{\mathrm{an}} \ge 2$, tính đến tháng 12 năm 2026, chưa có chứng minh nào đã được bình duyệt trong trường hợp tổng quát.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $N$ | độ dẫn của một đường cong eliptic trên $\mathbb{Q}$ | @sec:bsdm-l-function |
| $L(E, s)$ | hàm L của một đường cong eliptic $E$ trên $\mathbb{Q}$ | @sec:bsdm-l-function |
| $\Lambda(E, s)$ | hàm L đầy đủ $(\sqrt{N}/(2\pi))^s \Gamma(s) L(E, s)$ | @sec:bsdm-l-function |
| $w(E)$ | số gốc của $E$, dấu của phương trình hàm của nó | @sec:bsdm-l-function |
| $r_{\mathrm{an}}$ | hạng giải tích, cấp triệt tiêu của $L(E, s)$ tại $s = 1$ | @sec:bsdm-conjecture |
| $R_E$ | regulator của $E$, định thức của phép ghép cặp độ cao trên một cơ sở của $E(\mathbb{Q})$ theo môđun phần xoắn | @sec:bsdm-conjecture |
| $\Gamma_0(N)$ | nhóm con đồng dư gồm các ma trận trong $\mathrm{SL}_2(\mathbb{Z})$ có phần tử dưới bên trái chia hết cho $N$ | @sec:bsdm-modular |
| $M_2(\Gamma_0(N))$ | không gian các dạng modula trọng số 2 cho $\Gamma_0(N)$ | @sec:bsdm-modular |
| $S_2(\Gamma_0(N))$ | không gian các dạng cusp trọng số 2 cho $\Gamma_0(N)$ | @sec:bsdm-modular |
| $\mathbb{H}$ | nửa mặt phẳng trên, gồm các số phức có phần ảo dương | @sec:bsdm-modular |
| $q$ | số $e^{2 \pi i \tau}$ | @sec:bsdm-modular |
