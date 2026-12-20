---
title: Ghi chú
source: content/C3-numerical-linear-algebra/13-preconditioning/notes.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

## Lịch sử

A. van der Sluis chứng minh năm 1969 rằng phép chia tỉ lệ đường chéo gần như tối ưu [@vandersluis1969]. J. A. Meijerink và H. A. van der Vorst chứng minh năm 1977 rằng các phân tích không đầy đủ của các ma trận M tồn tại, và các thử nghiệm của họ với CG có IC(0) đã đưa CG trở lại thành một phương pháp lặp [@meijerink1977]. I. Gustafsson đưa ra phân tích Cholesky không đầy đủ cải biên và chứng minh bậc $h^{-1}$ năm 1978, dựa trên phép bù đường chéo của Dupont, Kendall và Rachford (1968) [@gustafsson1978; @dupont1968]. Cuốn sách của O. Axelsson tập hợp lý thuyết về phép tách và phân tích không đầy đủ [@axelsson1994].

Y. Saad đưa ra GMRES linh hoạt năm 1993 [@saad1993], và cuốn sách của ông cho ILUT và các mức lấp đầy dạng chuẩn của chúng [@saad2003]. M. J. Grote và T. Huckle làm cho các nghịch đảo xấp xỉ thưa trở nên thực dụng với các cấu trúc thưa thích nghi năm 1997 [@grote1997]. M. F. Murphy, G. H. Golub và A. J. Wathen tìm ra ba trị riêng của @thm:pcd-saddle-three năm 2000 [@murphy2000]. M. Benzi tổng quan lĩnh vực này năm 2002 [@benzi2002], và Benzi, Golub và J. Liesen tổng quan các bài toán điểm yên ngựa năm 2005 [@benzigolubliesen2005].

## Đi tiếp từ đây

C10 Phương trình đạo hàm riêng số xây dựng các bộ tiền điều kiện mà chương này mới nêu tên: đa lưới, với $\kappa$ không phụ thuộc vào $h$, và phân rã miền với một không gian thô. Ở đó tương đương phổ của @thm:pcd-equivalence được chứng minh cho các ma trận phần tử hữu hạn bằng cách so sánh các dạng toàn phương của chúng. Trong C4 Tối ưu hóa, CG có tiền điều kiện giải các hệ Newton của các bài toán lớn, và các hệ điểm yên ngựa của @sec:pcd-saddle là các điều kiện tối ưu của các bài toán quy hoạch toàn phương với ràng buộc đẳng thức.

## Sách khác

Saad [@saad2003] trình bày đầy đủ các phân tích không đầy đủ và các phương pháp Krylov cùng các dạng có tiền điều kiện của chúng. Axelsson [@axelsson1994] chứng minh các chặn cho MIC và SSOR. Greenbaum [@greenbaum1997] xét các bộ tiền điều kiện trong lý thuyết của các phương pháp Krylov, và Varga [@varga2000] trình bày lý thuyết về các ma trận M và các phép tách chính quy. Golub và Van Loan [@golubvanloan2013] trình bày ngắn gọn với nhiều tài liệu tham khảo.
