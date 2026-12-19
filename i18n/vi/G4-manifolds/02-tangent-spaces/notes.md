---
title: Ghi chú
source: content/G4-manifolds/02-tangent-spaces/notes.md
source_hash: "454ccfd6"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo năm 1936 của Whitney định nghĩa đa tạp khả vi bằng bản đồ, và cùng với nó là các ánh xạ trơn giữa các đa tạp và hạng của chúng [@whitney1936]. Ở đó vectơ tiếp xúc vẫn là vectơ của một $\mathbb{R}^N$ bao quanh, như trong G3. Cuốn sách năm 1946 của Chevalley về nhóm Lie thay chúng bằng đạo hàm tại một điểm: một vectơ tiếp xúc tại $p$ là một ánh xạ tuyến tính trên các hàm xác định gần $p$ tuân theo quy tắc Leibniz [@chevalley1946]. Định nghĩa này không cần không gian bao quanh và không cần chọn bản đồ, và đó là định nghĩa của @sec:tgt-derivations. Chevalley làm việc với các hàm giải tích; trường hợp trơn cần các hàm bướu của @lem:tgt-bump và bổ đề Hadamard, là những thứ làm cho đạo hàm tại một điểm có tính địa phương.

Câu hỏi của @ex:tgt-height và @prop:tgt-cube-root, liệu một tập có thể mang các cấu trúc trơn không vi phôi với nhau hay không, có một câu trả lời bất ngờ trong các số chiều cao hơn. Năm 1956, Milnor tìm ra các đa tạp trơn đồng phôi với $S^7$ nhưng không vi phôi với nó [@milnor1956] (@exr:tgt-milnor). Năm 1960, Kervaire dựng một đa tạp đóng $10$ chiều không có cấu trúc trơn nào cả [@kervaire1960] (@exr:tgt-kervaire). Vậy cấu trúc trơn của @def:smf-smooth-manifold là dữ liệu thêm trên một đa tạp tôpô, và nó không phải lúc nào cũng duy nhất hay tồn tại.

## Đi tiếp từ đây

Chương 3 phân loại các ánh xạ trơn theo hạng của vi phân: phép dìm, phép ngập và phép nhúng. Nó chứng minh định lý hạng hằng từ định lý hàm ngược của @sec:tgt-inverse, và tìm các đa tạp con dưới dạng tập mức. Chương 4 chứng minh định lý Sard: tập các giá trị tới hạn của một ánh xạ trơn có độ đo không. Chương 5 lấy một vectơ tiếp xúc tại mỗi điểm, tức là một lát cắt của phân thớ tiếp xúc, và lấy tích phân nó để được một dòng. Chương 6 định nghĩa phân thớ vectơ tổng quát, với $TM$ và $T^*M$ là các ví dụ đầu tiên. Các Chương 7 và 8 dựng tensor và dạng vi phân từ không gian đối tiếp xúc, và đối vectơ $df$ trở thành dạng vi phân đầu tiên. Chương 10 cho thấy $d\theta$ trên đường tròn không phải là $df$ với bất kỳ hàm trơn $f$ nào.

## Sách khác

[@lee2013, Chapter 2 and Chapter 3] là nguồn gần nhất với chương này, với vectơ tiếp xúc là đạo hàm tại một điểm và phân thớ tiếp xúc dựng bằng bổ đề bản đồ. [@lee2013, Chapter 11] trình bày đối vectơ và phân thớ đối tiếp xúc. [@tu2011, Chapter 3] làm cùng các ý tưởng đó với nhiều phép tính trong bản đồ hơn, và xuất phát từ mầm hàm thay vì các hàm toàn cục. Mục 17 của nó trình bày đối vectơ như các dạng vi phân bậc $1$.

Mathlib phát biểu tính trơn của một ánh xạ giữa các đa tạp bằng `ContMDiff I I' n f`, nghĩa là trơn trong các bản đồ cho bởi các mô hình có góc `I` và `I'`, và dạng theo từng điểm của nó là `ContMDiffAt` [@mathlib2026]. Một vi phôi là một `Diffeomorph I I' M M' n`. Không gian tiếp xúc `TangentSpace I x` được định nghĩa chính là không gian vectơ mô hình, và vi phân là `mfderiv I I' f x`, một ánh xạ tuyến tính liên tục giữa các không gian tiếp xúc. Quy tắc dây chuyền là `mfderiv_comp`, phân thớ tiếp xúc là `TangentBundle I M`, và vi phân toàn cục là `tangentMap I I' f`. Đạo hàm tại một điểm xuất hiện dưới dạng `PointDerivation`, nhưng chúng không phải là định nghĩa chính của không gian tiếp xúc. Một vi phôi địa phương là `IsLocalDiffeomorph`.
