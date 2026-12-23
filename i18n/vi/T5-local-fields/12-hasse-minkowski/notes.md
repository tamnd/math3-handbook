---
title: "Ghi chú"
source: content/T5-local-fields/12-hasse-minkowski/notes.md
source_hash: "fa3d0ecb"
translator: agent
reviewed_by: ""
---

## Lịch sử

Legendre tìm ra các điều kiện cho $ax^2 + by^2 + cz^2 = 0$ và công bố chúng với một chứng minh bằng phép xuống thang [@legendre1798]. Ba năm sau, Gauss cho in luật thuận nghịch và định lý ba bình phương, cùng với lý thuyết của ông về các dạng ba biến [@gauss1801]. Meyer xét năm biến vào năm 1884 [@meyer1884]. Ông chứng minh rằng có nghiệm nếu không phải mọi hệ số đều cùng dấu.

Năm 1890, Minkowski đặt câu hỏi: khi nào có thể biến đổi hai dạng có hệ số hữu tỉ thành nhau? Ông đưa ra câu trả lời với một dấu cho mỗi số nguyên tố [@minkowski1890]. Khi đó chưa có các số $p$-adic, nên ông làm việc với các đồng dư thức modulo lũy thừa của số nguyên tố. Hilbert nêu công thức tích trong bản báo cáo năm 1897 của ông [@hilbert1897]. Hasse nối các ý tưởng này với các trường của thầy ông là Hensel. Năm 1923, ông chứng minh rằng có nghiệm tại mọi chỗ thì có nghiệm hữu tỉ [@hasse1923], và một năm sau, ông chứng minh được định lý cho mọi trường số [@hasse1924].

Bước đi từ nghiệm hữu tỉ đến nghiệm nguyên mang tên của Davenport và Cassels. Weil chỉ ra rằng L. Aubry đã dùng bước này cho ba bình phương vào năm 1912 [@weil1984].

Những phương trình đầu tiên mà với chúng nguyên lý không đúng đến từ hai tác giả không biết về nhau. Lind viết về chúng trong luận án của ông ở Uppsala năm 1940 [@lind1940], và bài báo của Reichardt ra đời năm 1942 [@reichardt1942]. Selmer nghiên cứu các phương trình bậc ba $ax^3 + by^3 + cz^3 = 0$ vào năm 1951 [@selmer1951]. Ví dụ của ông đã trở thành ví dụ nổi tiếng nhất.

Với các trường khác, câu hỏi về số biến vẫn đang được nghiên cứu. Cho $F$ là trường hàm của một đường cong trên $\mathbb{Q}_p$ với $p \neq 2$. Parimala và Suresh chứng minh rằng mỗi dạng toàn phương trên $F$ có ít nhất $9$ biến đều có nghiệm không tầm thường [@parimalasuresh2010].

## Đi tiếp từ đây

T6 chứng minh công thức tích cho mọi trường số, và từ đó chứng minh định lý Hasse tổng quát. Ở đó, công thức trở thành một khẳng định về nhóm Brauer: các bất biến của một đại số trên một trường số có tổng bằng $0$. T4 nghiên cứu các đường cong giống $1$. Với chúng, có nghiệm tại mọi chỗ là chưa đủ. T13 xét các số chiều cao hơn. Ở đó, một công thức tích có thể cho thấy rằng không có điểm hữu tỉ nào, dù có điểm tại mọi chỗ. Đó là cản trở Brauer-Manin.

Mathlib có định lý Dirichlet (`Nat.forall_exists_prime_gt_and_eq_mod`), luật thuận nghịch (`legendreSym.quadratic_reciprocity`) và định lý Lagrange về bốn bình phương (`Nat.sum_four_squares`) [@mathlib2026]. Theo như ta biết, Mathlib chưa có công thức tích cho ký hiệu Hilbert, chưa có bổ đề Davenport-Cassels và chưa có định lý Hasse-Minkowski. Đó là các việc còn để ngỏ cho phần Lean của bộ sách này.

## Sách khác

Phần về ba bình phương, cùng các chứng minh của @thm:lhmk-given-symbols và @thm:lhmk-hasse-minkowski, theo mẫu của [@serre1973, Chương III và IV]. Cuốn [@cassels1978, Chương 6] chứng minh định lý theo một cách khác. Các chương sau của cuốn đó trình bày các dạng trên $\mathbb{Z}$, các giống của chúng và số lớp. Trong những bài giảng ngắn, [@cassels1991] giải thích nguyên lý này và việc nó không còn đúng với các đường cong giống $1$.
