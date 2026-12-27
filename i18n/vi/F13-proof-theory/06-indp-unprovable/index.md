---
title: "Các mệnh đề đúng mà số học Peano không chứng minh được"
source: content/F13-proof-theory/06-indp-unprovable/index.md
source_hash: "ad2cb713"
translator: agent
reviewed_by: ""
---

Lấy số 4 và viết nó thành $2^2$. Thay mỗi số 2 bằng 3 rồi trừ đi 1. Ta được $3^3 - 1 = 26$. Viết 26 bằng các lũy thừa của 3, thay mỗi số 3 bằng 4 rồi trừ đi 1. Ta được 41. Sau đó đến 60, 83, 109, 139, và các số cứ tiếp tục tăng lâu hơn mức mà bất kỳ máy tính nào theo kịp. Dãy này có bao giờ đạt đến 0 không? Có, và dãy bắt đầu từ mỗi số khác cũng vậy. Chứng minh dùng các số thứ tự, và nó chỉ dài nửa trang.

Năm 1982 Kirby và Paris chỉ ra rằng số học Peano không thể chứng minh điều này. Mệnh đề không nói gì về các chứng minh, các chương trình hay các lý thuyết. Nó nói về các số và các lũy thừa của chúng, và học sinh trong một lớp học có thể chơi với nó. Chương 4 đã cho ta một câu đúng không có chứng minh trong $\mathsf{PA}$, là câu nói rằng $\mathsf{PA}$ phi mâu thuẫn. Trong chương này, các câu đến từ những phần khác của toán học: các số, các cây và các phép tô màu. @fig:indp-opening cho thấy câu đầu tiên trong số đó hoạt động ra sao.

::: figure fig:indp-opening {fig=f13-indp-opening width=0.95}
Chín số hạng đầu tiên của dãy Goodstein bắt đầu từ 4. Bên trái là các số, chúng tăng từ số hạng này sang số hạng kế tiếp. Bên phải là các số thứ tự của cùng những số hạng ấy, mỗi số thứ tự ở trên một bậc riêng, và chúng giảm từ số hạng này sang số hạng kế tiếp.
:::

Mọi kết quả về tính không chứng minh được của chương này đều có cùng một lý do. Mỗi mệnh đề nói rằng với mỗi điểm bắt đầu có một số, chẳng hạn độ dài của một quá trình hay đầu cuối của một khoảng. Xét như một hàm của điểm bắt đầu, số này tăng nhanh hơn mỗi hàm mà $\mathsf{PA}$ chứng minh là toàn phần. Kết quả của Chương 5 là có những hàm như vậy. Ở đây ta tìm thấy chúng bên trong những mệnh đề trông vô hại. @sec:indp-cichon tính chính xác độ dài của một dãy Goodstein, và @sec:indp-goodstein rút ra kết luận. @sec:indp-hydra và @sec:indp-hydra-unprovable làm điều tương tự cho một trận đấu giữa Hercules và một cái cây. @sec:indp-ramsey và @sec:indp-paris-harrington bàn về ví dụ được tìm thấy đầu tiên, một mệnh đề về các phép tô màu của Paris và Harrington. Trong @sec:indp-outlook, ta hỏi phương pháp này đi được bao xa.

## Mục tiêu

Sau chương này bạn có thể:

- tính các số hạng của một dãy Goodstein cùng với các số thứ tự của chúng, và nói dãy kết thúc ở cơ số nào;
- chứng minh rằng cơ số này là một giá trị của hệ thống phân cấp Hardy, và kết luận rằng $\mathsf{PA}$ không chứng minh rằng mọi dãy Goodstein đều kết thúc;
- phân biệt “với mỗi số bắt đầu có một chứng minh” với “có một chứng minh chung cho mọi số bắt đầu”;
- gán cho mỗi con hydra một số thứ tự, và chỉ ra rằng Hercules thắng với mỗi chiến lược;
- so sánh độ dài của một trận đấu với một hàm tăng quá nhanh đối với $\mathsf{PA}$;
- chứng minh định lý Ramsey vô hạn, rồi từ đó chứng minh nguyên lý Paris-Harrington;
- tô màu các số hạng của một dãy Goodstein sao cho không tập lớn tương đối nào chỉ có một màu, và giải thích vì sao khi đó $\mathsf{PA}$ không thể chứng minh nguyên lý này.

## Kiến thức cần có

Từ F3 bạn cần các cơ số di truyền (@eq:oar-bump, @lem:oar-hereditary) và các dãy Goodstein (@def:oar-goodstein, @thm:oar-goodstein). Từ Chương 3 bạn cần các mã (@def:onot-code), tổng tự nhiên (@def:onot-natural-sum), chuẩn (@def:onot-norm), các dãy cơ bản (@def:onot-fundamental-sequence) và quy nạp siêu hạn cho các công thức (@def:onot-ti-schema). Từ Chương 4 bạn cần @thm:gent-lower. Từ Chương 5 bạn cần hai hệ thống phân cấp (@def:ptot-fast-growing, @def:ptot-hardy, @thm:ptot-hardy), các chương trình tìm kiếm của @lem:ptot-search và kết quả @cor:ptot-epsilon.

Nếu bạn muốn có một ví dụ trọn vẹn về một mệnh đề không chứng minh được, hãy đọc các mục từ 6.1 đến 6.3. Sau đó có thể đọc các mục về hydra và các mục về phép tô màu theo thứ tự nào cũng được.
