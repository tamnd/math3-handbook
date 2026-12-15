---
title: Đọc và viết chứng minh, với Lean
source: content/F1-proofs/12-lean-proofs/index.md
source_hash: "a4629988"
translator: agent
reviewed_by: ""
---

Đến đây bạn đã đọc và viết nhiều chứng minh: chứng minh trực tiếp, chứng minh bằng phản chứng và chứng minh chia trường hợp, chứng minh bằng quy nạp, các chứng minh về tập hợp, về hàm và về lực lượng. Chương cuối này nhìn vào chính các chứng minh. Bạn đọc một chứng minh mà bạn không viết ra như thế nào? Bạn biến một trang ghi chép thành một chứng minh mà một người bạn kiểm tra được như thế nào? Những lỗi nào hay gặp, và bạn tìm ra chúng bằng cách nào? Và khi một máy tính nói rằng một chứng minh là đúng, điều đó có nghĩa là gì? @fig:two-checks cho thấy câu trả lời của chương này trong một hình.

::: figure fig:two-checks {fig=f1-two-checks width=1.0}
Ai kiểm tra cái gì. Người đọc kiểm tra mỗi bước của một chứng minh với một phần tin tưởng, còn Lean kiểm tra mỗi bước mà không tin tưởng gì. Cả hai đều kiểm tra rằng chứng minh chứng minh được mệnh đề. Bước nét đứt, từ điều bạn muốn nói đến mệnh đề mà bạn viết ra, không có ai kiểm tra ngoài bạn.
:::

Chương có hai nửa. Ba mục đầu nói về chứng minh trên giấy. Chúng đưa ra một phương pháp để đọc một chứng minh, cùng các phần và các từ của một chứng minh viết tốt. Sau đó chúng liệt kê năm lỗi mà bạn sẽ gặp đi gặp lại, trong bài của người khác và trong bài của chính bạn. Ba mục cuối nói về Lean. Mỗi chương trước làm một chứng minh trong Lean, mỗi lần với một vài tactic. Ở đây các tactic được gom lại trong một bảng, cùng với bước của chứng minh trên giấy mà mỗi tactic thực hiện. Sau đó ta xem cách tìm một bổ đề trong Mathlib, và xem Lean kiểm tra gì và không kiểm tra gì.

Hai nửa gặp nhau ở một ý. Một chứng minh là một danh sách các bước, mỗi bước suy ra từ những gì đứng trước nó theo một quy tắc. Người đọc kiểm tra các bước một cách cẩn thận và với một phần tin tưởng. Lean kiểm tra chúng mà hoàn toàn không tin tưởng gì. Không bên nào kiểm tra rằng mệnh đề nói đúng điều bạn muốn nói, và phần đó vẫn là việc của bạn.

Phần lớn bài tập của chương này là bài tập Lean. Bạn học được nhiều hơn từ chúng nếu bạn chạy Lean, nhưng những bài đầu có thể làm trên giấy. Hãy làm bài tập cùng một người bạn: một người viết, người kia đọc với vai người hoài nghi, rồi hai người đổi vai.

## Mục tiêu

Sau chương này, bạn có thể:

- đọc một chứng minh theo bốn bước: tìm mục tiêu, tìm kế hoạch, kiểm tra từng bước, thử trên một ví dụ;
- viết một chứng minh theo một thứ tự tốt, với các từ quen dùng, ký hiệu rõ ràng và mức chi tiết phù hợp;
- tìm ra năm lỗi hay gặp trong một chứng minh: chứng minh mệnh đề đảo, thiếu một trường hợp, lượng từ sai thứ tự, chia cho 0, và lập luận vòng quanh;
- biến một chứng minh ngắn trên giấy thành một chứng minh Lean với các tactic `intro`, `apply`, `exact`, `rw`, `simp`, `induction`, `rcases`, `use`, `constructor`, `omega` và `decide`;
- tìm một bổ đề trong Mathlib theo tên của nó, bằng `exact?` và `apply?`, và bằng tài liệu;
- nói được một chứng minh Lean bảo đảm điều gì, và kiểm tra rằng một mệnh đề Lean nói đúng điều nó cần nói.

## Kiến thức cần có

Chương này dùng toàn bộ cuốn sách, nhưng không có gì mới. Bạn cần logic của Chương 1 và 2, các phương pháp chứng minh của Chương 3 và phép quy nạp của Chương 7. Các ví dụ dùng tập hợp (Chương 4), hàm (@prop:comp-surjective), quan hệ chia hết (@prop:divides-rules) và các số tự nhiên của Chương 11. Với các mục về Lean, bạn cần đã đọc ít nhất một mục về Lean của một chương trước, chẳng hạn @sec:proofs-in-lean.
