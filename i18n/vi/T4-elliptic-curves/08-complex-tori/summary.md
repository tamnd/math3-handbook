---
title: Tóm tắt
source: content/T4-elliptic-curves/08-complex-tori/summary.md
source_hash: "808b7a77"
translator: agent
reviewed_by: ""
---

- Một dàn $\Lambda$ cho đường cong $Y^2 = 4X^3 - g_2X - g_3$ qua $z \mapsto (\wp(z), \wp'(z))$, và phép cộng trên $\mathbb{C}/\Lambda$ là quy tắc dây cung (@eq:ctor-collinear).
- Một phương trình Weierstrass có dàn với $g_2 = c_4/12$, $g_3 = c_6/216$ và cùng $j$. Các đường cong trên $\mathbb{C}$ đẳng cấu khi và chỉ khi các dàn của chúng vị tự (@thm:ctor-j-agree, @def:ctor-homothetic, @prop:ctor-homothetic-iso).
- Trên $\mathbb{C}$, $E[n] = \tfrac1n\Lambda/\Lambda \cong (\mathbb{Z}/n\mathbb{Z})^2$, các nửa chu kỳ cho các nghiệm $e_i$, và với một đường cong trên $\mathbb{Q}$, nhóm Galois tác động lên $E[n]$ qua $\mathrm{GL}_2(\mathbb{Z}/n\mathbb{Z})$ (@thm:ctor-torsion, @prop:ctor-half-periods, @prop:ctor-galois-torsion).
- Các chu kỳ, tức các tích phân của vi phân bất biến dọc theo các vòng đóng, tạo thành $\Lambda$. AGM tính chu kỳ thực $\Omega_E$, bằng $5.98691729\ldots$ với $y^2 + y = x^3 - x$ (@def:ctor-periods, @def:ctor-real-period, @prop:ctor-agm-period, @alg:ctor-periods).
- Một đường cong thực có một dàn bất biến dưới phép liên hợp: dàn chữ nhật với hai đường tròn thực khi $\Delta > 0$, dàn hình thoi với một đường tròn khi $\Delta < 0$ (@lem:ctor-real-lattice, @thm:ctor-real-components). Lôgarit eliptic nghịch đảo $\psi$ (@alg:ctor-wp-map).
- Các ánh xạ chỉnh hình giữa các mặt xuyến giữ cố định 0 là $z \mapsto \alpha z$ với $\alpha\Lambda \subseteq \Lambda'$. Các ánh xạ bổ sung $\alpha \notin \mathbb{Z}$ là các số nguyên bậc hai ảo (@thm:ctor-maps, @prop:ctor-multiplication-n).
- $\mathbb{C}/\Lambda$ có giống một, và một đường cong giống một có một $K$-điểm thì là eliptic trên $K$ (@def:ctor-genus-one).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\omega$ | vi phân bất biến $dx/(2y + a_1 x + a_3)$ của một phương trình Weierstrass | @sec:ctor-periods |
| $\Lambda_E$ | dàn các chu kỳ của một đường cong eliptic $E$ trên $\mathbb{C}$, các tích phân của vi phân bất biến dọc theo các vòng đóng | @sec:ctor-periods |
| $\Omega_E$ | chu kỳ thực của một đường cong eliptic $E$ trên $\mathbb{R}$, tích phân của $\lvert \omega \rvert$ trên $E(\mathbb{R})$ | @sec:ctor-periods |
