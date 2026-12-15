---
title: Ghi chú
source: content/A2-advanced-linear-algebra/01-vector-spaces/notes.md
source_hash: "e851f36a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Trường hữu hạn xuất hiện trước tiên trong số học. Fermat, Euler và Gauss đã tính toán với các số dư modulo một số nguyên tố, và năm 1830 Évariste Galois thêm vào đó các nghiệm “ảo” và tìm ra các trường có $p^n$ phần tử. Từ “trường”, tiếng Đức là Körper, là của Richard Dedekind, người dùng nó cho các tập số đóng với bốn phép toán. Ernst Steinitz viết lý thuyết trừu tượng đầu tiên về trường năm 1910 [@steinitz1910]. Ông định nghĩa đặc số và trường nguyên tố như ở @sec:fld-fields, và ông dùng bậc của một mở rộng, thứ mà Dedekind đã thấy là số chiều của một không gian vectơ, như ở @sec:fld-change-of-field.

Cơ sở của $\mathbb{R}$ trên $\mathbb{Q}$ xuất hiện năm 1905, khi Georg Hamel dùng nó để tìm các nghiệm không liên tục của $f(x + y) = f(x) + f(y)$ [@hamel1905]. Hamel dùng định lý sắp thứ tự tốt của Zermelo năm 1904, khi đó đang bị tranh cãi gay gắt; Gregory Moore kể lại tiên đề chọn đã trở thành một công cụ bình thường như thế nào [@moore1982]. Max Zorn đề xuất nguyên lý cực đại của mình năm 1935, trong một ghi chú dài bốn trang nhằm thay các thứ tự tốt trong đại số bằng một công cụ đơn giản hơn [@zorn1935]. Kazimierz Kuratowski đã công bố một nguyên lý tương tự năm 1922, và Felix Hausdorff một nguyên lý gần với nó năm 1914 [@hausdorff1914], nhưng chính dạng của Zorn, với nhiều ứng dụng trong đại số, đã đặt tên cho bổ đề.

## Đi tiếp từ đây

Chương 2 xây dựng không gian thương $V/W$ của một không gian theo một không gian con, thứ thay thế cho phần bù mà không cần phải chọn. Chương 3 nghiên cứu không gian $\operatorname{Hom}(V, F)$, không gian đối ngẫu. Ở đó các ví dụ vô hạn chiều của chương này trở nên quan trọng: $F[x]$ có số chiều đếm được, còn không gian đối ngẫu của nó, một bản sao của $F^{\mathbb{N}}$, thì không. Phần II làm việc trong $\operatorname{End}(V)$ trên một trường tổng quát, và dạng chính tắc hữu tỉ của Chương 7 đúng trên mọi trường, kể cả $\mathbb{F}_p$. Công thức tháp và các trường hữu hạn là điểm xuất phát của A5 Lý thuyết Galois, và các trường hữu hạn mang các mã của A1, Mục 4.7 và của các tập sách sau về lý thuyết mã và mật mã học. Môđun, chủ đề của A6, là các không gian vectơ có vô hướng lấy từ một vành, không phải từ một trường. Khi đó nhiều kết quả của chương này không còn đúng, và A6 giải thích những kết quả nào còn giữ được.

## Sách khác

[@roman2008, Chapter 1] làm việc trên một trường bất kỳ ngay từ đầu và chứng minh sự tồn tại và tính bất biến của cơ sở bằng bổ đề Zorn, như chúng ta làm. [@halmos1958, Chapter 1] là cách trình bày ngắn gọn kinh điển về không gian trên một trường tổng quát. [@axler2024, Chapter 3] trình bày không gian các ánh xạ tuyến tính và các ma trận theo cùng cách như @sec:fld-hom, trên $\mathbb{R}$ và $\mathbb{C}$. [@lidl1997, Chapter 2] là tài liệu tham khảo chuẩn về trường hữu hạn. [@stanley2012, Section 1.7] đếm các không gian con của $\mathbb{F}_q^n$ và trình bày các hệ số nhị thức Gauss như các $q$-tương tự của hệ số nhị thức. [@aigner2018, Chapter 10] đưa ra lời giải đầy đủ của bài toán thứ ba của Hilbert bằng bất biến Dehn của @exr:fld-dehn.
