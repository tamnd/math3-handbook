---
title: "Ghi chú"
source: content/C6-signal-processing/10-compressed-sensing/notes.md
source_hash: "c37482d1"
translator: agent
reviewed_by: ""
---

## Lịch sử

Prony công bố phương pháp của ông năm 1795, trong một bài báo về sự giãn nở của các chất khí và chất hơi [@prony1795]. Năm 1989 Donoho và Stark chứng minh rằng một tín hiệu thưa có thể được khôi phục từ các tần số không đầy đủ [@donohostark1989]. Lĩnh vực này có được dạng hiện nay nhờ một vài bài báo quanh năm 2005. Candès, Romberg và Tao khôi phục các tín hiệu từ các tần số ngẫu nhiên [@candesrombergtao2006], Candès và Tao đưa ra các hằng số đẳng cự hạn chế [@candestao2005], còn Donoho đặt tên cho lĩnh vực này [@donoho2006]. Cohen, Dahmen và DeVore nghiên cứu tính chất không gian null trong trường hợp tổng quát [@cohendahmendevore2009]. Chứng minh ngắn trong @sec:cpsr-stable lấy từ bài viết ngắn năm 2008 của Candès [@candes2008]. Chứng minh cho các ma trận ngẫu nhiên bằng lưới là của Baraniuk, Davenport, DeVore và Wakin [@baraniuk2008]. Achlioptas chứng minh các cận cho dấu ngẫu nhiên năm 2003, để dùng cho phép chiếu ngẫu nhiên [@achlioptas2003].

Rudelson và Vershynin xét các hàng ngẫu nhiên của ma trận Fourier [@rudelsonvershynin2008]. Blumensath và Davies phân tích phương pháp lấy ngưỡng cứng lặp [@blumensathdavies2009]. Donoho và Tanner so sánh đường biên trong các thí nghiệm với hình học của các đa diện lồi ngẫu nhiên [@donohotanner2009]. Lustig, Donoho và Pauly đưa phương pháp này vào các máy chụp cộng hưởng từ [@lustig2007].

## Đi tiếp từ đây

Tính chất không gian null và các hằng số đẳng cự có những phiên bản cho các ma trận có hạng nhỏ, cho các vectơ có các thành phần khác không nằm thành từng khối, và cho các dữ liệu chỉ giữ dấu của các tích. Trong mọi trường hợp này, một phép đo ngẫu nhiên và một bài toán lồi phối hợp với nhau. Mục liên kết với C5 trình bày trường hợp thứ nhất.

## Sách khác

[@foucartrauhut2013] trình bày lĩnh vực này với các chứng minh đầy đủ. Chương 4 của sách có tính chất không gian null, Chương 6 có các hằng số đẳng cự, Chương 9 có các ma trận ngẫu nhiên, Chương 10 có các cận dưới, và Chương 12 có các tần số ngẫu nhiên.

Mathlib có một số công cụ trong số này [@mathlib2026]. Lưới là `Metric.IsCover`, và thể tích của một quả cầu là `EuclideanSpace.volume_ball`. Hàm sinh mômen của một biến chuẩn là `ProbabilityTheory.mgf_gaussianReal`. Các cận đuôi cho tổng nằm trong `ProbabilityTheory.HasSubgaussianMGF.measure_sum_ge_le_of_iIndepFun`, và `Nat.choose_le_pow_div` là bước thứ nhất của cận mà ta dùng cho $\binom Ns$. Chúng tôi không tìm thấy tính chất không gian null và hằng số đẳng cự hạn chế trong Mathlib.
