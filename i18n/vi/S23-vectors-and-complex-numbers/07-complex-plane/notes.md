---
title: Ghi chú
source: content/S23-vectors-and-complex-numbers/07-complex-plane/notes.md
source_hash: "b6e340fa"
translator: agent
reviewed_by: ""
---

## Lịch sử

Caspar Wessel, sinh năm 1745 ở Na Uy, là một nhà đo đạc làm việc cho công trình đo đạc Đan Mạch của Viện Hàn lâm Hoàng gia Đan Mạch. Đến năm 1796, ông đã hoàn thành công trình này và vẽ tấm bản đồ chính xác đầu tiên của đất nước ấy [@oconnor2000e]. Công việc đo đạc dẫn ông đến một bài báo về các hướng trong mặt phẳng. Bài báo được trình bày trước Viện Hàn lâm Hoàng gia Đan Mạch ngày 10 tháng 3 năm 1797 và được công bố năm 1799. Lần đầu tiên, số phức có một ý nghĩa hình học. Theo nhà sử học Michael Crowe, Wessel là người đầu tiên cộng các vectơ [@oconnor2000e].

Hầu như không ai chú ý đến bài báo này. Jean-Robert Argand tìm lại cùng hình ảnh ấy năm 1806, và Carl Friedrich Gauss năm 1831. Mãi đến năm 1895, Juel mới làm người ta chú ý đến bài báo của Wessel, và một bản dịch tiếng Pháp ra đời năm 1897 [@oconnor2000e]. Nhiều sách đến nay vẫn gọi mặt phẳng phức là [biểu đồ Argand]{.idx} hoặc mặt phẳng Gauss.

## Đi tiếp từ đây

Chương 8 đo hướng của điểm $z$ bằng một góc, gọi là acgumen, và viết $z = |z|(\cos\theta + i\sin\theta)$. Khi đó quy tắc $|zw| = |z|\,|w|$ của chương này có một quy tắc đi kèm cho các góc, và mỗi phép nhân trở thành một phép quay kèm một phép co giãn, như với $i$ ở Mục 4. Chương 10 đặt các nghiệm của $z^n = 1$ lên đường tròn $|z| = 1$ làm các đỉnh của một đa giác đều, và Chương 11 dùng các đường tròn trong mặt phẳng để chứng minh rằng mỗi đa thức có một nghiệm phức.

Ở bậc đại học, cùng hình ảnh này là điểm khởi đầu của giải tích phức, nơi các hàm của $z$ được xem là các ánh xạ của mặt phẳng. Bất đẳng thức tam giác và khoảng cách $|z - w|$ làm cho $\mathbb{C}$ trở thành một không gian mêtric. Trong thư viện Lean của sách này, môđun của $z$ được viết là $\lVert z \rVert$, tức là chuẩn.

## Sách khác

Needham [@needham2023, Chương 1] xây dựng hình học của số phức với nhiều hình vẽ, và đi xa hơn nhiều. Nahin [@nahin2010, Chương 3] kể lại cách Wessel, Argand và Gauss tìm ra hình ảnh này. Andreescu và Andrica [@andreescu2005, Chương 3] có nhiều bài toán về số phức trong hình học, ở mức thi học sinh giỏi.
