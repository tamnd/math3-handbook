---
title: "Hàm một chiều và tính giả ngẫu nhiên"
source: content/C9-cryptography/02-pseudorandomness/index.md
source_hash: "467e7ccf"
translator: agent
reviewed_by: ""
---

128 bit ngẫu nhiên có làm được việc của một triệu bit ngẫu nhiên không? Cận của Shannon nói là không, nếu kẻ tấn công có thời gian không giới hạn. Chương này nói là có, nếu kẻ tấn công phải hiệu quả và nếu có một bài toán khó trung bình. Bài toán đó có thể thuộc gần như bất kỳ loại nào. Ta chỉ cần một hàm dễ tính và khó nghịch đảo.

::: figure fig:owfn-map {fig=c9-owfn-map width=1.0}
Các phép suy ra của chương này. Một mũi tên từ hộp này đến hộp khác nói rằng đối tượng thứ nhất cho đối tượng thứ hai. Bốn hộp tô màu đi đến được nhau, nên hoặc cả bốn đối tượng đều tồn tại, hoặc không đối tượng nào tồn tại. Mũi tên đứt nét được phát biểu mà không chứng minh (@prop:owfn-hill). Các hoán vị một chiều cho mọi thứ còn lại, nhưng chưa ai biết đường nào quay về chúng.
:::

@fig:owfn-map là kế hoạch của chương. Từ một hoán vị một chiều, ta rút ra một bit trông như ngẫu nhiên, rồi nhiều bit, rồi một hàm có số giá trị lớn theo hàm mũ, và rồi một hoán vị. Mỗi mũi tên là một phép quy dẫn an toàn với độ hao hụt chính xác, và gần như mọi mũi tên đều dùng lập luận lai (@thm:secd-hybrid). Chưa ai chứng minh được rằng hộp đầu tiên không rỗng. Vì vậy mỗi định lý ở đây có dạng: nếu điều này khó, thì điều kia an toàn.

## Mục tiêu

Sau chương này, bạn có thể:

- dự đoán đầu ra của một bộ sinh tuyến tính từ một vài số hạng;
- định nghĩa một hàm một chiều, và nói những ứng viên nào đang được dùng;
- tìm một xâu ẩn nhờ một máy tiên tri chỉ đúng thường xuyên hơn một đồng xu một chút;
- dựng một bộ sinh an toàn từ một hoán vị một chiều và kéo dài đầu ra của nó, với độ hao hụt chính xác;
- dùng sự tương đương giữa tính an toàn và việc không dự đoán được bit kế tiếp;
- dựng một hàm giả ngẫu nhiên từ một bộ sinh, và một hoán vị giả ngẫu nhiên từ một hàm;
- tính xem sau bao nhiêu truy vấn thì một hoán vị không còn trông giống một hàm nữa.

## Kiến thức cần có

Từ Chương 1 bạn cần lợi thế (@def:secd-advantage, @def:secd-distinguisher), lập luận lai (@thm:secd-hybrid), kẻ tấn công hiệu quả và hàm không đáng kể (@def:secd-efficient, @def:secd-negligible), phép quy dẫn (@def:secd-reduction) và bổ đề về hiệu (@lem:secd-difference). Từ P1 bạn cần các biến cố [[pairwise-independent|độc lập từng đôi]], [[variance|phương sai]] (@def:variance), bất đẳng thức Chebyshev (@thm:chebyshev-inequality) và bài toán ngày sinh (@prop:birthday). Từ A5 bạn cần [[linear-feedback-shift-register|thanh ghi dịch phản hồi tuyến tính]] (@def:ffld-lfsr). Từ T1 bạn cần cấp modulo $n$ (@prop:ord-divides), các [[primitive-root|căn nguyên thủy]] (@thm:ord-primitive-p), các [[quadratic-residue|thặng dư bậc hai]] cùng tiêu chuẩn Euler (@thm:qres-euler-criterion), và số căn bậc hai modulo $n$ (@prop:qres-mod-n-count).
