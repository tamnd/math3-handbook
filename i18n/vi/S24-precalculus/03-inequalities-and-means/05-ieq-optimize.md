---
title: "Giá trị tốt nhất mà không cần đồ thị"
source: content/S24-precalculus/03-inequalities-and-means/05-ieq-optimize.md
source_hash: "23c89bfe"
translator: agent
reviewed_by: ""
---

S15 đã tìm diện tích lớn nhất của một hàng rào bằng cách hoàn thành bình phương, và các chương sau của cuốn sách này sẽ tìm giá trị lớn nhất và nhỏ nhất bằng hệ số góc. Bất đẳng thức giữa các trung bình cho một cách thứ ba, và thường là cách ngắn nhất. Nó áp dụng được khi một đại lượng là một tổng mà các số hạng có tích không đổi, hoặc một tích mà các thừa số có tổng không đổi.

## Tổng cố định, tích cố định

::: proposition prop:ieq-fixed (Tổng cố định và tích cố định)
Cho $a \ge 0$ và $b \ge 0$.

1. Nếu $a + b = s$ thì $ab \le \frac{s^2}{4}$, với dấu bằng đúng khi $a = b = \frac{s}{2}$.
2. Nếu $ab = p$ thì $a + b \ge 2\sqrt{p}$, với dấu bằng đúng khi $a = b = \sqrt{p}$.
:::

::: proof
Cả hai phần đều là @thm:ieq-mean. Ở phần thứ nhất, $\sqrt{ab} \le \frac{s}{2}$, và bình phương cho $ab \le \frac{s^2}{4}$. Ở phần thứ hai, $\frac{a + b}{2} \ge \sqrt{p}$. Trong cả hai, dấu bằng xảy ra đúng khi $a = b$.
:::

Điều này trả lời câu hỏi mở đầu. Một hình chữ nhật có chu vi 20 có các cạnh $a$ và $b$ với $a + b = 10$, nên diện tích của nó không vượt quá $\frac{10^2}{4} = 25$, và chỉ hình vuông cạnh 5 đạt được giá trị đó. Không bảng số nào chứng minh được điều này, nhưng một dòng đại số thì làm được.

::: example ex:ieq-area-36 (Một câu hỏi cột mốc)
Một hình chữ nhật có diện tích 36. Các cạnh $a$ và $b$ của nó thỏa mãn $ab = 36$, nên theo @prop:ieq-fixed, $a + b \ge 2\sqrt{36} = 12$, và chu vi $2(a + b)$ ít nhất là 24. Nó bằng 24 chỉ với hình vuông cạnh 6.
:::

@fig:ieq-fixed-area minh họa ví dụ này. Các góc đối diện của những hình chữ nhật có diện tích 36 nằm trên đường cong $xy = 36$, và chu vi $2\left(x + \frac{36}{x}\right)$ của chúng có một thung lũng với điểm thấp nhất tại hình vuông.

::: figure fig:ieq-fixed-area {fig=s24-ieq-fixed-area width=0.95}
Các hình chữ nhật có diện tích 36. Trái: các hình chữ nhật 4 nhân 9, 6 nhân 6 và 9 nhân 4, với các góc đối diện nằm trên đường cong $xy = 36$. Phải: chu vi $P = 2\left(x + \frac{36}{x}\right)$ theo cạnh $x$. Nó nhỏ nhất, bằng 24, tại hình vuông.
:::

Cùng lập luận đó chỉ ra rằng $x + \frac{1}{x} \ge 2$ với mọi $x > 0$, với dấu bằng chỉ tại $x = 1$. Các số hạng $x$ và $\frac{1}{x}$ có tích không đổi bằng 1. Đây là bất đẳng thức mà @sec:nfo-sums-products đã chứng minh bằng tính toán.

## Tách một số hạng

Bất đẳng thức giữa các trung bình cho một cận dưới của một tổng chỉ khi tích của các số hạng không đổi. Đôi khi ta phải tách một số hạng trước để tích trở thành không đổi.

::: example ex:ieq-split (Tách một số hạng)
Tìm giá trị nhỏ nhất của $x^2 + \frac{2}{x}$ với $x > 0$. Hai số hạng có tích $2x$, không phải là hằng số. Tách số hạng thứ hai thành hai nửa bằng nhau:
$$ x^2 + \frac{2}{x} = x^2 + \frac{1}{x} + \frac{1}{x} \ge 3\sqrt[3]{x^2 \cdot \frac{1}{x} \cdot \frac{1}{x}} = 3, $$
theo @thm:ieq-mean-three. Dấu bằng cần $x^2 = \frac{1}{x}$, tức là $x = 1$, và khi đó giá trị là $1 + 2 = 3$. Vậy giá trị nhỏ nhất là 3, tại $x = 1$.
:::

::: pitfall pit:ieq-not-constant (Cận phải là một hằng số)
Với $x^2 + \frac{2}{x}$, bất đẳng thức cho hai số hạng cho $x^2 + \frac{2}{x} \ge 2\sqrt{2x}$. Điều này đúng, nhưng vế phải thay đổi theo $x$, nên nó không phải là một cận dưới cho mọi $x$ cùng một lúc. Một cận dưới phải là một số cố định. Kiểm tra thứ hai: cận phải đạt được. Nếu dấu bằng không thể xảy ra, cận đó không phải là giá trị nhỏ nhất.
:::

