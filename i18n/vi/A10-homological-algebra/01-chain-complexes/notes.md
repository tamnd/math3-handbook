---
title: "Ghi chú"
source: content/A10-homological-algebra/01-chain-complexes/notes.md
source_hash: "607f1670"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cho đến những năm 1920, các nhà tôpô mô tả một không gian bằng các con số: hạng và hệ số xoắn của các ma trận liên thuộc. Năm 1925, Emmy Noether chỉ ra rằng các con số này mô tả một nhóm [@noether1925]. Năm 1929, Mayer đưa ra các phức xích, cùng các chu trình và các nhóm đồng điều của chúng, như những đối tượng thuần túy đại số [@mayer1929]. Năm 1947, Kelley và Pitcher đặt tên cho dãy khớp và nghiên cứu các dãy phức xích [@kelley1947]. Eilenberg và Steenrod cho phép bậc là mọi số nguyên, và đọc một phức đối xích như một phức xích theo @eq:chcx-index. Cuốn sách của họ cũng phát biểu bổ đề năm [@eilenbergsteenrod1952]. Bổ đề con rắn xuất hiện trong cuốn sách của Cartan và Eilenberg [@cartaneilenberg1956].

Sau đó Buchsbaum [@buchsbaum1955] và Grothendieck [@grothendieck1957] tìm ra các tiên đề cho những phạm trù mà trong đó mọi điều này đều đúng. Công trình của họ đặt ra câu hỏi làm thế nào để chứng minh một bổ đề về biểu đồ mà không có phần tử. Định lý nhúng là một câu trả lời, và @sec:chcx-covers là một câu trả lời khác. Bài báo của Weibel [@weibel1999] kể lịch sử này một cách chi tiết, và ở đây chúng tôi theo bài báo đó.

## Đi tiếp từ đây

Chương 2 nối đối đồng điều của ba phức thành một dãy khớp dài nhờ @thm:chcx-snake. Chương 3 thay một vật bằng một phức các vật xạ ảnh hay các vật nội xạ, và Chương 4 áp dụng các hàm tử cho nó. @cor:chcx-rows-qis là công cụ so sánh hai cách thay như vậy, và nó làm cho Tor và Ext đối xứng trong Chương 5. Chương 9 làm tinh @thm:chcx-acyclic-rows thành các dãy phổ. Các Chương 11 và 12 xây dựng phạm trù dẫn xuất từ $\mathsf{K}(\mathcal{A})$.

Mathlib [@mathlib2026] định nghĩa `CochainComplex`, `Homotopy`, `HomotopyCategory` và `QuasiIso` như ở đây, cho các phức trong mọi phạm trù thích hợp. @prop:chcx-covers là `CategoryTheory.epi_iff_surjective_up_to_refinements`, và @prop:chcx-exact-covers là `CategoryTheory.ShortComplex.exact_iff_exact_up_to_refinements`. Tệp đó ghi nhận phương pháp này là từ các ghi chép chưa công bố của George Bergman. Vi phân của `CochainComplex.HomComplex` có dấu của @eq:chcx-hom-complex.

## Sách khác

Chương 1 của [@weibel1994] trình bày cùng các chủ đề này với các phức xích. [@gelfandmanin2003, Chapter III] đi thẳng từ các phức đến phạm trù dẫn xuất. [@kashiwaraschapira2006, Chapter 11] xét các phức trong các phạm trù cộng tính, với phép dịch chuyển và phức kép. [@maclane1963, Chapter XII] săn các vật con và các vật thương thay cho các phần tử.
