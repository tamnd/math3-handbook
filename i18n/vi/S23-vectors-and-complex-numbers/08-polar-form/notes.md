---
title: Ghi chú
source: content/S23-vectors-and-complex-numbers/08-polar-form/notes.md
source_hash: "d12db7db"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hình ảnh hình học đầu tiên của số phức đến từ Caspar Wessel, một nhà đo đạc người Na Uy. Ông trình bày bài báo của mình trước Viện Hàn lâm Hoàng gia Đan Mạch năm 1797, và bài báo được in năm 1799 [@oconnor2000w]. Wessel làm việc với các đoạn thẳng có hướng trong mặt phẳng. Ông cộng chúng bằng cách nối đuôi, như ở Chương 1, và nhân chúng bằng cách nhân các độ dài và cộng các góc [@nahin2010]. Đó chính là @thm:polar-product.

Wessel viết bằng tiếng Đan Mạch, và bài báo của ông có ít người đọc. Jean-Robert Argand tìm ra cùng hình ảnh ấy năm 1806, và Carl Friedrich Gauss công bố nó năm 1831 [@oconnor2000w]. Công trình của Wessel chỉ được biết đến năm 1895, gần một thế kỷ sau, và một bản dịch tiếng Pháp ra đời năm 1897 [@oconnor2000w]. Vì lý do này, nhiều sách gọi mặt phẳng phức là sơ đồ Argand.

## Đi tiếp từ đây

Chương 9 nhân một số với chính nó nhiều lần. Nhờ @thm:polar-product, các lũy thừa có dạng lượng giác đơn giản, và từ đó ta có công thức De Moivre và dạng mũ $e^{i\theta}$. Chương 10 giải phương trình $z^n = 1$ và tìm các đỉnh của đa giác đều dưới dạng các lũy thừa của một số. Chương 11 theo dõi acgumen của một đa thức dọc theo một đường tròn để chứng minh rằng mỗi đa thức đều có nghiệm.

Trong A1 Đại số tuyến tính, phép quay mặt phẳng quanh $0$ là một ánh xạ tuyến tính, với ma trận
$$ \begin{bmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{bmatrix}. $$
Phép nhân với $\cos\alpha + i\sin\alpha$ là cùng ánh xạ đó, được viết bằng một số phức.

Trong thư viện Lean của sách này, acgumen chính là `Complex.arg` của Mathlib. Mathlib chứng minh rằng nó thuộc $(-\pi, \pi]$, và viết môđun là $\lVert z \rVert$. Mathlib phát biểu quy tắc về acgumen của một tích với các góc được lấy theo môđulô $2\pi$, như trong @rem:polar-arg-product.

## Sách khác

Needham [@needham2023, Chương 1] giải thích phép nhân như một phép quay và một phép co giãn với nhiều hình vẽ, và dùng nó suốt trong giải tích phức. Andreescu và Andrica [@andreescu2005] có một chương về dạng lượng giác, với nhiều bài toán về phép quay và đa giác đều. Nahin [@nahin2010] kể chi tiết câu chuyện về Wessel và Argand. Stillwell [@stillwell2010] đặt hình ảnh hình học này vào lịch sử của đại số. Coxeter và Greitzer [@coxeter1967] chứng minh định lý Napoleon của @exr:polar-napoleon bằng hình học phẳng.
