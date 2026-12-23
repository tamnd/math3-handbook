---
title: "Ghi chú"
source: content/G9-differential-topology/01-sard-theorem/notes.md
source_hash: "b1c718a0"
translator: agent
reviewed_by: ""
---

## Lịch sử

A. P. Morse chứng minh định lý cho các hàm vào năm 1939 [@morse1939], và Sard chứng minh cho các ánh xạ vào $\mathbb{R}^n$ vào năm 1942 [@sard1942]. Chứng minh của chúng tôi cho @lem:msrd-flat theo Norton, người đã dùng bổ đề để so sánh số chiều Hausdorff của một tập các điểm tới hạn với độ trơn của hàm [@norton1986]. Bates và Moreira đưa ra các dạng cho những ánh xạ có các đạo hàm cấp cao nhất thỏa mãn điều kiện Lipschitz hoặc điều kiện Hölder [@bates1993; @moreira2001].

Whitney nhúng các đa tạp trừu tượng vào $\mathbb{R}^{2n+1}$ thành các tập đóng vào năm 1936 [@whitney1936], và vào $\mathbb{R}^{2n}$ vào năm 1944 [@whitney1944].

## Đi tiếp từ đây

Chương 2 dùng các giá trị chính quy cho các họ ánh xạ. Các Chương 3 và 4 dùng @thm:msrd-preimage-boundary cho các phép đồng luân và cho bậc. Lý thuyết Morse bắt đầu từ @prop:msrd-sublevel. Trong không gian vô hạn chiều không có độ đo Lebesgue. Smale chứng minh một dạng của định lý Sard cho các ánh xạ Fredholm giữa các đa tạp Banach, trong đó các giá trị tới hạn tạo thành một tập thuộc phạm trù thứ nhất [@smale1965b].

Mathlib [@mathlib2026] có trường hợp $m = n$ của định lý với tên `MeasureTheory.addHaar_image_eq_zero_of_det_fderivWithin_eq_zero`, và một phép nhúng của một đa tạp compact vào một $\mathbb{R}^N$ nào đó với tên `exists_embedding_euclidean_of_compact`. Lớp `ContDiffPointwiseHolderAt` dành cho các hàm như trong @exr:msrd-hoelder. Chúng tôi không tìm thấy ở đó cả @lem:msrd-flat lẫn @thm:msrd-morse-sard.

## Sách khác

Cuốn sách ngắn của Milnor chứng minh định lý Sard cho các ánh xạ trơn và chứng minh rằng các nghịch ảnh là đa tạp có biên, trong các Mục 2 và 3 [@milnor1965]. Hirsch có một chương về tính hoành với định lý của chương này [@hirsch1976, Chương 3]. Guillemin và Pollack làm việc với các đa tạp trong không gian Euclid, và Chương 1 trong sách của họ có định lý nhúng [@guillemin1974, Chương 1].
