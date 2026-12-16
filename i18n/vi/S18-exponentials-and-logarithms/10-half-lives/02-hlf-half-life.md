---
title: Chu kỳ bán rã
source: content/S18-exponentials-and-logarithms/10-half-lives/02-hlf-half-life.md
source_hash: "9ada0958"
translator: agent
reviewed_by: ""
---

Một đại lượng thể hiện sự [[exponential-decay|suy giảm theo hàm mũ]] có [[decay-factor|hệ số giảm]] $b$ nằm giữa 0 và 1. Nó không nhân đôi. Nó giảm một nửa, và với cùng lập luận như trong @sec:hlf-doubling-time, nó giảm một nửa trong cùng một khoảng thời gian từ mọi thời điểm bắt đầu.

## Giảm một nửa từ mọi thời điểm bắt đầu

::: theorem thm:hlf-half-life (Chu kỳ bán rã)
Cho $Q(t) = a \cdot b^t$ với $a > 0$ và $0 < b < 1$. Có đúng một số $H > 0$ sao cho $Q(t + H) = \frac12 Q(t)$ với mọi số thực $t$. Số đó là
$$ H = \log_b \tfrac12 = \frac{\log 2}{\log \frac1b} = \frac{\ln 2}{\ln \frac1b}, \qquad \text{và} \qquad Q(t) = a \left(\tfrac12\right)^{t/H}. $$
:::

::: proof
Như trong chứng minh của @thm:hlf-doubling, $Q(t + s) = Q(t) \, b^s$ và $Q(t) > 0$. Vậy $Q(t + s) = \frac12 Q(t)$ khi và chỉ khi $b^s = \frac12$, một điều kiện không chứa $t$. Theo @thm:xeq-solve nghiệm duy nhất của nó là $s = \log_b \frac12$, và $s > 0$ vì $x \mapsto b^x$ nghịch biến và $\frac12 < 1 = b^0$. Theo công thức đổi cơ số và quy tắc nghịch đảo, $\log_b \frac12 = \frac{\log \frac12}{\log b} = \frac{-\log 2}{-\log \frac1b} = \frac{\log 2}{\log \frac1b}$. Cuối cùng, $b^H = \frac12$ cho $b = \left(\frac12\right)^{1/H}$, nên $b^t = \left(\frac12\right)^{t/H}$.
:::

::: definition def:hlf-half-life (Chu kỳ bán rã)
**Chu kỳ bán rã** của một mô hình hàm mũ giảm $Q(t) = a \cdot b^t$ là số $H = \log_b \frac12$. Trong mỗi khoảng thời gian có độ dài $H$, đại lượng giảm còn một nửa.
:::

Sau một chu kỳ bán rã, còn lại một nửa lượng ban đầu. Sau hai chu kỳ bán rã, còn lại một phần tư, sau ba chu kỳ, một phần tám, và sau $n$ chu kỳ, phần $\frac{1}{2^n}$. @fig:hlf-halves cho thấy các bước giảm một nửa của iot-131, một loại nguyên tử mà các bác sĩ dùng để chữa các bệnh của tuyến giáp. Chu kỳ bán rã của nó khoảng 8,02 ngày.

::: figure fig:hlf-halves {fig=s18-hlf-halves width=0.7}
Khối lượng của 80 mg iot-131, với chu kỳ bán rã 8,02 ngày. Sau 8,02; 16,04; 24,06 và 32,08 ngày, còn lại các khối lượng 40, 20, 10 và 5 mg. Đồ thị tiến gần tới 0 nhưng không bao giờ chạm tới.
:::

::: pitfall pit:hlf-twice (Hai chu kỳ bán rã không làm mất hết)
“Chu kỳ bán rã là 8 ngày, nên sau 16 ngày không còn gì cả.” Điều này sai. 8 ngày thứ hai làm mất một nửa phần còn lại, nên còn lại một phần tư. Một mô hình hàm mũ không bao giờ đạt tới 0, vì $b^t > 0$.
:::

## Thuốc trong cơ thể

Trong Chương 1, một bệnh nhân có 200 mg thuốc trong máu, và cơ thể đào thải 30 % mỗi giờ (@ex:dbl-medicine). Lượng thuốc sau $t$ giờ là $200 \cdot 0.7^t$. Chu kỳ bán rã của nó là
$$ H = \frac{\log 2}{\log \frac{1}{0.7}} \approx \frac{0.30103}{0.15490} \approx 1.94 \text{ giờ}. $$

