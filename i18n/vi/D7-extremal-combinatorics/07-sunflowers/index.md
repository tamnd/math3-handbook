---
title: "Hoa hướng dương"
source: content/D7-extremal-combinatorics/07-sunflowers/index.md
source_hash: "2ddf690d"
translator: agent
reviewed_by: ""
---

Hãy vẽ các cạnh giữa các điểm, bao nhiêu cũng được, nhưng phải theo một quy tắc. Không có ba cạnh nào cùng chung một điểm, và không có ba cạnh nào đôi một rời nhau. Bạn có thể vẽ bao nhiêu cạnh? @fig:sunf-opening cho thấy một hình có sáu cạnh.

::: figure fig:sunf-opening {fig=d7-sunf-opening width=1}
(a) Hai tam giác không có điểm chung. Trong sáu cạnh này, không có ba cạnh nào chung một điểm, và không có ba cạnh nào đôi một rời nhau. (b) Ba tập, mỗi tập có bốn điểm. Hai tập bất kỳ trong số đó có đúng điểm được đánh dấu là điểm chung, nên chúng tạo thành một hoa hướng dương có ba cánh hoa.
:::

Không thể có cạnh thứ bảy, dù số điểm là bao nhiêu. Mục tiếp theo chứng minh điều này trong vài dòng. Hai hình bị cấm là ba cạnh tại một điểm và ba cạnh rời nhau. Đó là hai loại hoa hướng dương có ba cánh hoa mà các cạnh có thể tạo thành. Trong một hoa hướng dương, hai tập bất kỳ đều có cùng một giao.

Với các tập có $w$ điểm, câu hỏi này đã cũ và khó. Năm 1960, Erdős và Rado chứng minh rằng một họ lớn gồm các tập $w$ phần tử luôn chứa một hoa hướng dương. Cận của hai ông tăng như $w!$, và hai ông hỏi liệu có một cận dạng $C^w$ hay không. Chương này chứng minh một cận gần với dạng đó, và cho thấy có thể làm gì với các hoa hướng dương.

Phần cuối của chương nói về một câu hỏi cũ khác về các họ tập hợp. Một họ hữu hạn, có ít nhất một tập khác rỗng, chứa hợp của hai tập bất kỳ của nó. Có phải luôn có một điểm nằm trong một nửa số tập hay không? Câu hỏi này còn mở từ năm 1979. Ta chứng minh một cận yếu hơn, hơn 38 phần trăm, bằng entropy của các tập ngẫu nhiên. Cận đầu tiên thuộc loại này có từ năm 2022.

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm các họ cặp lớn nhất không chứa hoa hướng dương, và dựng các họ lớn gồm các tập $w$ phần tử từ các họ nhỏ;
- chuyển từ một họ lớn sang một họ liên kết trải, và tìm một hoa hướng dương trong đó bằng một phân hoạch ngẫu nhiên;
- so sánh hai cận bằng các số chính xác, và nói được với những $w$ nào thì mỗi cận tốt hơn;
- thay một họ bằng các lõi của những hoa hướng dương trong đó, và chặn kích thước của các họ mà hai tập bất kỳ có chung $t$ điểm;
- dùng bốn quy tắc cho entropy, và chứng minh rằng trong một họ hữu hạn đóng với phép hợp, có một điểm nằm trong ít nhất một tỉ phần $\frac{3 - \sqrt 5}{2}$ của các tập;
- tìm một hoa hướng dương trong một họ lớn bằng một chương trình nhanh.

## Kiến thức cần có

Từ D4 Chương 12, bạn cần định nghĩa của [[sunflower|hoa hướng dương]] (@def:kkc-sunflower) và cận của Erdős và Rado (@thm:kkc-erdos-rado). @sec:sunf-spread dùng các họ trải (@def:kkc-spread) và cận cho các ngưỡng (@cor:kkc-fknp) của cùng chương đó. Ta nhắc lại cả hai ở đó. Từ Chương 6, bạn cần các ký hiệu $[n]$, $\mathcal{P}([n])$ và $\binom{[n]}{k}$, và cần @thm:sset-ahlswede-khachatrian để so sánh. Entropy được giải thích trong @sec:sunf-entropy.

Mọi tập là thành viên của một họ đều hữu hạn, trừ trong @pit:sunf-infinite. Một họ không có thành viên lặp lại. Hàm $\log$ là lôgarit tự nhiên, và $\log_2$ là lôgarit cơ số 2.
