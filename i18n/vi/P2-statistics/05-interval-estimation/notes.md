---
title: Ghi chú
source: content/P2-statistics/05-interval-estimation/notes.md
source_hash: "b78e3878"
translator: agent
reviewed_by: ""
---

## Lịch sử

Những phát biểu rằng một tham số nằm trong một phạm vi với một xác suất nào đó có trước cái tên khoảng tin cậy rất lâu. Anders Hald tìm thấy một phân tích Bayes kiểu này trong một bài viết của Laplace năm 1774, và một phân tích không theo Bayes trong một bài viết của Lagrange năm 1776 [@miller2026c]. Cả hai đều nói về xác suất thành công trong các phép thử Bernoulli. R. A. Fisher đưa ra khoảng fiducial trong một bài báo năm 1930 có tên “Inverse Probability” [@fisher1930].

Jerzy Neyman đưa ra thuật ngữ này năm 1934, trong một bài báo về phương pháp lấy mẫu đại diện. Ông đề nghị gọi một số khoảng nhất định là “the confidence intervals” (các khoảng tin cậy), và gọi xác suất được chọn là “confidence coefficient” (hệ số tin cậy) [@neyman1934; @miller2026c]. Năm 1937 ông đưa ra lý thuyết tổng quát, trong đó mức tin cậy là một tính chất của phương pháp trên mọi mẫu [@neyman1937]. Đó là cách đọc của @pit:cint-probability-of-mu.

Các khoảng cho một tỉ lệ có lịch sử riêng. Edwin Wilson tìm ra khoảng của @def:cint-wilson năm 1927, bằng cách giải một bất phương trình bậc hai theo $p$ [@wilson1927]. C. J. Clopper và E. S. Pearson công bố khoảng chính xác của @def:cint-clopper-pearson năm 1934, trong một bài báo về “confidence or fiducial limits” (các giới hạn tin cậy hay fiducial) cho phân phối nhị thức [@clopper1934]. Năm 1998, Alan Agresti và Brent Coull nhận thấy khoảng chính xác phủ quá thường xuyên còn khoảng Wald phủ quá hiếm. Khoảng điểm của Wilson phủ gần với mức, và khoảng Wald sau khi thêm hai lần thành công và hai lần thất bại cũng vậy [@agresti1998]. Năm 2001, Lawrence Brown, Tony Cai và Anirban DasGupta chỉ ra rằng độ phủ thất thường của khoảng Wald dai dẳng hơn nhiều so với người ta vẫn nghĩ. Họ khuyên dùng khoảng Wilson hoặc một khoảng dựa trên tiên nghiệm Jeffreys khi $n$ nhỏ, và khoảng của Agresti và Coull khi $n$ lớn hơn [@brown2001].

Bài toán hai mẫu với phương sai không bằng nhau bắt nguồn từ câu hỏi của Student. F. E. Satterthwaite công bố một phân phối xấp xỉ của các giá trị ước lượng của các thành phần phương sai năm 1946 [@satterthwaite1946], và B. L. Welch xét sự mở rộng bài toán của Student cho nhiều phương sai tổng thể khác nhau năm 1947 [@welch1947]. Công thức cho $\nu$ trong @prop:cint-welch thường được gọi là công thức Welch-Satterthwaite. Dữ liệu giấc ngủ của chương này lấy từ bài báo năm 1908 của Student [@student1908], và những cú ngựa đá lấy từ cuốn sách năm 1898 của Bortkiewicz [@bortkiewicz1898].

## Đi tiếp từ đây

Chương 6 biến các khoảng thành các kiểm định và ngược lại: một giá trị của $\theta$ nằm trong một tập tin cậy đúng khi một kiểm định ở mức $\alpha$ chấp nhận nó. Chương đó cũng đưa ra định lý Wilks, nguồn gốc của con số 1.92 trong khoảng hợp lý, được chứng minh cho một tham số và phát biểu cho nhiều tham số. Chương 7 đưa ra các khoảng tin cậy Bayes, là những phát biểu xác suất về $\theta$ khi biết dữ liệu, tức cách đọc mà @pit:cint-probability-of-mu cấm dùng cho khoảng tin cậy. Với một tiên nghiệm phẳng, khoảng tin cậy Bayes của chương đó cho một trung bình chuẩn trùng với khoảng $t$ của chương này. Chương 9 dựng các khoảng bằng bootstrap khi không biết đại lượng trục nào. P7 xét tổng quát các khoảng tiệm cận.

## Đọc thêm

Wasserman (2004) trình bày các khoảng của chương này trong những mục ngắn, cùng với dải DKW [@wasserman2004]. Brown, Cai và DasGupta (2001) so sánh chi tiết các khoảng cho một tỉ lệ [@brown2001]. Van der Vaart (1998) chứng minh tổng quát các kết quả tiệm cận của @sec:cint-wald và @sec:cint-likelihood [@vandervaart1998]. Efron và Hastie (2016) đặt khoảng tin cậy bên cạnh các phương án Bayes và bootstrap của nó [@efron2016]. Bài báo năm 1937 của Neyman dài, nhưng các mục đầu tiên của nó giải thích ý tưởng một cách rõ ràng [@neyman1937].

## Lean

Mathlib có phân phối nhị thức dưới dạng `PMF.binomial` và dưới dạng độ đo `ProbabilityTheory.binomial`, phân phối chuẩn là `ProbabilityTheory.gaussianReal`, phân phối gamma là `ProbabilityTheory.gammaMeasure` và phân phối beta là `ProbabilityTheory.betaMeasure`. Hàm phân phối của một phân phối trên $\mathbb R$ là `ProbabilityTheory.cdf`. Cận hợp trong chứng minh của @prop:cint-bonferroni là `MeasureTheory.measure_biUnion_finset_le`. Mathlib không có phân phối $t$, khi bình phương hay $F$, nên @thm:cint-t-interval cần chúng trước. Một mô-đun Lean sẽ định nghĩa một tập tin cậy là một hàm từ các mẫu vào các tập với một cận dưới cho độ phủ, và chứng minh @thm:cint-pivot-interval, @thm:cint-clopper-pearson-coverage và @prop:cint-bonferroni.
