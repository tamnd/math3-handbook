---
title: "Bài tập"
source: content/S18-exponentials-and-logarithms/01-doubling/exercises.md
source_hash: "a74f198f"
translator: agent
reviewed_by: ""
---

::: exercise exr:dbl-squares {level=1}
Trên bàn cờ của chương này, ô 5, ô 12 và ô 20 có bao nhiêu hạt? Các ô từ 1 đến 20 gộp lại có bao nhiêu hạt?
:::

::: exercise exr:dbl-tables {level=1}
Những dãy nào tăng hoặc giảm theo một hệ số cố định? Với mỗi dãy như vậy, hãy cho giá trị ban đầu, hệ số và quy tắc $Q_n = a \cdot b^n$.

(a) 2, 10, 50, 250 (b) 64, 48, 36, 27 (c) 1, 4, 9, 16 (d) 10, 7, 4, 1
:::

::: exercise exr:dbl-factors {level=1}
Hãy cho hệ số của mỗi sự thay đổi, và cho biết đó là tăng hay giảm.

(a) tăng 12 % (b) giảm 12 % (c) tăng 200 % (d) giảm 2,5 %
:::

::: exercise exr:dbl-values {level=1}
Cho $P_n = 3 \cdot 2^n$ và $R_n = 50 \cdot 0.8^n$. Hãy tính $P_0$, $P_4$ và $P_{10}$, và $R_0$, $R_1$ và $R_3$.
:::

::: exercise exr:dbl-past {level=1}
Một đại lượng bằng $Q(t) = 48 \cdot 2^t$ tại thời điểm $t$ tính bằng năm, với $t = 0$ là hiện tại. Hãy tính $Q(-1)$, $Q(-3)$ và $Q(-4)$. Các số này có ý nghĩa gì?
:::

::: exercise exr:dbl-fold-metre {level=1}
Một tờ giấy dày 0,1 mm. Chồng giấy dày bao nhiêu sau 7 lần gấp? Sau bao nhiêu lần gấp thì chồng giấy lần đầu dày hơn 1 m?
:::

::: exercise exr:dbl-half-sum {level=2}
Hãy chứng minh rằng $\frac12 + \frac14 + \dots + \frac{1}{2^n} = 1 - \frac{1}{2^n}$ với mọi số tự nhiên $n \ge 1$. Hãy dùng phương pháp của @prop:dbl-sum, hoặc dùng chính @prop:dbl-sum.
:::

::: exercise exr:dbl-triple-sum {level=2}
(a) Hãy chứng minh rằng $1 + 3 + 9 + \dots + 3^{n-1} = \frac{3^n - 1}{2}$.

(b) Cho $b \ne 1$. Hãy chứng minh rằng $1 + b + b^2 + \dots + b^{n-1} = \frac{b^n - 1}{b - 1}$.
:::

::: exercise exr:dbl-two-values {level=2}
Một đại lượng tăng theo một hệ số cố định. Sau 2 bước nó bằng 18, và sau 5 bước nó bằng 486. Hãy tìm hệ số và giá trị ban đầu.
:::

::: exercise exr:dbl-offers {level=2}
Hai công việc trả 2000 đồng xu mỗi tháng trong năm đầu. Công việc A thêm 100 đồng xu vào lương tháng mỗi năm. Công việc B thêm 4 % mỗi năm. Hãy viết lương tháng trong năm $n + 1$ của mỗi công việc. Vào năm nào công việc B lần đầu trả nhiều hơn? Hãy dùng máy tính cầm tay.
:::

::: exercise exr:dbl-up-down {level=2}
Một giá tiền tăng 10 % rồi giảm 10 %. Một giá tiền thứ hai giảm 10 % rồi tăng 10 %. Hãy so sánh hai giá cuối cùng với các giá lúc đầu. Sau đó hãy chứng minh rằng tăng $p$ % rồi giảm $p$ % luôn kết thúc dưới giá lúc đầu, với $0 < p < 100$.
:::

::: exercise exr:dbl-bernoulli-two {level=2}
Cho $r \ge 0$. Hãy chứng minh rằng $(1 + r)^n \ge 1 + nr + \frac{n(n - 1)}{2} r^2$ với mọi số tự nhiên $n \ge 0$. Hãy leo từ $n$ lên $n + 1$ như trong chứng minh của @prop:dbl-bernoulli.
:::

::: exercise exr:dbl-medicine-tenth {level=2}
Cơ thể đào thải 30 % lượng thuốc mỗi giờ, như trong @ex:dbl-medicine. Sau bao nhiêu giờ trọn thì lượng thuốc còn lại ít hơn một phần mười liều? Câu trả lời có phụ thuộc vào liều không?
:::

