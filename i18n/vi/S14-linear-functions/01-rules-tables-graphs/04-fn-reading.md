---
title: Đọc một đồ thị
source: content/S14-linear-functions/01-rules-tables-graphs/04-fn-reading.md
source_hash: "11963bbb"
translator: agent
reviewed_by: ""
---

Một đồ thị trả lời các câu hỏi mà không cần tính. Trên đồ thị của việc thuê xe đạp ở @fig:fn-read, hãy bắt đầu ở số 5 trên trục số giờ, đi lên đến đường thẳng, rồi đi sang ngang đến trục số tiền. Bạn đọc được số tiền 26. Câu hỏi của Mai ở đầu chương, số tiền cho 7 giờ, có cùng loại đáp án. Câu hỏi của Leo đi theo chiều ngược lại. Hãy bắt đầu ở số 30 trên trục số tiền, đi sang ngang đến đường thẳng, rồi đi xuống trục số giờ. Bạn đọc được 6 giờ.

::: figure fig:fn-read {fig=s14-fn-read width=0.7}
Đọc đồ thị của $c = 4h + 6$ theo hai chiều. Bằng màu: từ đầu vào 5 đi lên đến đường thẳng và sang ngang đến đầu ra 26. Bằng màu đen: từ đầu ra 30 đi sang ngang đến đường thẳng và xuống đến đầu vào 6.
:::

## Hai chiều đọc

Cách đọc thứ nhất đi từ một đầu vào đến đầu ra của nó. Nó giống phép tính $4 \times 5 + 6 = 26$. Cách đọc thứ hai đi từ một đầu ra trở về một đầu vào. Nó giống việc giải [[equation|phương trình]] $4h + 6 = 30$. Trong S11, bạn đã giải nó thành $4h = 24$ và $h = 6$. Một đồ thị giải phương trình bằng mắt.

Một số đọc từ đồ thị thường không chính xác. Trên giấy kẻ ô vuông, bạn đọc được đến khoảng nửa ô. Vậy ta dùng đồ thị để có một đáp án nhanh hoặc một ước lượng, và dùng công thức để có đáp án chính xác. Nếu hai kết quả không khớp nhau, có một lỗi trong đồ thị hoặc trong phép tính.

::: example ex:fn-read (Đọc số liệu của bể nước)
Bể nước ở @fig:fn-dots-or-line chứa $y = 4t + 10$ lít sau $t$ phút, và bể đầy khi chứa 34 lít.

1. Sau 3 phút: đồ thị cho khoảng 22 lít, và công thức cho $4 \times 3 + 10 = 22$ lít.
2. Khi nào bể chứa 30 lít? Đồ thị cho 5 phút. Phương trình $4t + 10 = 30$ cho $4t = 20$, nên $t = 5$.
3. Khi nào bể đầy? Phương trình $4t + 10 = 34$ cho $t = 6$ phút. Sau đó quy tắc dừng lại, vì nước tràn ra ngoài.
:::

## Đi lên hay đi xuống

@fig:fn-up-down cho thấy hai đường thẳng. Khi ta đi từ trái sang phải, đường thẳng của $y = 2x - 1$ đi lên, và đường thẳng của $y = -x + 3$ đi xuống. Dấu của $m$ quyết định chiều.

::: figure fig:fn-up-down {fig=s14-fn-up-down width=0.6}
Đồ thị của $y = 2x - 1$ (nét liền) đi lên từ trái sang phải, vì $m = 2$ là số dương. Đồ thị của $y = -x + 3$ (nét đứt) đi xuống, vì $m = -1$ là số âm. Các chấm là các điểm ứng với các đầu vào 1 và 2.
:::

::: proposition prop:fn-up-down (Dấu của m)
Cho $y = mx + b$ là một hàm số bậc nhất, và cho $x_1 < x_2$ là hai đầu vào với các đầu ra $y_1$ và $y_2$.

1. Nếu $m > 0$ thì $y_1 < y_2$: đầu vào lớn hơn cho đầu ra lớn hơn.
2. Nếu $m < 0$ thì $y_1 > y_2$: đầu vào lớn hơn cho đầu ra nhỏ hơn.
3. Nếu $m = 0$ thì $y_1 = y_2$: mọi đầu ra đều bằng nhau.
:::

::: proof
Đặt $h = x_2 - x_1$. Vì $x_1 < x_2$ nên số $h$ dương. Theo @prop:fn-equal-steps, $y_2 - y_1 = m \times h$. Nếu $m > 0$ thì $m \times h$ là tích của hai số dương, nên nó dương, và $y_2 > y_1$. Nếu $m < 0$ thì $m \times h$ là một số âm nhân với một số dương, nên nó âm, và $y_2 < y_1$. Nếu $m = 0$ thì $m \times h = 0$, và $y_2 = y_1$.
:::

