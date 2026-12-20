---
title: Ghi chú
source: content/F5-computability/09-incompleteness-theorems/notes.md
source_hash: "05838161"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1931, Gödel chứng minh định lý thứ nhất cho các lý thuyết $\omega$-phi mâu thuẫn, bằng hàm $\beta$ và câu phủ nhận tính khả chứng của chính nó, và ông công bố trước định lý thứ hai [@godel1931]. Năm 1936, Rosser thay tính $\omega$-phi mâu thuẫn bằng tính phi mâu thuẫn [@rosser1936]. Hilbert và Bernays đưa ra chứng minh đầy đủ đầu tiên của định lý thứ hai vào năm 1939 [@hilbertbernays1939], và năm 1955 Löb đơn giản hóa các điều kiện của họ để trả lời câu hỏi của Henkin [@lob1955]. Kleene suy ra tính bất toàn từ lý thuyết các hàm tính được và từ các tập không tách được bằng tập quyết định được [@kleene1952]. Năm 1953, Tarski, Mostowski và Robinson đưa ra khái niệm không quyết định được một cách cốt yếu, lý thuyết hữu hạn $\mathsf{Q}$ và phương pháp diễn giải [@tarski1953]. Julia Robinson định nghĩa $\mathbb{Z}$ trong trường $\mathbb{Q}$ vào năm 1949 [@robinson1949], và Tarski quyết định được lý thuyết của trường số thực [@tarski1951]. Tennenbaum công bố định lý của ông trong một bản tóm tắt năm 1959 [@tennenbaum1959].

## Đi tiếp từ đây

Chương 10 đếm các lượng từ đứng trước một công thức bị chặn và dựng phân cấp số học trên các tập $\Sigma_1$ của chương này. Chương 12 chứng minh định lý bất toàn của Chaitin, rút ra tính bất toàn từ thông tin thay vì từ bài toán dừng. Chương 13 làm mạnh @thm:ginc-ce-sigma-one: mọi tập c.e. đều được định nghĩa bởi một phương trình đa thức, hoàn toàn không có lượng từ bị chặn. F13 chứng minh tính phi mâu thuẫn của $\mathsf{PA}$ bằng quy nạp dọc theo một số thứ tự, một chứng minh mà định lý thứ hai buộc phải nằm ngoài $\mathsf{PA}$.

## Sách khác

[@smith2013] chứng minh các định lý bất toàn theo cả hai cách, bằng bổ đề đường chéo và bằng tính toán được, và chứng minh chi tiết các điều kiện suy dẫn được. [@kaye1991] trình bày các mô hình của $\mathsf{PA}$, kèm định lý Tennenbaum cho phép nhân. [@mathlib2026] có hàm $\beta$ dưới tên `Nat.beta`, cùng `Nat.unbeta` và `Nat.beta_unbeta_coe`.
