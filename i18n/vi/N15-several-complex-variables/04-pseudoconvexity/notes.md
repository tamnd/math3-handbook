---
title: "Ghi chú"
source: content/N15-several-complex-variables/04-pseudoconvexity/notes.md
source_hash: "725ba375"
translator: agent
reviewed_by: ""
---

## Lịch sử

Định lý về các hàm chỉnh hình theo từng biến có trong bài báo của Hartogs năm 1906 [@hartogs1906]. Về các bước tiếp theo, ta theo bài biên niên sử của Noguchi [@noguchi2018]. Vào các năm 1910 và 1911, E. E. Levi viết về các miền có biên khả vi hai lần, và ông tìm ra điều kiện mang tên ông [@levi1910]. Câu hỏi liệu điều kiện này có đủ hay không trở thành bài toán Levi.

Oka công bố rằng ông có một lời giải vào năm 1941, và bài báo đầy đủ cho $\mathbb{C}^2$ ra đời năm 1942. Ông không đặt điều kiện nào lên biên. Trong công trình này, ông đưa vào các hàm của @def:plsh-psh dưới tên *fonctions pseudoconvexes*. Cũng khoảng thời gian đó, Lelong gọi chúng là *fonctions plurisousharmoniques*, và tên này được dùng cho đến nay. Bài biên niên sử cũng mô tả các báo cáo mà Oka viết năm 1943 và không công bố. Các báo cáo này giải bài toán trong mọi số chiều. Các lời giải được công bố đầu tiên cho mọi số chiều là của Oka năm 1953, và của Bremermann và của Norguet năm 1954.

Ví dụ @eq:plsh-kohn-nirenberg có từ năm 1973 [@kohnnirenberg1973]. Kolář nghiên cứu các miền mẫu có tính chất này [@kolar2007], và ông nêu @prop:plsh-narasimhan như một bổ đề của Narasimhan. Miền hình con sâu của @exr:plsh-worm lấy từ một bài báo của Diederich và Fornaess [@diederichfornaess1977a]. Miền này giả lồi và có biên trơn. Nhưng với $\mu$ lớn, bao đóng của miền không phải là giao của một dãy thu hẹp dần các miền giả lồi lớn hơn có biên trơn. Bài tổng quan của Krantz và Peloso mô tả những khó khăn khác xảy ra trên miền này [@krantzpeloso2007].

## Đi tiếp từ đây

Chương 5 giải phương trình $\bar\partial u = f$ trên một miền giả lồi, trong các không gian có trọng. Trọng này được dựng từ hàm của @thm:plsh-exhaustion, và dạng Levi của hàm này cho ta đánh giá chính. Chương 6 suy ra chiều ngược lại của @thm:plsh-holomorphy.

Dạng Levi của một biên xuất hiện trở lại trong Mục 6.7 và trong Chương 11, ở đó đối tượng nghiên cứu là hạn chế của các hàm chỉnh hình trên một siêu mặt thực. Bổ đề Hartogs và hàm $-\log d_\Omega$ là mẫu cho các chứng minh về sau với $\log \lvert f \rvert$ và với các trọng nhận giá trị $-\infty$.

## Liên hệ: các hàm điều hòa dưới trong giải tích thực

Trong $\mathbb{R}^n$, trung bình trên một mặt cầu thay cho trung bình trên đường tròn, và một hàm thuộc lớp $C^2$ là điều hòa dưới nếu Laplacian của hàm $\ge 0$. Tập N9 trình bày lý thuyết này cho các phương trình có Laplacian, với cùng nguyên lý cực đại. Tập G6 dùng các hàm điều hòa dưới trên các mặt Riemann và tìm các hàm điều hòa bằng cách lấy supremum, theo phương pháp Perron. Với $n \ge 2$, mỗi hàm đa điều hòa dưới trên $\mathbb{C}^n$ là điều hòa dưới trên $\mathbb{R}^{2n}$, vì Laplacian bằng 4 lần vết của ma trận Levi. Khẳng định đảo sai: lấy $2 \lvert z \rvert^2 - \lvert w \rvert^2$. Lớp hàm lớn hơn này không bất biến qua các ánh xạ song chỉnh hình.

## Sách khác

Các sách của Hörmander [@hormander1990], Range [@range1986] và Krantz [@krantz2001] có các chương về chủ đề này, và cuốn sách mở của Demailly bắt đầu với chủ đề này [@demailly2012]. Đối với các miền ống có một định lý mạnh hơn của Bochner: mỗi hàm chỉnh hình trên miền ống trên một tập mở liên thông $\omega$ đều thác triển được lên miền ống trên bao lồi của $\omega$ [@bochner1938]. Định lý này cho ta ngay bước từ (2) đến (1) trong @thm:plsh-tube.

## Lean

Mathlib có `UpperSemicontinuousOn`, trung bình trên đường tròn `Real.circleAverage`, các hàm điều hòa (tên trong thư viện là `InnerProductSpace.HarmonicOnNhd`) cùng với tính chất giá trị trung bình của chúng, và `ConvexOn` cho các hàm lồi [@mathlib2026]. Công thức @eq:plsh-log-mean có ở đó, ở dạng mà @exr:plsh-lean dùng. Ở đó ta không tìm thấy các hàm điều hòa dưới, các hàm đa điều hòa dưới, dạng Levi hay các miền giả lồi. Bước đầu tiên có thể là định nghĩa của hàm điều hòa dưới từ các phần nói trên, và khẳng định đầu tiên trong phần 1 của @prop:plsh-subharmonic.
