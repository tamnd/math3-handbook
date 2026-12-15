---
title: "Phương trình dạng $(x + h)^2 = k$"
source: content/S15-polynomials-and-quadratic-equations/07-completing-square/01-cs-square-equal.md
source_hash: "6fd0a52d"
translator: agent
reviewed_by: ""
---

Phương trình ở phần mở đầu đã trở thành $(x + 5)^2 = 64$. Ở dạng này, một bình phương bằng một số. Ta giải các phương trình như vậy trước, vì mọi phương trình bậc hai đều có thể đưa về dạng này, như các mục sau sẽ cho thấy.

## Một bình phương bằng một số

Chương 2 đã giải phương trình $x^2 = c$. Ta nhắc lại kết quả (@prop:surd-square-equation). Nếu $c > 0$, có đúng hai nghiệm, $\sqrt{c}$ và $-\sqrt{c}$. Nếu $c = 0$, nghiệm duy nhất là 0. Nếu $c < 0$, không có nghiệm nào, vì một bình phương không bao giờ là số âm.

Lập luận đó vẫn dùng được khi bình phương là bình phương của $x + h$ chứ không phải của $x$. Ta đặt một tên mới cho biểu thức trong ngoặc, giải theo chữ mới, rồi quay lại.

::: proposition prop:cs-shifted-square (Phương trình $(x + h)^2 = k$)
Cho $h$ và $k$ là các số.

1. Nếu $k > 0$, phương trình $(x + h)^2 = k$ có đúng hai nghiệm, $x = -h + \sqrt{k}$ và $x = -h - \sqrt{k}$.
2. Nếu $k = 0$, nó có đúng một nghiệm, $x = -h$.
3. Nếu $k < 0$, nó không có nghiệm nào.
:::

::: proof
Đặt $u = x + h$. Một số $x$ là một nghiệm của $(x + h)^2 = k$ khi và chỉ khi số $u = x + h$ là một nghiệm của $u^2 = k$. Mỗi $u$ đến từ đúng một $x$, cụ thể là $x = u - h$.

Nếu $k > 0$, các nghiệm của $u^2 = k$ là $u = \sqrt{k}$ và $u = -\sqrt{k}$ theo @prop:surd-square-equation. Vậy các nghiệm theo $x$ là $x = \sqrt{k} - h$ và $x = -\sqrt{k} - h$. Chúng khác nhau, vì $\sqrt{k} > 0$.

Nếu $k = 0$, nghiệm duy nhất của $u^2 = 0$ là $u = 0$. Vậy nghiệm duy nhất theo $x$ là $x = -h$.

Nếu $k < 0$, phương trình $u^2 = k$ không có nghiệm nào. Vậy $(x + h)^2 = k$ cũng không có nghiệm nào.
:::

Ta viết gộp hai nghiệm của trường hợp thứ nhất thành $x = -h \pm \sqrt{k}$. Ký hiệu $\pm$ được đọc là “cộng hoặc trừ”, và nó thay cho hai số.

::: example ex:cs-shifted
(a) $(x - 2)^2 = 9$. Ở đây $x - 2 = 3$ hoặc $x - 2 = -3$. Vậy $x = 5$ hoặc $x = -1$. Thử lại: $(5 - 2)^2 = 9$ và $(-1 - 2)^2 = 9$.

(b) $(x + 1)^2 = 7$. Ở đây $x + 1 = \pm\sqrt{7}$, nên $x = -1 \pm \sqrt{7}$. Dưới dạng số thập phân, $x \approx 1.65$ hoặc $x \approx -3.65$.

(c) $(2x - 3)^2 = 5$. Ở đây $2x - 3 = \pm\sqrt{5}$, nên $2x = 3 \pm \sqrt{5}$ và $x = \frac{3 \pm \sqrt{5}}{2}$.

(d) $(x + 4)^2 = 0$. Nghiệm duy nhất là $x = -4$.

(e) $(x + 4)^2 = -1$. Không có nghiệm nào: vế trái không bao giờ là số âm.
:::

Ở (c), biểu thức trong ngoặc là $2x - 3$ chứ không phải $x + h$. Chứng minh vẫn dùng được với mọi biểu thức trong ngoặc có dạng $px + q$ với $p \ne 0$: trước hết giải theo biểu thức trong ngoặc, sau đó giải hai phương trình bậc nhất.

## Hình vẽ: một parabol và một đường thẳng

Ta có thể nhìn thấy ba trường hợp. Vẽ đồ thị của $y = (x - 2)^2$. Nó có hình một cái chén, với điểm thấp nhất tại $(2, 0)$. Một nghiệm của $(x - 2)^2 = k$ là một số $x$ mà tại đó đồ thị có độ cao $k$. Vậy ta vẽ đường thẳng nằm ngang $y = k$ và tìm các điểm mà nó gặp đồ thị (@fig:cs-shifted).

::: figure fig:cs-shifted {fig=s15-cs-shifted width=0.8}
Đồ thị của $y = (x - 2)^2$ và ba đường thẳng nằm ngang. Đường thẳng $y = 9$ gặp nó tại $x = -1$ và $x = 5$. Đường thẳng $y = 0$ chỉ gặp nó tại $x = 2$. Đường thẳng $y = -1$ không gặp nó.
:::

