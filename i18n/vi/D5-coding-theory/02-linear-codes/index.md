---
title: "Mã tuyến tính và giải mã bằng hội chứng"
source: content/D5-coding-theory/02-linear-codes/index.md
source_hash: "6b98802e"
translator: agent
reviewed_by: ""
---

Một mã cho 200 bit thông điệp có $2^{200}$ từ mã, nhiều hơn $10^{60}$ từ. Không bộ nhớ nào chứa nổi một danh sách như vậy. Thay vào đó, chương này giữ một ma trận. Mã trong hình có 16 từ mã, và bốn từ trong đó, các hàng của $G$, đủ để viết ra mọi từ còn lại (@fig:lcod-opening).

::: figure fig:lcod-opening {fig=d5-lcod-opening width=1}
Thông điệp $m = 1011$ nhân với ma trận $G$ cho từ mã $0110011$ của mã Hamming [7,4]. Phép nhân cộng các hàng của $G$ ở những chỗ mà $m$ có chữ số 1, ở đây là các hàng 1, 3 và 4.
:::

Ý tưởng này có hiệu quả vì các từ mã tạo thành một không gian con, và một cơ sở gồm 200 vectơ mô tả $2^{200}$ từ mã. Cũng phần đại số tuyến tính đó cho một ma trận thứ hai, dùng để kiểm tra một từ có thuộc mã hay không. Giá trị của nó trên một từ nhận được, gọi là hội chứng, chỉ phụ thuộc vào các lỗi, và một bảng các hội chứng thay cho phép tìm kiếm trên mọi từ mã.

## Mục tiêu

Sau chương này, bạn có thể:

- lưu một mã tuyến tính dưới dạng ma trận sinh hoặc ma trận kiểm tra chẵn lẻ, và chuyển từ dạng này sang dạng kia;
- đọc khoảng cách tối thiểu từ trọng số của các từ mã hoặc từ các cột của một ma trận kiểm tra;
- tính mã đối ngẫu của một mã, và nhận ra các mã tự đối ngẫu;
- giải mã bằng hội chứng và đại diện lớp kề, và chứng minh rằng cách này cho một từ mã gần nhất;
- đếm các mã tuyến tính, và dùng một mã tuyến tính ngẫu nhiên;
- giải thích cách giải mã theo tập thông tin hoạt động và vì sao nó chậm khi có nhiều lỗi.

## Kiến thức cần có

Từ Chương 1, bạn cần khoảng cách và trọng số Hamming (@def:chan-weight), khoảng cách tối thiểu (@def:chan-min-distance), giải mã theo từ mã gần nhất (@def:chan-nearest), @thm:chan-correct-detect và thể tích của một quả cầu (@thm:chan-ball-volume). Một bài tập dùng kênh nhị phân đối xứng (@prop:chan-ml-nearest). Từ A1, bạn cần [[subspace|không gian con]], [[basis|cơ sở]], [[dimension|số chiều]], [[row-reduction|rút gọn hàng]], [[null-space|không gian null]] và [[rank-of-matrix|hạng]] của một ma trận, và mã Hamming (@eq:hamming-matrix, @alg:hamming). Từ A2, bạn cần [[dual-space|không gian đối ngẫu]] (@thm:dual-annihilator-dimension), các dạng không suy biến (@def:form-nondegenerate) và [[quotient-space|không gian thương]] (@thm:quo-dimension).

Từ A3, bạn cần phân hoạch thành các lớp kề (@prop:cos-cosets-partition) và định lý quỹ đạo và nhóm con ổn định (@thm:act-orbit-stabilizer), và từ A5 trường có $q$ phần tử (@thm:ffld-existence). Từ D1, bạn cần xác suất hữu hạn, tính tuyến tính của kỳ vọng (@thm:linearity-expectation-finite) và bất đẳng thức Markov (@prop:dp-markov). Từ D2, bạn cần [[gaussian-binomial|hệ số nhị thức Gauss]] (@thm:qan-subspace-count) và cấp của nhóm tuyến tính tổng quát (@thm:qan-gl-order).
