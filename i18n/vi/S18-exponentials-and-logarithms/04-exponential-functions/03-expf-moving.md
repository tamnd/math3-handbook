---
title: "Dịch chuyển đồ thị"
source: content/S18-exponentials-and-logarithms/04-exponential-functions/03-expf-moving.md
source_hash: "8198b0b3"
translator: agent
reviewed_by: ""
---

S17 đã dịch chuyển đồ thị: lên và xuống, sang trái và sang phải, co giãn và lấy đối xứng. Trong mục này ta dịch chuyển đồ thị của $y = b^x$. Có một điều bất ngờ trước tiên: với một hàm số mũ, tịnh tiến sang trái cũng giống như co giãn theo phương thẳng đứng.

## Tịnh tiến là co giãn

::: proposition prop:expf-shift-stretch (Tịnh tiến là co giãn)
Cho $b > 0$ với $b \ne 1$, và cho $h$ là một số thực. Khi đó
$$ b^{x + h} = b^h \cdot b^x \qquad \text{với mọi số thực } x. $$
Vậy đồ thị của $y = b^x$ tịnh tiến sang trái $h$ đơn vị chính là đồ thị của $y = b^x$ co giãn theo phương thẳng đứng với hệ số $b^h$.
:::

::: proof
Đẳng thức là quy tắc tích cho số mũ thực, @thm:rexp-laws. Theo S17, đồ thị của $y = f(x + h)$ là đồ thị của $y = f(x)$ tịnh tiến sang trái $h$ đơn vị (@thm:tr-horizontal). Đồ thị của $y = k \cdot f(x)$ là đồ thị của $y = f(x)$ qua [[vertical-stretch|phép co giãn theo phương thẳng đứng]] với hệ số $k$ (@thm:tr-vertical-stretch). Ở đây cả hai cho cùng một hàm số.
:::

::: example ex:expf-shift
Đồ thị của $y = 2^{x + 1}$ là đồ thị của $y = 2^x$ tịnh tiến sang trái 1 đơn vị. Nó cũng là đồ thị của $y = 2 \cdot 2^x$: mọi chiều cao đều gấp đôi. Tương tự, $y = 3 \cdot 2^x$ là một phép tịnh tiến của $y = 2^x$ sang trái, một đoạn bằng số $h$ với $2^h = 3$. Số đó nằm giữa 1 và 2, vì $2 < 3 < 4$, và Chương 7 gọi nó là $\log_2 3 \approx 1.585$. @fig:expf-same-curve cho thấy cả hai phép tịnh tiến.
:::

::: figure fig:expf-same-curve {fig=s18-expf-same-curve width=0.9}
(a) Tịnh tiến đồ thị của $y = 2^x$ sang trái một đơn vị cho cùng một đường cong như khi nhân đôi mọi chiều cao: đường cong $y = 2^{x + 1} = 2 \cdot 2^x$. (b) Đường cong $y = 3 \cdot 2^x$ là đồ thị của $y = 2^x$ tịnh tiến sang trái khoảng 1,585.
:::

Vậy mọi đường cong $y = a \cdot b^x$ với $a > 0$ và cùng một cơ số $b$ đều có cùng một hình dạng: mỗi đường là một phép tịnh tiến theo phương ngang của $y = b^x$. Điều này không đúng với parabol: $y = 2x^2$ hẹp hơn $y = x^2$, và không có phép tịnh tiến nào biến đường này thành đường kia.

## Phép đối xứng

::: proposition prop:expf-mirrors (Hai phép đối xứng)
Cho $b > 0$ với $b \ne 1$.

1. Đồ thị của $y = b^{-x}$ là ảnh của đồ thị $y = b^x$ qua phép đối xứng trục $y$, và $b^{-x} = \left(\frac{1}{b}\right)^x$.
2. Đồ thị của $y = -b^x$ là ảnh của đồ thị $y = b^x$ qua phép đối xứng trục $x$. Tập giá trị của nó là tập tất cả các số âm.
:::

::: proof
Với phần 1, [[reflection-y-axis|phép đối xứng qua trục tung]] biến đồ thị của $f$ thành đồ thị của $y = f(-x)$ (@thm:tr-mirror-y). Theo quy tắc lũy thừa của lũy thừa, $b^{-x} = \left(b^{-1}\right)^x = \left(\frac{1}{b}\right)^x$. Với phần 2, [[reflection-x-axis|phép đối xứng qua trục hoành]] biến đồ thị của $f$ thành đồ thị của $y = -f(x)$ (@thm:tr-mirror-x). Các giá trị $-b^x$ là số đối của các số dương, nên chúng lấp đầy tập các số âm.
:::

Vậy các hàm số có cơ số giữa 0 và 1 không phải là một họ mới: $0.5^x$ là $2^x$ nhìn qua một tấm gương. Một hàm số như $y = -2^x$ không phải là hàm số mũ theo định nghĩa của ta, nhưng nó là một hàm số mũ đã được dịch chuyển.

## Lên và xuống: một tiệm cận mới

