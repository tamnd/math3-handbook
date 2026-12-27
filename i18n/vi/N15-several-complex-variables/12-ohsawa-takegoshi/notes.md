---
title: "Ghi chú"
source: content/N15-several-complex-variables/12-ohsawa-takegoshi/notes.md
source_hash: "b3fb3dc1"
translator: agent
reviewed_by: ""
---

## Lịch sử

Chứng minh đầu tiên của Ohsawa và Takegoshi dùng hình học Kähler. Siu và Berndtsson đơn giản hóa chứng minh này, và Chen tìm ra một chứng minh ngắn từ định lý Hörmander [@blocki2014a].

Suita chứng minh rằng bất đẳng thức @eq:otex-suita là ngặt đối với các hình vành khăn [@suita1972]. Ohsawa nhận ra mối liên hệ với định lý thác triển và chứng minh $c_D^2 \le 750 \, \pi K_D$. Các chứng minh sau đó cho các thừa số 2 và 1.954, và Błocki đạt đến 1 vào năm 2013 [@blocki2013]. Chứng minh thứ hai của ông đi qua các tập mức dưới của hàm Green [@blocki2014], và @exr:otex-sublevel gần với chứng minh này.

Chứng minh đầu tiên của Siu cho định lý của ông rất dài. Chứng minh bằng phép xấp xỉ là của Demailly [@blocki2014a].

## Đi tiếp từ đây

Nadel chứng minh một định lý triệt tiêu cho đối đồng điều với giá trị trong các bó iđêan nhân tử. G15 cần những định lý như vậy cho các đa tạp xạ ảnh. Với $n \ge 2$, hàm tương tự của hàm Green là nghiệm của một phương trình Monge-Ampère, một chủ đề của N50.

## Liên hệ: mặt Riemann

G6 xây dựng hàm Green trên một mặt Riemann bằng phương pháp Perron, và dùng dấu ngược lại. Câu hỏi của Suita cũng có nghĩa trên các mặt này, và định lý của Guan và Zhou về đẳng thức nói về những mặt như vậy [@guanzhou2015].

## Sách khác

Cuốn sách của Demailly [@demailly2012] có các chương về số Lelong và về các đánh giá trong $L^2$. Bài tổng quan của Błocki [@blocki2014a] chứng minh định lý thác triển với một hằng số nào đó và giải thích con đường đi đến hằng số tốt nhất.

## Lean

Mathlib có `ConvexOn.map_integral_le`, tức bất đẳng thức Jensen [@mathlib2026]. Trong Mathlib ta không tìm thấy các hàm đa điều hòa dưới hay toán tử $\bar\partial$ trên các dạng, nên chỉ có đồng nhất thức của @lem:otex-ode có chứng minh trong Lean.
