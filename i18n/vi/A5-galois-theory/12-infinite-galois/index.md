---
title: Lý thuyết Galois vô hạn
source: content/A5-galois-theory/12-infinite-galois/index.md
source_hash: "6d0284cf"
translator: agent
reviewed_by: ""
---

Chương 5 tìm được một trường $\mathbb{F}_{p^n}$ cho mỗi $n$, với $\mathbb{F}_{p^m} \subseteq \mathbb{F}_{p^n}$ khi và chỉ khi $m \mid n$. Gộp tất cả chúng lại, ta được một trường $\overline{\mathbb{F}}_p$ có bậc vô hạn trên $\mathbb{F}_p$. Mỗi tự đẳng cấu của nó thu hẹp thành một lũy thừa $\operatorname{Fr}^{a_n}$ của Frobenius trên mỗi $\mathbb{F}_{p^n}$. Các số mũ $a_n \in \mathbb{Z}/n$ phải khớp nhau mỗi khi một tầng nằm trong một tầng khác.

Với $n \mid 24$, các trường tạo thành dàn của @fig:igal-opening. Nhóm tự đẳng cấu không phải là $\mathbb{Z}$, tức là các lũy thừa của Frobenius. Nó là một nhóm lớn hơn $\widehat{\mathbb{Z}}$ gồm các dãy tương thích, và nó không đếm được. Một phần tử của nó là ánh xạ đồng nhất trên $\mathbb{F}_{p^{2^j}}$ với mọi $j$, và là Frobenius trên $\mathbb{F}_{p^m}$ với mọi $m$ lẻ.

::: figure fig:igal-opening {fig=a5-igal-opening width=0.95}
Các trường con $\mathbb{F}_{p^n}$ của $\overline{\mathbb{F}}_p$ với các ước $n$ của 24, được nối khi một trường nằm trong trường kế tiếp với bậc nguyên tố. Độ cao của mỗi trường tăng theo $n$. Các đoạn chấm ngắn rời khỏi dàn hướng về $\mathbb{F}_{p^9}$, $\mathbb{F}_{p^{16}}$, $\mathbb{F}_{p^{18}}$, $\mathbb{F}_{p^{36}}$, $\mathbb{F}_{p^{48}}$, $\mathbb{F}_{p^{72}}$ và phần còn lại của $\overline{\mathbb{F}}_p$. Các bậc trên các cạnh là 2 và 3.
:::

Trước hết, chương này dựng $\overline{\mathbb{F}}_p$ và tìm các tự đẳng cấu của nó. Sau đó nó định nghĩa giới hạn ngược và nhóm profinite, mà $\widehat{\mathbb{Z}}$ và các số nguyên $p$-adic $\mathbb{Z}_p$ là những ví dụ đầu tiên. Mọi mở rộng Galois, hữu hạn hay không, đều có một nhóm Galois profinite. Tôpô Krull trên nhóm đó quyết định những nhóm con nào tương ứng với các trường. Định lý cơ bản của Krull cho tương ứng giữa các nhóm con đóng và các trường trung gian.

Hai họ trên $\mathbb{Q}$ cho thấy định lý này hoạt động. Các căn của đơn vị có cấp là lũy thừa của $p$ cho nhóm $\mathbb{Z}_p^\times$, và tất cả các căn của đơn vị cho $\widehat{\mathbb{Z}}^\times$. Căn bậc hai của mọi số nguyên tố cho một tích của đếm được bản sao của $\mathbb{Z}/2$. Nhóm này có không đếm được nhóm con chỉ số 2, nhưng chỉ có đếm được trường bậc hai. Mục cuối gọi tên nhóm Galois tuyệt đối $G_K$, đối tượng mà các cuốn sách về lý thuyết số nghiên cứu.

## Mục tiêu

Sau chương này, bạn có thể:

- dựng $\overline{\mathbb{F}}_p$ như một hợp của các trường hữu hạn, và đếm các đa thức bất khả quy mỗi bậc trên $\mathbb{F}_p$;
- tính toán với các dãy tương thích trong $\widehat{\mathbb{Z}}$ và $\mathbb{Z}_p$, và tìm một phần tử của $\widehat{\mathbb{Z}}$ không phải là số nguyên;
- đồng nhất $\operatorname{Gal}(\overline{\mathbb{F}}_p/\mathbb{F}_p)$ với $\widehat{\mathbb{Z}}$, với Frobenius là một phần tử sinh tôpô;
- viết một nhóm Galois vô hạn thành một giới hạn ngược của các nhóm hữu hạn, và quyết định một nhóm con có mở hay đóng trong tôpô Krull hay không;
- phát biểu định lý cơ bản cho các mở rộng Galois vô hạn, và tìm trường cố định của một nhóm con và bao đóng của một nhóm con;
- mô tả $\operatorname{Gal}(\mathbb{Q}(\zeta_{p^\infty})/\mathbb{Q})$ là $\mathbb{Z}_p^\times$ và $\operatorname{Gal}(\mathbb{Q}^{\mathrm{ab}}/\mathbb{Q})$ là $\widehat{\mathbb{Z}}^\times$;
- giải thích vì sao $\operatorname{Gal}(\mathbb{Q}(\sqrt 2, \sqrt 3, \sqrt 5, \dots)/\mathbb{Q})$ có các nhóm con chỉ số 2 chỉ cố định $\mathbb{Q}$.

## Kiến thức cần có

Từ Chương 5, bạn cần các trường hữu hạn, các trường con của chúng (@thm:ffld-subfields) và [[frobenius-automorphism|tự đẳng cấu Frobenius]] (@thm:ffld-galois-cyclic). Từ Chương 6, bạn cần [[galois-group|nhóm Galois]], [[galois-extension|các mở rộng Galois]] (@thm:ftgt-galois-equiv) và [[galois-correspondence|định lý cơ bản]] (@thm:ftgt-fundamental). Từ Chương 7, bạn cần [[cyclotomic-field|các trường chia đường tròn]] (@thm:cycl-galois-group) và [[kronecker-weber-theorem|định lý Kronecker-Weber]]. Từ Chương 2, bạn cần việc mở rộng các đẳng cấu lên các trường phân rã (@thm:splf-extension) và tính duy nhất của trường phân rã (@thm:splf-uniqueness). Từ Chương 11, bạn cần [[algebraic-closure|bao đóng đại số]] (@thm:aclo-existence, @thm:aclo-uniqueness), dù @sec:igal-closure-fp dựng $\overline{\mathbb{F}}_p$ bằng tay. Từ A3, bạn cần cấu trúc của $(\mathbb{Z}/p^k)^\times$ (@prop:fab-units-structure), và từ A4, bạn cần [[chinese-remainder-theorem|định lý phần dư Trung Hoa]] (@cor:rcrt-f1). Từ F1, bạn cần [[countable-set|các tập đếm được]] và [[uncountable-set|các tập không đếm được]] (@thm:cantor-diagonal). Từ A2, bạn cần [[zorns-lemma|bổ đề Zorn]] và sự tồn tại của cơ sở (@thm:fld-basis-exists), trong một nhận xét của @sec:igal-krull và trong @sec:igal-square-roots.
