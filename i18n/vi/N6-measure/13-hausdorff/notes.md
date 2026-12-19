---
title: Ghi chú
source: content/N6-measure/13-hausdorff/notes.md
source_hash: "f45fc1e9"
translator: agent
reviewed_by: ""
---

## Lịch sử

Constantin Carathéodory định nghĩa độ đo ngoài bằng tiên đề vào năm 1914, đưa ra phép thử của ông cho các tập đo được, và dựng độ đo tuyến tính của các tập trong không gian bằng các phủ có đường kính nhỏ [@caratheodory1914]. Độ đo tuyến tính này là $\mathcal{H}^1$.

Felix Hausdorff mở rộng cách dựng này vào năm 1918 cho các độ đo có bậc $s > 0$ bất kỳ, với các lũy thừa của đường kính [@hausdorff1918]. Ông chứng tỏ rằng tập Cantor có một độ đo bậc $\log 2/\log 3$ dương và hữu hạn, nên số chiều không nhất thiết là số nguyên.

P. A. P. Moran tìm ra năm 1946 số chiều của các tập dựng từ các mảnh đồng dạng không chồng lên nhau nhiều, là nghiệm của $\sum_i r_i^s = 1$ [@moran1946]. John Hutchinson chứng minh năm 1981 rằng tập hút của các ánh xạ co tồn tại và duy nhất, và chứng minh @thm:haus-self-similar dưới điều kiện tập mở [@hutchinson1981].

## Đi tiếp từ đây

Bất đẳng thức đẳng kính và một định lý phủ thuộc loại đã chứng minh ở Chương 10 cho hằng số chính xác $\kappa_n = 2^n/\alpha_n$ [@mattila1995, Chapter 4]. Lý thuyết độ đo hình học đo các đường cong và các mặt trong $\mathbb{R}^n$ bằng $\mathcal{H}^1$ và $\mathcal{H}^2$. Các tập Cantor trở lại trong N10 Hệ động lực, trong động lực ký hiệu, và các độ đo bất biến trên các tập như vậy trở lại trong một tập sách sau về lý thuyết ergodic.

## Sách khác

[@falconer2014, Chapters 2 to 4] trình bày số chiều Hausdorff và số chiều đếm hộp không có hằng số, như ở đây, và nguyên lý phân bố khối lượng. [@falconer2014, Chapter 9] chứng minh @thm:haus-self-similar. [@mattila1995, Chapter 4] dùng độ đo đã chuẩn hóa và chứng minh bất đẳng thức đẳng kính. [@folland1999, Chapter 11] và [@steinshakarchi2005, Chapter 7] là các sách chuẩn có trình bày độ đo Hausdorff và các tập tự đồng dạng.

Trong Mathlib, độ đo Hausdorff là `MeasureTheory.Measure.hausdorffMeasure`, viết là `μH[d]`, không có hằng số [@mathlib2026]. Nó được dựng bằng `MeasureTheory.OuterMeasure.mkMetric`, một độ đo ngoài mêtric theo nghĩa của `MeasureTheory.OuterMeasure.IsMetric`, và `MeasureTheory.OuterMeasure.IsMetric.borel_le_caratheodory` là @thm:haus-metric-borel. Định lý `MeasureTheory.hausdorffMeasure_pi_real` nói rằng $\mathcal{H}^n$ là độ đo Lebesgue trên kiểu `ι → ℝ`, có khoảng cách là $d_\infty$, nên ở đó hằng số bằng $1$. Trên $\mathbb{R}^n$ Euclid hằng số $2^n/\alpha_n$ vẫn còn. Định lý `MeasureTheory.hausdorffMeasure_real` là phần (1) của @prop:haus-lebesgue-line. Số chiều là `dimH`, và `hausdorffMeasure_of_lt_dimH` và `hausdorffMeasure_of_dimH_lt` cho @thm:haus-jump ở mỗi phía của nó. Với @prop:haus-countable-stability có `dimH_iUnion`, `Set.Countable.dimH_zero` và `LipschitzOnWith.dimH_image_le`, và `Real.dimH_of_nonempty_interior` cho số chiều của các tập mở. Mathlib không có các tập tự đồng dạng và không có số chiều đếm hộp.
