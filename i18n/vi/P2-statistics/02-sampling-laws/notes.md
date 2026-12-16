---
title: Ghi chú
source: content/P2-statistics/02-sampling-laws/notes.md
source_hash: "c199a6e3"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phân phối khi bình phương của phương sai mẫu có trước tên gọi của nó. Năm 1876, nhà trắc địa Friedrich Robert Helmert tìm ra phân phối của tổng bình phương các độ lệch của các sai số chuẩn bằng phép đổi biến trực giao của @def:sdist-helmert-matrix [@helmert1876]. Karl Pearson gặp cùng phân phối này năm 1900 trong kiểm định sự phù hợp của ông, nơi ông viết thống kê là $\chi^2$, và phân phối mang tên theo ký hiệu đó của ông [@pearson1900].

William Sealy Gosset làm việc cho Guinness và công bố dưới bút danh “Student” [@hanley2008]. Bài báo năm 1908 của ông dẫn ra phân phối của trung bình chuẩn hóa Student mà không có chứng minh đầy đủ, và kiểm tra nó bằng một mô phỏng với 750 mẫu cỡ 4 rút từ các tấm thẻ [@student1908]. Năm 1912, Fisher gửi cho ông một chứng minh đầy đủ, với hình học của chương này, và công bố nó năm 1915 [@fisher1915]; @exr:sdist-fisher-geometry đi theo chứng minh đó. Chữ $t$ xuất hiện vào đầu thập niên 1920, và cuốn sách năm 1925 của Fisher đã phổ biến các bảng của nó [@miller2026s; @fisher1925]. Fisher làm việc với $z = \frac12 \ln F$ cho tỉ số của hai phương sai. Năm 1934, George Snedecor lập bảng cho chính tỉ số đó và đặt tên nó là $F$ để tôn vinh Fisher, người không thích chữ cái này [@snedecor1934; @miller2026f]. Mệnh đề đảo của @thm:sdist-normal-sample là của Eugene Lukacs năm 1942 [@lukacs1942].

Evgeny Slutsky chứng minh định lý của mình năm 1925, trong một bài báo dài về giới hạn của các dãy ngẫu nhiên [@slutsky1925]. Jay Ver Hoef đã truy nguồn gốc của phương pháp delta đến một ghi chú của Robert Dorfman năm 1938 [@verhoef2012].

## Đi tiếp từ đây

Phần còn lại của P2 dựa trên chương này. Chương 5 biến trung bình chuẩn hóa Student và $\frac{(n - 1)S^2}{\sigma^2}$ thành các khoảng tin cậy, và Chương 6 biến chúng thành các kiểm định. Chương 10 đến 12 áp dụng @thm:sdist-projection-chi-squared cho các phần dư của một mô hình tuyến tính, có tổng bình phương bằng $\sigma^2$ nhân với một biến $\chi^2(n - p)$. Thống kê $F$ của phân tích phương sai là tỉ số của hai biến khi bình phương độc lập. Định lý Cochran ở Chương 12 tách $\lVert \mathbf{Z} \rVert^2$ thành nhiều phần độc lập cùng một lúc.

P7 Thống kê toán học đưa phương pháp delta lên nhiều chiều và chứng minh phân phối tiệm cận của các phân vị. P18 Suy luận phi tham số thay các phân phối của chương này bằng các lập luận hoán vị và hạng.

## Đọc thêm

Joseph Blitzstein và Jessica Hwang (2019) trình bày phân phối chuẩn nhiều chiều và các phân phối khi bình phương, $t$ và $F$ với nhiều ví dụ [@blitzstein2019]. Aad van der Vaart (1998) đưa ra bổ đề Slutsky, phương pháp delta và phân phối tiệm cận của các phân vị ở dạng tổng quát nhất [@vandervaart1998]. Chương 8 của DLMF liệt kê các tính chất của các hàm gamma và beta không đầy đủ [@olver2026], và Numerical Recipes giải thích các chuỗi và các liên phân số của @sec:sdist-chi-squared và @sec:sdist-f [@press2007].

## Lean

Phân phối chuẩn trên $\mathbb{R}^p$ là `ProbabilityTheory.multivariateGaussian` trong Mathlib, được định nghĩa như trong @def:sdist-mvn: ảnh của phân phối Gauss chuẩn tắc `ProbabilityTheory.stdGaussian` qua $\mathbf{x} \mapsto \boldsymbol\mu + \Sigma^{1/2}\mathbf{x}$. `ProbabilityTheory.stdGaussian_eq_map_pi_orthonormalBasis` nói rằng phân phối Gauss chuẩn tắc có các tọa độ chuẩn tắc độc lập trong mọi cơ sở trực chuẩn, đó là @prop:sdist-orthogonal-invariance. Định lý Slutsky là `MeasureTheory.TendstoInDistribution.prodMk_of_tendstoInMeasure_const`, cho cặp $(X_n, Y_n)$, cùng với `MeasureTheory.TendstoInDistribution.continuous_comp_prodMk_of_tendstoInMeasure_const` cho một hàm liên tục của cặp. Mathlib có phân phối gamma `ProbabilityTheory.gammaMeasure`, nhưng không có phân phối khi bình phương, $t$ hay $F$, nên @def:sdist-t, @def:sdist-f, @thm:sdist-projection-chi-squared và @thm:sdist-normal-sample là mới.
