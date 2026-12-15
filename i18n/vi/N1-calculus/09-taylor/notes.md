---
title: Ghi chú
source: content/N1-calculus/09-taylor/notes.md
source_hash: "58c9650d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Brook Taylor công bố chuỗi mang tên ông năm 1715, trong cuốn sách *Methodus incrementorum directa et inversa*. Ông nhận được nó như giới hạn của một công thức cho sai phân hữu hạn, và ông không đặt câu hỏi chuỗi có hội tụ hay không. Gregory, Newton, Leibniz, Johann Bernoulli và de Moivre đã tìm ra các dạng của chuỗi này trước ông [@oconnor2000t]. Năm 1772, Lagrange gọi nó là nguyên lý cơ bản của phép tính vi phân.

Lagrange cố gắng xây dựng toàn bộ giải tích trên chuỗi lũy thừa, trong cuốn *Théorie des fonctions analytiques* năm 1797, và ông định nghĩa các đạo hàm của $f$ là các hệ số trong chuỗi của nó [@oconnor1999l]. Trong công trình này, ông cũng đưa ra phần dư của @thm:taylor-lagrange, với định lý giá trị trung bình làm công cụ [@hairer2008]. Cauchy đưa ra dạng thứ hai của phần dư vào những năm 1820. Ông cũng đưa ra hàm $\exp(-1/x^2)$ của @ex:tay-flat, và do đó chỉ ra rằng một hàm số không phải lúc nào cũng là tổng của chuỗi Taylor của nó [@hairer2008]. Điều này chấm dứt chương trình của Lagrange.

Chứng minh trong @exr:tay-e-irrational rằng $e$ là số vô tỉ thường được gán cho Joseph Fourier. Trong luận án năm 1895, Émile Borel chứng minh rằng mọi dãy số thực đều là dãy các đạo hàm tại một điểm của một hàm trơn [@borel1895]. Đây là @exr:tay-borel. Luận án này, với Darboux là người hướng dẫn, cũng chứa định lý phủ ngày nay mang tên Heine và Borel [@oconnor2008b].

## Đi tiếp từ đây

Chương 13 dùng phần dư để chặn sai số của các phương pháp số: công thức hình thang và công thức Simpson, và phương pháp Newton. Chương 15 nghiên cứu chuỗi Taylor như một chuỗi lũy thừa, với bán kính hội tụ của nó, và đưa ra các điều kiện để một hàm trơn là tổng của chuỗi Taylor của nó. Chương 16 chứng minh các sự kiện về $\exp$, $\sin$ và $\cos$ mà các ví dụ của chương này dùng. Với nhiều biến, tiêu chuẩn đạo hàm cấp hai dùng ma trận các đạo hàm cấp hai, và các hàm bướu của @exr:tay-bump là một công cụ cơ bản của giải tích trên đa tạp.

## Sách khác

Spivak [@spivak2008, Chapter 20] trình bày định lý Taylor với phần dư dạng Lagrange, dạng Cauchy và dạng tích phân, phép tính $e$, và nhiều bài tập. Abbott [@abbott2015, Chapter 6] chứng minh dạng Lagrange bằng định lý giá trị trung bình suy rộng và thảo luận $\exp(-1/x^2)$ cùng với chuỗi lũy thừa. Rudin [@rudin1976, Chapter 5] chứng minh định lý Taylor với dạng Lagrange trong vài dòng, như Định lý 5.15. Hairer và Wanner [@hairer2008] cho thấy các kết quả này đã phát triển như thế nào từ các phép tính của Newton, Euler và Lagrange.
