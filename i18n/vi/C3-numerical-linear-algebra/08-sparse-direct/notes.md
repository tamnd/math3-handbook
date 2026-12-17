---
title: Ghi chú
source: content/C3-numerical-linear-algebra/08-sparse-direct/notes.md
source_hash: "a18fdf7d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phép khử thưa bắt đầu từ các ứng dụng. H. M. Markowitz chọn các phần tử trụ của LU thưa trong quy hoạch tuyến tính năm 1957 [@markowitz1957]. S. Parter mô tả phép khử trên đồ thị của một ma trận năm 1961 [@parter1961]. W. F. Tinney và J. W. Walker dùng bậc nhỏ nhất cho các lưới điện năm 1967 [@tinneywalker1967]. E. Cuthill và J. McKee đưa ra thứ tự của họ năm 1969 [@cuthill1969], và A. George nhận thấy rằng thứ tự ngược thường cho một bao nhỏ hơn [@georgeliu1981].

Lý thuyết đến vào những năm 1970. A. George đưa ra chia cắt lồng nhau năm 1973 [@george1973], và A. J. Hoffman, M. S. Martin và D. J. Rose chỉ ra trong cùng năm đó rằng không thứ tự nào của lưới cần ít hơn cỡ $k^{3}$ flop [@hoffmanmartinrose1973]. D. J. Rose, R. E. Tarjan và G. S. Lueker chứng minh định lý đường đi lấp đầy [@rose1976]. R. J. Lipton và R. E. Tarjan chứng minh định lý tập tách phẳng năm 1979 [@lipton1979]. M. Yannakakis chỉ ra năm 1981 rằng việc tìm thứ tự có phần lấp đầy ít nhất là NP-đầy đủ [@yannakakis1981].

Cây khử xuất hiện trong công trình của R. Schreiber năm 1982 [@schreiber1982], và J. W. H. Liu tổng quan các ứng dụng của nó năm 1990 [@liu1990]. I. S. Duff và J. K. Reid đưa ra phương pháp đa mặt trước năm 1983 [@duffreid1983]. P. R. Amestoy, T. A. Davis và I. S. Duff đưa ra bậc nhỏ nhất xấp xỉ năm 1996 [@amestoy1996].

## Đi tiếp từ đây

Chương 9 chuyển sang các phương pháp lặp cổ điển, chúng chỉ cần tích với $A$ và không cần nhân tử nào. Trong ba chiều, nhân tử tăng như $n^{4/3}$ (@exr:spm-prove-nd-grid), và các phương pháp lặp trở thành lựa chọn tốt hơn. Các Chương 10 tới 12 xây dựng các phương pháp Krylov, và Chương 13 dùng các phép phân tích không đầy đủ làm bộ tiền điều kiện. Cây và các tập tách trở lại ở đó trong các bộ tiền điều kiện song song và phân rã miền.

## Sách khác

George và Liu [@georgeliu1981] là sách kinh điển về các thứ tự cho các hệ xác định dương. Davis [@davis2006] trình bày các thuật toán của chương này dưới dạng các chương trình C ngắn. Golub và Van Loan [@golubvanloan2013] trình bày các hệ thưa và các hệ băng trong số các phương pháp trực tiếp. Saad [@saad2003] trình bày các định dạng lưu trữ và cách nhìn đồ thị từ phía các phương pháp lặp.