## Chiếc hộp không nắp

Một tấm bìa hình vuông cạnh 12 cm trở thành một chiếc hộp không nắp: cắt một hình vuông cạnh $x$ ở mỗi góc rồi gập bốn mép lên, như trong @fig:ieq-box. Đáy là một hình vuông cạnh $12 - 2x$, và chiều cao là $x$, nên thể tích là
$$ V = x(12 - 2x)^2, \qquad 0 < x < 6. $$

::: figure fig:ieq-box {fig=s24-ieq-box width=0.95}
Một chiếc hộp không nắp làm từ một tấm bìa cạnh 12. Trái: tấm bìa với một hình vuông cạnh $x = 2$ bị cắt ở mỗi góc, và các đường gập vẽ nét đứt. Phải: thể tích $V = x(12 - 2x)^2$ theo phần cắt $x$. Nó lớn nhất, bằng 128, tại $x = 2$.
:::

::: example ex:ieq-box (Chiếc hộp lớn nhất)
Ba thừa số $x$, $12 - 2x$ và $12 - 2x$ không có tổng không đổi: tổng của chúng là $24 - 3x$. Nhưng các thừa số $4x$, $12 - 2x$ và $12 - 2x$ có tổng bằng 24 với mọi $x$. Theo @thm:ieq-mean-three,
$$ 4x(12 - 2x)^2 \le \left(\frac{4x + (12 - 2x) + (12 - 2x)}{3}\right)^3 = 8^3 = 512. $$
Vậy $V = \frac{1}{4} \cdot 4x(12 - 2x)^2 \le 128$. Dấu bằng cần $4x = 12 - 2x$, tức là $x = 2$. Chiếc hộp lớn nhất có chiều cao 2 cm, đáy 8 cm nhân 8 cm, và thể tích 128 cm$^3$.
:::

Thừa số 4 được chọn sao cho các số hạng chứa $x$ triệt tiêu trong tổng: $4x - 2x - 2x = 0$. Tìm ra một thừa số như vậy là cái khéo của phương pháp này.

## Chiếc lon rẻ nhất

Một chiếc lon là một hình trụ kín có bán kính $r$ và chiều cao $h$, và nó cần chứa được 1 lít, tức là $\pi r^2 h = 1000$ cm$^3$. Kim loại làm lon có diện tích bằng hai nắp và một mặt xung quanh:
$$ S = 2\pi r^2 + 2\pi r h = 2\pi r^2 + \frac{2000}{r}, $$
vì $h = \frac{1000}{\pi r^2}$. Bán kính nào cần ít kim loại nhất?

::: example ex:ieq-can (Ít kim loại nhất)
Hai số hạng $2\pi r^2$ và $\frac{2000}{r}$ không có tích không đổi. Tách số hạng thứ hai:
$$ S = 2\pi r^2 + \frac{1000}{r} + \frac{1000}{r} \ge 3\sqrt[3]{2\pi r^2 \cdot \frac{1000}{r} \cdot \frac{1000}{r}} = 3\sqrt[3]{2\pi \cdot 10^6} \approx 553.6. $$
Dấu bằng cần $2\pi r^2 = \frac{1000}{r}$, tức là $r^3 = \frac{1000}{2\pi}$ và $r \approx 5.42$ cm. Khi đó $h = \frac{1000}{\pi r^2} = 2r \approx 10.84$ cm. Chiếc lon tốn ít kim loại nhất có chiều cao bằng chiều rộng.
:::

@fig:ieq-can vẽ diện tích $S$ theo bán kính, cùng với hai phần của nó. Một chiếc lon mảnh phí kim loại ở mặt xung quanh, và một chiếc lon dẹt phí kim loại ở hai nắp. Lon thật thường cao hơn thế này, vì kim loại làm nắp dày hơn và các đường nối cũng tốn kim loại.

::: figure fig:ieq-can {fig=s24-ieq-can width=0.85}
Diện tích bề mặt $S = 2\pi r^2 + \frac{2000}{r}$ của một chiếc lon 1 lít theo bán kính $r$ (nét liền), với hai nắp $2\pi r^2$ và mặt xung quanh $\frac{2000}{r}$ (nét đứt). Diện tích nhỏ nhất khoảng 553.6 cm$^2$, tại $r \approx 5.42$ cm.
:::

::: check chk:ieq-optimize
1. Hai số không âm có tổng bằng 14. Giá trị lớn nhất của tích của chúng là bao nhiêu?
2. Tìm giá trị nhỏ nhất của $4x + \frac{9}{x}$ với $x > 0$, và giá trị $x$ tại đó nó đạt được.
3. Một cánh đồng hình chữ nhật có diện tích 800 m$^2$ nằm dọc theo một con sông, và hàng rào chỉ chạy dọc theo ba cạnh còn lại. Hàng rào ngắn nhất là bao nhiêu?
4. Tìm giá trị nhỏ nhất của $x + \frac{4}{x^2}$ với $x > 0$.
:::
