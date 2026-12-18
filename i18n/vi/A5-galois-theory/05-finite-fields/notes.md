---
title: Ghi chú
source: content/A5-galois-theory/05-finite-fields/notes.md
source_hash: "5e184596"
translator: agent
reviewed_by: ""
---

## Lịch sử

Galois [@galois1830] viết về các trường hữu hạn hai năm trước khi mất, trong một bài báo ngắn về lý thuyết số. Ông lấy một đồng dư bất khả quy $F(x) \equiv 0$ modulo $p$ bậc $\nu$ và ghép thêm một nghiệm ảo $i$, giống như $\sqrt{-1}$ được ghép thêm vào các số thực. Ông tính toán với $p^\nu$ biểu thức theo $i$, chứng tỏ rằng chúng thỏa $x^{p^\nu} = x$, và khẳng định rằng một trong số chúng là một căn nguyên thủy (@exr:ffld-galois-imaginaries). Các trường $\mathbb{F}_{p^n}$ đến nay vẫn được gọi là trường Galois theo bài báo này.

Moore [@moore1893] chứng minh vào năm 1893 rằng mọi trường hữu hạn là một trong các trường của Galois, và với mỗi lũy thừa nguyên tố có một trường, sai khác một đẳng cấu (@exr:ffld-moore). Ông gặp chúng khi dựng một họ các nhóm đơn, các nhóm mà ngày nay được viết là $\operatorname{PSL}_2(\mathbb{F}_q)$. Ký hiệu $\operatorname{GF}[p^n]$ của ông còn tồn tại dưới dạng $\operatorname{GF}(q)$ trong lý thuyết mã.

Thanh ghi dịch ra đời cùng với điện tử số. Golomb [@golomb1967] viết trình bày chuẩn về các dãy của chúng, với chu kỳ là cấp của $x$ modulo $f$. Rabin [@rabin1980fields] đưa ra phép thử của @prop:ffld-rabin, cùng với một phương pháp xác suất nhanh tìm các nghiệm của một đa thức trên $\mathbb{F}_q$. Daemen và Rijmen [@daemen2002] chọn $\mathbb{F}_{256}$ cho mật mã của họ vì ánh xạ nghịch đảo của nó rất xa với tuyến tính trên $\mathbb{F}_2$, và mật mã này trở thành AES vào năm 2001.

## Đi tiếp về đâu

Chương 6 chứng minh định lý cơ bản của lý thuyết Galois, và các trường hữu hạn là trường hợp gọn gàng nhất của nó: dàn các trường con của $\mathbb{F}_{p^n}$ là dàn các nhóm con của $\mathbb{Z}/n$ lộn ngược (@fig:ffld-lattices). Chương 7 rút gọn các đa thức chia đường tròn modulo $p$, nơi chúng phân tích theo cấp của $p$. Chương 10 dùng sự phân tích các đa thức modulo $p$ để tìm các phần tử của các nhóm Galois trên $\mathbb{Q}$, vì ánh xạ Frobenius modulo $p$ cho một kiểu chu trình. Chương 11 dựng bao đóng đại số của $\mathbb{F}_p$ như trong @exr:ffld-closure. Các kệ lý thuyết số và mật mã học xây dựng trên lôgarit rời rạc và trên $\mathbb{F}_{2^n}$, và lý thuyết mã dựng các mã Reed-Solomon từ các đa thức trên $\mathbb{F}_q$.

Gói `gf` xây dựng trên `fpoly` của A4. Trong Mathlib [@mathlib2026], `GaloisField p n` là trường có $p^n$ phần tử, được dựng như trường phân rã của $x^{p^n} - x$, và `GaloisField.card` cho kích thước của nó. `FiniteField.pow_card` là $a^q = a$, và `FiniteField.roots_X_pow_card_sub_X` là @prop:ffld-roots-xq. Tính duy nhất là `FiniteField.algEquivOfCardEq` và `GaloisField.algEquivGaloisField`. `FiniteField.nonempty_algHom_iff_finrank_dvd` nói rằng một trường hữu hạn nhúng được vào một trường hữu hạn khác đúng khi bậc của nó chia hết bậc của trường kia, cốt lõi của @thm:ffld-subfields. Tự đẳng cấu Frobenius trên một trường cơ sở hữu hạn là `FiniteField.frobeniusAlgEquivOfAlgebraic`. Tính cyclic của $\mathbb{F}_q^\times$ suy ra từ `isCyclic_subgroup_units`, và `ZMod.card_units_eq_totient` đếm các phần tử khả nghịch của $\mathbb{Z}/n$.

## Sách khác

[@dummitfoote2004, Section 14.3] trình bày cùng nội dung: sự tồn tại và tính duy nhất, các trường con, nhóm Galois cyclic và sự phân tích $x^{p^n} - x$, với phép đếm các đa thức bất khả quy bằng nghịch đảo Möbius. Lidl và Niederreiter [@lidl1997] là tài liệu tham khảo chuẩn. Chương 2 của họ dựng các trường, Chương 3 nghiên cứu cấp của một đa thức và các đa thức nguyên thủy, và Chương 8 bàn về các dãy truy hồi tuyến tính, đầu ra của các thanh ghi dịch.
