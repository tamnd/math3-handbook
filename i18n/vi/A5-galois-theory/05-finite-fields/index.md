---
title: Trường hữu hạn
source: content/A5-galois-theory/05-finite-fields/index.md
source_hash: "f30d3095"
translator: agent
reviewed_by: ""
---

Một trường hữu hạn là nơi nhỏ nhất mà toàn bộ lý thuyết Galois diễn ra cùng một lúc. Mọi trường hữu hạn có $p^n$ phần tử với một số nguyên tố $p$. Với mỗi số như vậy có một trường, sai khác một đẳng cấu, ký hiệu $\mathbb{F}_{p^n}$. Các trường con của nó dễ liệt kê, các tự đẳng cấu của nó tạo thành một nhóm cyclic, và mọi mở rộng hữu hạn của nó là mở rộng đơn. Chương này chứng minh các sự kiện đó bằng tay, rồi Chương 6 đọc chúng như trường hợp đầy đủ đầu tiên của định lý cơ bản.

Ví dụ đầu tiên có bảng đầy đủ là $\mathbb{F}_8 = \mathbb{F}_2[x]/(x^3 + x + 1)$. Bảy phần tử khác không của nó là các lũy thừa $1, \alpha, \alpha^2, \dots, \alpha^6$ của lớp $\alpha$ của $x$. Vậy phép nhân trong $\mathbb{F}_8$ là phép cộng các số mũ theo modulo 7, và bảng nhân là một mẫu dịch chuyển (@fig:ffld-opening).

::: figure fig:ffld-opening {fig=a5-ffld-opening width=0.95}
Bảng nhân của $\mathbb{F}_8 = \mathbb{F}_2[x]/(x^3 + x + 1)$. Các hàng và các cột là $0, 1, \alpha, \dots, \alpha^6$, và mỗi ô cho tích dưới dạng một lũy thừa của $\alpha$. Vì $\alpha^i\alpha^j = \alpha^{i + j \bmod 7}$, các ô bằng nhau nằm trên các đường chéo phụ, và các màu chạy dọc theo chúng.
:::

Các sự kiện này đến từ một đa thức. Trong một trường có $q$ phần tử, mọi phần tử thỏa $a^q = a$, nên trường là tập các nghiệm của $x^q - x$. Nhận xét duy nhất này cho sự tồn tại, tính duy nhất, các trường con và sự phân tích $x^q - x$ thành các đa thức bất khả quy. Khi đó ánh xạ Frobenius $a \mapsto a^p$ của A4 hóa ra sinh ra toàn bộ nhóm tự đẳng cấu.

Mục cuối chuyển sang tính toán. Một thanh ghi dịch phản hồi tuyến tính là phép nhân với $x$ trong $\mathbb{F}_2[x]/(f)$, và chu kỳ của nó là cấp của $x$. Trường $\mathbb{F}_{256}$ là phần số học bên trong mật mã AES.

## Mục tiêu

Sau chương này bạn có thể:

- dựng $\mathbb{F}_4$, $\mathbb{F}_8$, $\mathbb{F}_9$ và $\mathbb{F}_{16}$ từ các đa thức bất khả quy, và tính toán trong chúng;
- chứng minh rằng một trường có $p^n$ phần tử tồn tại và duy nhất sai khác một đẳng cấu;
- tìm một phần tử sinh của $\mathbb{F}_q^\times$ và dùng nó để tính lôgarit rời rạc;
- liệt kê các trường con của $\mathbb{F}_{p^n}$ và vẽ dàn của chúng;
- mô tả các tự đẳng cấu của $\mathbb{F}_{p^n}$ và các liên hợp của một phần tử;
- phân tích $x^{p^n} - x$ thành các đa thức bất khả quy, và kiểm tra tính bất khả quy của một đa thức bằng phép thử Rabin;
- tìm chu kỳ của một thanh ghi dịch phản hồi tuyến tính, và tính toán trong trường của AES.

## Kiến thức cần có

Từ Chương 1, bạn cần [[element-minimal-polynomial|đa thức tối tiểu của một phần tử]] và công thức tháp cùng hệ quả của nó (@cor:fext-degree-divides). Từ Chương 2, bạn cần [[splitting-field|trường phân rã]] và tính duy nhất của chúng (@thm:splf-uniqueness), cùng chặn trên của số tự đẳng cấu (@thm:splf-aut-bound). Từ Chương 4, bạn cần [[formal-derivative|đạo hàm hình thức]] và sự kiện các trường hữu hạn là hoàn chỉnh (@thm:sepn-perfect-fields). Từ A4, bạn cần [[frobenius-map|ánh xạ Frobenius]] (@prop:idom-frobenius-hom), [[quotient-ring|vành thương]] $F[x]/(f)$ và phép đếm các đa thức bất khả quy (@thm:irrt-count). Từ A3, bạn cần [[order-of-element|cấp của phần tử]], định lý Lagrange và sự kiện một nhóm con hữu hạn của $F^\times$ là một [[cyclic-group|nhóm cyclic]] (@prop:fab-field-cyclic).
