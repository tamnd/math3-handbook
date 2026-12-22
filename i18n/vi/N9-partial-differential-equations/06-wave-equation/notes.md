---
title: "Ghi chú"
source: content/N9-partial-differential-equations/06-wave-equation/notes.md
source_hash: "7590166f"
translator: agent
reviewed_by: ""
---

## Lịch sử

D'Alembert viết chuyển động của một dây thành tổng của hai sóng vào năm 1747 [@dalembert1747]. Không lâu sau, Euler đòi hỏi những đường cong tổng quát hơn những gì d'Alembert cho phép, và cuộc tranh cãi về ý nghĩa của khái niệm hàm kéo dài hàng chục năm (@exr:pwv-functions). Trong các bài báo về âm thanh, Euler tìm ra phương trình sóng cho không khí, kể cả cho sóng trụ và sóng cầu [@euler1766].

Poisson giải phương trình trong ba chiều và trong hai chiều bằng các tích phân [@poisson1819]. Kirchhoff cần nhiều hơn thế, đó là một công thức cho ánh sáng phía sau một lỗ trên một màn chắn. Bài báo của ông về các tia sáng cho sóng tại một điểm từ các giá trị của nó trên một mặt đóng tại những thời điểm trước đó [@kirchhoff1883]. Công thức của chương này là trường hợp mặt cầu (@exr:pwv-light-rays).

Huygens giải thích đường đi của ánh sáng bằng những sóng nhỏ. Mỗi điểm mà ánh sáng tới được phát ra một sóng, và ánh sáng tại một thời điểm sau đó nằm trên hình bao chung của mọi sóng này [@huygens1690]. Ông không nói vì sao không có ánh sáng phía sau hình bao. Hadamard đặt câu hỏi với những phương trình nào thì dạng chặt của nguyên lý này đúng, và ông dùng phương pháp hạ chiều cho các phương trình trong một số chẵn chiều [@hadamard1923].

## Đi tiếp từ đây

Chương 7 giải phương trình sóng trên các tập bị chặn bằng các hàm riêng. Chương 8 dùng năng lượng để chứng minh rằng tốc độ là hữu hạn trong mọi số chiều, và các nghiệm trên tập bị chặn là duy nhất. Chương 11 tìm lại các công thức bằng biến đổi Fourier, và viết chúng bằng một nghiệm cơ bản.

## Sách khác

[@evans2010, Section 2.4] có các công thức cho mọi $n$, nguồn và năng lượng. [@john1982, Chapters 2 and 5] xét đường thẳng, trung bình cầu và phương pháp hạ chiều. [@strauss2008, Chapters 2, 3 and 9] có nhiều ví dụ trên đường thẳng và trong không gian.

Mathlib có phép lấy đạo hàm dưới dấu tích phân dưới tên `hasDerivAt_integral_of_dominated_loc_of_deriv_le` và độ đo mặt của mặt cầu đơn vị dưới tên `MeasureTheory.Measure.toSphere` [@mathlib2026]. Các công thức của d'Alembert, Kirchhoff và Poisson chưa có trong Mathlib.