Đồ thị của $y = b$, với $m = 0$, là một đường thẳng nằm ngang ở độ cao $b$. Mọi đầu vào có cùng một đầu ra. Vé xem phim giá 9 với mọi độ tuổi là một ví dụ.

::: example ex:fn-up-down (Đi lên, đi xuống hay nằm ngang)
1. $y = 7x - 100$ đi lên, vì $m = 7 > 0$. Các đầu ra của nó âm với các đầu vào nhỏ, nhưng chúng vẫn tăng.
2. $y = 50 - 3x$ đi xuống, vì $m = -3 < 0$.
3. $y = -4$ nằm ngang, vì $m = 0$. Đồ thị của nó là đường thẳng nằm ngang ở dưới trục $x$ 4 đơn vị.
4. Cây nến $y = 20 - 2t$ đi xuống. Một cây nến đang cháy thì ngắn dần.
:::

::: example ex:fn-up-then-down (Một phản ví dụ)
Leo ghi nhiệt độ mỗi 3 giờ trong một ngày mùa xuân: 8, 6, 9, 15, 17, 14, 10 và 8 °C lúc 0, 3, 6, 9, 12, 15, 18 và 21 giờ. Các điểm đi xuống, rồi đi lên, rồi lại đi xuống. Theo @prop:fn-up-down, một hàm số bậc nhất đi lên ở mọi chỗ, đi xuống ở mọi chỗ, hoặc không đi lên cũng không đi xuống. Vậy nhiệt độ trong ngày này không phải là một hàm số bậc nhất của thời gian. Nó là một quy tắc, nhưng đồ thị của nó không phải là một đường thẳng.
:::

## Từ đồ thị đến công thức

Khi đồ thị của một hàm số bậc nhất đi qua các điểm nút của lưới ô vuông, ta đọc được công thức của nó từ đồ thị. Ta cần $b$, đầu ra ứng với đầu vào 0, và $m$, sự thay đổi của đầu ra ứng với mỗi bước 1 của đầu vào.

::: example ex:fn-method-read-formula (Đọc công thức của một đường thẳng)
Một đường thẳng đi qua các điểm $(0, -2)$ và $(1, 1)$, và đi qua $(2, 4)$. Tìm công thức của nó.

Bước 1. Đọc đầu ra ứng với đầu vào 0. Đường thẳng cắt trục $y$ tại $(0, -2)$, nên $b = -2$.

Bước 2. Đọc sự thay đổi ứng với một bước sang ngang. Từ $(0, -2)$ đến $(1, 1)$, đường thẳng đi sang ngang 1 và đi lên 3, nên $m = 3$.

Bước 3. Viết công thức: $y = 3x - 2$.

Bước 4. Kiểm tra bằng một điểm thứ ba. Với $x = 2$, $3 \times 2 - 2 = 4$, và đường thẳng đi qua $(2, 4)$.
:::

Chương 2 đưa ra một cách tìm $m$ từ hai điểm bất kỳ của đường thẳng, không chỉ từ hai điểm cách nhau một bước. Chương 3 học kỹ hai số $m$ và $b$ của đồ thị.

::: pitfall pit:fn-wrong-axis (Bắt đầu trên nhầm trục)
Mai muốn tìm số tiền cho 4 giờ trên @fig:fn-read. Bạn ấy tìm số 4 trên trục số tiền và đi sang ngang. Đường đi của bạn ấy không gặp đường thẳng, vì đường thẳng bắt đầu ở số tiền 6, và bạn ấy bối rối. Bạn ấy đã bắt đầu trên nhầm trục. Đầu vào luôn nằm trên trục nằm ngang. Để tìm một đầu ra, hãy bắt đầu trên trục nằm ngang và đi lên. Để tìm một đầu vào, hãy bắt đầu trên trục thẳng đứng và đi sang ngang. Hãy nói tên của mỗi trục trước khi bắt đầu: “số giờ theo chiều ngang, số tiền theo chiều dọc”.
:::

::: check chk:fn-reading
1. Trên @fig:fn-read, hãy đọc số tiền cho 2 giờ. Kiểm tra bằng công thức $c = 4h + 6$.
2. Dùng công thức để tìm số giờ ứng với số tiền 38.
3. Đồ thị của $y = -\tfrac{1}{2}x + 4$ đi lên hay đi xuống từ trái sang phải? Hãy nói vì sao.
4. Một đường thẳng đi qua $(0, 5)$ và $(1, 3)$. Tìm công thức của nó.
:::
