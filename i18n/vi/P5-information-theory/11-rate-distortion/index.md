---
title: "Lý thuyết tốc độ theo độ méo"
source: content/P5-information-theory/11-rate-distortion/index.md
source_hash: "0f1e7325"
translator: agent
reviewed_by: ""
---

Một chiếc điện thoại chụp một bức ảnh gồm 12 triệu điểm, mỗi điểm cần ba byte. Tổng cộng là 36 triệu byte. Tệp mà điện thoại lưu chỉ có vài triệu byte, và mắt không thấy khác biệt nào. Không có mã nào của Chương 5 làm được điều này với mọi bức ảnh, vì một mã như vậy trả lại chính xác từng bit. Điện thoại từ bỏ một phần của sự thật, và hy vọng rằng không ai thấy thiếu phần đó.

Vậy ta có một sự đánh đổi mới. Một bên là số bit mà ta lưu trữ. Bên kia là mức thiệt hại mà ta chấp nhận. Với mỗi mức thiệt hại $D$, có một số bit nhỏ nhất cho mỗi chữ cái, đó là hàm tốc độ theo độ méo $R(D)$. @fig:ratd-curve cho thấy hàm này với ba đồng xu.

::: figure fig:ratd-curve {fig=p5-ratd-curve width=1.0}
Số bit nhỏ nhất cho mỗi lần tung, theo tỉ lệ $D$ các lần tung bị sai mà ta chấp nhận. Ba đồng xu cho mặt ngửa với các xác suất 0.5, 0.2 và 0.1. Tại $D = 0$, mỗi đường cong bắt đầu ở entropy của đồng xu. Đường cong kết thúc ở tỉ lệ sai của một phép đoán luôn cho cùng một mặt.
:::

Câu trả lời có cùng dạng với dung lượng của một kênh. Dung lượng là giá trị lớn nhất của thông tin tương hỗ trên các phân phối đầu vào. Hàm $R(D)$ là giá trị nhỏ nhất của thông tin tương hỗ trên các kênh. Trong cả hai trường hợp, phần đảo cộng thông tin theo từng chữ cái, còn nửa kia lấy ngẫu nhiên một bảng. Có một chỗ đổi vai. Một mã kênh muốn các đám mây của các từ tách xa nhau. Ở đây, các đám mây phải phủ mọi thứ.

Hai mục cuối trở lại với thực tế. Ta làm tròn các số thực đến một lưới, và thấy rằng việc này tốn thêm khoảng một phần tư bit cho mỗi số. Sau đó ta gửi một nguồn qua một kênh có nhiễu, và chấp nhận một mức thiệt hại nào đó trong kết quả.

## Mục tiêu

Sau chương này bạn có thể:

- tính hàm tốc độ theo độ méo của một đồng xu, của một chữ cái có phân phối đều và của một biến chuẩn;
- chứng minh rằng không có mã nào với độ méo trung bình $D$ có tốc độ nhỏ hơn $R(D)$;
- dùng một bảng ngẫu nhiên để chứng minh rằng mỗi tốc độ lớn hơn $R(D)$ đều đủ;
- tính $R(D)$ bằng một phép lặp cho một bảng độ méo hữu hạn bất kỳ, và nói được kết quả cách giá trị đúng bao xa;
- so sánh một lưới, phương pháp Lloyd và một mã khối với cận $R(D)$;
- quyết định xem có thể gửi một nguồn qua một kênh với một độ méo trung bình cho trước hay không.

## Kiến thức cần có

Chương 1: @thm:entr-bounds, @thm:entr-chain-rule, @thm:entr-conditioning. Chương 2: @thm:mutu-nonnegative, @def:mutu-information, @prop:mutu-forms, @ex:mutu-noisy-bit, @thm:mutu-concave-convex, @prop:mutu-continuous, @def:mutu-markov-triple, @thm:mutu-data-processing. Chương 4: @def:aepr-varentropy, @cor:aepr-ball. Chương 7: @def:cpty-dmc, @def:cpty-capacity, @lem:cpty-compensation, @thm:cpty-kkt, @thm:cpty-blahut-arimoto, @thm:cpty-n-letters. Chương 8: @def:cnvs-code, @thm:cnvs-fano. Chương 9: @def:ccth-jointly-typical, @thm:ccth-joint-aep, @eq:ccth-pointwise, @thm:ccth-coding, @def:ccth-source-channel, @ex:ccth-hamming. Chương 10: @def:gchn-differential-entropy, @eq:gchn-normal-entropy, @def:gchn-tame, @lem:gchn-tame, @prop:gchn-sum. P1: @thm:chebyshev-inequality, @def:conditional-expectation, @thm:tower-rule, @def:normal-law, @ex:jd-polar-normal, @ex:jd-normal-sum. N1: @def:convex-function, @prop:jensen-finite. N3: @thm:cpt-heine-borel, @prop:cpt-rm-sequential, @thm:mcont-extreme-value. Các bài tập còn dùng @lem:aepr-type-class, @ex:ccth-uncoded và @thm:convolution-density.

Trong các Mục 2 đến 5, 7 và 9, mọi bảng chữ cái đều hữu hạn và khác rỗng. Các Mục 6 và 8 xét các số thực. Lôgarit $\log$ có cơ số 2, và $\ln$ là lôgarit tự nhiên. Hàm $h$ của một số trong $[0, 1]$ là entropy nhị phân, còn $h(X)$ là entropy vi phân của một biến $X$ có mật độ.

Các chương trình nằm trong `examples/P5/distortion/`.