Đồ thị của $y = b^x + k$ là đồ thị của $y = b^x$ tịnh tiến lên trên $k$ đơn vị. Mọi điểm đều dịch chuyển, và tiệm cận dịch chuyển theo: nó trở thành đường thẳng $y = k$. Tập giá trị trở thành tập tất cả các $y > k$.

::: example ex:expf-sketch
Phác họa đồ thị của $y = 3 - 2^{x - 1}$, và tìm tiệm cận, tập giá trị và các giao điểm với hai trục của nó.

Dựng nó bằng ba phép dịch chuyển từ $y = 2^x$. Tịnh tiến sang phải 1 đơn vị để được $y = 2^{x - 1}$. Lấy đối xứng qua trục $x$ để được $y = -2^{x - 1}$. Tịnh tiến lên trên 3 đơn vị để được $y = 3 - 2^{x - 1}$.

Hai phép đầu giữ nguyên tiệm cận $y = 0$, vì một phép tịnh tiến theo phương ngang và một phép đối xứng qua trục $x$ để đường thẳng này nằm yên. Phép cuối đưa nó tới $y = 3$, ở đầu bên trái. Tập giá trị là tất cả các $y < 3$. Tại $x = 0$ ta được $y = 3 - \frac{1}{2} = \frac{5}{2}$. Đồ thị cắt trục $x$ tại chỗ $2^{x - 1} = 3$; theo @thm:expf-range có đúng một $x$ như vậy. Vì $2^1 = 2 < 3 < 4 = 2^2$, ta được $1 < x - 1 < 2$, nên $2 < x < 3$. Máy tính cho $x \approx 2.585$. @fig:expf-sketch cho thấy ba phép dịch chuyển.
:::

::: figure fig:expf-sketch {fig=s18-expf-sketch width=0.92}
Ba phép dịch chuyển của @ex:expf-sketch. (a) $y = 2^x$ và $y = 2^{x - 1}$, lệch sang phải một đơn vị. (b) Ảnh đối xứng $y = -2^{x - 1}$. (c) Đồ thị cuối cùng $y = 3 - 2^{x - 1}$, với tiệm cận $y = 3$, giao điểm $\left(0, \frac{5}{2}\right)$ với trục tung và nghiệm gần $2.585$.
:::

::: pitfall pit:expf-asymptote (Tiệm cận vẫn ở 0)
Lan vẽ $y = 2^x - 4$ và để đường cong tiến gần trục $x$ ở bên trái, như với $2^x$. Nhưng mọi điểm đã dịch xuống dưới 4 đơn vị, và tiệm cận cũng vậy: nó là đường thẳng $y = -4$. Đường cong cắt trục $x$ tại $x = 2$, chỗ $2^x = 4$. Hãy luôn dịch chuyển tiệm cận cùng với đồ thị.
:::

## Co giãn theo phương ngang đổi cơ số

Một [[horizontal-stretch|phép co giãn theo phương ngang]] cũng không cho gì mới. Theo quy tắc lũy thừa của lũy thừa, $b^{cx} = \left(b^c\right)^x$. Vậy đồ thị của $y = 2^{x/2}$ là đồ thị của $y = 2^x$ giãn theo phương ngang với hệ số 2, và nó cũng là hàm số mũ với cơ số $2^{1/2} = \sqrt{2}$. Trong @fig:expf-family, đường cong cho cơ số 5 không phải là một hình dạng mới: nó là đường cong cho cơ số 2 bị nén theo phương ngang.

::: proposition prop:expf-all-bases (Một hình dạng cho mọi cơ số)
Cho $b > 1$. Có đúng một số $c > 0$ với $2^c = b$, và khi đó $b^x = 2^{cx}$ với mọi $x$. Vậy đồ thị của $y = b^x$ là đồ thị của $y = 2^x$ qua một phép co giãn theo phương ngang với hệ số $\frac{1}{c}$.
:::

::: proof
Theo @thm:expf-range có đúng một số thực $c$ với $2^c = b$. Vì $b > 1 = 2^0$ và $2^x$ đồng biến, nên $c > 0$. Theo quy tắc lũy thừa của lũy thừa, $b^x = \left(2^c\right)^x = 2^{cx}$. Theo S17, $y = f(cx)$ là đồ thị của $y = f(x)$ co giãn theo phương ngang với hệ số $\frac{1}{c}$ (@thm:tr-horizontal-stretch).
:::

::: check chk:expf-moving
1. Viết $y = 5 \cdot 3^x$ dưới dạng $y = 3^{x + h}$. Số $h$ nằm giữa hai số tự nhiên nào?
2. Cho biết tiệm cận và tập giá trị của $y = 2^{x + 3} - 1$, và giao điểm của nó với trục $y$.
3. Phép dịch chuyển nào biến đồ thị của $y = 4^x$ thành đồ thị của $y = \left(\frac{1}{4}\right)^x$? Và thành đồ thị của $y = 2^x$?
4. Mô tả đồ thị của $y = 1 - \left(\frac{1}{2}\right)^x$: tiệm cận, tập giá trị và điểm nó cắt trục $x$.
:::
