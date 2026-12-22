---
title: "Ghi chú"
source: content/T2-algebraic-number-theory/09-cyclotomic-fields/notes.md
source_hash: "24c78a22"
translator: agent
reviewed_by: ""
---

## Lịch sử

Trong một lá thư năm 1753, Euler nói rằng ông có một chứng minh cho số mũ $3$, nhưng chứng minh trong cuốn *Algebra* năm 1770 của ông có một chỗ hổng. Ông tính toán với các số $a + b\sqrt{-3}$ như thể chúng có số học của các số nguyên. Sophie Germain chia bài toán thành hai trường hợp và chứng minh trường hợp thứ nhất cho mọi số mũ nguyên tố dưới $100$ [@oconnor1996fl].

Ngày 1 tháng 3 năm 1847, Lamé công bố một chứng minh tổng quát ở Paris [@lame1847], và ông nói rằng ý tưởng đến từ Liouville. Liouville phát biểu tiếp theo và nghi ngờ rằng cách phân tích thành các số nguyên tố là duy nhất. Ngày 24 tháng 5, ông đọc một lá thư trong đó Kummer nói rằng nó không duy nhất, và rằng các số lý tưởng sửa được điều đó [@oconnor1996fl]. Kummer đã tìm ra các số lý tưởng năm 1845 [@lemmermeyer2009]. Chứng minh cho các số nguyên tố chính quy có từ cuối tháng 3 năm 1847, và ông gửi nó cho Dirichlet vào tháng 4. Từ các lá thư, Lemmermeyer cho thấy công trình của Jacobi về các tổng Jacobi đã dẫn Kummer tới các số lý tưởng của ông [@lemmermeyer2009]. Viện Hàn lâm Paris trao giải thưởng về định lý này cho Kummer năm 1857, dù ông không dự thi [@oconnor1997ku]. Chứng minh đầy đủ cho các số nguyên tố chính quy, với cả hai trường hợp và tiêu chuẩn, nằm trong [@kummer1850].

## Đi tiếp từ đây

Chương 5 cho các chặn dùng để chứng minh rằng một nhóm lớp là tầm thường, và Chương 6 chứng minh rằng nó luôn hữu hạn. Chương 7 tìm hạng của nhóm các đơn vị. Chương 10 chứng minh công thức số lớp, mà tiêu chuẩn Kummer dựa vào. Trong T4, đường cong $x^3 + y^3 = 1$ là một đường cong eliptic, và chặn $\lvert A \rvert < 2\sqrt p$ của Mục 9 là một trường hợp của một định lý về mọi đường cong eliptic.

Trong Mathlib [@mathlib2026], @thm:cyfd-integers cho các lũy thừa của số nguyên tố là `IsCyclotomicExtension.Rat.isIntegralClosure_adjoin_singleton_of_prime_pow`, và `IsCyclotomicExtension.Rat.discr_prime_pow` là biệt thức. Các tên `IsCyclotomicExtension.Rat.three_pid` và `IsCyclotomicExtension.Rat.five_pid` ứng với @prop:cyfd-euclidean, và @thm:cyfd-three cho các số nguyên là `fermatLastTheoremThree`. Chúng tôi không tìm thấy định nghĩa nào của số nguyên tố chính quy ở đó.

## Sách khác

[@edwards1977] đi theo con đường của Kummer từng bước một, với các phép tính của ông, và chứng minh cả hai trường hợp cho các số nguyên tố chính quy. [@stewarttall2015] dẫn người mới bắt đầu đi từ các số đại số tới định lý Kummer. [@marcus2018] có nhiều bài tập về các trường chia đường tròn. [@irelandrosen1990] trình bày các tổng Gauss và Jacobi và dùng chúng để đếm điểm trên các đường cong. [@washington1997] là cuốn sách chuẩn về các trường chia đường tròn sau Kummer, với chứng minh của các khẳng định trong các Mục 8 và 10 tới hết định lý của Herbrand.
