---
title: "Ghi chú"
source: content/N8-fourier-analysis/05-fourier-transform/notes.md
source_hash: "620da162"
translator: agent
reviewed_by: ""
---

## Lịch sử

Fourier đi tới tích phân trong Chương IX của Théorie analytique de la chaleur, về chuyển động tự do của nhiệt trên một đường thẳng vô hạn và trong một vật thể vô hạn [@fourier1822]. Trong Điều 346, ông viết một hàm thành tích phân của $Q \cos qx$ theo $q$, và tìm $Q$ bằng cách thay tích phân bằng một tổng với bước nhỏ theo $q$, gần giống như trong @eq:ftr-riemann-sum. Cách này viết một hàm chẵn thành một tích phân kép của các hàm cosin (@exr:ftr-fourier-integral). Bước chuyển giữa tổng và tích phân chỉ là hình thức. Poisson đưa ra một chứng minh trong luận văn năm 1816 của ông về sóng, với một thừa số $e^{-kq}$ và $k \to 0$, chính là thủ thuật của @exr:ftr-abel-inversion. Luận văn năm 1823 của ông về các tích phân xác định và các chuỗi thêm một chứng minh với thừa số $e^{-kq^2}$, như trong chứng minh của @thm:ftr-inversion [@poisson1823; @annaratone1997].

Riemann chứng tỏ trong Habilitationsschrift năm 1854 của ông rằng các hệ số của một hàm khả tích dần tới $0$ [@riemann1867], và Lebesgue mở rộng điều này cho tích phân của mình [@lebesgue1906]; @thm:ftr-riemann-lebesgue mang tên cả hai. Cuốn sách năm 1933 của Wiener phát triển một cách hệ thống phép biến đổi trên $L^1$ và $L^2$, với các hàm Hermite và các định lý Tauber [@wiener1933]. Các bài giảng năm 1932 của Bochner bàn về các tích phân Fourier với các hàm xác định dương [@bochner1932]. Schwartz đưa ra không gian $\mathcal{S}$ trong một bài báo năm 1947-48 và chứng minh ở đó rằng phép biến đổi ánh xạ không gian này lên chính nó, nên nó mở rộng được cho các phân bố tăng chậm bằng đối ngẫu [@schwartz1948]. Tập hai của Théorie des distributions của ông, năm 1951, bàn về cả hai trong Chương VII [@schwartz1950].

## Đi tiếp từ đây

Chương 6 chứng minh định lý Plancherel trên $\mathcal{S}(\mathbb{R}^n)$ bằng công thức nhân, và mở rộng phép biến đổi thành một ánh xạ unita của $L^2(\mathbb{R}^n)$. Chương đó tìm được các hàm Hermite ứng với các trị riêng $1$, $-i$, $-1$ và $i$. Chương 7 chứng minh công thức tổng Poisson, công thức giải thích độ chính xác của công thức hình thang trong các Mục 5.4 và 5.7. Chương 8 định nghĩa biến đổi của một phân bố tăng chậm bởi $\hat T(\varphi) = T(\hat\varphi)$ và tìm các nghiệm cơ bản, trong đó có $\frac{e^{-|x|}}{4\pi |x|}$ cho $1 - \Delta$ trong $\mathbb{R}^3$. Chương 11 biến sự đánh đổi giữa một hàm và biến đổi của nó trong @fig:ftr-dilation thành các nguyên lý bất định của Heisenberg và Hardy, và chứng minh định lý Paley-Wiener. Tập xác suất P3 dùng chính phép biến đổi này dưới tên hàm đặc trưng, như Mục 5.8 giải thích.

## Sách khác

[@steinshakarchi2003a, Chapters 5 and 6] trình bày phép biến đổi trên $\mathbb{R}$ và $\mathbb{R}^n$ qua không gian Schwartz, ở trình độ của chương này. [@katznelson2004, Chapter VI] phát triển phép biến đổi trên $L^1(\mathbb{R})$ bằng các nhân khả tổng. [@folland1999, Chapter 8] chứng minh định lý nghịch đảo bằng các trung bình Gauss, như ở đây. [@steinweiss1971, Chapter IV] tính biến đổi của các hàm xuyên tâm bằng các hàm Bessel, còn [@watson1922] và [@olver2026, Chapter 10] cho các sự kiện về $J_\nu$ dùng trong Mục 5.7.

Mathlib viết `𝓕 f` cho biến đổi của `f : V → E` trên một không gian tích trong thực hữu hạn chiều, với nhân `𝐞 (-⟪v, w⟫)` cho bởi `Real.fourierChar`, như `Real.fourier_eq` phát biểu [@mathlib2026]. Tích phân tổng quát là `VectorFourier.fourierIntegral`, và tính liên tục của nó là `VectorFourier.fourierIntegral_continuous`. Cận của @thm:ftr-riemann-lebesgue là `Real.norm_fourier_le_integral_norm`, còn giới hạn là `Real.zero_at_infty_fourier` trên đường thẳng và `tendsto_integral_exp_inner_smul_cocompact` trong trường hợp tổng quát. Hàm Gauss là `fourierIntegral_gaussian`, `fourier_gaussian_pi` và `fourier_gaussian_innerProductSpace`. Các quy tắc của @prop:ftr-derivative là `Real.fourier_fderiv` và `Real.fderiv_fourier`, và định lý tích chập là `Real.fourier_mul_convolution_eq`. Không gian Schwartz là `SchwartzMap`, với các nửa chuẩn `SchwartzMap.seminorm` và `schwartz_withSeminorms`, phép biến đổi `SchwartzMap.fourierTransformCLM`, và quy tắc tích chập `SchwartzMap.fourier_convolution`. Công thức nhân trên $\mathcal{S}$ là `SchwartzMap.integral_fourier_mul_eq`. Phép nghịch đảo là `MeasureTheory.Integrable.fourierInv_fourier_eq` tại các điểm liên tục, và `Continuous.fourierInv_fourier_eq` với $f$ liên tục. Một môđun Lean cho chương này sẽ là `Math3/N8/Ch05FourierTransform.lean`.
