---
title: Ghi chú
source: content/N10-dynamical-systems/09-horseshoe/notes.md
source_hash: "e0a0283c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cartwright và Littlewood nghiên cứu phương trình van der Pol với một tham số lớn và một ngoại lực tuần hoàn. Họ thấy rằng với một số tham số nó có các nghiệm tuần hoàn với hai chu kỳ rất khác nhau tồn tại cạnh nhau [@cartwright1945]. Levinson đơn giản hóa phương trình của họ thành một phương trình tuyến tính từng khúc và tìm được vô hạn nghiệm tuần hoàn, được mã hóa bằng các dãy ký hiệu [@levinson1949]. Móng ngựa của Smale ra đời từ việc ông đọc bài báo của Levinson.

Bài báo năm 1965 của Smale [@smale1965] chứng minh rằng một vi phôi có một điểm đồng luân hoành có một bước lặp liên hợp với một phép dịch trên một tập Cantor, và do đó có vô hạn điểm tuần hoàn. Poincaré đã thấy mớ rối của một quỹ đạo đồng luân hoành trong bài toán ba vật [@poincare1890], và Birkhoff đã tìm được các quỹ đạo tuần hoàn tích tụ về một điểm như vậy. Bài tổng quan năm 1967 của Smale [@smale1967] đặt ra chương trình nghiên cứu các tập hyperbolic: Tiên đề A, phân tích phổ và giả thuyết ổn định cấu trúc. Công trình của Anosov cùng năm đó [@anosov1967] chứng minh rằng các vi phôi nay mang tên ông, và các dòng trắc địa của các đa tạp có độ cong âm, là ổn định cấu trúc.

Hénon đề xuất ánh xạ của mình năm 1976 như một mô hình đơn giản của ánh xạ Poincaré của các phương trình Lorenz [@henon1976], và ông tìm được tập hút của nó bằng thí nghiệm số. Devaney và Nitecki tìm được các tham số mà tại đó nó có một móng ngựa [@devaney1979]. Các bài giảng của Moser [@moser1973] chứng minh định lý Smale và Birkhoff bằng một phép liên hợp với phép dịch trên các dãy, và áp dụng nó cho bài toán ba vật.

## Đi tiếp đến đâu

Chương 10 đo độ hỗn loạn của móng ngựa bằng entropy tô pô $\log 2$ của nó, và trở lại với tập hút Hénon và tập hút Lorenz bằng các số mũ Lyapunov. Chương 11 nghiên cứu trung bình của các hàm dọc theo các quỹ đạo, và phép dịch của Chương 8 là một trong các ví dụ của nó. Tính ổn định cấu trúc của các tập hyperbolic, mà @thm:hors-persistence là một trường hợp, dẫn tới lý thuyết các vi phôi Tiên đề A [@smale1967] và tới giả thuyết ổn định, được Robbin, Robinson và Mañé chứng minh.

## Sách khác

[@katok1995, Chapter 6] trình bày các tập hyperbolic, các trường nón, các đa tạp ổn định, bổ đề lambda và định lý Smale và Birkhoff trong số chiều bất kỳ. [@katok1995, Chapter 18] trình bày cấu trúc tích địa phương và tính ổn định cấu trúc của các tập hyperbolic. [@guckenheimer1983, Chapter 5] cho móng ngựa và định lý Smale và Birkhoff, và [@guckenheimer1983, Chapter 6] cho định lý Shilnikov và sự bùng nổ đồng luân của các phương trình Lorenz, với sự chú ý tới các ứng dụng. [@devaney2003, Part Two] phát triển móng ngựa và ánh xạ Hénon ở mức của chương này. [@palis1982, Chapter 2] chứng minh bổ đề lambda và định lý Hartman và Grobman. [@moser1973] cho phép mã hóa bằng các dãy và cách dùng nó trong cơ học thiên thể.

Mathlib không có các tập hyperbolic và không có các đa tạp ổn định. Nó có các phần mà các phát biểu của chương này dùng. Mathlib viết một phép liên hợp là `Function.Semiconj f ga gb`, nghĩa là $f \circ g_a = g_b \circ f$. Các điểm tuần hoàn và chu kỳ nguyên tố của chúng là `Function.IsPeriodicPt f n x` và `Function.minimalPeriod f x`. `cantorSet` là tập Cantor bỏ một phần ba ở giữa $C$. Các phép dịch nằm trong `SymbolicDynamics.FullShift`, như ở Chương 8. @exr:hors-lean kiểm tra ánh xạ ngược của ánh xạ Hénon.
