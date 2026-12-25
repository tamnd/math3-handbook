---
title: "Ghi chú"
source: content/C6-signal-processing/02-sampling/notes.md
source_hash: "ce0baa01"
translator: agent
reviewed_by: ""
---

## Lịch sử

Chuỗi lấy mẫu đã được tìm ra nhiều lần. Năm 1915, E. T. Whittaker nghiên cứu nó như một cách đưa một hàm trơn đi qua các giá trị cho trước [@whittaker1915]. Kotelnikov chứng minh định lý cho ngành truyền thông năm 1933 [@kotelnikov1933], và bài báo năm 1949 của Shannon làm cho giới kỹ sư biết đến nó [@shannon1949b].

Năm 1948, Bennett nghiên cứu phổ của sai số do phép làm tròn gây ra [@bennett1948]. Năm 1967, Landau chứng minh định lý của ông về mật độ của các thời điểm lấy mẫu khi phổ nằm trong một tập cho trước bất kỳ [@landau1967]. Một bài báo năm 1992 của Gröchenig tìm một hàm có băng tần giới hạn từ các mẫu không đều bằng một phép lặp, kèm các đánh giá cho tốc độ hội tụ của nó [@grochenig1992]. Năm 2003, Daubechies và DeVore mô tả một họ bộ chuyển đổi sigma-delta mọi bậc có các trạng thái luôn bị chặn [@daubechiesdevore2003]. @thm:smpl-sigma-delta là trường hợp bậc một.

## Đi tiếp từ đây

Chương 3 cắt một tín hiệu còn hữu hạn mẫu, và khi đó phổ cũng trở thành một danh sách. Chương 4 thiết kế các bộ lọc mà chương này mới chỉ nêu yêu cầu. Chương 7 dựng các sóng con từ bộ lọc, giảm mẫu và tăng mẫu, với các quy tắc của @prop:smpl-resampling. Hai chương cuối thay băng tần bằng một kiểu đơn giản khác.

## Sách khác

[@oppenheimschafer2010, Chapter 4] trình bày phép lấy mẫu, sự đổi tốc độ, phép làm tròn và các bộ chuyển đổi từ góc nhìn của kỹ sư, với nhiều bài tập. [@mallat2009, Chapter 3] gần với phong cách của chương này hơn, và còn mô tả những không gian khác cũng có định lý lấy mẫu.

Mathlib có hai sự kiện đứng sau sự gập dưới tên `Real.cos_add_int_mul_two_pi` và `Real.cos_two_pi_sub`. Thư viện có hàm `Real.sinc` là $\frac{\sin x}{x}$, không có thừa số $\pi$, nên $\operatorname{sinc}(u)$ của ta là `Real.sinc (π * u)`. Hệ đứng sau @thm:smpl-orthonormal có ở đó dưới tên `orthonormal_fourier`, và sự hội tụ của chuỗi của nó dưới tên `hasSum_fourier_series_L2` [@mathlib2026]. Chúng tôi không tìm thấy định lý lấy mẫu nào trong Mathlib, và cũng không thấy gì về @thm:smpl-missing, @thm:smpl-dither hay @thm:smpl-sigma-delta. Một mô-đun Lean cho chương này sẽ là `Math3/C6/Ch02Sampling.lean`.
