---
title: Ghi chú
source: content/N5-complex-analysis/12-gamma-zeta/notes.md
source_hash: "6097760c"
translator: agent
reviewed_by: ""
---

## Lịch sử

Euler tìm ra hàm gamma năm 1729 như một phép nội suy các giai thừa, và về sau viết nó thành tích phân của @eq:gz-euler-integral. Trong cuốn Introductio năm 1748 ông đưa ra tích trên các số nguyên tố của @thm:gz-euler-product, cùng với tích của hàm sin [@euler1748]. Gauss nghiên cứu hàm này trong công trình của ông về chuỗi siêu bội [@gauss1813b], với giới hạn của @eq:gz-gauss làm định nghĩa. Weierstrass về sau viết $\frac{1}{\Gamma}$ thành tích @eq:gz-weierstrass, một hình mẫu cho phép phân tích các hàm nguyên của ông.

Riemann viết một công trình ngắn duy nhất về số các số nguyên tố dưới một cận cho trước, năm 1859 [@riemann1859]. Nó thác triển $\zeta$ lên mặt phẳng, chứng minh phương trình hàm hai lần, ước lượng số các không điểm trong dải, và phát biểu giả thuyết. Hadamard [@hadamard1896] và de la Vallée Poussin [@vallee1896] chứng minh định lý số nguyên tố năm 1896 theo con đường của @sec:gz-primes. Luận án của Hadamard [@hadamard1892] chứa định lý khoảng trống của @thm:gz-gap. Đặc trưng của $\Gamma$ bằng tính lồi trong @exr:gz-bohr-mollerup là của Bohr và Mollerup, và Artin lấy nó làm nền tảng cho cuốn sách ngắn của ông [@artin1931]. Edwards [@edwards1974] đọc công trình của Riemann từng dòng một và bổ sung các chứng minh.

## Đi tiếp từ đây

N1, Chapter 12, nghiên cứu $\Gamma$ trên đường thẳng thực, với công thức Stirling và hằng số Euler. Chương này mở rộng công việc đó lên mặt phẳng phức. Chương về hàm nguyên chứng minh tích của hàm sin mà @exr:gz-reflection-product dùng, và phân tích Hadamard, viết $\xi(s) = \frac12 s(s - 1) \Lambda(s)$ thành một tích trên các không điểm của $\zeta$. Chương về hàm elliptic dùng các hàm theta hai biến. Trong các tập sách về lý thuyết số, T1 đưa ra các cận Chebyshev cho $\pi(x)$ bằng các phương pháp sơ cấp, và T3 chứng minh định lý số nguyên tố từ @thm:gz-no-zeros-line. N8 chứng minh công thức tổng Poisson đứng sau @prop:gz-theta. G6 dựng các mặt Riemann của $\sqrt z$, của $\log z$ và của các hàm đại số, hình ảnh của @sec:gz-monodromy.

## Sách khác

[@ahlfors1979, Chapter 8] trình bày thác triển giải tích, định lý đơn đạo và mặt Riemann, và [@ahlfors1979, Chapter 5] trình bày hàm gamma và hàm zeta. [@steinshakarchi2003, Chapters 6 and 7] đưa ra hàm gamma, phương trình hàm qua theta, và một chứng minh của định lý số nguyên tố. [@needham2023] vẽ thác triển của $\log$ và $\sqrt z$ dọc các đường. Xấp xỉ Lanczos lấy từ [@lanczos1964], và phương pháp của @alg:gz-zeta lấy từ [@borwein2000]. Trong Mathlib [@mathlib2026], hàm gamma là `Complex.Gamma`, với `Complex.GammaIntegral`, `Complex.Gamma_eq_integral`, `Complex.Gamma_add_one`, `Complex.Gamma_one`, `Complex.Gamma_conj` và `Real.Gamma_one_half_eq`. @thm:gz-gamma-continuation là `Complex.differentiableAt_Gamma`, @cor:gz-gamma-no-zeros là `Complex.Gamma_ne_zero`, và @thm:gz-gamma-product là `Complex.GammaSeq_tendsto_Gamma`. Công thức phản xạ và công thức nhân đôi là `Complex.Gamma_mul_Gamma_one_sub` và `Complex.Gamma_mul_Gamma_add_half`, và hàm beta là `Complex.betaIntegral`, với `Complex.Gamma_mul_Gamma_eq_betaIntegral`. Hàm zeta là `riemannZeta`, với `zeta_eq_tsum_one_div_nat_cpow`, `riemannZeta_eulerProduct_tprod`, `differentiableAt_riemannZeta` và `riemannZeta_residue_one`. Phương trình hàm là `riemannZeta_one_sub` và `completedRiemannZeta_one_sub`, hàm theta là `jacobiTheta` với `jacobiTheta_S_smul`, và @prop:gz-zeta-bernoulli là `riemannZeta_neg_nat_eq_bernoulli`. @thm:gz-no-zeros-line là `riemannZeta_ne_zero_of_one_le_re`. @thm:gz-uniqueness suy ra từ `AnalyticOnNhd.eqOn_of_preconnected_of_eventuallyEq`. Định lý đơn đạo, @prop:gz-lacunary và @thm:gz-gap không có trong Mathlib ở các dạng này.
