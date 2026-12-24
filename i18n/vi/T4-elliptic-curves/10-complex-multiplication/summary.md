---
title: Tóm tắt
source: content/T4-elliptic-curves/10-complex-multiplication/summary.md
source_hash: "ba07b458"
translator: agent
reviewed_by: ""
---

- Một đường cong $\mathbb{C}/\Lambda_\tau$ có các tự đồng cấu ngoài $\mathbb{Z}$ khi và chỉ khi $\tau$ là bậc hai ảo (@lem:cmul-quadratic-tau, @def:cmul-cm).
- Một vành bậc hai ảo trong trường $K$ là $\mathbb{Z} + f\mathcal{O}_K$, có biệt thức $f^2 d_K$, và mỗi biệt thức $D$ có đúng một vành bậc hai ảo $\mathcal{O}_D$. Sai khác một phép vị tự, các dàn CM là các iđêan (@thm:cmul-orders, @prop:cmul-lattice-ideal).
- Mọi dạng nguyên thủy xác định dương đều tương đương với đúng một dạng rút gọn. Số lớp $h(D)$ đếm các dạng rút gọn có biệt thức $D$ (@thm:cmul-reduced-unique, @def:cmul-class-number).
- Các dạng rút gọn có biệt thức $D$ tương ứng với $h(D)$ đường cong trên $\mathbb{C}$ có vành tự đồng cấu $\mathcal{O}_D$ (@prop:cmul-forms-curves).
- Khai triển q tính được $j$, và $j(\sqrt{-2}) = 8000$. Có đúng 13 biệt thức có số lớp bằng một, một định lý được trích dẫn (@prop:cmul-j-values, @thm:cmul-class-one).
- Đa thức lớp Hilbert $H_D$ có hệ số nguyên, một định lý được trích dẫn. Do đó $e^{\pi\sqrt{163}}$ cách một số nguyên không quá $10^{-12}$ (@thm:cmul-integrality, @prop:cmul-163).
- Với $p \equiv 1 \pmod 4$, đường cong $y^2 = x^3 - x$ có $a_p = 2A$, trong đó $p = A^2 + B^2$, $B$ chẵn và $A + B \equiv 1 \pmod 4$. Một công thức tương tự đúng với $y^2 = x^3 + 1$ (@thm:cmul-gaussian-count, @prop:cmul-eisenstein-count).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $[i]$ | tự đẳng cấu $(x, y) \mapsto (-x, iy)$ của $y^2 = x^3 - x$ | @sec:cmul-examples |
| $[\omega]$ | tự đẳng cấu $(x, y) \mapsto (\omega x, y)$ của $y^2 = x^3 + 1$ | @sec:cmul-examples |
| $\omega$ | căn bậc ba của 1 cho bởi $(-1 + \sqrt{-3})/2$ | @sec:cmul-examples |
| $R(\Lambda)$ | các nhân tử $c$ với $c \Lambda$ nằm trong $\Lambda$ | @sec:cmul-examples |
| $\mathcal{O}_K$ | vành các số nguyên của một trường bậc hai ảo $K$ | @sec:cmul-orders |
| $d_K$ | biệt thức của một trường bậc hai ảo $K$ | @sec:cmul-orders |
| $\mathcal{O}_D$ | vành bậc hai ảo có biệt thức $D$ | @sec:cmul-orders |
| $[a, b, c]$ | dạng toàn phương hai biến $ax^2 + bxy + cy^2$ | @sec:cmul-forms |
| $\tau_f$ | nghiệm của một dạng $f$ trong nửa mặt phẳng trên | @sec:cmul-forms |
| $h(D)$ | số lớp của một biệt thức $D$ | @sec:cmul-forms |
| $q$ | số $e^{2 \pi i \tau}$ | @sec:cmul-j-values |
| $H_D(x)$ | đa thức lớp Hilbert của $D$ | @sec:cmul-integrality |
