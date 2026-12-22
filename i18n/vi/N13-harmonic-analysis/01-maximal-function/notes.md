---
title: "Ghi chú"
source: content/N13-harmonic-analysis/01-maximal-function/notes.md
source_hash: "5065b806"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hardy và Littlewood đưa ra hàm cực đại trên đường thẳng năm 1930, với các trung bình trên những khoảng kết thúc tại một điểm. Họ chặn nó bằng cách sắp xếp lại hàm theo thứ tự giảm, và áp dụng nó cho các giá trị biên của các hàm giải tích [@hardylittlewood1930]. Năm 1932 F. Riesz tìm ra một chứng minh ngắn với bổ đề mà ngày nay được gọi là bổ đề mặt trời mọc [@rieszf1932]. Wiener chuyển sang các hình cầu trong $\mathbb{R}^n$ với một bổ đề phủ năm 1939, trong một bài báo về định lý ergodic [@wiener1939].

Jessen, Marcinkiewicz và Zygmund xét các hình chữ nhật năm 1935 và tìm ra lớp hàm với $n - 1$ lôgarit [@jessen1935]. Besicovitch chứng minh định lý phủ của ông năm 1945 và dùng nó để lấy đạo hàm của một độ đo theo một độ đo khác [@besicovitch1945]. Chiều đảo của @thm:hmx-llogl là một bài ghi chú của Stein năm 1969 [@stein1969]. Chặn với một hàm trọng nằm trong bài báo của Fefferman và Stein năm 1971, ở đó nó là một bước đi tới một chặn cho các dãy hàm [@feffermanstein1971]. Năm 2003 Melas tìm ra hằng số tốt nhất trong chặn yếu cho hàm cực đại có tâm trên đường thẳng [@melas2003].

## Đi tiếp từ đây

Chương 2 biến các chặn yếu thành các chặn mạnh, và Chương 4 chặn các tích phân kỳ dị bằng các hình lập phương dừng. Chương 7 lặp lại việc dừng bên trong mỗi hình lập phương để chứng minh bất đẳng thức của John và Nirenberg. Chương 9 xét các hàm trọng, Chương 10 xét các trung bình trên các mặt cầu, và Chương 12 xét các hình chữ nhật theo mọi hướng.

## Sách khác

N6 có lý thuyết đầu tiên, với bổ đề Vitali, trong Chương 10 của nó. [@stein1970, Chapter I] là bài trình bày kinh điển, với hàm $u(x, t)$ trong Chương III của nó. [@duoandikoetxea2001, Chapter 2] bắt đầu từ các tích chập và xét hàm cực đại nhị phân và phép so sánh của @prop:hmx-compare. [@grafakos2014, Chapter 1] có $L^p$ yếu, và Chương 2 của nó có nhiều bài tập về các hàm cực đại. [@stein1993, Chapters I and II] thay các hình cầu bằng các họ tập tổng quát, và có bất đẳng thức của Fefferman và Stein. [@mattila1995] chứng minh định lý Besicovitch và phép lấy đạo hàm các độ đo Radon.

Mathlib có định lý phủ dưới tên `Besicovitch.exist_disjoint_covering_families`, với một hằng số phụ thuộc vào không gian, và phần 2 của @cor:hmx-differentiation dưới tên `Besicovitch.ae_tendsto_rnDeriv`. Công thức bánh nhiều tầng @eq:hmx-layer-cake là `MeasureTheory.lintegral_rpow_eq_lintegral_meas_lt_mul` [@mathlib2026]. Hàm cực đại, $L^p$ yếu và các hình lập phương nhị phân trong $\mathbb{R}^n$ chưa có trong thư viện vào lúc viết sách này.
