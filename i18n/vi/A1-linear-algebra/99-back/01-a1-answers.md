---
title: Đáp án bài kiểm tra
source: content/A1-linear-algebra/99-back/01-a1-answers.md
source_hash: "c1544e2c"
translator: agent
reviewed_by: ""
---

## Bạn đã sẵn sàng chưa?

Đây là đáp án của @sec:a1-are-you-ready ở đầu sách. Sau mỗi đáp án, phần trong ngoặc nêu tên mục dạy kỹ năng đó. Nếu bạn làm sai một câu, hãy đọc mục đó, rồi làm lại câu hỏi.

1. Phương trình thứ hai cho $x = 1 + y$. Thay vào phương trình thứ nhất: $2 + 2y + 3y = 7$, nên $y = 1$ và $x = 2$. Trong hệ thứ hai, hai lần phương trình thứ nhất là $2x + 4y = 6$, và vế này không thể bằng $5$, nên hệ vô nghiệm. Hai đường thẳng song song. Với $6$ thay cho $5$, phương trình thứ hai gấp đôi phương trình thứ nhất, nên hai phương trình mô tả cùng một đường thẳng, và mọi điểm $(3 - 2t, t)$ trên nó là một nghiệm. Chương 2 chứng minh rằng ba trường hợp này là tất cả các trường hợp, với một hệ có cỡ bất kỳ. (S14, Mục 6.3, 8.1 và 8.3.)
2. $3\mathbf{u} - 2\mathbf{v} = (6, 3) - (2, 6) = (4, -3)$, có độ dài $\sqrt{16 + 9} = 5$. Phương trình $a(2, 1) + b(1, 3) = (8, 9)$ là hệ $2a + b = 8$, $a + 3b = 9$, có nghiệm $a = 3$, $b = 2$. Mục 1.3 bắt đầu từ câu hỏi này. (S23, Mục 1.4, 2.1 và 2.3.)
3. Tích vô hướng là $1 \cdot 3 + 2 \cdot 1 = 5$, và các độ dài là $\sqrt5$ và $\sqrt{10}$. Vậy $\cos\theta = 5/\sqrt{50} = 1/\sqrt2$, và góc bằng $45°$. (S23, Mục 3.3.)
4. Hình chiếu là $\dfrac{(4, 2) \cdot (1, 1)}{(1, 1) \cdot (1, 1)}\,(1, 1) = \tfrac62 (1, 1) = (3, 3)$. Hiệu $(4, 2) - (3, 3) = (1, -1)$ vuông góc với $(1, 1)$, và khoảng cách là độ dài $\sqrt2$ của nó. Chương 10 và 11 chiếu lên mặt phẳng và lên không gian con có số chiều bất kỳ theo cùng cách đó. (S23, Mục 3.4 và 4.4.)
5. Một vectơ chỉ phương của đường thẳng là $(4, 1) - (1, 2) = (3, -1)$, nên một phương trình vectơ là $(x, y) = (1, 2) + t(3, -1)$. Vectơ $(1, 3)$ vuông góc với $(3, -1)$, nên nó là một vectơ pháp tuyến. Đường thẳng là $x + 3y = c$, và điểm $(1, 2)$ cho $c = 7$. Kiểm tra với điểm $(4, 1)$: $4 + 3 = 7$. (S23, Mục 4.1 và 4.2.)
6. Mặt phẳng $\frac{x}{2} + \frac{y}{3} + \frac{z}{6} = 1$ đi qua ba điểm đó. Nhân với $6$: $3x + 2y + z = 6$. Một vectơ pháp tuyến là $(3, 2, 1)$. Điểm $(1, 1, 1)$ cho $3 + 2 + 1 = 6$, nên nó nằm trên mặt phẳng. (S23, Mục 5.4.)
7. Theo định lý côsin, $c^2 = 3^2 + 5^2 - 2 \cdot 3 \cdot 5 \cos 60° = 34 - 15 = 19$, nên $c = \sqrt{19} \approx 4.36$. Mục 1.4 dùng định lý này để tìm góc giữa hai vectơ. (S19, Mục 2.1 và 4.3.)
8. Phép quay một góc $\theta$ biến $(x, y)$ thành $(x\cos\theta - y\sin\theta,\ x\sin\theta + y\cos\theta)$. Với $\cos 60° = \tfrac12$ và $\sin 60° = \tfrac{\sqrt3}{2}$, điểm $(2, 0)$ đi tới $(1, \sqrt3)$, và $(0, 2)$ đi tới $(-\sqrt3, 1)$. Chương 3 viết phép quay này thành một ma trận. (S23, Mục 8.4; S19, Mục 2.2 và 5.2.)
9. Chia cho $36$: $\dfrac{x^2}{9} + \dfrac{y^2}{4} = 1$. Hai bán trục có độ dài $3$, dọc theo trục $x$, và $2$, dọc theo trục $y$, và đường elip cắt các trục tại $(\pm 3, 0)$ và $(0, \pm 2)$. Chương 12 tìm các trục của một đường elip nằm nghiêng như $5x^2 + 4xy + 2y^2 = 6$, và Chương 13 bắt đầu từ đường elip mà một ma trận biến đường tròn đơn vị thành. (S24, Mục 4.2.)
10. $\lambda^2 - 7\lambda + 10 = (\lambda - 2)(\lambda - 5)$, nên các nghiệm là $2$ và $5$, có tổng $7$ và tích $10$. Với phương trình thứ hai, công thức nghiệm cho $\lambda = \dfrac{2 \pm \sqrt{4 - 20}}{2} = 1 \pm 2i$, có tổng $2$ và tích $1 + 4 = 5$. Phương trình thứ nhất là phương trình đặc trưng của ma trận ở đầu Chương 8, và các nghiệm của nó là các trị riêng của ma trận đó. (S15, Mục 8.1 và 8.2; S23, Mục 6.5 và 11.4.)
11. $(2 + i)(3 - i) = 6 - 2i + 3i - i^2 = 7 + i$. $\lvert 3 + 4i \rvert = \sqrt{9 + 16} = 5$. $(1 + i)^2 = 2i$, nên $(1 + i)^8 = (2i)^4 = 16$. Ở dạng lượng giác, $1 + i$ có môđun $\sqrt2$ và góc $45°$, nên $(1 + i)^8$ có môđun $16$ và góc $360°$. (S23, Mục 6.3, 7.2 và 9.1.)
12. $1 - 6 + 11 - 6 = 0$, nên $\lambda = 1$ là một nghiệm, và $\lambda - 1$ là một nhân tử theo định lý về nghiệm và nhân tử. Phép chia cho ta $\lambda^3 - 6\lambda^2 + 11\lambda - 6 = (\lambda - 1)(\lambda^2 - 5\lambda + 6) = (\lambda - 1)(\lambda - 2)(\lambda - 3)$. Hai nghiệm còn lại là $2$ và $3$. (S17, Mục 8.2 và 9.1.)
13. $f(g(x)) = 2x^2 + 1$ và $g(f(x)) = (2x + 1)^2 = 4x^2 + 4x + 1$, nên thứ tự là quan trọng. Để tìm hàm ngược của $f$, giải $y = 2x + 1$ theo $x$: $f^{-1}(y) = (y - 1)/2$. Hàm $g$ không là đơn ánh, vì $g(-1) = g(1) = 1$, nên không có hàm nào hoàn tác được nó. Chương 3 gặp lại các sự kiện này với ma trận: tích $AB$ là “trước hết $B$, rồi $A$”, và nó phụ thuộc vào thứ tự. (S17, Mục 5.1, 5.2, 6.1 và 6.2.)
14. Tổng là $40$, nên giá trị trung bình là $\bar{x} = 40/8 = 5$. Các độ lệch so với giá trị trung bình là $-3, -1, -1, -1, 0, 0, 2, 4$, và tổng bình phương của chúng là $32$. Phương sai là $32/8 = 4$ và độ lệch chuẩn là $2$. Giá trị trung bình là $\bar{x} = \frac1n \sum_{i=1}^{n} x_i$. Độ lệch chuẩn mẫu là $\sqrt{32/7} \approx 2.14$. Chương 14 chia cho $N - 1$ theo cùng cách đó. (S22, Mục 3.2 và 3.5; S20, Mục 6.1.)
15. Với $n = 1$, cả hai vế bằng $1$. Giả sử công thức đúng với một $n \ge 1$ nào đó. Khi đó $1 + 3 + \dots + (2n - 1) + (2n + 1) = n^2 + 2n + 1 = (n + 1)^2$, chính là công thức với $n + 1$. Theo quy nạp, công thức đúng với mọi $n \ge 1$. (S20, Mục 8.2 và 8.3.)
