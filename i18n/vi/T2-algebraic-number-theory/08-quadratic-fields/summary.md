---
title: "Tóm tắt"
source: content/T2-algebraic-number-theory/08-quadratic-fields/summary.md
source_hash: "c898752b"
translator: agent
reviewed_by: ""
---

- Một trường bậc hai được đặt tên bằng biệt thức $d$ của nó, một biệt thức cơ bản (@def:qfld-fundamental). Một số như vậy là tích của các biệt thức nguyên tố theo một cách duy nhất (@lem:qfld-prime-discriminants).
- Đặc trưng $\chi_d$ cho biết một số nguyên tố phân rã thế nào: $1$ là phân rã, $-1$ là quán tính, $0$ là rẽ nhánh (@def:qfld-character). Nó chỉ phụ thuộc vào thặng dư modulo $\lvert d \rvert$ (@thm:qfld-character).
- Đúng năm trường bậc hai ảo có phép chia theo chuẩn, là các trường với $d = -3, -4, -7, -8, -11$ (@thm:qfld-norm-euclidean). Trường với $d = -19$ chỉ có các iđêan chính, nhưng không có hàm Euclid.
- Chuẩn trên một iđêan với một cơ sở định hướng là một dạng, và các lớp hẹp của iđêan tương ứng với các lớp dạng (@thm:qfld-forms). Các giá trị của một dạng là chuẩn của các iđêan trong lớp của nó (@lem:qfld-values).
- Với $d < 0$, mỗi lớp có đúng một dạng rút gọn, và $h(d)$ là số các dạng đó (@thm:qfld-reduced). Tích của các lớp có một công thức theo các hệ số (@prop:qfld-composition).
- Với $d > 0$, các phần tử khả nghịch là $\pm\varepsilon^k$ (@prop:qfld-units). Các dạng rút gọn chia thành các chu trình, mỗi lớp hẹp một chu trình, và một vòng quanh một chu trình là phần tử khả nghịch $\eta$ (@thm:qfld-cycles). Ta có $h^+(d) = h(d)$ nếu $\operatorname{N}(\varepsilon) = -1$ và $h^+(d) = 2h(d)$ trong trường hợp còn lại (@prop:qfld-narrow).
- Các điều kiện của Legendre đủ để $ax^2 + by^2 + cz^2 = 0$ có nghiệm (@thm:qfld-legendre).
- Nếu $t$ số nguyên tố chia hết $d$ thì có $2^{t-1}$ giống và $2^{t-1}$ lớp lưỡng nghĩa, và giống chính là nhóm các bình phương (@thm:qfld-genus). Các đồng dư quyết định giống của các dạng nhận một số nguyên tố (@cor:qfld-genus-primes). Với $x^2 + 5y^2$, đó là tất cả (@cor:qfld-five).
- Các dạng trong cùng một giống nhận cùng các thặng dư modulo mọi $N$ (@prop:qfld-same-residues). Vậy $x^2 + 14y^2$ cần nhiều hơn các đồng dư.
- Đa thức $n^2 + n + q$ có các giá trị nguyên tố với $0 \leq n \leq q - 2$ khi và chỉ khi $h(1 - 4q) = 1$ (@thm:qfld-rabinowitsch). Có chín trường bậc hai ảo có số lớp $1$ (@thm:qfld-class-number-one, chỉ phát biểu).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $q^*$ | số nguyên tố $q$ với dấu $(-1)^{(q-1)/2}$ | @sec:qfld-character |
| $\chi_d$ | đặc trưng của trường bậc hai có biệt thức $d$ | @sec:qfld-character |
| $[a, b, c]$ | dạng $ax^2 + bxy + cy^2$ | @sec:qfld-forms |
| $\operatorname{Cl}^+(K)$ | nhóm lớp hẹp của $K$ | @sec:qfld-forms |
| $[\mathfrak{a}]^+$ | lớp hẹp của iđêan phân $\mathfrak{a}$ | @sec:qfld-forms |
| $h(d)$ | số lớp của trường bậc hai có biệt thức $d$ | @sec:qfld-forms |
| $h^+(d)$ | cấp của nhóm lớp hẹp | @sec:qfld-forms |
| $\varepsilon$ | phần tử khả nghịch cơ bản của một trường bậc hai thực | @sec:qfld-real |
| $\eta$ | phần tử khả nghịch nhỏ nhất lớn hơn $1$ và có chuẩn $1$ | @sec:qfld-real |
| $\psi_i$ | các đặc trưng giống của các lớp hẹp | @sec:qfld-genus |
