---
title: "Ghi chú"
source: content/F13-proof-theory/01-hilberts-program/notes.md
source_hash: "25d12e57"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hilbert đã có một phiên bản đầu tiên của chương trình trong một bài giảng ở Heidelberg năm 1904 [@zach2007]. Ông trở lại với nó sau năm 1917, với P. Bernays là cộng sự gần gũi nhất. Bài giảng năm 1925 của ông về cái vô hạn là bản trình bày được biết đến nhiều nhất, với sự so sánh giữa các mệnh đề lý tưởng và các điểm lý tưởng [@hilbert1926]. W. Ackermann, J. von Neumann và những người khác đi tìm các chứng minh của tính phi mâu thuẫn cho những phần của số học. Hai tập sách của Hilbert và Bernays tập hợp các kết quả [@hilbertbernays1968; @hilbertbernays1939].

K. Gödel thông báo các định lý của mình năm 1930 và công bố chúng năm 1931 [@godel1931]. Ông viết rằng định lý thứ hai không trái với quan điểm của Hilbert, vì có thể có những chứng minh hữu hạn luận không viết được trong hệ. Tập thứ hai của Hilbert và Bernays có chứng minh đầy đủ đầu tiên của định lý thứ hai, từ các điều kiện về công thức khả chứng. Ba điều kiện ở dạng dùng trong cuốn sách này là của M. Löb, người đã dùng chúng cho định lý của ông [@lob1955].

T. Skolem đã xây dựng số học từ đệ quy và không dùng lượng từ trước khi $\mathsf{PRA}$ có tên [@skolem1923]. Việc lý thuyết này là dạng chính xác của lập luận hữu hạn luận là luận đề của W. W. Tait [@tait1981]. J. B. Rosser thay đổi khái niệm chứng minh để cải tiến định lý thứ nhất [@rosser1936]. S. Feferman nghiên cứu xem các khẳng định về tính phi mâu thuẫn phụ thuộc thế nào vào công thức cho các tiên đề [@feferman1960], và @exr:hilp-strange-axioms theo ý tưởng của ông. T. Arai tìm ra các công thức kiểu Rosser mà điều kiện suy dẫn được thứ hai hoặc thứ ba đúng [@arai1990].

## Đi tiếp từ đây

Chương 2 bắt đầu với công cụ của cuốn sách, đó là khử cắt. Chương 4 chứng minh rằng $\mathsf{PA}$ phi mâu thuẫn, với $\mathsf{PRA}$ và thêm một nguyên lý, và dùng phép mã hóa của @sec:hilp-arithmetization. Chương 8 tìm thấy $\mathsf{PRA}$ bên trong $\mathsf{PA}$ và chứng minh rằng những phần nhỏ của $\mathsf{PA}$ chứa nó. Ở đó các tính chất của @def:hilp-contains-pra được chứng minh. Chương 10 có các mở rộng bảo toàn với các tập, và đó là những câu trả lời hiện đại tốt nhất cho @eq:hilp-remaining-question.

Ba điều kiện suy dẫn được có thể đọc như những luật cho một ký hiệu $\Box$, không cần số học nào. Cùng với định lý Löb làm một luật nữa, chúng tạo thành một logic mô thái, đó là logic khả chứng. Logic này mô tả chính xác những gì $\mathsf{PA}$ chứng minh về công thức khả chứng của chính nó [@boolos1994]. Cuốn sách này không trình bày logic đó.

## Sách khác

Bài tổng quan của Zach [@zach2007] có phần lịch sử và cuộc thảo luận triết học, với nhiều tài liệu tham khảo. Cuốn sách của Lindström [@lindstrom2017] đi xa hơn trong các chủ đề của @sec:hilp-second, @sec:hilp-relative và @sec:hilp-speedup: các khẳng định về tính phi mâu thuẫn, các phép diễn giải, tính bảo toàn một phần và độ dài của các chứng minh. Giáo trình của Smith [@smith2013] là một con đường chậm hơn đi qua các định lý bất toàn, với các điều kiện suy dẫn được.
