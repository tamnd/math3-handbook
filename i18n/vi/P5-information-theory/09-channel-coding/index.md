---
title: "Định lý mã hóa kênh của Shannon và sự tách mã nguồn và mã kênh"
source: content/P5-information-theory/09-channel-coding/index.md
source_hash: "9550b774"
translator: agent
reviewed_by: ""
---

Hãy hình dung một tàu thăm dò vũ trụ gửi một bức ảnh về Trái Đất. Tín hiệu yếu đến mức cứ mười bit thì có một bit đến nơi bị sai. Các kỹ sư có thể lặp lại mỗi bit nhiều lần. Khi đó bức ảnh đến nơi gần như đúng, nhưng phải mất nhiều tuần. Hoặc họ có thể chấp nhận một bức ảnh đầy lỗi. Một sự đánh đổi như vậy trông giống một quy luật của tự nhiên. Các điểm trong @fig:ccth-repetition cho thấy sự đánh đổi này: nhiều bản sao hơn làm giảm sai số, và cũng làm giảm tốc độ.

Năm 1948, Claude Shannon chứng minh rằng có một cách tốt hơn. Mỗi kênh có một số $C$, là dung lượng của kênh. Khi tốc độ nhỏ hơn $C$, ta có thể làm cho sai số nhỏ tùy ý *mà không* phải giảm tốc độ. Ta chỉ cần các từ mã dài hơn. Chương 8 đã chỉ ra rằng khi tốc độ lớn hơn $C$, điều này là không thể. Chương này chứng minh tin tốt lành đó.

::: figure fig:ccth-repetition {fig=p5-ccth-repetition width=1.0}
Sai số của một bit theo tốc độ với nhiễu 0.1, trên thang lôgarit. Các điểm là các phép lặp lại với 1, 3, 5, 7, 9 và 11 bản sao. Dải tô màu chứa mọi tốc độ nhỏ hơn dung lượng 0.531. Theo định lý, các mã với những tốc độ này có thể có sai số nhỏ tùy ý.
:::

Chứng minh của Shannon gây bất ngờ. Chứng minh này chọn mã bằng cách tung đồng xu và chỉ ra rằng tính trung bình, mã là tốt. Vậy có rất nhiều mã tốt, nhưng chứng minh không trao cho bạn một mã mà máy có thể giải mã được. Vì vậy ta đi tiếp theo hai hướng. Ta hỏi sai số giảm nhanh đến mức nào và các từ phải dài bao nhiêu. Ta cũng làm cho các mã đơn giản hơn, cho đến khi có một mã với bộ mã hóa nhanh và bộ giải mã nhanh cho kênh xóa.

Mục cuối cùng nối hai nửa của cuốn sách. Một nguồn được nén như trong Chương 5, kết quả được bảo vệ như trong chương này, và với các từ dài, không có cách làm nào khác tốt hơn.

## Mục tiêu

Sau chương này bạn có thể:

- quyết định xem hai từ có điển hình đồng thời hay không, và chặn xác suất để hai từ độc lập điển hình đồng thời;
- chứng minh rằng mỗi tốc độ nhỏ hơn dung lượng đều đạt được, và chuyển từ một sai số trung bình nhỏ sang một sai số lớn nhất nhỏ;
- tính một cận cho sai số của mã tốt nhất có độ dài cho trước, và ước lượng phần tốc độ bị mất với các từ ngắn;
- suy ra cận Gallager và đọc từ cận đó sai số giảm nhanh đến mức nào;
- giải thích vì sao các mã tuyến tính là đủ tốt cho kênh nhị phân đối xứng;
- xây dựng một mã phân cực cho kênh xóa, chạy bộ giải mã của mã này, và chứng minh rằng mã đạt tới dung lượng;
- nói được khi nào một nguồn có thể được gửi qua một kênh, và vì sao có thể lập kế hoạch riêng cho việc nén và việc bảo vệ.

## Kiến thức cần có

Chương 1: @thm:entr-chain-rule, @thm:entr-conditioning. Chương 2: @def:mutu-information, @prop:mutu-forms, @thm:mutu-concave-convex, @def:mutu-markov-triple, @thm:mutu-data-processing. Chương 4: @def:aepr-varentropy, @eq:aepr-chebyshev, @def:aepr-typical, @thm:aepr-rate-exists, @thm:aepr-markov-aep, @thm:aepr-markov-rate, @thm:aepr-smb. Các bài tập còn dùng @cor:aepr-ball và @lem:aepr-type-class. Chương 7: @def:cpty-dmc, @def:cpty-capacity, @thm:cpty-exists, @prop:cpty-examples, @thm:cpty-n-letters. Chương 8: @def:cnvs-code, @def:cnvs-achievable, @thm:cnvs-fano, @prop:cnvs-ml, @thm:cnvs-weak-converse, @prop:cnvs-bit-error, @thm:cnvs-strong-converse. P1: @thm:union-bound, @thm:markov-inequality, @thm:chebyshev-inequality, @thm:hoeffding, @thm:clt-mgf. N1: @prop:jensen-finite. Một bài tập dùng @thm:ms-packing-bound của N3.

Mọi bảng chữ cái đều hữu hạn và khác rỗng, $\log$ là lôgarit cơ số 2, và $\ln$ là lôgarit tự nhiên. Hàm $h$ là entropy nhị phân, và $I(p, W)$ là thông tin tương hỗ của kênh $W$ với phân phối đầu vào $p$. Trong các công thức về bit, các tổng được lấy theo modulo 2 ở những chỗ có nói rõ như vậy.

Các chương trình nằm trong `examples/P5/coding2/`.
