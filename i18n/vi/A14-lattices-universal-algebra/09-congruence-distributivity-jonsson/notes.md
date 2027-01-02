---
title: "Ghi chú"
source: content/A14-lattices-universal-algebra/09-congruence-distributivity-jonsson/notes.md
source_hash: "142e00fe"
translator: agent
reviewed_by: ""
---

## Lịch sử

Jónsson tìm ra các hạng thức mang tên ông và chứng minh bổ đề của mình trong một bài báo năm 1967 [@jonsson1967, Theorem 2.1, p. 111, and Lemma 3.1, p. 114]. Cùng bài báo đó suy ra trường hợp hữu hạn [@jonsson1967, Corollary 3.4, p. 115] và tính phân phối của dàn các đa tạp con [@jonsson1967, Corollary 4.2, p. 116]. Mục 5 của bài báo chuyển sang các đa tạp dàn [@jonsson1967, p. 117].

Burris và Sankappanavar đặt tên định lý về các đa tạp số học theo Pixley [@burrissankappanavar1981, Chapter II, Theorem 12.5, p. 80]. Phần tài liệu tham khảo của mục đó trong sách của họ liệt kê bài báo năm 1963 của ông [@burrissankappanavar1981, Chapter II, §12, p. 82]. Họ đặt tên bổ đề nội suy cho một hạng thức đa số theo Baker và Pixley [@burrissankappanavar1981, Chapter IV, Lemma 10.4, p. 172], và liệt kê bài báo năm 1975 của hai ông [@burrissankappanavar1981, Chapter IV, §10, p. 175]. Họ đặt tên định lý cơ sở hữu hạn theo Baker và liệt kê bài báo năm 1977 của ông trên cùng trang đó [@burrissankappanavar1981, Chapter V, Theorem 4.18, p. 237]. Sách này đã không mở các bài báo của Pixley, của Baker và Pixley, và của Baker [@pixley1963; @bakerpixley1975; @baker1977].

## Đi tiếp từ đây

Chương 10 nghiên cứu các clone. Ở đó các đại số con của các lũy thừa $A^d$ trong @thm:jns-baker-pixley trở thành các quan hệ, và các phép toán bảo toàn chúng lập thành clone của $A$. Các Chương 11 và 12 phát triển mối liên hệ này giữa các phép toán và các quan hệ, và tìm mọi clone trên $\{0, 1\}$. Cuốn A22 trình bày bài toán thỏa mãn ràng buộc, trong đó các đại số con của các lũy thừa là các quan hệ ràng buộc. Cuốn F8 trình bày các siêu tích trong lý thuyết mô hình.

## Lean

Các khẳng định Lean của chương này dựa trên Mathlib tại commit fc4f59e577f ngày 16 tháng 11 năm 2026 [@mathlib2026].

## Kế hoạch

Chương không có bài tập riêng về $\mathsf{HS}(\mathbf{2})$, vì @ex:jns-two tìm các thành viên của nó và các thành viên bất khả quy trực tiếp con của nó. Chương không có bài tập về một siêu lũy thừa của một đại số hữu hạn. Thật vậy, @prop:jns-finite-ultraproduct với $\mathcal{K} = \{A\}$ nói rằng một siêu lũy thừa như thế đẳng cấu với $A$. Chương không có bài tập suy ra định lý phần dư Trung Hoa của cuốn A4 từ @prop:jns-crt, vì @ex:jns-integers suy ra phần tồn tại của định lý đó. Kế hoạch nêu cuốn sách năm 2011 của Bergman làm một nguồn. Sách này đã không mở cuốn sách đó, nên chương không trích dẫn nó.

## Sách khác

Burris và Sankappanavar chứng minh định lý về các hạng thức Jónsson, định lý Pixley và bổ đề Jónsson [@burrissankappanavar1981, Chapter II, §12, and Chapter IV, §6]. Các Mục 9 và 10 của Chương IV trong sách của họ trình bày các đa tạp có phép toán phân biệt và các đại số tựa nguyên thủy [@burrissankappanavar1981, Chapter IV, pp. 164-175]. Kearnes và Kiss nghiên cứu các điều kiện của @fig:jns-hierarchy và nhiều điều kiện khác qua hình dạng của các dàn tương đẳng [@kearneskiss2013].
