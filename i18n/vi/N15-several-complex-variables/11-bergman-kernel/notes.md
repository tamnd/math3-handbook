---
title: "Ghi chú"
source: content/N15-several-complex-variables/11-bergman-kernel/notes.md
source_hash: "5df0e006"
translator: agent
reviewed_by: ""
---

## Lịch sử

Stefan Bergman bắt đầu viết luận án ở Berlin vào năm 1920, dưới sự hướng dẫn của Richard von Mises. Luận án nói về khai triển của các hàm điều hòa theo các hàm trực giao, và được công bố năm 1922 [@bergman1922; @sauer2026]. Năm 1932, trong kỳ thi để trở thành giảng viên đại học, ông trình bày về các hàm trực giao của hai biến phức. Năm 1933, ông mất vị trí của mình theo luật mới của chính quyền Quốc xã [@sauer2026].

Đối với nửa sau của chương, ta dựa theo một bài tường thuật của Range [@range2010]. Các phương trình tiếp xúc đã có trong một bài báo của Wirtinger từ năm 1926. Severi chứng minh một định lý thác triển cho các hàm giải tích thực vào năm 1931. Hellmuth Kneser tìm ra phép thác triển sang một phía vào năm 1936, cho các hàm liên tục ở gần một điểm giả lồi mạnh trong $\mathbb{C}^2$. Lewy chứng minh lại định lý này hai mươi năm sau [@lewy1956], và ông không biết bài báo của Kneser. Một năm sau đó, ông công bố phương trình không có nghiệm [@lewy1957].

Định lý của Mục 11.7 thường mang tên Bochner, vì bài báo của ông về định lý Hartogs [@bochner1943]. Theo Range, tên gọi này là một sai lầm. Fichera chứng minh định lý mà không cần dữ liệu giải tích thực vào năm 1957. Kohn và Rossi nghiên cứu các dạng trên biên của một miền trong một đa tạp phức. Hai ông thác triển các hàm CR trơn từ biên vào miền, với một điều kiện về dạng Levi [@kohnrossi1965].

Định lý Fefferman về dáng điệu của nhân ở biên ra đời năm 1974 [@fefferman1974]. Chứng minh sau đó của Bell và Ligocka cho các ánh xạ chỉ dùng tính chính quy của phép chiếu Bergman [@bellligocka1980].

## Đi tiếp từ đây

Chương 12 dùng nhân có trọng, @prop:berg-weight. Một định lý thác triển kèm theo một cận cho ta các đánh giá dưới của $K_\varphi(z, z)$, và các đánh giá như vậy mô tả các cực điểm của một hàm đa điều hòa dưới.

Nếu một miền bị chặn có một thương compact theo một nhóm rời rạc các tự đẳng cấu thì miền đó phải có bao nhiêu tính đối xứng? Đối với một miền như vậy, nếu miền được cho bởi các bất đẳng thức đa thức, một bản thảo ngày 24 tháng 9 năm 2026 khẳng định rằng miền đó song chỉnh hình với một miền đối xứng bị chặn [@openai2026semialgebraic]. Một bản thảo ngày 25 tháng 9 năm 2026 nói về một miền co rút được có số chiều ba với một mêtric Kähler đầy đủ. Mọi độ cong nhát cắt thực của miền này đều nằm giữa hai hằng số âm. Bản thảo khẳng định rằng miền này không song chỉnh hình với bất kỳ miền bị chặn nào [@openai2026pinched]. Hai bản thảo này chưa được bình duyệt.

## Liên hệ: phương trình đạo hàm riêng

N9 chứng minh định lý Cauchy-Kovalevskaya, @thm:pcl-kovalevskaya: với dữ liệu giải tích thực, một phương trình tuyến tính có các nghiệm địa phương. Kết quả của @thm:berg-lewy cho thấy rằng không thể thay “giải tích thực” bằng “trơn”. Đối với các toán tử có hệ số hằng, không có trở ngại nào như vậy [@malgrange1956].

## Liên hệ: hình học Riemann

Phần thực của mêtric Bergman là một mêtric Riemann theo nghĩa của G8, và các tự đẳng cấu của miền là các phép đẳng cự. Trên hình cầu, đây là mêtric hyperbolic phức. Hình học vi phân có một mêtric bất biến thứ hai, là mêtric Kähler-Einstein đầy đủ. Hai mêtric này trùng nhau trên hình cầu. Trên một miền giả lồi bị chặn có biên trơn và có kiểu hữu hạn trong $\mathbb{C}^2$, hai mêtric này trùng nhau, sai khác một thừa số, chỉ khi miền song chỉnh hình với hình cầu [@savalexiao2023].

## Sách khác

Krantz [@krantz2001] trình bày nhân Bergman, các mêtric bất biến và phương trình Lewy. Range [@range1986] phát triển lý thuyết bằng các công thức tích phân và áp dụng lý thuyết vào dáng điệu ở biên của các ánh xạ song chỉnh hình. Phép thác triển các hàm CR bằng phương trình $\bar\partial$ cũng có trong cuốn sách của Hörmander [@hormander1990], và bài báo năm 1965 của ông có các đánh giá cho nhân ở biên [@hormander1965]. Boas và Straube viết một bài tổng quan về tính chính quy ở biên của phép chiếu Bergman [@boasstraube1996]. Bài tổng quan của Merker và Porten nói về các hàm CR trên các đa tạp con có đối chiều bất kỳ [@merkerporten2006].

## Lean

Mathlib có các không gian Hilbert gồm các hàm với một nhân tái sinh, `RKHS`, có nhân `RKHS.kernel` và công thức tái sinh `RKHS.kerFun_inner` [@mathlib2026]. Phép chiếu trực giao lên một không gian con đóng là `Submodule.starProjection`. Trong Mathlib ta không tìm thấy không gian $A^2(\Omega)$, quy tắc biến đổi, các hàm CR hay phương trình Lewy.
