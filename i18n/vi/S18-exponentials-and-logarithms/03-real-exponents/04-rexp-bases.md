---
title: "Những cơ số nào?"
source: content/S18-exponentials-and-logarithms/03-real-exponents/04-rexp-bases.md
source_hash: "11355d36"
translator: agent
reviewed_by: ""
---

Cho tới giờ, cơ số luôn lớn hơn 1. Trong mục này ta cho phép mọi cơ số dương, và ta giải thích vì sao cuốn sách không bao giờ viết $b^x$ với một cơ số âm $b$ và một số mũ $x$ không phải là số nguyên.

## Cơ số 1 và các cơ số nhỏ hơn 1

Với cơ số 1, không có gì để kẹp: mọi lũy thừa với số mũ hữu tỉ của 1 đều bằng 1, nên ta đặt $1^x = 1$ với mọi số thực $x$.

Với một cơ số $b$ sao cho $0 < b < 1$, số $\frac{1}{b}$ lớn hơn 1, nên $\left(\frac{1}{b}\right)^x$ đã có nghĩa. Các quy tắc về số mũ cho ta biết $b^x$ phải bằng bao nhiêu.

::: definition def:rexp-small-base (Cơ số nằm giữa 0 và 1)
Cho $0 < b < 1$, và cho $x$ là một số thực. Khi đó $b^x = \left(\dfrac{1}{b}\right)^{-x}$.
:::

Với $x$ hữu tỉ, đây là lũy thừa cũ, vì $b^r = \left(\frac{1}{b}\right)^{-r}$ với số mũ hữu tỉ. Các quy tắc của @thm:rexp-laws vẫn còn đúng: chẳng hạn $b^x b^y = \left(\frac{1}{b}\right)^{-x}\left(\frac{1}{b}\right)^{-y} = \left(\frac{1}{b}\right)^{-x-y} = b^{x+y}$. Quy tắc thứ tự đảo ngược lại, như trong @prop:rexp-order-small: với $0 < b < 1$ và $x < y$ ta được $b^x > b^y$.

::: example ex:rexp-half-root-two
$\left(\frac{1}{2}\right)^{\sqrt{2}} = 2^{-\sqrt{2}} = \dfrac{1}{2^{\sqrt{2}}} \approx \dfrac{1}{2.665} \approx 0.375$.
:::

@fig:rexp-bases cho thấy các đồ thị với các cơ số 3, 2, 1, $\frac{1}{2}$ và $\frac{1}{3}$. Tất cả đều đi qua điểm $(0, 1)$, vì $b^0 = 1$. Đồ thị với cơ số $\frac{1}{b}$ là ảnh đối xứng của đồ thị với cơ số $b$ qua trục $y$, vì $\left(\frac{1}{b}\right)^x = b^{-x}$. Chương 4 nghiên cứu các đồ thị này như những hàm số.

::: figure fig:rexp-bases {fig=s18-rexp-bases width=0.8}
Đồ thị của $y = b^x$ với $b = 3$, 2, 1, $\frac{1}{2}$ và $\frac{1}{3}$. Tất cả đều đi qua $(0, 1)$. Các đồ thị với $2$ và $\frac{1}{2}$ đối xứng với nhau qua trục $y$, và các đồ thị với $3$ và $\frac{1}{3}$ cũng vậy.
:::

## Cơ số 0

Với $x > 0$, rất tự nhiên khi đặt $0^x = 0$. Với $x < 0$, lũy thừa sẽ là $\frac{1}{0^{-x}} = \frac{1}{0}$, một biểu thức không có nghĩa. Lũy thừa $0^0$ là một câu chuyện dài, và S15 đã bỏ nó ra ngoài. Trong cuốn sách này, cơ số của $b^x$ luôn dương, nên cơ số 0 không xuất hiện.

## Cơ số âm

