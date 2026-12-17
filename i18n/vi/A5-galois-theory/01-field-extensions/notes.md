---
title: Ghi chú
source: content/A5-galois-theory/01-field-extensions/notes.md
source_hash: "0774ba21"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các trường số có trước khái niệm trừu tượng về trường. Từ của Dedekind cho trường là Körper, một tập các số phức đóng với bốn phép toán. Công trình năm 1877 của ông, nay có bản tiếng Anh [@dedekind1996], nghiên cứu các trường có bậc hữu hạn trên $\mathbb{Q}$ và các số nguyên trong chúng. Ông chứng minh rằng tổng và tích của các số nguyên đại số lại là số nguyên đại số. Lập luận đó là lập luận của @exr:fext-sum-module: một môđun hữu hạn sinh đóng với phép nhân với một phần tử buộc phần tử đó thỏa một đa thức monic.

Kronecker theo quan điểm ngược lại vào năm 1887 [@kronecker1887]. Ông không muốn giả thiết rằng một nghiệm của một đa thức tồn tại như một số phức. Thay vào đó, ông tính toán với các đa thức modulo đa thức bất khả quy, chính là cách dựng $K[x]/(m)$ của @thm:fext-simple-structure và @exr:fext-kronecker. Theo cách này, một nghiệm là một lớp thặng dư, và các quy tắc như nhau dù ta nghĩ tới nghiệm phức nào.

Steinitz xây dựng lý thuyết trừu tượng vào năm 1910 [@steinitz1910]. Các trường của ông không cần nằm trong $\mathbb{C}$, và chúng có thể có đặc số nguyên tố. Ông định nghĩa bậc của một mở rộng là số chiều của một không gian vectơ và chứng minh công thức tháp theo dạng đó. Ông chia các phần tử thành phần tử đại số và phần tử siêu việt, và chứng minh rằng đại số trên đại số thì đại số. Ông cũng đặc trưng các mở rộng hữu hạn là mở rộng đơn, kết quả của @exr:fext-steinitz.

Hermite chứng minh năm 1873 rằng $e$ là siêu việt [@hermite1873]. Đó là số đầu tiên xuất hiện từ nơi khác trong toán học được chứng minh là siêu việt. Lindemann áp dụng phương pháp của Hermite cho $\pi$ vào năm 1882 [@lindemann1882]. Vì một số dựng được bằng thước và compa là đại số, định lý của ông khép lại bài toán cổ về cầu phương hình tròn.

## Đi tiếp từ đây

Chương 2 ghép thêm mọi nghiệm của một đa thức cùng một lúc và dựng các trường phân rã, với cách dựng của Kronecker trong chương này làm một bước. Chương 3 áp dụng công thức tháp cho các phép dựng bằng thước và compa: mọi số dựng được có bậc là một lũy thừa của 2 trên $\mathbb{Q}$, nên $\sqrt[3]{2}$ không dựng được. Chương 5 dựng mọi trường hữu hạn dưới dạng $\mathbb{F}_p[x]/(m)$, như $\mathbb{F}_4$ đã được dựng ở đây. Chương 6 chỉ ra rằng các trường trung gian của $\mathbb{Q}(\sqrt 2, \sqrt 3)$ và $\mathbb{Q}(\sqrt[3]{2}, \omega)$ tìm được trong chương này là tất cả. Chương 11 quay lại các phần tử siêu việt và $\overline{\mathbb{Q}}$. Chuẩn và vết trở lại trong Chương 10, nơi chúng giúp tính nhóm Galois, và trong lý thuyết số đại số, nơi chuẩn của một iđêan mở rộng chuẩn của một phần tử.

Gói `numfield` được dùng trong mọi chương sau của tập này. Trong Mathlib [@mathlib2026], một mở rộng là một cặp trường với `Algebra K L`, một trường trung gian là `IntermediateField K L`, trường $K(S)$ là `IntermediateField.adjoin K S`, đa thức tối tiểu là `minpoly K α`, và bậc là `Module.finrank K L`. Định lý rằng một mở rộng hữu hạn là đại số là `Algebra.IsAlgebraic.of_finite`, và chuẩn và vết là `Algebra.norm K` và `Algebra.trace K L`.

## Sách khác

[@dummitfoote2004, Chapter 13] trình bày cùng nội dung trong hai mục đầu: mở rộng trường, $K(\alpha) \cong K[x]/(m_\alpha)$, công thức tháp, mở rộng đại số và trường hợp thành, với các phép dựng bằng thước và compa ngay sau đó. Mục 14.2 của sách đó xét chuẩn và vết trong các bài tập. [@dedekind1996] vẫn là một tài liệu tốt để đọc trước tiên về các trường số đại số, với phần giới thiệu lịch sử của Stillwell.
