---
title: Ghi chú
source: content/N6-measure/09-radon-nikodym/notes.md
source_hash: "890c4562"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1881 Camille Jordan viết một hàm có biến phân bị chặn thành hiệu của hai hàm tăng [@jordan1881]. @prop:radn-distribution-jordan chứng tỏ rằng đây là phân tích Jordan của một độ đo có dấu. Năm 1913 Johann Radon xây dựng tích phân đối với một hàm tập cộng tính đếm được trên các tập Borel của $\mathbb{R}^n$ [@radon1913]. Ông chứng minh rằng một hàm tập bằng không trên các tập không của một hàm tập khác thì có một mật độ đối với hàm tập đó. Hans Hahn tách không gian thành một phần dương và một phần âm trong cuốn sách năm 1921 của ông [@hahn1921].

Năm 1930 Otton Nikodym mở rộng định lý của Radon cho một σ-đại số trừu tượng [@nikodym1930], và định lý ngày nay mang tên cả hai người. Năm 1933 Andrey Kolmogorov dùng nó để định nghĩa xác suất có điều kiện và kỳ vọng có điều kiện theo một biến ngẫu nhiên [@kolmogorov1933]. Joseph Doob đưa nó về dạng σ-đại số của @sec:radn-conditional [@doob1953]. Chứng minh ngắn bằng $L^2$ trong @sec:radn-theorem là của John von Neumann [@vonneumann1940].

## Đi tiếp từ đây

Chương 10 chứng minh định lý vi phân của Lebesgue, nên các tỉ số của @fig:radn-ratios dần tới mật độ hầu khắp nơi. P3 xây dựng martingale dựa trên kỳ vọng có điều kiện của @sec:radn-conditional.

## Sách khác

[@folland1999, Chapter 3] trình bày độ đo có dấu, định lý Radon-Nikodym và phép vi phân trên $\mathbb{R}^n$. [@steinshakarchi2005, Chapter 6] đưa ra cùng các kết quả trong một không gian độ đo trừu tượng. [@tao2011, Section 1.6] chứng minh các định lý vi phân trên đường thẳng, mà Chương 10 sẽ trình bày. [@billingsley1995, Sections 32 and 34] chứng minh định lý và xây dựng kỳ vọng có điều kiện cho xác suất.

Trong Mathlib [@mathlib2026], một độ đo có dấu là `MeasureTheory.SignedMeasure`, phân tích Hahn là `MeasureTheory.SignedMeasure.exists_compl_positive_negative`, phân tích Jordan là `MeasureTheory.SignedMeasure.toJordanDecomposition` và $|\nu|$ là `MeasureTheory.SignedMeasure.totalVariation`. Các quan hệ $\perp$ và $\ll$ là `MeasureTheory.Measure.MutuallySingular` và `MeasureTheory.Measure.AbsolutelyContinuous`. Đạo hàm $\frac{d\nu}{d\mu}$ là `MeasureTheory.Measure.rnDeriv`, và `MeasureTheory.Measure.withDensity_rnDeriv_eq` là định lý Radon-Nikodym. Phân tích Lebesgue là lớp `MeasureTheory.Measure.HaveLebesgueDecomposition`, với `MeasureTheory.Measure.singularPart`, và $\mathbb{E}[f \mid \mathcal{G}]$ là `MeasureTheory.condExp`.
