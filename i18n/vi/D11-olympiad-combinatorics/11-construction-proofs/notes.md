---
title: Ghi chú
source: content/D11-olympiad-combinatorics/11-construction-proofs/notes.md
source_hash: "02582108"
translator: agent
reviewed_by: ""
---

## Lịch sử

Leonardo xứ Pisa đưa ra một quy tắc tham lam cho các phân số đơn vị trong cuốn Liber Abaci năm 1202, giữa nhiều quy tắc cho cùng một việc [@sigler2002]. J. J. Sylvester phát biểu quy tắc tham lam của @prop:cons-egyptian năm 1880 và chứng minh rằng nó dừng [@sylvester1880]. Ông cũng xem xét sự tăng nhanh của các mẫu số, điều mà khai triển của $\frac{35}{47}$ trong @exr:cons-egyptian-code cho thấy.

F. Gray ở Phòng thí nghiệm Bell Telephone nộp đơn xin bằng sáng chế cho mã phản chiếu năm 1947, và bằng sáng chế được cấp năm 1953 [@gray1953]. M. H. Martin công bố quy tắc của @exr:cons-prefer-one năm 1934 [@martin1934], nên các dãy của @def:cons-de-bruijn đã được biết đến trước khi có tên. N. G. de Bruijn đếm chúng năm 1946 bằng một đồ thị trên các từ, như trong @thm:cons-de-bruijn [@debruijn1946]. Năm 1975, sau khi R. P. Stanley tìm thấy nguồn cũ hơn, de Bruijn viết rằng C. Flye Sainte-Marie đã tìm ra cùng phép đếm đó năm 1894 [@debruijn1975]. Y. Caro tìm ra cận của @exr:cons-caro-wei trong một báo cáo năm 1979, và V. K. Wei tìm ra nó một cách độc lập trong một bản ghi nhớ năm 1981 [@caro1979; @wei1981].

Năm bài toán có tên đến từ kỳ thi Olympic Toán học Quốc tế. Các quân xe hòa bình của @prop:cons-rooks là Bài 2, và các đồng xu của @exr:cons-cape-town là Bài 5, của kỳ thi Olympic lần thứ 55, tổ chức tại Cape Town năm 2014 [@imo2014]. Sáu hộp của @prop:cons-boxes là Bài 5 của kỳ thi Olympic lần thứ 51, tổ chức tại Astana năm 2010 [@imo2010]. Những con bọ chét của @exr:cons-fleas và các lá bài của @prop:cons-magician là Bài 3 và Bài 4 của kỳ thi Olympic lần thứ 41, tổ chức tại Taejon năm 2000 [@imo2000]. Những viên đá của @prop:cons-stones là Bài 4 của kỳ thi Olympic lần thứ 59, tổ chức tại Cluj-Napoca năm 2018 [@imo2018]. Tam giác Nhật Bản của @prop:cons-japanese là Bài 5 của kỳ thi Olympic lần thứ 64, tổ chức tại Chiba năm 2023 [@imo2023]. Chứng minh cận của nó bằng tổng các hàng theo ghi chú của E. Chen, người ghi công nó cho H. Ng [@chen2023].

## Đi tiếp từ đây

D12, Thuật toán, nghiên cứu các thuật toán tham lam trong Chương 7 và chứng minh chúng đúng bằng các lập luận trao đổi, phương pháp của @exr:cons-coins-best. Nó cũng cho các công cụ để chặn thời gian một thuật toán chạy, điều mà chương này cố ý bỏ qua trong @prop:cons-boxes.

D3, Lý thuyết đồ thị, nghiên cứu đồ thị có hướng trong Chương 9 và chứng minh định lý ma trận-cây trong Chương 10. Một dạng của định lý đó cho đồ thị có hướng đếm các chu trình Euler của một đồ thị như $D_k$, và điều này cho phép đếm của @exr:cons-de-bruijn-count.

Chương tiếp theo chuyển sang trò chơi. Một chiến lược thắng cũng là một phép xây dựng, như trong @prop:cons-stones: một người chơi dựng một nước đáp trả cho mọi nước đi của người kia.

## Sách khác

[@engel1998] có các chương về nguyên lý quy nạp và về trò chơi, với nhiều bài toán mà câu trả lời là một ví dụ phải được dựng. [@zeitz2017] cho thấy cách đoán câu trả lời từ các trường hợp nhỏ, đó là bước đầu tiên của mỗi phép xây dựng trong chương này.
