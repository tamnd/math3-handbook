---
title: "Giải phương trình lượng giác"
source: content/S19-trigonometry/12-trig-equations/index.md
source_hash: "786edf6b"
translator: agent
reviewed_by: ""
---

Ở Chương 7, ta đã tìm một mô hình cho độ sâu của nước trong một bến cảng, tính bằng mét, $t$ giờ sau nửa đêm:
$$ d(t) = 2.7 + 1.9\cos\frac{2\pi(t - 3)}{12.4} . $$
Một chiếc thuyền cần độ sâu 2 m. Vào những lúc nào nó có thể vào cảng? @fig:teq-tide cho thấy câu trả lời trên đồ thị: thuyền có thể vào cảng khi làn sóng nằm phía trên đường thẳng $d = 2$. Để tìm chính xác các thời điểm, ta phải giải phương trình $d(t) = 2$, tức là
$$ \cos\frac{2\pi(t - 3)}{12.4} = -\frac{0.7}{1.9} . $$

::: figure fig:teq-tide {fig=s19-teq-tide width=0.9}
Độ sâu $d(t)$ của nước trong một ngày và đường thẳng $d = 2$. Chúng gặp nhau bốn lần. Giữa hai lần đầu và giữa hai lần cuối, độ sâu nhỏ hơn 2 m.
:::

Hàm arccos của Chương 11 cho một nghiệm của phương trình này. Nhưng đồ thị gặp đường thẳng bốn lần trong một ngày, và vô số lần nếu ta kéo dài đồ thị. Trong chương này ta học cách tìm mọi nghiệm từ một nghiệm.

::: note {for=teachers}
Mục 1 tìm mọi nghiệm của $\sin x = a$, $\cos x = a$ và $\tan x = a$ từ các giá trị chính của Chương 11. Mục 2 chọn các nghiệm trong một khoảng và giải bài toán thủy triều. Mục 3 biến các phương trình khó hơn thành phương trình cơ bản bằng đại số và đẳng thức lượng giác, và cảnh báo việc chia cho một biểu thức có thể bằng 0. Mục 4 giải $a\sin x + b\cos x = c$ theo hai cách. Hãy yêu cầu học sinh vẽ phác đồ thị và đường thẳng trước khi tính toán, như phần đầu sách gợi ý. Hình phác cho các em biết cần chờ đợi bao nhiêu nghiệm trong mỗi chu kỳ.
:::

## Mục tiêu

Sau chương này bạn có thể:

1. tìm mọi nghiệm của $\sin x = a$, $\cos x = a$ và $\tan x = a$, và viết chúng với một số nguyên $k$;
2. tìm các nghiệm của một phương trình trong một khoảng cho trước, và kiểm tra số nghiệm bằng một hình phác của đồ thị;
3. giải các phương trình trở thành phương trình cơ bản sau một phép đặt ẩn phụ, một phép phân tích thành nhân tử hoặc một đẳng thức lượng giác, mà không làm mất nghiệm;
4. giải $a\sin x + b\cos x = c$, và dùng phương trình lượng giác trong các mô hình sóng.

## Trước khi bắt đầu

Từ Chương 7 bạn cần chu kỳ $2\pi$ của sin và côsin (@thm:wav-period), chu kỳ $\pi$ của tang (@prop:wav-tan-period) và các nghiệm của ba hàm số (@prop:wav-zeros). Từ Chương 8 bạn cần quy tắc $\sin^2 x + \cos^2 x = 1$ (@thm:idn-pythagorean). Từ Chương 9 và 10 bạn cần công thức cộng và công thức nhân đôi, dạng $R\sin(x + \varphi)$ (@thm:afm-harmonic) và phép đặt $t = \tan\frac{x}{2}$ (@thm:dha-t). Từ Chương 11 bạn cần $\arcsin$, $\arccos$ và $\arctan$. Từ S15 bạn cần cách giải phương trình bậc hai.
