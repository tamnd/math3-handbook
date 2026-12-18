---
title: Ghi chú
source: content/G4-manifolds/06-vector-bundles/notes.md
source_hash: "2e564a8a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Phân thớ vectơ ra đời từ việc nghiên cứu trường vectơ và khung trên đa tạp. Năm 1935, trong luận án của mình, Stiefel hỏi khi nào một đa tạp mang $k$ trường vectơ độc lập tuyến tính tại mỗi điểm, và cũng trong năm đó Whitney bắt đầu nghiên cứu các phân thớ cầu. Phân thớ tiếp xúc, phân thớ pháp của một đa tạp con và phân thớ của một phép phủ là những ví dụ đầu tiên. Năm 1936, Whitney đưa ra định nghĩa đa tạp khả vi mà tập sách này dùng, và chứng minh rằng mỗi đa tạp như vậy nhúng được vào một không gian Euclid [@whitney1936]. Ánh xạ Hopf năm 1931 [@hopf1931], phân thớ đường tròn $S^3 \to S^2$ đứng sau khung của @prop:vbd-ts3-trivial, là một phân thớ sớm khác không phải là một tích.

Cuốn sách năm 1951 của Steenrod [@steenrod1951] trình bày lý thuyết tổng quát. Sách có các phân thớ tọa độ, các phép biến đổi tọa độ với điều kiện đối chu trình @eq:vbd-cocycle, và cách dựng một phân thớ từ các phép biến đổi của nó. Sách cũng phân loại các phân thớ trên mặt cầu bằng các ánh xạ đặc trưng, tức là các hàm dán của @sec:vbd-clutching (@exr:vbd-steenrod). Năm 1957, Milnor dạy một khóa học về các lớp đặc trưng ở Princeton. Cùng với Stasheff, ông biến bài giảng thành cuốn sách năm 1974 [@milnorstasheff1974], mà các mục đầu tiên bàn về phân thớ đường thẳng chính tắc trên $\mathbb{R}P^n$ và tổng Whitney (@exr:vbd-milnorstasheff). Năm 1958, Bott và Milnor, và Kervaire, chứng minh rằng $S^1$, $S^3$ và $S^7$ là các mặt cầu khả song duy nhất có số chiều dương.

## Đi tiếp từ đây

Chương 7 dựng các phân thớ tensor của $M$ từ $TM$ và $T^*M$ bằng các phép dựng của @sec:vbd-constructions, và một mêtric Riemann là một mêtric phân thớ @eq:vbd-bundle-metric trên $TM$. Chương 8 định nghĩa dạng vi phân là lát cắt của các lũy thừa ngoài của $T^*M$. Chương 9 hỏi khi nào mọi hàm chuyển của $TM$ có thể có định thức dương, đó là tính định hướng được, và tích các dấu của @thm:vbd-line-bundles-circle là trường hợp đầu tiên của nó. Chương 10 dùng bậc để chứng minh rằng mỗi trường trên một mặt cầu chiều chẵn có một không điểm. Chương 11 nghiên cứu các phân bố, tức là các phân thớ con của $TM$. Chương 12 chỉ ra rằng mỗi nhóm Lie là khả song. G8 đặt các liên thông lên phân thớ vectơ, một cách lấy đạo hàm các lát cắt của chúng. G11 nghiên cứu các lớp đặc trưng, đo xem một phân thớ cách phân thớ tầm thường bao xa, qua các ánh xạ vào đa tạp Grassmann của @sec:vbd-tautological.

## Sách khác

[@lee2013, Chapter 10] trình bày phân thớ vectơ, khung địa phương và khung toàn cục, đồng cấu phân thớ, phân thớ con và cách dựng phân thớ từ một đối chu trình theo cùng thứ tự với chương này, và [@lee2013, Chapter 6] chứng minh định lý lân cận ống. [@tu2011, Chapter 12] giới thiệu phân thớ vectơ qua phân thớ tiếp xúc cùng các lát cắt và khung của nó, với ít kiến thức cần có hơn. [@milnorstasheff1974, Sections 2 and 3] là bản trình bày ngắn kinh điển về các ví dụ và các phép dựng, kể cả các phân thớ chính tắc. [@steenrod1951, Parts I and II] là bản trình bày kinh điển về phân thớ tọa độ và phân thớ trên mặt cầu.

Mathlib định nghĩa phân thớ vectơ tôpô bằng `VectorBundle 𝕜 F E` và tầm thường hóa địa phương bằng `Bundle.Trivialization` [@mathlib2026]. Cấu trúc `VectorBundleCore` dựng một phân thớ từ một đối chu trình: các trường `coordChange`, `coordChange_self` và `coordChange_comp` của nó là các hàm chuyển và @eq:vbd-cocycle. Phân thớ tiếp xúc được dựng theo cách này, bằng `tangentBundleCore`. Phân thớ trơn là `ContMDiffVectorBundle`, và lát cắt trơn là `ContMDiffSection`. Khung địa phương là `IsLocalFrameOn`. Phân thớ tích là `Bundle.Trivial B F`, với instance `Bundle.Trivial.vectorBundle` (@exr:vbd-lean). Tổng Whitney là tích theo từng thớ `E₁ ×ᵇ E₂` với instance `VectorBundle.prod`, và phân thớ kéo lùi là `Bundle.Pullback` với `VectorBundle.pullback`. Phân thớ các ánh xạ tuyến tính liên tục là `fun x ↦ E₁ x →L[ℝ] E₂ x`, với instance `Bundle.ContinuousLinearMap.vectorBundle`. Mêtric phân thớ là `RiemannianBundle`. Mathlib chưa có phân thớ pháp, phân thớ chính tắc và phép dựng bằng hàm dán.
