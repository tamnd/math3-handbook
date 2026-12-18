---
title: Ghi chú
source: content/G4-manifolds/07-tensors-lie-derivative/notes.md
source_hash: "c1ac074e"
translator: agent
reviewed_by: ""
---

## Lịch sử

Gauss đo một mặt từ bên trong bằng dạng $E \, du^2 + 2F \, du \, dv + G \, dv^2$. Riemann mở rộng ý tưởng này lên số chiều bất kỳ trong bài giảng năm 1854 của ông tại Göttingen, được in sau khi ông mất [@riemann1868] (@exr:tlie-riemann). Một đa tạp $n$ chiều được gán một phần tử độ dài $ds$, là căn bậc hai của một dạng toàn phương dương theo các vi phân, và mêtric quyết định hình học. Riemann cũng đếm được $n(n - 1)/2$ đại lượng độ cong tại mỗi điểm.

Năm 1869, Christoffel và Lipschitz đặt câu hỏi khi nào hai dạng như vậy chỉ khác nhau một phép đổi tọa độ. Câu trả lời của họ dẫn tới phép tính tensor của Ricci và Levi-Civita, khoảng năm 1900, phép tính này đổi các thành phần theo những quy tắc như @eq:tlie-change-of-components. Einstein dùng phép tính này cho lý thuyết hấp dẫn của ông năm 1915. Các phân thớ và lát cắt của chương này đến muộn hơn, với công trình của Whitney và những người khác trong thập niên 1930, và chúng cho các trường tensor một ý nghĩa không phụ thuộc tọa độ.

Năm 1892, Killing nghiên cứu các chuyển động của một không gian có phần tử độ dài [@killing1892] (@exr:tlie-killing). Ông viết các điều kiện cho một chuyển động vô cùng bé thành một hệ phương trình đạo hàm riêng tuyến tính, tức là phương trình Killing @eq:tlie-killing-equation. Đạo hàm Lie của một trường tensor được Ślebodziński đưa ra năm 1931, và van Dantzig đặt tên cho nó.

## Đi tiếp từ đây

Chương 8 nghiên cứu các tensor hiệp biến thay phiên, tức là các dạng vi phân, cùng với đạo hàm ngoài mở rộng $f \mapsto df$. Đạo hàm Lie trở lại ở đó, trong công thức Cartan $\mathcal{L}_X = d \, i_X + i_X \, d$. Chương 9 lấy tích phân các dạng, và thể tích của một đa tạp Riemann là một tích phân như vậy. Chương 10 biến dạng góc của @prop:tlie-angle-form thành đối đồng điều de Rham thứ nhất của đường tròn. Chương 12 cho mỗi nhóm Lie một mêtric được các phép tịnh tiến trái của nó giữ nguyên, và tìm lại đại số Lie của $\mathrm{SO}(3)$ trong @thm:tlie-killing-sphere. G8 là cuốn sách về hình học Riemann. Nó dựng liên thông Levi-Civita và tensor độ cong từ mêtric, với các đường trắc địa là các đường cong có độ dài ngắn nhất.

## Sách khác

[@lee2013, Chapters 11 to 13] là nguồn gần nhất với chương này: trường đối vectơ và tích phân đường, tensor và đạo hàm Lie, và mêtric Riemann cùng với khoảng cách và gradient. [@docarmo2016, Sections 2-5 and 4-2] là nguồn của G3 cho dạng cơ bản thứ nhất và các phép đẳng cự giữa các mặt, những nội dung mà chương này mở rộng.

Mathlib định nghĩa một mêtric Riemann trên một phân thớ vectơ là cấu trúc `Bundle.RiemannianMetric`, với một tích trong đối xứng xác định dương `inner b` trên mỗi thớ [@mathlib2026]. Lớp `Bundle.RiemannianBundle` ghi nhận một mêtric như vậy, `Bundle.ContMDiffRiemannianMetric` đòi hỏi mêtric đó trơn, và `IsRiemannianManifold` phát biểu rằng khoảng cách của một đa tạp đến từ một mêtric trên phân thớ tiếp xúc của nó. Độ dài của một đường đi và khoảng cách của @def:tlie-riemannian-distance là `Manifold.pathELength` và `Manifold.riemannianEDist`, với giá trị trong $[0, \infty]$. Định lý `Manifold.metrizableSpace` nói rằng mỗi đa tạp Hausdorff $\sigma$-compact lấy mô hình trên một không gian hữu hạn chiều là khả mêtric, nhưng chứng minh của nó không dùng mêtric Riemann. Các tensor hiệp biến tại một điểm là `ContinuousMultilinearMap`, và các tensor thay phiên của Chương 8 là `AlternatingMap`. Mathlib chưa có định lý tồn tại mêtric Riemann, chưa có đạo hàm Lie của trường tensor và chưa có trường Killing.
