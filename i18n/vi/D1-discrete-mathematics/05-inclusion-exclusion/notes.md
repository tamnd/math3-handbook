---
title: Ghi chú
source: content/D1-discrete-mathematics/05-inclusion-exclusion/notes.md
source_hash: "83308202"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài toán chiếc mũ bắt nguồn từ một trò chơi bài. Trong lần xuất bản đầu tiên của cuốn sách về các trò chơi may rủi, năm 1708, P. R. de Montmort nghiên cứu một trò chơi với mười ba lá bài cùng một chất. Các lá bài được lật lên lần lượt từng lá trong khi một người chơi đếm từ một đến mười ba, và Montmort hỏi xác suất để không lá bài nào xuất hiện đúng ở vị trí của số được đếm. Trong lần xuất bản thứ hai [@montmort1713], ông in lời giải của mình cùng các lá thư trao đổi với Nicolaus Bernoulli, trong đó có số đếm của @thm:derangement-count và hệ thức truy hồi của @exr:ie-derangement-recurrence. Quy tắc dấu cho $n$ tập ở @thm:inclusion-exclusion đã được A. de Moivre dùng trong các công trình về xác suất của ông, và vào thế kỷ mười chín, J. J. Sylvester cùng những người khác đã phát biểu nó ở dạng tổng quát.

L. Euler nghiên cứu số $\varphi(n)$ của F1 Chương 9 vào thế kỷ mười tám trong công trình của ông về số dư, và chứng minh công thức tích. Chữ cái $\varphi$ là của C. F. Gauss, còn tên gọi “totient” là của Sylvester. Cái sàng gạch bỏ các bội thì lâu đời hơn nhiều: nó được gắn với tên Eratosthenes, người làm việc ở Alexandria vào thế kỷ thứ ba trước Công nguyên. Các cái sàng có dấu, ở dạng của chương này, là điểm khởi đầu của lý thuyết sàng trong lý thuyết số, ngành đếm các số nguyên tố bằng những cận giống như các cận của Mục 6.

E. Lucas phát biểu bài toán ménage của @exr:ie-menage trong cuốn sách về lý thuyết số của ông [@lucas1891]. J. Touchard tìm ra công thức của bài tập năm 1934 [@touchard1934], nhưng không có chứng minh đầy đủ, và I. Kaplansky đưa ra chứng minh bằng nguyên lý bao hàm và loại trừ năm 1943 [@kaplansky1943], cùng với số đếm các cặp láng giềng của phần 2. C. E. Bonferroni công bố các bất đẳng thức của Mục 6 năm 1936 [@bonferroni1936], cho xác suất của hợp các biến cố, và thống kê ngày nay vẫn dùng chúng để kiểm soát nhiều phép kiểm định cùng một lúc.

## Đi tiếp từ đây

Chương 6 giải các hệ thức truy hồi như $D_n = (n-1)(D_{n-1} + D_{n-2})$ một cách tổng quát. Chương 7 tìm lại công thức của $D_n$ từ một hàm sinh mũ, và Chương 8 nghiên cứu các số Stirling $S(n, k)$ của Mục 4 qua hệ thức truy hồi riêng của chúng. Nguyên lý tổng quát có một phiên bản cho mọi tập sắp thứ tự bộ phận hữu hạn, gọi là phép nghịch đảo Möbius, được trình bày trong D2 Tổ hợp; @thm:inclusion-exclusion là trường hợp các tập con của $[n]$. Trong lý thuyết số, cùng ý tưởng đó cho hàm Möbius và các cái sàng đếm số nguyên tố. P1 Xác suất dùng nguyên lý này và các bất đẳng thức Bonferroni cho xác suất của hợp các biến cố, với các hoán vị không điểm bất động là ví dụ đầu tiên.

## Sách khác

[@levin2019, Chapter 1] miễn phí trên mạng và có một mục về nguyên lý này với các hoán vị không điểm bất động, các toàn ánh và nhiều bài tập. [@lovasz2003] trình bày nguyên lý bao hàm và loại trừ với cùng các ví dụ và cùng nhịp độ. [@stanley2012, Chapter 2] là tài liệu tham khảo cho các phương pháp sàng trong tổ hợp, trong đó có bài toán ménage và phép nghịch đảo Möbius. [@graham1994, Section 4.9] nghiên cứu $\varphi(n)$ và hàm Möbius, còn [@graham1994, Chapter 5] đếm các hoán vị không điểm bất động. [@hardy2008, Chapter 16] chứng minh các tính chất của $\varphi(n)$ trong lý thuyết số.
