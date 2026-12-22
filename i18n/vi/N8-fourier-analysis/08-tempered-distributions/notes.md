---
title: "Ghi chú"
source: content/N8-fourier-analysis/08-tempered-distributions/notes.md
source_hash: "6f2ae33b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Cuốn sách năm 1932 của Bochner cho các hàm có độ tăng đa thức những biến đổi suy rộng, dưới dạng các đạo hàm hình thức của các hàm thông thường [@bochner1932]. @exr:tdis-bochner đi theo ông. Sobolev chứng minh định lý nhúng của ông năm 1938, cho các hàm có đạo hàm suy rộng trong $L^p$ trên một miền [@sobolev1938]. Các không gian $H^s$ của chương này là trường hợp $p = 2$ trên $\mathbb{R}^n$, mở rộng cho mọi cấp thực. Schwartz xây dựng lý thuyết phân bố trong những năm 1940. Tập hai của cuốn sách của ông, năm 1951, định nghĩa các phân bố ôn hòa cùng biến đổi Fourier của chúng và chứng minh định lý cấu trúc [@schwartz1950, Chapter VII]. $\delta$ của Dirac có trước lý thuyết này, và các nhà vật lý đã dùng nó thành công trước khi nó có định nghĩa.

## Đi tiếp từ đây

Các Chương 9 và 10 mở rộng phép biến đổi cho các nhóm, nơi nhóm đối ngẫu thay cho các tần số. Tập N13 chứng minh các cận $L^p$ cho các hàm nhân và các tích phân kỳ dị, mà $\operatorname{pv} \frac1x$ là ví dụ đầu tiên. Các không gian Sobolev và các nghiệm cơ bản là những công cụ chính cho phương trình đạo hàm riêng, và lược trở lại trong lý thuyết số cùng với các hàm theta.

## Sách khác

[@folland1999, Chapter 9] bàn về các phân bố, các phân bố ôn hòa và các không gian Sobolev trong một chương. [@hormander1983, Chapter VII] chứng minh các kết quả của chương này ở dạng tổng quát đầy đủ, cùng công thức tổng Poisson và các nghiệm cơ bản, rồi đi tiếp tới các câu hỏi giải tích.

Mathlib định nghĩa không gian `TemperedDistribution` với tôpô yếu-sao, và phép biến đổi trên nó bằng `TemperedDistribution.fourier_apply`, tức là @eq:tdis-fourier [@mathlib2026]. Delta là `TemperedDistribution.delta`, với `TemperedDistribution.fourier_delta_zero` cho $\hat \delta = 1$. Định lý `MeasureTheory.Lp.fourier_toTemperedDistribution_eq` là phần 2 của @prop:tdis-agreement. Các không gian Sobolev được cho bởi vị từ `TemperedDistribution.MemSobolev`.
