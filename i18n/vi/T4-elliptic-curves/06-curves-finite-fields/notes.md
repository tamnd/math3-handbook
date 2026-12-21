---
title: Ghi chú
source: content/T4-elliptic-curves/06-curves-finite-fields/notes.md
source_hash: "5f223354"
translator: agent
reviewed_by: ""
---

## Lịch sử

Mục cuối cùng trong nhật ký toán học của Gauss, đề ngày 9 tháng 7 năm 1814, đếm số nghiệm của $x^2 + y^2 + x^2y^2 \equiv 1$ modulo một số nguyên tố $p \equiv 1 \pmod 4$. Khi thêm bốn điểm ở vô cực, số đếm của ông là $(A - 1)^2 + B^2 = p + 1 - 2A$, với $A$ và $B$ như trong @sec:ecff-supersingular. Đây cũng là số điểm của $y^2 = x^3 - x$.

Luận án năm 1924 của Emil Artin nghiên cứu các mở rộng bậc hai của trường các hàm hữu tỉ trên $\mathbb{F}_p$, tức các trường hàm của các đường cong $y^2 = f(x)$ [@artin1924]. Ông định nghĩa các hàm zeta của chúng, và kiểm tra trên nhiều ví dụ rằng các không điểm nằm trên đường thẳng $\operatorname{Re} s = \tfrac12$. Helmut Hasse chứng minh điều này cho các đường cong eliptic vào năm 1933, và công bố chứng minh trong ba bài báo [@hasse1936]. Chứng minh của ông dùng vành các tự đồng cấu, như @sec:ecff-hasse đã làm.

Max Deuring phân loại các vành tự đồng cấu của đường cong eliptic trên mọi trường [@deuring1941]. Ông tìm ra các đường cong siêu kỳ dị, mà các tự đồng cấu có thể lập thành một vành không giao hoán, và chứng minh @thm:ecff-deuring. André Weil chứng minh giả thuyết Riemann cho mọi đường cong trên một trường hữu hạn vào năm 1948, và phát biểu các giả thuyết của ông cho các đa tạp mọi số chiều vào năm 1949 [@weil1949].

## Đi tiếp từ đây

Chương 7 dùng các nhóm $E(\mathbb{F}_p)$ cho mật mã học và cho phương pháp phân tích thừa số của Lenstra, nơi chặn Hasse kiểm soát cấp của các nhóm. Chương 9 chứng minh các sự kiện của @prop:ecff-degree, khi đã có các kết quả được trích dẫn về đối ngẫu và về vi phân. Chương 10 giải thích công thức $a_p = 2A$ của Gauss bằng phép nhân phức. Ở Chương 12, các số $a_p$ với mọi số nguyên tố $p$ dựng nên hàm $L$ của một đường cong trên $\mathbb{Q}$.

## Sách khác

[@silverman2009, Chapter V] chứng minh chặn Hasse (Theorem V.1.1), cùng tính hữu tỉ của hàm zeta và giả thuyết Riemann cho đường cong eliptic (Section V.2). Sách cũng cho nhiều mô tả của các đường cong siêu kỳ dị (Theorem V.3.1). [@silvermantate2015, Chapter 4] đếm điểm trên trường hữu hạn ở mức của chương này, kèm phép rút gọn các đường cong trên $\mathbb{Q}$.

Trong Mathlib [@mathlib2026], `WeierstrassCurve.baseChange` chuyển một đường cong từ $\mathbb{F}_q$ sang một mở rộng như $\mathbb{F}_{q^n}$. Với một đường cong trên một trường địa phương có rút gọn tốt, `WeierstrassCurve.localPolynomial` là đa thức $1 - aT + qT^2$ của @eq:ecff-zeta-rational cho đường cong rút gọn, và `WeierstrassCurve.localEulerFactor` là nhân tử Euler dựng từ nó.

## Liên kết

A5, Chương 5 dựng các trường hữu hạn và tự đẳng cấu Frobenius (@def:ffld-frobenius). A5, Chương 12 đồng nhất nhóm Galois của $\overline{\mathbb{F}}_p$ trên $\mathbb{F}_p$ với các số nguyên profinite, và lũy thừa bậc $k$ của tự đẳng cấu Frobenius với số nguyên $k$ (@thm:igal-galois-fp). T1, Chương 2 trình bày phương pháp bước nhỏ bước lớn (@alg:ord-bsgs), và T1, Chương 3 trình bày ký hiệu Legendre và tiêu chuẩn Euler (@thm:qres-euler-criterion). N5, Chương 12 phát biểu giả thuyết Riemann cho hàm zeta Riemann, và @sec:ecff-zeta chứng minh bản tương tự của nó cho $E$.