Đường thẳng $y = 9$ gặp đồ thị tại hai điểm, $x = -1$ và $x = 5$. Chúng nằm ở hai phía của 2, cùng cách 2 một khoảng 3. Đường thẳng $y = 0$ chạm đồ thị tại một điểm, $x = 2$. Đường thẳng $y = -1$ nằm dưới toàn bộ đồ thị, và không có nghiệm nào. Chương 9 nghiên cứu các đồ thị như vậy, chúng được gọi là parabol.

## Cách thứ hai: hiệu hai bình phương

Khi $k > 0$, phương trình $(x + h)^2 = k$ cũng giải được bằng cách phân tích thành nhân tử. Viết $k = \left(\sqrt{k}\right)^2$ và chuyển nó sang vế trái:
$$ (x + h)^2 - \left(\sqrt{k}\right)^2 = 0. $$
Vế trái là một [[difference-of-squares|hiệu hai bình phương]], nên nó phân tích được thành nhân tử:
$$ \left(x + h - \sqrt{k}\right)\left(x + h + \sqrt{k}\right) = 0. $$
Theo [[zero-product-property|tính chất tích bằng không]] của Chương 6, một trong các nhân tử bằng 0. Điều này cho cùng hai nghiệm $x = -h \pm \sqrt{k}$.

Ví dụ, $(x - 2)^2 = 9$ trở thành $(x - 2)^2 - 3^2 = 0$, nên $(x - 5)(x + 1) = 0$, và $x = 5$ hoặc $x = -1$. Hai cách cho cùng kết quả, đúng như phải thế.

::: pitfall pit:cs-one-root
Một lỗi thường gặp là lấy căn bậc hai của mỗi vế và làm mất một nghiệm. Từ $(x - 2)^2 = 9$, một số học sinh viết $x - 2 = 3$ và dừng lại ở $x = 5$. Nhưng $x = -1$ cũng là một nghiệm. Căn bậc hai của $(x - 2)^2$ là $|x - 2|$, chứ không phải $x - 2$ (@prop:surd-sqrt-square). Vậy bước đúng là $|x - 2| = 3$, nghĩa là $x - 2 = 3$ hoặc $x - 2 = -3$.
:::

## Các phương trình gần có dạng này

Một số phương trình cần một hoặc hai bước trước khi có dạng $(x + h)^2 = k$. Hãy chuyển các số sang vế phải, và chia cho thừa số đứng trước biểu thức trong ngoặc.

::: example ex:cs-almost
(a) $3(x + 2)^2 = 12$. Chia cả hai vế cho 3: $(x + 2)^2 = 4$. Vậy $x + 2 = \pm 2$, và $x = 0$ hoặc $x = -4$.

(b) $2(x - 1)^2 - 7 = 0$. Cộng 7 và chia cho 2: $(x - 1)^2 = \frac{7}{2}$. Vậy $x = 1 \pm \sqrt{\frac{7}{2}} = 1 \pm \frac{\sqrt{14}}{2}$.

(c) $5 - (x + 3)^2 = 9$. Khi đó $(x + 3)^2 = 5 - 9 = -4$. Một bình phương không bao giờ là số âm, nên không có nghiệm nào.

(d) $(x - 1)^2 = (2x + 1)^2$. Phương trình này không có dạng của ta, nhưng quy tắc của Chương 6 giúp ta: $A^2 = B^2$ khi và chỉ khi $A = B$ hoặc $A = -B$. Vậy $x - 1 = 2x + 1$, cho $x = -2$, hoặc $x - 1 = -2x - 1$, cho $x = 0$.
:::

Ở (b), ta đã viết $\sqrt{\frac{7}{2}}$ ở dạng đơn giản nhất của Chương 2: $\sqrt{\frac{7}{2}} = \frac{\sqrt{7}}{\sqrt{2}} = \frac{\sqrt{14}}{2}$.

## Cách tâm bao xa

Các nghiệm $-h + \sqrt{k}$ và $-h - \sqrt{k}$ có một ý nghĩa đơn giản trên trục số. Trung bình cộng của chúng là
$$ \frac{\left(-h + \sqrt{k}\right) + \left(-h - \sqrt{k}\right)}{2} = -h. $$
Vậy hai nghiệm nằm ở hai phía của $-h$, cả hai đều cách $-h$ một khoảng $\sqrt{k}$. Phương trình $(x + h)^2 = k$ hỏi: những số nào có bình phương khoảng cách tới điểm $-h$ bằng $k$? Thật vậy, $(x + h)^2 = (x - (-h))^2$ là bình phương của khoảng cách từ $x$ tới $-h$.

Cách nhìn này giải thích ba trường hợp. Nếu $k > 0$, có hai điểm cách $-h$ một khoảng $\sqrt{k}$, mỗi phía một điểm. Nếu $k = 0$, điểm duy nhất cách $-h$ một khoảng 0 là chính $-h$. Nếu $k < 0$, không có khoảng cách nào có bình phương là số âm.

::: check chk:cs-square-equal
1. Giải $(x + 3)^2 = 16$ và $(x - 5)^2 = 2$.
2. Giải $4(x - 1)^2 = 9$.
3. Mỗi phương trình sau có bao nhiêu nghiệm? (a) $(x - 7)^2 = 0$ (b) $(x + 1)^2 + 3 = 0$ (c) $(x + 1)^2 - 3 = 0$
4. Một học sinh giải $(x + 6)^2 = 25$ và viết $x = -1$. Còn thiếu gì?
:::