::: exercise exr:dbl-century {level=2}
Dân số của một nước tăng gấp đôi sau mỗi 25 năm. Năm 1900 nước đó có 1 triệu người. Trong một thế kỷ dân số tăng theo hệ số nào? Năm 2000 và năm 1850 có bao nhiêu người, nếu quy tắc này vẫn đúng?
:::

::: exercise exr:dbl-rows {level=3}
(a) Hãy chỉ ra rằng hàng $k$ của bàn cờ, gồm các ô từ $8k - 7$ đến $8k$, chứa $255 \cdot 2^{8(k - 1)}$ hạt.

(b) Hãy chỉ ra rằng hàng cuối cùng chứa hơn 99 % toàn bộ số gạo trên bàn cờ.
:::

::: exercise exr:dbl-hanoi {level=3}
Trò chơi tháp Hà Nội có ba cọc và $n$ cái đĩa có kích thước khác nhau. Lúc đầu mọi đĩa đều nằm ở cọc thứ nhất, đĩa lớn nhất ở dưới cùng. Một nước đi chuyển đĩa trên cùng của một cọc sang một cọc khác, và không bao giờ được đặt một đĩa lên trên một đĩa nhỏ hơn. Mục đích là chuyển mọi đĩa sang cọc thứ ba. Gọi $M_n$ là số nước đi ít nhất. Hãy chỉ ra rằng $M_{n+1} = 2M_n + 1$, và suy ra $M_n = 2^n - 1$.
:::

::: exercise exr:dbl-equality {level=3}
Với những $r \ge -1$ và những số tự nhiên $n \ge 0$ nào thì bất đẳng thức Bernoulli trở thành đẳng thức, $(1 + r)^n = 1 + nr$? Hãy chứng minh câu trả lời của bạn.
:::

::: exercise exr:dbl-slow-factor {level=3}
Hãy dùng @prop:dbl-wins để đưa ra một số tự nhiên $n$ với $1.01^n > 1000n$. Một máy tính tìm ra rằng $n \ge 1$ nhỏ nhất như vậy là 1424. Vì sao $n$ của bạn lớn hơn nhiều đến thế?
:::

::: exercise exr:dbl-squaring {level=3 source=biruni1879}
Vào khoảng năm 1000, al-Biruni tính số gạo trên bàn cờ bằng cách bình phương. Ô 2 chứa $2$ hạt, và bình phương cho số hạt trên ô 3, rồi trên ô 5, rồi trên ô 9.

(a) Hãy giải thích vì sao bình phương số hạt trên ô $k$ cho số hạt trên ô $2k - 1$.

(b) Chuỗi các phép bình phương đi tới những ô nào? Cần bao nhiêu phép bình phương để được $2^{64}$, và từ đó được tổng $2^{64} - 1$?

(c) Nhân đôi lặp lại cần 63 phép nhân để đi tới $2^{63}$. Phép bình phương cần bao nhiêu phép nhân cho $2^{63} = 2^{32} \cdot 2^{16} \cdot 2^{8} \cdot 2^{4} \cdot 2^{2} \cdot 2^{1}$?
:::

## Cùng trao đổi

1. Tin tức thường nói rằng một thứ gì đó “tăng theo hàm mũ” khi nó tăng nhanh. Tăng nhanh có giống với tăng trưởng theo hàm mũ không? Hãy tìm một đại lượng tăng nhanh nhưng không theo một hệ số cố định, và một đại lượng tăng theo một hệ số cố định nhưng lúc đầu tăng chậm.
2. Hoa súng phủ một cái ao. Diện tích của chúng nhân đôi mỗi ngày, và vào ngày 30 chúng phủ kín cả ao. Vào ngày nào chúng phủ một nửa ao? Một phần tư ao? Vì sao câu chuyện này làm mọi người ngạc nhiên?
3. Dự án: hãy gấp một tờ giấy nhiều lần nhất có thể, và đo bề dày sau mỗi lần gấp bằng một cái thước. Hãy so sánh các số của bạn với $0.1 \cdot 2^n$ mm. Vì sao việc gấp phải dừng lại?
4. Hãy tìm một đại lượng trong cuộc sống của bạn giảm theo một hệ số cố định: độ nóng của một tách trà, lượng pin của một chiếc điện thoại, giá của một chiếc ô tô cũ. Bạn sẽ kiểm tra quy tắc này bằng dữ liệu như thế nào?
