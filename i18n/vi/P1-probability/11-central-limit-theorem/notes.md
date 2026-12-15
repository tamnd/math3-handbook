---
title: Ghi chú
source: content/P1-probability/11-central-limit-theorem/notes.md
source_hash: "4315a23f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Abraham de Moivre tìm ra đường cong chuẩn năm 1733, trong một bài báo ngắn bằng tiếng Latin về tổng các số hạng của nhị thức $(1 + 1)^n$. Ông in một bản tiếng Anh trong lần xuất bản thứ hai của The Doctrine of Chances năm 1738 [@demoivre1738]. Ông cần dạng tiệm cận của $n!$ cho công trình này, và James Stirling cho ông hằng số $\sqrt{2\pi}$ [@stirling1730]. Pierre-Simon Laplace mở rộng kết quả cho mọi $p$, rồi cho tổng các sai số với phân phối bất kỳ. Chứng minh của ông dùng thứ mà ngày nay ta gọi là hàm đặc trưng, và nó nằm trong cuốn sách năm 1812 của ông [@laplace1812]. Gauss và Laplace dùng phân phối chuẩn cho sai số đo, và nó thường được đặt theo tên Gauss.

Các chứng minh chặt chẽ đầy đủ đầu tiên đến từ trường phái Saint Petersburg. Pafnuty Chebyshev và Andrey Markov đưa ra các chứng minh bằng mômen. Aleksandr Lyapunov chứng minh định lý năm 1901 dưới điều kiện mômen của ông, bằng hàm đặc trưng [@lyapunov1901]. Jarl Waldemar Lindeberg tìm ra điều kiện của mình năm 1922 và chứng minh định lý bằng cách thay lần lượt từng số hạng bằng một biến chuẩn [@lindeberg1922]. William Feller chứng minh năm 1935 rằng điều kiện này cũng cần khi không có số hạng nào lớn. George Pólya đặt cho định lý cái tên “định lý giới hạn trung tâm” năm 1920, trong bài báo chứa @prop:clt-polya [@polya1920].

Francis Galton chế tạo bảng của mình, mà ông gọi là quincunx, trong những năm 1870, và mô tả nó trong Natural Inheritance năm 1889 [@galton1889]. Ông ấn tượng với phân phối chuẩn đến mức gọi nó là “luật tối cao của sự phi lý”. Tốc độ hội tụ được Andrew Berry tìm ra năm 1941 và Carl-Gustav Esseen tìm ra năm 1942, độc lập với nhau [@berry1941] [@esseen1942]. Việc tìm hằng số tốt nhất vẫn tiếp tục; giá trị $0.4748$ có từ năm 2011 [@shevtsova2011]. Định lý liên tục cho hàm sinh mômen là của John Curtiss năm 1942 [@curtiss1942].

## Đi tiếp từ đây

Chương 12 chứng minh một định lý giới hạn trung tâm cho xích Markov, nơi các số hạng phụ thuộc nhau: thời gian ở trong một trạng thái xấp xỉ chuẩn, với một phương sai có tính đến các tương quan. Chương 13 dùng xấp xỉ chuẩn cho khoảng sai số của các mô phỏng, và nó lật ngược định lý: tổng các biến đều là một cách thô để tạo các biến chuẩn, và có những phương pháp tốt hơn.

Thống kê dựa trên định lý này. Khoảng tin cậy, kiểm định giả thuyết và khoảng sai số của hồi quy đều là các xấp xỉ chuẩn. Định lý giới hạn trung tâm nhiều chiều, trong Tập P3, nói rằng tổng các vectơ ngẫu nhiên xấp xỉ chuẩn với ma trận hiệp phương sai của một số hạng. Chuyển động Brown là giới hạn của một bước đi ngẫu nhiên với các bước cỡ $\frac{1}{\sqrt n}$, và định lý giới hạn trung tâm cho các số gia chuẩn của nó. Trong vật lý, phân phối chuẩn của vận tốc một phân tử và sự lan truyền của nhiệt đều đến từ tổng của nhiều hiệu ứng ngẫu nhiên nhỏ.

## Đọc thêm

William Feller (1968) trình bày định lý de Moivre và Laplace với các số hạng sai số cẩn thận, và nhiều ứng dụng [@feller1968]. Patrick Billingsley (1995) chứng minh các định lý liên tục và các định lý của Lindeberg và Lyapunov, và bàn về cận Berry-Esseen [@billingsley1995]. Geoffrey Grimmett và David Stirzaker (2020) trình bày đầy đủ chứng minh bằng hàm đặc trưng [@grimmett2020]. Joseph Blitzstein và Jessica Hwang (2019) giải thích định lý bằng mô phỏng và nhiều ví dụ từ thống kê [@blitzstein2019]. Charles Grinstead và Laurie Snell (1997) xử lý trường hợp Bernoulli và trường hợp tổng quát bằng chương trình [@grinstead1997].

## Lean

Trong Mathlib, hội tụ theo phân phối là `MeasureTheory.TendstoInDistribution`, và phân phối chuẩn tắc là `ProbabilityTheory.gaussianReal 0 1`. Định lý giới hạn trung tâm nằm trong tệp `Mathlib/Probability/CentralLimitTheorem.lean`. `ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum` là trường hợp với kỳ vọng 0 và phương sai 1. `ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum_sub` là trường hợp tổng quát với mômen bậc hai hữu hạn, nội dung của @thm:clt, và @exr:clt-lean dùng nó. Chứng minh đi qua hàm đặc trưng, như trong @sec:clt-general: `ProbabilityTheory.charFun_inv_sqrt_mul_sum` tính hàm đặc trưng của tổng đã đổi thang, và định lý liên tục Lévy kết thúc chứng minh. Cũng có một phiên bản cho các vectơ ngẫu nhiên trong một không gian hữu hạn chiều. Hàm sinh mômen là `ProbabilityTheory.mgf`, và phân phối nhị thức là `PMF.binomial`. Định lý de Moivre và Laplace và cận Berry-Esseen không có trong Mathlib.
