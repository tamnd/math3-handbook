---
title: Ghi chú
source: content/N6-measure/04-measurable-functions/notes.md
source_hash: "f7f7f715"
translator: agent
reviewed_by: ""
---

## Lịch sử

Henri Lebesgue định nghĩa hàm đo được trong luận án năm 1902 của ông [@lebesgue1902], bằng điều kiện các tập $\{a < f < b\}$ đo được. Các bài giảng năm 1904 của ông [@lebesgue1904] chia miền giá trị của một hàm thành các khoảng nhỏ và cộng các độ đo của nghịch ảnh của chúng, đó là ý tưởng đằng sau các hàm bậc thang của @sec:mfn-simple. Lebesgue thấy rằng giới hạn của các hàm đo được vẫn đo được, nên tích phân của ông có thể chuyển qua giới hạn ở những chỗ mà tích phân Riemann không làm được.

Dmitri Egoroff chứng minh năm 1911 rằng hội tụ hầu khắp nơi gần như là hội tụ đều [@egoroff1911]. Carlo Severini đã tìm ra cùng kết quả này năm 1910, trong một bài báo về chuỗi các hàm trực giao, nên một số sách gọi nó là định lý Severini và Egorov. Nikolai Lusin, một học trò của Egoroff ở Moskva, chứng minh năm 1912 rằng một hàm đo được gần như liên tục [@lusin1912]. Về sau J. E. Littlewood gom các sự kiện này lại thành ba nguyên lý của giải tích thực, được trích ở cuối @sec:mfn-lusin.

Độ đo ảnh đến cùng với xác suất. Khi Kolmogorov đặt xác suất trên nền độ đo năm 1933 [@kolmogorov1933], một biến ngẫu nhiên trở thành một hàm đo được và luật của nó là ảnh của xác suất qua nó, như trong @sec:mfn-link-p1.

## Đi tiếp từ đây

Chương 5 định nghĩa tích phân của một hàm đơn giản qua dạng chuẩn của nó, và tích phân của một hàm đo được $f \ge 0$ là cận trên đúng của tích phân các hàm đơn giản nằm dưới nó. Bổ đề chính của chương đó nói rằng các hàm bậc thang $\varphi_n$ của @thm:mfn-simple-approx đạt tới cận trên đúng này, và Chương 6 biến bổ đề đó thành định lý hội tụ đơn điệu. Chương 7 chứng minh công thức bánh nhiều tầng, công thức tính $\int |f| \, d\mu$ từ hàm phân phối $\lambda_f$. Chương 8 chứng minh rằng các hàm liên tục có giá compact trù mật trong $L^p$, một dạng của định lý Lusin, và Chương 12 chứng minh định lý Lusin cho độ đo Radon.

## Sách khác

[@folland1999, Chapter 2] trình bày hàm đo được, hàm đơn giản và định lý Egorov theo cùng thứ tự như chương này, và chứng minh định lý Lusin cho độ đo Radon ở Chương 7 của sách. [@steinshakarchi2005, Chapter 1] chứng minh cả hai định lý cho độ đo Lebesgue trên $\mathbb{R}^n$ và phát biểu ba nguyên lý của Littlewood. [@tao2011, Section 1.3] xây dựng tích phân từ các hàm đơn giản và chứng minh các định lý Egorov và Lusin như những dạng của các nguyên lý Littlewood. [@billingsley1995] coi biến ngẫu nhiên là ánh xạ đo được và luật của chúng là độ đo ảnh.

Trong Mathlib, một ánh xạ đo được là `Measurable`, và `Continuous.measurable`, `Measurable.add`, `Measurable.mul` và `measurable_of_tendsto_metrizable` cho @prop:mfn-continuous-borel, @thm:mfn-operations và @thm:mfn-limits. Hàm đơn giản là `MeasureTheory.SimpleFunc`, và `MeasureTheory.SimpleFunc.eapprox` là một dãy hàm bậc thang như trong @thm:mfn-simple-approx. Định lý Egorov là `MeasureTheory.tendstoUniformlyOn_of_ae_tendsto`, và độ đo ảnh là `MeasureTheory.Measure.map` [@mathlib2026].