Với một số mũ nguyên, một cơ số âm không gây hại gì: $(-2)^3 = -8$ và $(-2)^{-2} = \frac{1}{4}$. Rắc rối bắt đầu với các phân số. Trong Chương 2 ta đã gặp lỗi hay gặp với $(-8)^{1/3}$ và $(-8)^{2/6}$. Căn bậc ba của $-8$ là $-2$, nhưng $(-8)^{2/6}$ đọc là $\sqrt[6]{(-8)^2} = \sqrt[6]{64}$ lại bằng $2$. Hai cách viết của cùng một số mũ, $\frac{1}{3} = \frac{2}{6}$, cho hai giá trị khác nhau.

Ngay cả khi ta chỉ dùng các phân số tối giản có mẫu số lẻ, nơi căn bậc lẻ của một số âm tồn tại, các điểm cũng không tạo thành một đường cong. @fig:rexp-negative cho thấy các điểm $\left(\frac{p}{q}, (-2)^{p/q}\right)$ với $q \le 9$ lẻ. Một tử số chẵn cho một lũy thừa dương, và một tử số lẻ cho một lũy thừa âm. Gần mọi số mũ đều có điểm của cả hai loại, khoảng $2^x$ ở trên trục và khoảng $-2^x$ ở dưới trục.

::: figure fig:rexp-negative {fig=s18-rexp-negative width=0.85}
Các điểm $\left(\frac{p}{q}, (-2)^{p/q}\right)$ với các phân số tối giản $\frac{p}{q}$ nằm giữa 0 và 2 và $q = 1, 3, 5, 7, 9$. Các chấm đặc có tử số chẵn và nằm trên trục. Các vòng tròn có tử số lẻ và nằm dưới trục. Các đường cong nét đứt là $y = 2^x$ và $y = -2^x$.
:::

Vậy không có phép kẹp nào cho $(-2)^{\sqrt{2}}$: các lũy thừa ở gần số mũ $\sqrt{2}$ không tiến gần tới một số. Các quy tắc về số mũ cho một lý do thứ hai, bằng một chứng minh chỉ một dòng.

::: proposition prop:rexp-no-negative (Cơ số âm không có lũy thừa thực)
Không có số thực $c$ nào sao cho $c^2 = -2$. Vậy không có nghĩa nào của $(-2)^{1/2}$ như một số thực có thể tuân theo quy tắc $\left(b^x\right)^y = b^{xy}$, quy tắc sẽ cho $\left((-2)^{1/2}\right)^2 = (-2)^1 = -2$.
:::

::: proof
Với mọi số thực $c$, bình phương $c^2 = c \cdot c$ là tích của hai số cùng dấu, hoặc bằng 0, nên $c^2 \ge 0$. Nhưng $-2 < 0$.
:::

::: pitfall pit:rexp-calculator (Máy tính biết rõ nhất)
Kim gõ $(-8)^{\wedge}(1/3)$ vào máy tính và nhận được một thông báo lỗi, hoặc một số lạ có chữ $i$ trong đó. Bạn ấy gõ $(-8)^{\wedge}(2/6)$ và nhận được 2. Máy tính không hỏng. Lũy thừa với số mũ phân số cần một cơ số dương. Với căn bậc ba của $-8$, hãy viết $\sqrt[3]{-8} = -2$, và dùng các quy tắc cho căn bậc lẻ của Chương 2.
:::

Từ giờ trở đi, cơ số của một lũy thừa với số mũ thực là một số dương. Kết quả luôn dương: $b^x > 0$ với mọi $b > 0$ và mọi số thực $x$.

::: check chk:rexp-bases
1. Viết $\left(\frac{1}{3}\right)^{\pi}$ thành một lũy thừa của 3, và cho biết nó lớn hơn hay nhỏ hơn $\left(\frac{1}{3}\right)^{3}$.
2. Trong các điểm $(0, 1)$, $(1, 2)$ và $(-1, 2)$, những điểm nào nằm trên đồ thị của $y = \left(\frac{1}{2}\right)^x$?
3. Tính $(-2)^{1/3}$, $(-2)^{2/3}$ và $(-2)^{3/3}$ như những số thực, bằng căn bậc lẻ. Chúng nằm trên hay dưới trục?
4. Vì sao cuốn sách không định nghĩa $(-3)^{\sqrt{2}}$?
:::
