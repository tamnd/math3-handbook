---
title: Ghi chú
source: content/A5-galois-theory/08-radicals/notes.md
source_hash: "f5142713"
translator: agent
reviewed_by: ""
---

## Lịch sử

Scipione del Ferro giải phương trình bậc ba $x^3 + px = q$ vào khoảng năm 1515 và giữ bí mật phương pháp. Tartaglia tìm lại nó năm 1535 và kể cho Cardano năm 1539 dưới dạng một bài thơ. Cardano công bố nó trong Ars Magna năm 1545 [@cardano1545], cùng với lời giải phương trình bậc bốn của học trò ông là Ferrari (@exr:kumm-ars-magna). Cardano làm việc với các số dương, nên ông cần một quy tắc riêng cho mỗi cách sắp xếp các số hạng. Bombelli gặp phương trình bậc ba $x^3 = 15x + 4$ trong cuốn Algebra năm 1572 của ông. Ông thấy rằng công thức cho nghiệm 4 của nó qua các căn bậc ba của $2 \pm 11i$ (@ex:kumm-bombelli), và ông viết ra các quy tắc tính toán với những số như vậy.

Lagrange [@lagrange1771] và Vandermonde [@vandermonde1771] năm 1771 đặt câu hỏi vì sao các phương pháp này hiệu quả. Lagrange tìm ra các giải thức của @def:kumm-resolvent. Ông chứng tỏ rằng mỗi phương trình đã giải được có một phương trình phụ bậc thấp hơn, mà các nghiệm là những hàm của các nghiệm chỉ nhận ít giá trị dưới các hoán vị (@exr:kumm-lagrange-quartic). Với phương trình bậc năm, các phương trình phụ có bậc 6 trở lên, và ông nghi ngờ rằng có một công thức. Galois [@galois1846] biến mối nghi ngờ đó thành tiêu chuẩn của ông. Ông gắn một nhóm với mỗi phương trình và chỉ ra việc thêm một căn bậc $p$ tác động lên nhóm như thế nào. Khi đã có các căn bậc $p$ của đơn vị, căn mới thu nhỏ nhóm thành một nhóm con chuẩn tắc có chỉ số 1 hoặc $p$. Luận văn của ông được viết năm 1830 và chỉ được công bố năm 1846.

Kummer [@kummer1847] nghiên cứu các trường sinh bởi các căn của đơn vị và các căn bậc $p$ của chúng, trong công trình của ông về định lý lớn Fermat. Các mở rộng của @def:kumm-kummer mang tên ông. Báo cáo của Hilbert về các trường số [@hilbert1897] tập hợp lý thuyết của thời ông, và định lý thứ chín mươi của nó là @thm:kumm-hilbert90. Artin và Schreier tìm ra các mở rộng của @prop:kumm-artin-schreier năm 1927, trong công trình của họ về các trường đóng thực.

## Đi tiếp về đâu

Chương 9 dùng tiêu chuẩn Galois để chứng minh rằng phương trình tổng quát bậc 5 không giải được bằng căn thức, và đưa ra các phương trình bậc năm trên $\mathbb{Q}$ có nhóm $S_5$. Chương 10 tính các nhóm Galois của các đa thức bậc ba và bậc bốn bằng biệt thức và giải thức bậc ba, tức là đa thức bậc ba của @exr:kumm-lagrange-quartic. Các trường chia đường tròn của Chương 7 cung cấp các căn của đơn vị mà các bước Kummer cần. Trong lý thuyết số, lý thuyết Kummer mô tả mọi mở rộng abel có số mũ $n$ của một trường chứa các căn bậc $n$ của đơn vị. Định lý 90 của Hilbert trở thành mệnh đề rằng một nhóm đối đồng điều thứ nhất triệt tiêu.

Gói `radicals` cài đặt công thức Cardano, phương pháp Ferrari và giải thức Lagrange bằng số phức dấu phẩy động, và kiểm tra chúng với phương pháp Newton. Nó cũng tính dãy dẫn xuất của các nhóm $F_{20}$, $S_4$ và $S_5$ như các nhóm hoán vị. Trong Mathlib [@mathlib2026], `solvableByRad F E` là trường trung gian gồm các phần tử của $E$ giải được bằng căn thức trên $F$. Một chiều của @thm:kumm-criterion là `isSolvable_gal_of_irreducible`. Nó nói rằng nếu một nghiệm của một đa thức bất khả quy $q$ giải được bằng căn thức thì nhóm Galois của $q$ giải được. `gal_X_pow_sub_C_isSolvable` và `gal_X_pow_sub_one_isSolvable` nói rằng các nhóm của $x^n - a$ và $x^n - 1$ giải được (@exr:kumm-lean-x5-minus-2). Với lý thuyết Kummer, `isCyclic_of_isSplittingField_X_pow_sub_C` là @thm:kumm-pure khi $x^n - a$ bất khả quy, khi đó `autEquivRootsOfUnity` đồng nhất nhóm với các căn bậc $n$ của đơn vị, và `isCyclic_tfae` kết hợp @thm:kumm-pure với @thm:kumm-cyclic. Định lý 90 của Hilbert là `groupCohomology.isMulCoboundary₁_of_isMulCocycle₁_of_aut_to_units`, trong ngôn ngữ của các đối chu trình.

## Sách khác

[@dummitfoote2004, Sections 14.6 and 14.7] tính các nhóm Galois của các đa thức bậc ba và bậc bốn và chứng minh tiêu chuẩn cho tính giải được bằng căn thức, với các giải thức Lagrange và lý thuyết Kummer. Artin [@artin1944] chứng minh Định lý 90 của Hilbert và lý thuyết các mở rộng Kummer bằng tính độc lập của các đặc trưng, như @sec:kumm-cyclic làm.
