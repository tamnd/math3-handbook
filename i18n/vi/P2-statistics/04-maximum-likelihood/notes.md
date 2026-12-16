---
title: Ghi chú
source: content/P2-statistics/04-maximum-likelihood/notes.md
source_hash: "eae2f72e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ý tưởng chọn tham số làm cho dữ liệu có xác suất lớn nhất ra đời trước tên gọi của nó. Stephen Stigler lần theo ý tưởng này qua công trình của Lagrange, Daniel Bernoulli, Euler, Laplace và Gauss, những người đã khám phá nó “không phải lúc nào cũng theo những cách mà ngày nay ta chấp nhận” [@stigler2007]. R. A. Fisher trình bày thủ tục số lần đầu năm 1912, và đưa ra phương pháp hợp lý cực đại năm 1922 [@fisher1922; @aldrich1997]. John Aldrich theo dõi những lý do thay đổi của Fisher cho phương pháp này trong thập niên đó, các khái niệm ông xây dựng quanh nó, trong đó có hàm hợp lý, tính đủ, tính hiệu quả và thông tin, và những cách tiếp cận ông bỏ đi, trong đó có xác suất ngược [@aldrich1997].

Fisher cũng đưa ra cận của @sec:mle-cramer-rao theo dạng riêng của ông. Stigler chỉ ra rằng cách Fisher suy ra bất đẳng thức thông tin bắt nguồn từ công trình của ông về phân tích phương sai. Stigler cũng trình bày một đặc trưng hóa chưa công bố năm 1930, trong đó Fisher nêu các điều kiện cho tính vững và tính hiệu quả [@stigler2007]. Cận ở dạng của @thm:mle-cramer-rao, được chứng minh bằng bất đẳng thức Cauchy-Schwarz, là của C. R. Rao năm 1945. Harald Cramér tìm ra nó một cách độc lập trong cuốn sách năm 1946 của ông, và Georges Darmois cùng Maurice Fréchet có những kết quả tương tự [@rao1945; @cramer1946; @kannan2021].

Abraham Wald chứng minh tính vững của MLE dưới các điều kiện tổng quát năm 1949 [@wald1949]. Solomon Kullback và Richard Leibler nghiên cứu độ phân kỳ của @sec:mle-consistency năm 1951, trong một bài báo có tên “On information and sufficiency” [@kullback1951]. James Reeds chứng minh năm 1985 rằng, với mô hình vị trí Cauchy, số các cực đại địa phương không toàn cục của hàm hợp lý có giới hạn là phân phối Poisson với trung bình $\frac1\pi$ [@reeds1985]. Arthur Dempster, Nan Laird và Donald Rubin đưa thuật toán EM về dạng tổng quát và đặt tên cho nó năm 1977, và chứng minh rằng các bước của nó không bao giờ làm giảm hàm hợp lý [@dempster1977].

## Đi tiếp từ đây

Chương 5 biến các sai số chuẩn của @sec:mle-standard-errors thành khoảng tin cậy, và Chương 6 dùng tỉ số hợp lý để xây dựng các kiểm định và giải thích số 1.92 của khoảng profile. Chương 7 thêm một phân phối tiên nghiệm vào hàm hợp lý và thu được các ước lượng Bayes, con đường mà Fisher đã rời bỏ. Chương 10 khớp các đường hồi quy bằng bình phương tối thiểu, chính là hợp lý cực đại khi các sai số có phân phối chuẩn. P7 trình bày tổng quát lý thuyết tiệm cận của chương này, với tính chuẩn tiệm cận địa phương. P5 nghiên cứu độ phân kỳ Kullback-Leibler như một phần của lý thuyết thông tin.

## Đọc thêm

Lehmann và Casella (1998) trình bày lý thuyết của chương này với đầy đủ các điều kiện chính quy, kể cả các cận cho nhiều tham số [@lehmann1998]. Wasserman (2004) trình bày nó trong hai chương ngắn [@wasserman2004]. Van der Vaart (1998) chứng minh tính vững và tính chuẩn tiệm cận tổng quát, với các M-ước lượng [@vandervaart1998]. Efron và Hastie (2016) đặt hợp lý cực đại trong bối cảnh tính toán hiện đại [@efron2016]. Bài báo của Stigler về lịch sử của phương pháp này đáng đọc tự thân nó [@stigler2007].

## Lean

Mathlib định nghĩa độ phân kỳ của @def:mle-kl là `InformationTheory.klDiv`, cho các độ đo, với giá trị trong $[0, \infty]$. Với các độ đo hữu hạn, nó thêm số hạng hiệu chỉnh $\nu(\text{univ}) - \mu(\text{univ})$, bằng 0 với các độ đo xác suất. Tính không âm của @thm:mle-gibbs là bổ đề `InformationTheory.integral_llr_add_sub_measure_univ_nonneg`, và trường hợp dấu bằng là `InformationTheory.klDiv_eq_zero_iff`. Bước Cauchy-Schwarz trong chứng minh của @thm:mle-cramer-rao suy ra từ `integral_mul_le_Lp_mul_Lq_of_nonneg` với $p = q = 2$. Mathlib chưa có hàm hợp lý, hàm điểm hay thông tin Fisher. Một mô-đun Lean sẽ định nghĩa hàm hợp lý của @def:mle-likelihood cho một họ tham số các độ đo có mật độ, và chứng minh @thm:mle-information-identity, @thm:mle-cramer-rao, @thm:mle-consistency và @thm:mle-asymptotic-normal dưới các điều kiện chính quy tường minh.
