---
title: "Ghi chú"
source: content/D12-algorithms/10-strings/notes.md
source_hash: "fefe7d99"
translator: agent
reviewed_by: ""
---

## Lịch sử

D. E. Knuth, J. H. Morris và V. R. Pratt cùng công bố bộ so khớp tuyến tính của @sec:str-kmp năm 1977 [@knuthmorrispratt1977]. Morris đã tìm ra nó khi ông viết một trình soạn thảo văn bản, còn Knuth và Pratt tìm ra nó một cách độc lập từ một kết quả về ôtômat. N. J. Fine và H. S. Wilf chứng minh định lý của họ về hai chu kỳ năm 1965, cho các dãy và cho các hàm của một biến thực [@fine1965]. P. Weiner dựng cây hậu tố trong thời gian tuyến tính năm 1973 [@weiner1973]. K. S. Booth tìm phép quay nhỏ nhất của một từ bằng hàm tiền tố năm 1980 [@booth1980].

R. M. Karp và M. O. Rabin công bố phương pháp dấu vân tay năm 1987 [@karp1987]. Họ chọn số nguyên tố một cách ngẫu nhiên, trong khi @sec:str-rabin-karp chọn cơ số. U. Manber và G. Myers đưa ra mảng hậu tố như một chỉ mục tốn ít bộ nhớ hơn cây hậu tố [@manber1993]. T. Kasai và các cộng sự tính mảng lcp trong thời gian tuyến tính năm 2001 [@kasai2001]. J. Kärkkäinen, P. Sanders và S. Burkhardt dựng mảng hậu tố trong thời gian tuyến tính bằng đệ quy trên hai phần ba số hậu tố [@karkkainen2006].

## Đi tiếp từ đây

Chương 11 viết đầu vào của các bài toán dưới dạng xâu trên một bảng chữ cái, và đo kích thước của chúng bằng số chữ cái. D15 Thuật toán ngẫu nhiên xét các dấu vân tay cùng với các cách dùng khác của lựa chọn ngẫu nhiên, và các phương pháp luôn đúng so với các phương pháp có lẽ đúng. Ôtômat của @sec:str-kmp là một ôtômat hữu hạn, và D2 cùng F5 Tính toán được nghiên cứu các máy này và các ngôn ngữ mà chúng chấp nhận.

## Sách khác

T. H. Cormen, C. E. Leiserson, R. L. Rivest và C. Stein [@cormen2022, Chapter 32] trình bày bộ so khớp ngây thơ, Rabin-Karp, ôtômat của một mẫu, Knuth-Morris-Pratt và mảng hậu tố. D. Gusfield [@gusfield1997] trình bày so khớp chính xác, cây hậu tố và các ứng dụng của chúng, và việc gióng hàng các dãy trong sinh học.
