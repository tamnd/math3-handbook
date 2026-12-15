---
title: "Công thức nghiệm và biệt thức"
source: content/S15-polynomials-and-quadratic-equations/08-quadratic-formula/index.md
source_hash: "625c2fb6"
translator: agent
reviewed_by: ""
---

Giải phương trình
$$ 2x^2 + 3x - 1 = 0. $$
Chương 5 cho ta biết rằng nó không phân tích được thành nhân tử với các số nguyên: các cặp số có tích $ac = -2$ là $1, -2$ và $-1, 2$, với các tổng $-1$ và $1$, và không tổng nào bằng 3. Chương 7 vẫn giải được nó. Chia cho 2, hoàn thành bình phương, và lấy căn bậc hai:
$$ \left(x + \frac{3}{4}\right)^2 = \frac{17}{16}, \quad\text{nên}\quad x = \frac{-3 \pm \sqrt{17}}{4}. $$
Đồ thị của $y = 2x^2 + 3x - 1$ cắt trục $x$ tại hai số này, gần 0.28 và $-1.78$ (@fig:qf-opening).

::: figure fig:qf-opening {fig=s15-qf-opening width=0.75}
Đồ thị của $y = 2x^2 + 3x - 1$. Nó cắt trục $x$ tại $x = \frac{-3 + \sqrt{17}}{4} \approx 0.28$ và tại $x = \frac{-3 - \sqrt{17}}{4} \approx -1.78$. Không nghiệm nào là phân số.
:::

Mỗi phương trình mới lại cần các bước như vậy: chia, chuyển vế, thêm góc, lấy căn. Trong chương này, ta làm các bước đó một lần, với các chữ $a$, $b$ và $c$ ở chỗ của các số. Kết quả là một công thức cho các nghiệm của mọi phương trình bậc hai từ ba hệ số của nó. Bên trong công thức có số $b^2 - 4ac$. Dấu của nó cho biết, trước mọi tính toán khác, phương trình có hai nghiệm, một nghiệm hay không có nghiệm nào.

::: note {for=teachers}
Mục 1 thiết lập công thức từ @prop:cs-equivalent của Chương 7, có chú ý tới dấu của $a$ dưới dấu căn. Mục 2 đặt tên cho biệt thức và chứng minh định lí về số nghiệm. Mục 3 đưa ra biệt thức thu gọn cho trường hợp hệ số ở giữa là số chẵn; đây là dạng thường dùng trong sách giáo khoa ở Việt Nam. Mục 4 so sánh các phương pháp, và chứng minh rằng các nghiệm của một phương trình có hệ số nguyên là số hữu tỉ khi và chỉ khi biệt thức là một số chính phương. Đây là phép thử phân tích thành nhân tử đã hứa ở Chương 5. Mục 5 giải các phương trình trở thành phương trình bậc hai sau một phép đặt ẩn phụ, và cho thấy phép bình phương và phép khử mẫu có thể làm thêm nghiệm sai như thế nào. Hãy để học sinh tự thiết lập công thức một lần, với một phiếu học tập ghi các bước. Các lỗi điển hình là dấu của $b$, tích $4ac$ khi $c$ âm, và gạch phân số chỉ nằm dưới một phần của tử số.
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. thiết lập công thức nghiệm bằng phương pháp hoàn thành bình phương, và dùng nó để giải mọi phương trình bậc hai;
2. tính biệt thức, và dựa vào dấu của nó để nói phương trình có bao nhiêu nghiệm, mà không cần giải;
3. dùng biệt thức thu gọn khi hệ số của $x$ là số chẵn;
4. chọn một phương pháp nhanh cho một phương trình cho trước, và dựa vào biệt thức để biết các nghiệm có phải là số hữu tỉ hay không;
5. giải phương trình trùng phương và các phương trình khác trở thành phương trình bậc hai, và kiểm tra các nghiệm sai.

## Kiến thức cần có

Từ Chương 7, bạn cần phương pháp hoàn thành bình phương và sự tương đương của $ax^2 + bx + c = 0$ với $\left(x + \frac{b}{2a}\right)^2 = \frac{b^2 - 4ac}{4a^2}$ (@prop:cs-equivalent). Từ Chương 2, bạn cần các quy tắc về căn bậc hai và dạng đơn giản nhất của một căn thức. Từ Chương 6, bạn cần tính chất tích bằng không và các bước làm mất hoặc thêm nghiệm.
