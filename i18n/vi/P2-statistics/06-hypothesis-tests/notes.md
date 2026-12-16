---
title: Ghi chú
source: content/P2-statistics/06-hypothesis-tests/notes.md
source_hash: "53d2c58a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các kiểm định ý nghĩa có trước lý thuyết của chúng. Năm 1710, John Arbuthnot so sánh số lễ rửa tội của bé trai và bé gái ở London trong 82 năm từ 1629 đến 1710. Năm nào số bé trai cũng nhiều hơn số bé gái, và ông lập luận rằng sự ngẫu nhiên không thể giải thích điều đó [@arbuthnot1710].

Karl Pearson công bố kiểm định khi bình phương về độ phù hợp năm 1900, và cùng với nó là xác suất của một độ lệch ít nhất lớn như vậy, mà ông gọi là “giá trị của P” [@pearson1900; @miller2026p]. R. A. Fisher đưa khái niệm bậc tự do vào thống kê năm 1922, trong một bài báo về kiểm định khi bình phương cho các bảng tiếp liên [@fisher1922b; @miller2026d]. Cuốn sách năm 1925 của ông biến giá trị p thành một công cụ làm việc. Sách ghi rằng giá trị ứng với P = .05, tức 1 trên 20, là 1.96 hay gần bằng 2, và rằng lấy điểm này làm giới hạn là tiện lợi [@fisher1925]. Cuốn sách năm 1935 của ông mở đầu chương thứ hai bằng câu chuyện người phụ nữ nếm trà của @ex:hyt-tea, và dùng thuật ngữ giả thuyết không, một giả thuyết không bao giờ được chứng minh hay xác lập, nhưng có thể bị bác bỏ [@fisher1935; @miller2026h].

Jerzy Neyman và Egon Pearson đặt một câu hỏi khác: trong các kiểm định có cùng một xác suất bác bỏ sai cho trước, kiểm định nào là tốt nhất? Các thuật ngữ giả thuyết đối và kiểm định giả thuyết đến từ bài báo của họ trên Biometrika năm 1928 [@miller2026h]. Bài báo năm 1933 của họ trên Philosophical Transactions đặt tên cho sai lầm loại thứ nhất và loại thứ hai, và tìm ra kiểm định tốt nhất của một giả thuyết đơn với một giả thuyết đối đơn [@neyman1933]. Họ đặt tên cho lực của một kiểm định cũng trong năm đó, và cho hàm lực năm 1936 [@miller2026p]. Kết quả của @thm:hyt-neyman-pearson được Neyman gọi là một bổ đề từ năm 1938 [@miller2026n]. Fisher đọc một kiểm định như một thước đo bằng chứng, còn Neyman và Pearson đọc nó như một quy tắc hành động với các tỉ lệ sai lầm đã biết. Cuộc tranh luận giữa họ kéo dài hàng chục năm. Năm 1993, Erich Lehmann lập luận rằng hai cách nhìn có thể được hợp nhất thành một lý thuyết [@lehmann1993].

Samuel Karlin và Herman Rubin nghiên cứu các họ có tỉ số hợp lý đơn điệu năm 1956 [@karlin1956]. S. S. Wilks tìm ra phân phối giới hạn của tỉ số hợp lý cho các giả thuyết hợp năm 1938 [@wilks1938]. Sture Holm công bố thủ tục bác bỏ tuần tự của ông năm 1979, như một dạng sắc hơn của hiệu chỉnh Bonferroni mà vẫn giữ bảo đảm của nó [@holm1979]. Năm 2016, Hiệp hội Thống kê Hoa Kỳ ra một tuyên bố về giá trị p, với sáu nguyên tắc về cách dùng và cách dùng sai chúng [@wasserstein2016].

## Đi tiếp từ đây

Chương 7 tính xác suất của một giả thuyết khi biết dữ liệu, điều mà giá trị p không phải (@pit:hyt-p-not-probability). Chương 8 trình bày các kiểm định hạng và kiểm định hoán vị, và Chương 9 trình bày bootstrap. Các Chương 10 đến 12 kiểm định các hệ số của mô hình tuyến tính bằng các thống kê $t$ và $F$, là các kiểm định tỉ số hợp lý giống như trong @sec:hyt-likelihood-ratio. P7 chứng minh định lý Wilks cho nhiều tham số, chứng tỏ rằng kiểm định t hai phía là tốt nhất trong các kiểm định không chệch, và kiểm soát tỉ lệ phát hiện sai, một mục tiêu yếu hơn tỉ lệ sai lầm theo họ của @sec:hyt-duality.

## Đọc thêm

Tuyên bố của Hiệp hội Thống kê Hoa Kỳ ngắn gọn, và mọi người dùng giá trị p đều nên đọc nó [@wasserstein2016].

## Lean

Mathlib chưa có kiểm định thống kê nào ở phiên bản được ghim. Hàm phân phối của một phân phối trên $\mathbb R$ là `ProbabilityTheory.cdf`, mà @thm:hyt-p-uniform sẽ dùng cùng với phép biến đổi phân vị của P1. Phân phối nhị thức là `PMF.binomial`, phân phối chuẩn là `ProbabilityTheory.gaussianReal`, và cận hợp của @prop:hyt-holm là `MeasureTheory.measure_biUnion_finset_le`. Một mô-đun `Math3/P2/Ch06HypothesisTests.lean` sẽ định nghĩa một kiểm định là một hàm đo được vào $[0, 1]$ và chứng minh @thm:hyt-neyman-pearson, @thm:hyt-karlin-rubin, @thm:hyt-duality và @prop:hyt-holm, cùng phần 1 của @thm:hyt-wilks khi phân phối khi bình phương đã được định nghĩa.
