---
title: "Ghi chú"
source: content/N8-fourier-analysis/06-plancherel/notes.md
source_hash: "0a234a2d"
translator: agent
reviewed_by: ""
---

## Lịch sử

Plancherel chứng minh định lý của ông năm 1910 [@plancherel1910]. Ông định nghĩa biến đổi của một hàm bình phương khả tích là đạo hàm của một tích phân, dạng của @exr:plch-plancherel-1910, và chứng minh rằng các tích phân bị cắt hội tụ theo trung bình. Wiener dựng phép biến đổi trên $L^2(\mathbb{R})$ từ các hàm Hermite trong cuốn sách năm 1933 của ông, như trong @exr:plch-wiener [@wiener1933]. Cuốn sách năm 1937 của Titchmarsh tập hợp lý thuyết các tích phân Fourier trên đường thẳng, với phép biến đổi trên $L^p$ và biến đổi Hilbert [@titchmarsh1937].

Nhân $\frac{1}{\pi x}$ và dạng của nó trên đường tròn xuất hiện trong công trình của Hilbert về các phương trình tích phân, và phép biến đổi được đặt theo tên ông. M. Riesz chứng minh năm 1928 rằng hàm liên hợp bị chặn trên $L^p$ với $1 < p < \infty$ [@riesz1928]. W. H. Young xét các hệ số Fourier và $p'$ chẵn, dưới dạng một kết quả về tính khả tổng [@young1912]. Hausdorff chứng minh bất đẳng thức của Mục 6.7 cho các hệ số Fourier và mọi $p'$ [@hausdorff1923].

## Đi tiếp từ đây

Chương 7 áp dụng biến đổi của hàm Gauss cho các hàm theta. Chương 8 mở rộng phép biến đổi cho các phân bố tăng chậm, bao gồm $L^p$ với $p > 2$, và tính biến đổi của giá trị chính của $\frac1x$, điều này cho hàm nhân của biến đổi Hilbert. Chương 10 chứng minh định lý Plancherel trên các nhóm abel compact địa phương, và Chương 11 chứng minh nguyên lý bất định cùng các kết quả họ hàng của nó. Tập N13 chứng minh bất đẳng thức Hausdorff-Young bằng phép nội suy, và định lý của Riesz bằng các tích phân kỳ dị của Calderón và Zygmund.

## Sách khác

[@steinshakarchi2003a, Chapter 5] chứng minh định lý Plancherel trên $\mathcal{S}(\mathbb{R})$, và Chương 6 của sách xét $\mathbb{R}^d$. [@folland1999, Chapter 8] cũng chứng minh nó bằng tính trù mật, và định nghĩa phép biến đổi trên $L^p$, $1 < p < 2$, qua $L^1 + L^2$. [@katznelson2004, Chapter VI] trình bày phép biến đổi trên đường thẳng, và Chương III của sách chứng minh định lý của Riesz cho hàm liên hợp.

Mathlib có phép biến đổi trên $L^2$ dưới dạng đẳng cấu tuyến tính đẳng cự `MeasureTheory.Lp.fourierTransformₗᵢ`, với `MeasureTheory.Lp.norm_fourier_eq` và `MeasureTheory.Lp.inner_fourier_eq` cho phần 1 của @thm:plch-plancherel [@mathlib2026]. Trên các hàm Schwartz, `SchwartzMap.integral_norm_sq_fourier` là @thm:plch-schwartz, và `SchwartzMap.toLp_fourier_eq` nói rằng hai phép biến đổi trùng nhau. Các đa thức Hermite là `Polynomial.hermite`, theo thang $e^{-x^2/2}$, với `Polynomial.deriv_gaussian_eq_hermite_mul_gaussian` làm công thức Rodrigues. Mathlib chưa có các hàm Hermite, biến đổi Hilbert và bất đẳng thức Hausdorff-Young.
