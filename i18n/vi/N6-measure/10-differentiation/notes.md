---
title: "Ghi chú"
source: content/N6-measure/10-differentiation/notes.md
source_hash: "941c1a38"
translator: agent
reviewed_by: ""
---

## Lịch sử

Henri Lebesgue nghiên cứu cách khôi phục một hàm từ đạo hàm của nó trong các bài giảng năm 1904 [@lebesgue1904]. Ở đó ông chứng minh rằng một hàm tăng liên tục có đạo hàm hầu khắp nơi, và chỉ ra rằng hàm đó không nhất thiết là tích phân của đạo hàm của nó. Năm 1910 ông mở rộng tích phân và đạo hàm của nó sang nhiều biến, và chứng minh rằng các trung bình của một hàm khả tích dần tới hàm đó hầu khắp nơi [@lebesgue1910]. Ông dùng các trung bình trên những họ tập co lại một cách chính quy về một điểm, các tập của @sec:ldiff-nicely, và các điểm của @def:ldiff-lebesgue-point ngày nay mang tên ông.

Giuseppe Vitali chứng minh định lý phủ của ông cho các khoảng năm 1908, và dùng nó để lấy đạo hàm của tích phân [@vitali1908]. @exr:ldiff-vitali1908 là định lý của ông trên đường thẳng. Hàm cực đại xuất hiện muộn hơn. G. H. Hardy và J. E. Littlewood đưa ra nó trên đường thẳng năm 1930, với các trung bình trên những khoảng kết thúc tại một điểm [@hardylittlewood1930]. Họ phát biểu bài toán bằng điểm trung bình đánh bóng của một vận động viên cricket, và chứng minh các cận bằng cách sắp xếp lại hàm theo thứ tự giảm dần.

Norbert Wiener chứng minh bất đẳng thức kiểu yếu cho các trung bình trên hình cầu trong nhiều chiều năm 1939, bằng một lập luận phủ thuộc loại trong @thm:ldiff-vitali-lemma [@wiener1939]. Ông dùng nó cho định lý ergodic. Elias Stein biến hàm cực đại thành một công cụ trung tâm của giải tích điều hòa [@stein1970, Chapter I].

## Đi tiếp từ đây

Chương 11 chứng minh công thức đổi biến cho một ánh xạ $\varphi$ lớp $C^1$ bằng cách lấy đạo hàm độ đo $E \mapsto m(\varphi(E))$ với các định lý của chương này. Chương 12 dựng các độ đo Radon, mà @prop:ldiff-measure-derivative cần trên $\mathbb{R}^n$. Chương 13 đo các tập có số chiều bất kỳ, và nó dùng một định lý phủ cùng loại. N5 Giải tích phức giải bài toán Dirichlet trong hình tròn bằng nhân Poisson. Một biến thể của @prop:ldiff-approximate-identity, cho các nhân có một hàm trội khả tích giảm theo bán kính, bao gồm nhân Poisson và cho các giá trị biên hầu khắp nơi của các hàm điều hòa bị chặn. Một tập sách sau về giải tích Fourier chặn các tích phân kỳ dị bằng hàm cực đại.

## Sách khác

Folland [@folland1999, Chapter 3] trình bày hàm cực đại, định lý vi phân trên $\mathbb{R}^n$ và các hàm có biến phân bị chặn, theo cùng thứ tự. Stein và Shakarchi [@steinshakarchi2005, Chapter 3] chứng minh định lý cực đại bằng bổ đề Vitali, rồi đến các định lý trên đường thẳng. Tao [@tao2011, Section 1.6] làm việc trên đường thẳng trước, với bổ đề mặt trời mọc của @exr:ldiff-hardylittlewood1930, rồi mới đến $\mathbb{R}^n$.

Trong Mathlib [@mathlib2026], một hàm khả tích địa phương là `MeasureTheory.LocallyIntegrable`. Bổ đề phủ là `Vitali.exists_disjoint_subfamily_covering_enlargement`. Mathlib chứng minh định lý vi phân cho một họ Vitali `v` dưới tên `VitaliFamily.ae_tendsto_average`, và cho các hình cầu dưới tên `IsUnifLocDoublingMeasure.ae_tendsto_average`. Định lý mật độ là `Besicovitch.ae_tendsto_measure_inter_div`, và đạo hàm của một độ đo là `VitaliFamily.ae_tendsto_rnDeriv`. Trên đường thẳng, `Monotone.ae_differentiableAt` là phần 1 của @thm:ldiff-monotone. `AbsolutelyContinuousOnInterval` là @def:ldiff-absolutely-continuous, và `intervalIntegral.integral_eq_sub_of_hasDerivAt` cho @cor:ldiff-bounded-derivative khi đã biết đạo hàm khả tích. Mathlib chưa có hàm cực đại Hardy-Littlewood trên $\mathbb{R}^n$.
