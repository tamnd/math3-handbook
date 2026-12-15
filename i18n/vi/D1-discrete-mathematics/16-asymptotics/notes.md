---
title: Ghi chú
source: content/D1-discrete-mathematics/16-asymptotics/notes.md
source_hash: "18033721"
translator: agent
reviewed_by: ""
---

## Lịch sử

P. Bachmann đưa ra ký hiệu $O$ trong một cuốn sách về lý thuyết số năm 1894, và E. Landau dùng nó rộng rãi đến mức nó thường được gọi là ký hiệu Landau. G. H. Hardy và J. E. Littlewood dùng $\Omega$ năm 1914 với một nghĩa yếu hơn, là “không phải $o$”. Năm 1976, D. E. Knuth đề xuất các nghĩa của $\Omega$ và $\Theta$ mà khoa học máy tính dùng ngày nay [@knuth1976]. J. Hartmanis và R. E. Stearns đo chi phí của một phép tính bằng số bước của nó như một hàm của kích thước đầu vào [@hartmanis1965], và cách đo này trở thành thước đo chuẩn của lý thuyết độ phức tạp.

Sắp xếp trộn nằm trong số các chương trình đầu tiên được viết cho một máy tính có chương trình lưu trữ: J. von Neumann viết nó năm 1945. Tìm kiếm nhị phân và sắp xếp chèn xuất hiện trong các bài giảng năm 1946 của J. Mauchly, lần thảo luận đầu tiên được công bố về sắp xếp bằng máy tính. Tập thứ ba của Knuth kể lại lịch sử này và phân tích chi tiết các phương pháp [@knuth1998]. Một phiên bản của tìm kiếm nhị phân đúng với mọi độ dài của danh sách chỉ xuất hiện năm 1960, do D. H. Lehmer đưa ra, và năm 2006 J. Bloch báo cáo rằng lỗi của @pit:asy-mid-overflow đã nằm trong thư viện Java suốt nhiều năm.

Năm 1960, trong một seminar, A. N. Kolmogorov phỏng đoán rằng để nhân hai số có $n$ chữ số cần khoảng $n^2$ phép toán. Trong vòng một tuần, A. Karatsuba, một sinh viên trong seminar, tìm ra phương pháp của Mục 5 [@karatsuba1962]. V. Strassen làm điều tương tự cho ma trận năm 1969 [@strassen1969]. J. L. Bentley, D. Haken và J. B. Saxe phát biểu định lý thợ năm 1980 [@bentley1980], và M. Akra và L. Bazzi giải các hệ thức truy hồi với các phần có kích thước khác nhau năm 1998 [@akra1998].

E. W. Dijkstra thiết kế thuật toán của mình năm 1956, trong khoảng hai mươi phút tại một quán cà phê ở Amsterdam, không dùng bút chì và giấy, để cho thấy sức mạnh của một máy tính mới. Ông công bố nó năm 1959 [@dijkstra1959]. M. L. Fredman và R. E. Tarjan làm cho nó chạy trong $O(m + n \log n)$ bước bằng đống Fibonacci [@fredman1987]. Vì thuật toán Dijkstra cũng sắp xếp các đỉnh theo khoảng cách của chúng, điều này từ lâu được coi là giới hạn, cho đến khi R. Duan, J. Mao, X. Mao, X. Shu và L. Yin tìm ra một phương pháp nhanh hơn cho các đồ thị có hướng thưa năm 2025 [@duan2025].

Năm 1959, L. R. Ford và S. M. Johnson tìm ra phương pháp trộn và chèn, dùng ít phép so sánh hơn sắp xếp trộn với $n$ nhỏ và đạt cận $\lceil \log_2 n! \rceil$ với $n \le 11$. S. Cook định nghĩa tính NP-đầy đủ năm 1971 [@cook1971], và L. Levin tìm ra cùng ý tưởng đó một cách độc lập. Danh sách 21 bài toán NP-đầy đủ năm 1972 của R. Karp [@karp1972] cho thấy hiện tượng này phổ biến đến mức nào. Từ năm 2000, câu hỏi P có bằng NP hay không là một trong bảy Bài toán Thiên niên kỷ của Viện Toán học Clay.

## Đi tiếp từ đây

C2 Thuật toán tiếp nối chương này. Nó trình bày thêm các phương pháp sắp xếp, đống và các cấu trúc dữ liệu khác, các thuật toán đồ thị như cây khung nhỏ nhất và luồng, quy hoạch động, và các lớp P và NP với các phép quy dẫn giữa các bài toán. N1 Giải tích định nghĩa giới hạn một cách tổng quát, các ký hiệu $o$ và $O$ gần một điểm, và chứng minh công thức Stirling. Các cận của Mục 3 cho $H_n$ và $\log_2 n!$ trở lại ở đó như những ví dụ về tích phân.

## Sách khác

T. H. Cormen, C. E. Leiserson, R. L. Rivest và C. Stein [@cormen2022, Chapters 2 to 4, 8 and 22] là sách giáo khoa chuẩn về thuật toán; sách trình bày mỗi chủ đề của chương này dài hơn, kể cả định lý thợ tổng quát. Tập thứ ba của Knuth [@knuth1998, Sections 5.2 and 5.3] phân tích sắp xếp chèn, sắp xếp trộn và số phép so sánh nhỏ nhất với độ chính xác cao. R. L. Graham, D. E. Knuth và O. Patashnik [@graham1994, Chapter 9] trình bày kỹ lưỡng ký hiệu $O$, với các tổng, các số điều hòa và công thức Stirling.
