---
title: Ghi chú
source: content/A4-rings/02-quotient-rings/notes.md
source_hash: "da7a5903"
translator: agent
reviewed_by: ""
---

## Lịch sử

Tính toán modulo một đa thức có trước khái niệm vành. Năm 1847 Cauchy mô tả các số phức như các đa thức thực được tính modulo $x^2 + 1$, chính là @ex:rquo-complex. Kronecker tổng quát hóa phương pháp này năm 1887 [@kronecker1887]. Ông thay các số đại số bằng các lớp đa thức modulo các hệ môđun, chẳng hạn một số nguyên tố cùng với một đa thức. Bằng cách này ông có thể tính toán với các nghiệm của một đa thức mà không cần chứng minh trước rằng có một trường chứa các nghiệm đó. @thm:rquo-adjoin-root là phép dựng của ông nói bằng ngôn ngữ hiện đại, và @exr:rquo-kronecker đi theo khung của ông.

Steinitz xây dựng lý thuyết trừu tượng về trường năm 1910 [@steinitz1910]. Ông dùng việc ghép thêm một nghiệm để biến mọi trường thành một phần của một trường trong đó mỗi đa thức tách được. Emmy Noether đưa lý thuyết iđêan và các định lý đẳng cấu về dạng tổng quát của chúng trong những năm 1920, và bài báo năm 1927 của bà [@noether1927] phát biểu chúng cho môđun. Iđêan nguyên tố và iđêan tối đại bắt nguồn từ lý thuyết iđêan của các vành số nguyên đại số, do Dedekind khởi đầu.

Năm 1929 Krull chứng minh rằng mọi iđêan thực sự của một vành giao hoán có đơn vị đều nằm trong một iđêan tối đại [@krull1929]. Ông dùng định lý sắp thứ tự tốt. Bổ đề Zorn năm 1935 [@zorn1935] cho chứng minh ngắn của @prop:rquo-maximal-exists, và chứng minh đó nay là chứng minh chuẩn.

## Đi tiếp từ đây

Chương 3 nghiên cứu các miền nguyên và dựng trường các thương của một miền nguyên. Chương 4 hỏi khi nào mọi iđêan đều là iđêan chính, như trong $\mathbb{Z}$ và $F[x]$, và dùng iđêan tối đại để phân tích thành các phần tử nguyên tố. Chương 6 đưa ra các tiêu chuẩn cho đa thức bất khả quy, để $F[x]/(f)$ là một trường. Chương 7 tách một thương $R/(IJ)$ thành một tích khi $I$ và $J$ nguyên tố cùng nhau. Chương 11 nghiên cứu các vành trong đó mọi xích iđêan đều dừng, và quay lại mối liên hệ giữa các điểm và các iđêan tối đại.

A5 bắt đầu từ @thm:rquo-adjoin-root. Tập này ghép thêm từng nghiệm một để dựng trường phân rã của một đa thức, và dựng một trường hữu hạn có $p^n$ phần tử với mỗi lũy thừa của số nguyên tố. Đại số giao hoán xem tập các iđêan nguyên tố của một vành như một không gian, và @fig:rquo-spec-z là một hình ảnh đầu tiên về nó.

## Sách khác

[@dummitfoote2004, Chapter 7] định nghĩa vành thương, chứng minh các định lý đẳng cấu cho vành, và nghiên cứu iđêan nguyên tố và iđêan tối đại với nhiều ví dụ. Chương 13 của sách dựng $F[x]/(f)$ như một trường chứa một nghiệm của $f$. [@dummitfoote2004, Chapter 9] nghiên cứu các vành đa thức và đưa ra các iđêan nguyên tố của $\mathbb{Z}[x]$.