::: pitfall pit:hlf-linear (Chu kỳ bán rã không phải là một phép chia)
“Mỗi giờ mất 30 %, nên 50 % mất trong $\frac{50}{30} \approx 1.67$ giờ.” Lập luận này coi sự suy giảm là tuyến tính. Cơ thể đào thải 30 % của phần còn lại, và phần còn lại nhỏ dần. Sau 1,67 giờ, còn lại $0.7^{1.67} \approx 0.55$ lượng thuốc, nhiều hơn một nửa. Chu kỳ bán rã đúng, 1,94 giờ, dài hơn.
:::

Một bác sĩ cho dùng một loại thuốc nhiều lần, để lượng thuốc trong cơ thể luôn đủ cao. Điều gì xảy ra khi mỗi liều đến sau liều trước một chu kỳ bán rã?

::: proposition prop:hlf-doses (Các liều tại mỗi chu kỳ bán rã)
Một bệnh nhân uống một liều $D$ của một loại thuốc vào các thời điểm $0, H, 2H, \ldots$, với $H$ là chu kỳ bán rã của thuốc. Ngay sau liều thứ $n$, lượng thuốc trong cơ thể là
$$ A_n = D\left(2 - \frac{1}{2^{n-1}}\right) < 2D. $$
:::

::: proof
Ta quy nạp theo $n$. Ngay sau liều thứ nhất, $A_1 = D = D(2 - 1)$. Giả sử công thức đúng với $n$. Trong một chu kỳ bán rã lượng $A_n$ giảm còn $\frac12 A_n$, rồi liều tiếp theo cộng thêm $D$:
$$ A_{n+1} = \frac12 D\left(2 - \frac{1}{2^{n-1}}\right) + D = D - \frac{D}{2^n} + D = D\left(2 - \frac{1}{2^n}\right). $$
Đây là công thức với $n + 1$. Vì $\frac{1}{2^{n-1}} > 0$, mọi $A_n$ đều nhỏ hơn $2D$.
:::

Vậy lượng thuốc tăng dần về phía $2D$ nhưng không bao giờ đạt tới, và ngay trước mỗi liều nó nhỏ hơn $D$ một chút (@fig:hlf-doses). Một liều đầu tiên $2D$ đưa bệnh nhân lên mức cao ngay lập tức.

::: figure fig:hlf-doses {fig=s18-hlf-doses width=0.75}
Các liều 100 mg cứ mỗi 6 giờ của một loại thuốc có chu kỳ bán rã 6 giờ. Ngay sau các liều, các lượng thuốc là 100; 150; 175; 187,5 và 193,75 mg. Chúng tiến gần tới mức nét đứt 200 mg.
:::

## Các nguyên tử phóng xạ

Một nguyên tử phóng xạ có thể vỡ ra vào bất kỳ lúc nào và trở thành một nguyên tử của một nguyên tố khác. Trong một mẫu lớn, cùng một tỉ lệ nguyên tử vỡ ra trong mỗi giây, nên số nguyên tử tuân theo một mô hình hàm mũ. Chu kỳ bán rã là khoảng thời gian trong đó một nửa số nguyên tử vỡ ra. @fig:hlf-atoms cho thấy một mẫu gồm 64 nguyên tử qua ba chu kỳ bán rã.

::: figure fig:hlf-atoms {fig=s18-hlf-atoms width=0.85}
Một mẫu gồm 64 nguyên tử phóng xạ. Sau mỗi chu kỳ bán rã, một nửa số nguyên tử còn lại (màu trắng) đã biến thành nguyên tử của một nguyên tố khác (màu xám): còn lại 64, 32, 16 và 8. Trong một mẫu thật các số đếm gần với các số này, chứ không bằng đúng.
:::

Xesi-137, từ tai nạn ở Chernobyl năm 1986, có chu kỳ bán rã 30,1 năm. Năm 2026, sau 40 năm, phần $\left(\frac12\right)^{40/30.1} \approx 0.40$ của nó vẫn còn đó.

Một mô hình với [[natural-exponential|hàm mũ tự nhiên]] $Q(t) = a\,e^{-kt}$, $k > 0$, có $b = e^{-k}$, nên chu kỳ bán rã của nó là $H = \frac{\ln 2}{k}$. Các nhà vật lý gọi $k$ là hằng số phân rã.

::: check chk:hlf-half-life
1. Tìm chu kỳ bán rã của $Q(t) = 50 \cdot 0.9^t$, với $t$ tính bằng giờ.
2. Một mẫu 80 mg iot-131 nằm trong kho 40 ngày. Còn lại bao nhiêu iot-131?
3. Một loại thuốc có chu kỳ bán rã 4 giờ. Sau 1 ngày còn lại phần nào của một liều?
4. Với các liều của @prop:hlf-doses, cần bao nhiêu liều trước khi lượng thuốc lớn hơn $1.99\,D$?
:::
