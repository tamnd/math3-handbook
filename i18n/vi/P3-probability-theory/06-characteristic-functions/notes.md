---
title: Ghi chú
source: content/P3-probability-theory/06-characteristic-functions/notes.md
source_hash: "18de820e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Pierre-Simon Laplace dùng trung bình của $e^{itX}$ trong lý thuyết giải tích về xác suất năm 1812 của ông, để xấp xỉ phân phối của tổng nhiều sai số bằng phân phối chuẩn [@laplace1812]. Aleksandr Lyapunov chứng minh định lý giới hạn trung tâm năm 1901 cho các số hạng độc lập có mômen cấp $2 + \delta$, bằng hàm đặc trưng [@lyapunov1901]. Chứng minh của ông là chứng minh đầy đủ đầu tiên cho các phân phối tổng quát.

Paul Lévy biến hàm đặc trưng thành một công cụ tổng quát trong cuốn sách năm 1925 của ông [@levy1925]. Cuốn sách chứa công thức nghịch đảo của @thm:chf-inversion và một dạng đầu tiên của định lý liên tục. Salomon Bochner mô tả các hàm đặc trưng như các hàm liên tục xác định dương năm 1932 [@bochner1932]. Harald Cramér và Herman Wold đưa các phân phối trên $\mathbb{R}^d$ về các phân phối trên đường thẳng năm 1936 [@cramerwold1936]. George Pólya đưa ra điều kiện đủ đơn giản của ông, @exr:chf-polya-general, năm 1949 [@polya1949].

## Đi tiếp từ đây

Chương 7 chứng minh định lý giới hạn trung tâm Lindeberg cho các số hạng độc lập có phân phối khác nhau, với cận của @cor:chf-second-order, và nghiên cứu các vectơ Gauss qua hàm đặc trưng $e^{i \langle t, m \rangle - \langle t, C t \rangle / 2}$ của chúng. Chương đó cũng chứng minh cận Berry-Esseen, cận này cần một bất đẳng thức làm trơn cho hàm đặc trưng. Biến đổi Fourier của N8 là hàm đặc trưng của một mật độ, sai khác dấu của $t$ và một thừa số $2\pi$, và @prop:chf-density là định lý nghịch đảo của nó. Tập N5 trình bày hàm mũ của một biến phức, mà chương này chỉ cần trên trục ảo.

## Sách khác

Rick Durrett (2019) trình bày công thức nghịch đảo, định lý liên tục và tiêu chuẩn Pólya, với nhiều bài tập [@durrett2019, Section 3.3]. Patrick Billingsley (1995) chứng minh cùng các kết quả với cùng cận đuôi [@billingsley1995, Section 26]. Tập thứ hai của William Feller chứng minh định lý Bochner và trình bày các phân phối ổn định và các phân phối khả phân vô hạn [@feller1971].

## Lean

Trong Mathlib, `MeasureTheory.charFun μ t` là $\int e^{i \langle x, t \rangle} \, d\mu(x)$ với một độ đo $\mu$ trên một không gian tích trong thực, và `charFun_apply_real` viết nó trên $\mathbb{R}$. Các sự kiện cơ bản là `charFun_zero`, `charFun_neg` và `norm_charFun_le_one`, mà @exr:chf-lean dùng đến. Tính duy nhất, @thm:chf-uniqueness, là `Measure.ext_of_charFun`. Tổng là `IndepFun.charFun_map_add_eq_mul` và `charFun_conv`, và phân phối chuẩn là `charFun_gaussianReal`.

Định lý liên tục Lévy là `MeasureTheory.ProbabilityMeasure.tendsto_iff_tendsto_charFun` trong tệp `LevyConvergence.lean`, và bước tính chặt của nó là `isTightMeasureSet_of_tendsto_charFun`. Định lý giới hạn trung tâm là `ProbabilityTheory.tendstoInDistribution_inv_sqrt_mul_sum_sub`, và phương pháp Cramér-Wold là `tendstoInDistribution_iff_tendstoInDistribution_inner` trong `CramerWold.lean`. Định lý Bochner và tiêu chuẩn Pólya chưa được tìm thấy trong Mathlib.
