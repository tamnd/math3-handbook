---
title: Vectơ trong không gian
source: content/S23-vectors-and-complex-numbers/05-space/index.md
source_hash: "ea99ebfd"
translator: agent
reviewed_by: ""
---

Một căn phòng dài 3 m, rộng 6 m và cao 2 m. Để trang trí cho một bữa tiệc, người ta căng một dây đèn từ một góc của sàn nhà đến góc đối diện của trần nhà, như trong @fig:space-opening. Dây đèn phải dài bao nhiêu? Nó tạo với sàn nhà một góc bằng bao nhiêu? Trên bản vẽ mặt sàn, dây đèn chạy dọc theo một đường chéo của một hình chữ nhật. Nhưng nó còn lên cao thêm 2 m, và bản vẽ mặt sàn không cho thấy điều đó.

::: figure fig:space-opening {fig=s23-space-opening width=0.6}
Một căn phòng dài 3 m, rộng 6 m và cao 2 m, với một sợi dây căng từ góc $P$ của sàn đến góc đối diện $Q$ của trần.
:::

Để mô tả căn phòng, ta cần ba số cho mỗi điểm: đi về phía trước bao xa, sang ngang bao xa và lên cao bao nhiêu. Vì vậy, vectơ trong không gian có ba thành phần. Mọi thứ khác vẫn như trong mặt phẳng: tổng, bội, độ dài và tích vô hướng đều tính được như cũ, chỉ thêm một số hạng. Sợi dây dài $\sqrt{3^2 + 6^2 + 2^2} = 7$ m, và @sec:three-axes giải thích vì sao.

Trong không gian có một số điều mới. Hai đường thẳng có thể không cắt nhau mà cũng không song song, và phương trình $n_1 x + n_2 y + n_3 z = c$ mô tả một mặt phẳng chứ không phải một đường thẳng. Chương này nói về điểm, độ dài, góc, đường thẳng và mặt phẳng trong không gian.

## Mục tiêu

Học xong chương này, bạn có thể:

1. cho tọa độ của các điểm trong không gian, và vẽ một điểm như một đỉnh của một hình hộp;
2. tính độ dài của một vectơ, khoảng cách giữa hai điểm và góc giữa hai vectơ trong không gian;
3. viết phương trình vectơ của một đường thẳng trong không gian, và xác định hai đường thẳng cắt nhau, song song hay chéo nhau;
4. viết phương trình của một mặt phẳng nhờ một vectơ pháp tuyến, và tìm giao điểm của một đường thẳng với một mặt phẳng;
5. tính khoảng cách từ một điểm đến một mặt phẳng.

## Kiến thức cần có

Bạn cần toàn bộ Chương 4: phương trình vectơ của đường thẳng, vectơ pháp tuyến và công thức tính khoảng cách. Từ Chương 2 và Chương 3, bạn cần thành phần, vectơ vị trí và tích vô hướng trong mặt phẳng. Từ hình học, bạn cần định lý Pythagoras và khái niệm đường thẳng vuông góc với mặt phẳng.

::: note {for=teachers}
Học sinh thấy khó hình dung các điểm trong không gian trên một trang giấy phẳng. Một hình hộp vẽ qua điểm đó, như trong @fig:space-box, giúp ích nhiều hơn một hình vẽ ba trục. Một góc lớp học cho sẵn ba trục; cả lớp có thể đo vị trí của các đồ vật trong phòng. Lỗi thường gặp nhất là mang các tính chất của mặt phẳng sang không gian mà không kiểm tra. Hai đường thẳng không cắt nhau thì không nhất thiết song song (@pit:space-not-parallel). Một phương trình bậc nhất là một mặt phẳng, không phải một đường thẳng (@pit:space-equation-is-plane). Các chứng minh lặp lại các chứng minh của Chương 3 và Chương 4 với thêm một số hạng, nên chúng là một bài ôn tập tốt. Tích có hướng, cho ngay một vectơ pháp tuyến, được để lại cho A1 Đại số tuyến tính; ở đây ta tìm vectơ pháp tuyến bằng cách giải hai phương trình.
:::
