---
title: "Ghi chú"
source: content/A10-homological-algebra/10-grothendieck-spectral-sequence/notes.md
source_hash: "8e715b2b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Các phần của chương này có trước định lý chính của nó. Schur nghiên cứu nhóm $H_2(G, \mathbb{Z})$ của một nhóm hữu hạn năm 1904, dưới dạng các hệ nhân tử cho các biểu diễn xạ ảnh [@schur1904]. Năm 1942, Hopf xem xét nhóm đồng điều thứ hai của một không gian. Ông hỏi nhóm cơ bản xác định phần nào của nó, và ông tìm ra @eq:grss-hopf [@hopf1942a]. Khi đó đồng điều của một nhóm chưa có định nghĩa. Việc tìm một định nghĩa cho cả các nhóm bậc cao hơn dẫn đến đối đồng điều của nhóm [@weibel1999].

Năm 1946, Leray công bố các bó và dãy phổ của ông cho một ánh xạ liên tục trong một loạt bài ngắn, trong đó [@leray1946] là bài đầu tiên. Hai năm sau, Lyndon công bố nghiên cứu của mình về đối đồng điều của một mở rộng nhóm [@lyndon1948]. Hochschild và Serre cho định lý về một nhóm con chuẩn tắc dạng của một dãy phổ [@hochschildserre1953]. Cartan và Eilenberg giải cả một phức trong cuốn sách của họ, và họ gọi kết quả là siêu đồng điều [@cartaneilenberg1956]. Năm 1957, Grothendieck chứng minh rằng mọi dãy phổ này đến từ một định lý về hợp thành của hai hàm tử [@grothendieck1957]. Trong cùng bài báo đó, ông chỉ ra rằng các bó có đủ vật nội xạ, nên định lý áp dụng được cho các không gian.

Evens dùng dãy phổ của một nhóm con của tâm để chứng minh rằng vành đối đồng điều của một nhóm hữu hạn là hữu hạn sinh [@evens1961]. @exr:grss-evens đi theo con đường của ông.

## Đi tiếp từ đây

Trong Chương 13, định lý có một dạng ngắn. Hàm tử dẫn xuất $\mathbf{R}F$ của một phức lại là một phức, và định lý nói rằng $\mathbf{R}(GF)$ là hợp thành của $\mathbf{R}G$ và $\mathbf{R}F$. Dãy phổ là phần còn lại của phát biểu này khi ta lấy đối đồng điều.

Cuốn sách đang được lên kế hoạch T6 (Lý thuyết trường các lớp) dùng dãy nâng và hạn chế cho các tháp trường số. Cuốn sách đang được lên kế hoạch G14 (Đối đồng điều của lược đồ) dùng @cor:grss-leray-cover cho các phủ bởi các tập mở afin, trong đó điều kiện được thỏa mãn. Cuốn sách đang được lên kế hoạch G10 (Lý thuyết đồng luân) trình bày dãy phổ của một thớ hóa. Với một thớ hóa, nó đóng vai trò mà @eq:grss-lhs đóng với một nhóm.

Mathlib [@mathlib2026] có dãy nâng và hạn chế ở bậc $1$ là `groupCohomology.H1InfRes`, cùng với chứng minh rằng nó khớp. Mathlib có phức Čech của một họ các vật trong một phạm trù là `cechComplexFunctor`. Một ghi chú trong tệp của Mathlib về đối đồng điều của nhóm nêu dãy phổ của một nhóm con chuẩn tắc như một việc cần làm. Chúng tôi không tìm thấy định lý của Grothendieck ở đó.

## Sách khác

[@weibel1994] trình bày các hàm tử siêu dẫn xuất, định lý của Grothendieck và dãy phổ của một nhóm con chuẩn tắc trong ba mục, với nhiều bài tập. [@brown1982] có một chương về các dãy phổ cho các nhóm tác động lên các không gian, trong đó có dãy phổ của một nhóm con chuẩn tắc. [@godement1958] là nguồn kinh điển cho phép so sánh đối đồng điều Čech với đối đồng điều của bó.
