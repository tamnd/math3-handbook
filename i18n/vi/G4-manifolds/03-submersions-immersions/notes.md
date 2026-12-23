---
title: Ghi chú
source: content/G4-manifolds/03-submersions-immersions/notes.md
source_hash: "546446da"
translator: agent
reviewed_by: ""
---

## Lịch sử

Bài báo năm 1936 của Whitney xây dựng các khái niệm của chương này cho các đa tạp định nghĩa bằng bản đồ [@whitney1936]. Nó định nghĩa hạng của một ánh xạ trơn, dùng phép dìm và phép nhúng, và chứng minh rằng mỗi đa tạp trơn $n$ chiều nhúng được vào $\mathbb{R}^{2n+1}$ và dìm được vào $\mathbb{R}^{2n}$. Các chứng minh là những dạng chuẩn địa phương, như trong @thm:sie-rank-theorem, ghép lại với nhau bằng một phân hoạch đơn vị. Năm 1944, Whitney hạ số chiều xuống $\mathbb{R}^{2n}$ cho phép nhúng [@whitney1944] và $\mathbb{R}^{2n-1}$ cho phép dìm khi $n \ge 2$ [@whitney1944b]. Bài báo thứ hai nghiên cứu cái ô của @exr:sie-whitney, điểm kỳ dị duy nhất mà một ánh xạ từ một mặt vào $\mathbb{R}^3$ không thể mất đi qua các thay đổi nhỏ.

Bản thân định lý hạng thì cổ hơn. Vào thế kỷ mười chín, nó là một định lý về sự phụ thuộc hàm: nếu ma trận Jacobi của $n$ hàm có hạng $r$ gần một điểm, thì $n - r$ hàm trong số đó là hàm của $r$ hàm còn lại. Bước 3 của chứng minh @thm:sie-rank-theorem chính là phát biểu này.

Hopf tìm ra ánh xạ $S^3 \to S^2$ năm 1931, để chứng tỏ rằng một ánh xạ giữa hai mặt cầu có số chiều khác nhau có thể là cốt yếu [@hopf1931]. Bất biến của ông cho một ánh xạ như vậy là số móc nối của hai thớ, và @exr:sie-hopf tính nó cho ánh xạ Hopf. Ánh xạ Hopf làm $S^3$ thành một phân thớ các đường tròn trên $S^2$ không phải là một tích: $S^3$ không vi phôi với $S^2 \times S^1$.

## Đi tiếp từ đây

Chương 4 chứng minh định lý Sard: các giá trị tới hạn của một ánh xạ trơn có độ đo không, nên hầu hết mọi giá trị là chính quy, và @thm:sie-regular-level-set áp dụng được cho hầu hết mọi tập mức. Sau đó nó chứng minh định lý nhúng Whitney ở dạng dễ: mỗi đa tạp vi phôi với một đa tạp con nhúng của một $\mathbb{R}^N$ nào đó. Chương 6 dựng các phân thớ vectơ, mà phép chiếu của chúng là các phép ngập có dạng địa phương của @cor:sie-local-forms. Chương 12 chứng minh rằng các nhóm ma trận của @sec:sie-level-sets là nhóm Lie, và dùng không gian tiếp xúc tại $I$, mà với $O(n)$ là không gian các ma trận phản đối xứng, làm đại số Lie.

## Sách khác

[@lee2013, Chapter 4 and Chapter 5] là nguồn gần nhất với chương này. Sách chứng minh định lý hạng theo cùng cách, trình bày đa tạp con nhúng và đa tạp con dìm bằng bản đồ lát cắt, và có cùng các ví dụ hình số tám và đường thẳng trù mật. [@tu2011, Chapter 9 and Chapter 11] chứng minh định lý tập mức chính quy trước và định lý hạng sau, với nhiều nhóm ma trận làm ví dụ. [@guillemin1974, Chapter 1] làm việc với các đa tạp trong $\mathbb{R}^N$ ngay từ đầu, nên mọi đa tạp con của nó đều là nhúng, và chỉ trong vài trang đã đến các định lý phép dìm địa phương và phép ngập địa phương. Chương tiếp theo của sách, về tính hoành, là một bước tiếp theo tốt sau chương này.

Mathlib có `Manifold.IsImmersionAt` và `Manifold.IsImmersion`, `Manifold.IsSubmersionAt` và `Manifold.IsSubmersion`, cùng với `Manifold.IsSmoothEmbedding` [@mathlib2026]. Phép dìm của Mathlib được định nghĩa bằng dạng chuẩn địa phương của @cor:sie-local-forms, qua các bản đồ mà trong đó ánh xạ là phép bao hàm của một phần bù, chứ không bằng một vi phân đơn ánh. Trong số chiều hữu hạn, hai định nghĩa trùng nhau, theo @thm:sie-rank-theorem. Các nhóm trực giao là `Matrix.orthogonalGroup` và `Matrix.specialOrthogonalGroup`, và cấu trúc trơn của mặt cầu đi kèm bổ đề `contMDiff_coe_sphere` của @exr:sie-lean. Tại thời điểm viết, Mathlib chưa có ánh xạ Hopf.
