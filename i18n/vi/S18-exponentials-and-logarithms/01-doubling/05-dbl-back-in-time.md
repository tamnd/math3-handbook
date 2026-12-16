---
title: "Ngược dòng thời gian"
source: content/S18-exponentials-and-logarithms/01-doubling/05-dbl-back-in-time.md
source_hash: "39192af1"
translator: agent
reviewed_by: ""
---

Một đám vi khuẩn hiện có 1000 tế bào, và nó nhân đôi mỗi giờ. Sau 3 giờ nó có $1000 \cdot 2^3 = 8000$ tế bào. Cách đây 3 giờ nó có bao nhiêu tế bào?

## Các bước âm

Lùi lại một giờ là hoàn tác một lần nhân đôi, nên số tế bào giảm một nửa. Cách đây một giờ có 500 tế bào, cách đây hai giờ có 250, và cách đây ba giờ có 125. Với [[negative-exponent]] của S15 (@def:exp-negative), số tế bào cách đây ba giờ là
$$ 1000 \cdot 2^{-3} = 1000 \cdot \frac18 = 125. $$
Vậy quy tắc $1000 \cdot 2^t$ cũng đúng cho quá khứ, với $t$ âm (@fig:dbl-timeline).

::: figure fig:dbl-timeline {fig=s18-dbl-timeline width=0.95}
Một trục thời gian tính bằng giờ, với $t = 0$ là hiện tại. Phía trên mỗi giờ là số tế bào $1000 \cdot 2^t$ của đám vi khuẩn: 125, 250, 500 trong quá khứ, 1000 ở hiện tại, và 2000, 4000, 8000 trong tương lai. Mỗi bước sang phải nhân đôi số tế bào, và mỗi bước sang trái chia đôi nó.
:::

::: proposition prop:dbl-all-integers (Sự tăng tại mọi thời điểm nguyên)
Cho $a > 0$ và $b > 0$, và đặt $Q(t) = a \cdot b^t$ với mọi số nguyên $t$. Khi đó:

1. $Q(t + 1) = b \cdot Q(t)$ với mọi số nguyên $t$, dương, bằng không hay âm;
2. $Q(s + t) = Q(s) \cdot b^t$ với mọi số nguyên $s$ và $t$.
:::

::: proof
Các quy tắc tính lũy thừa đúng với mọi số mũ nguyên (@thm:exp-laws-integers). Vậy $b^{t+1} = b^t \cdot b$, và $Q(t + 1) = a \cdot b^t \cdot b = b \cdot Q(t)$. Cũng vậy, $b^{s+t} = b^s \cdot b^t$ cho $Q(s + t) = a \cdot b^s \cdot b^t = Q(s) \cdot b^t$.
:::

Phần 2 nói rằng thời điểm ta bắt đầu không quan trọng. Từ một thời điểm $s$ bất kỳ, sau thêm $t$ bước, đại lượng được nhân với $b^t$. Quy tắc tính lũy thừa $b^{s+t} = b^s b^t$ là một quy luật của sự tăng: tăng trong $s$ bước rồi tăng tiếp trong $t$ bước cũng là tăng trong $s + t$ bước.

## Suy giảm là sự tăng chạy ngược

Chia đôi là nhân đôi chạy ngược. Bằng ký hiệu, $\left(\frac12\right)^t = \frac{1}{2^t} = 2^{-t}$. Tổng quát, $\left(\frac1b\right)^t = b^{-t}$ với mọi số nguyên $t$. Vậy các giá trị của một sự suy giảm với hệ số $\frac1b$ là các giá trị của một sự tăng với hệ số $b$, đọc từ phải sang trái (@fig:dbl-mirror).

::: figure fig:dbl-mirror {fig=s18-dbl-mirror width=0.8}
Các điểm $(t, 2^t)$ và $\left(t, \left(\frac12\right)^t\right)$ với $t = -3, \dots, 3$. Mỗi tập điểm là ảnh đối xứng của tập kia qua trục thẳng đứng, vì $\left(\frac12\right)^t = 2^{-t}$. Cả hai đều đi qua $(0, 1)$.
:::

## Thay đổi bước

Một đám vi khuẩn nhân đôi sau mỗi 20 phút. Trong một giờ có ba bước 20 phút, nên hệ số mỗi giờ là $2^3 = 8$. Trong một ngày 24 giờ có 72 bước, nên hệ số mỗi ngày là $2^{72} \approx 4.7 \times 10^{21}$. Một bước dài hơn có hệ số $b^k$, theo quy tắc $\left(b^k\right)^n = b^{kn}$ (@fig:dbl-steps).

::: figure fig:dbl-steps {fig=s18-dbl-steps width=0.9}
Một giờ gồm ba bước 20 phút. Mỗi bước ngắn nhân với 2, nên cả giờ nhân với $2 \cdot 2 \cdot 2 = 8$. Phía dưới là câu hỏi cho một bước 10 phút: hệ số nào, dùng hai lần, cho 2?
:::

::: example ex:dbl-decade
Một thị trấn tăng 3 % mỗi năm. Nó tăng theo hệ số nào trong 10 năm? Trong 30 năm?

Hệ số mỗi năm là $1.03$. Hệ số của 10 năm là $1.03^{10} \approx 1.344$, một mức tăng khoảng 34 %. Hệ số của 30 năm là $1.03^{30} = \left(1.03^{10}\right)^3 \approx 1.344^3 \approx 2.43$. Trong 30 năm số dân thị trấn tăng hơn gấp đôi.
:::

Bây giờ hãy đi theo chiều ngược lại. Một đám vi khuẩn tăng theo hệ số 8 mỗi giờ. Hệ số của nó cho mỗi 20 phút là bao nhiêu? Đó là một số $c$ với $c^3 = 8$, nên $c = 2$. Hệ số của nó cho mỗi 10 phút là bao nhiêu? Một số $c$ với $c^6 = 8$, tức là $c^2 = 2$. Vậy $c = \sqrt2 \approx 1.414$, căn bậc hai của S15. Còn hệ số cho mỗi phút? Ta cần một số $c$ với $c^{60} = 8$, hay $c^{20} = 2$. Chương 2 đặt tên cho số này, căn $\sqrt[20]{2}$, và viết nó dưới dạng một lũy thừa: $2^{1/20}$.

::: pitfall pit:dbl-divide-factor (Đừng chia hệ số)
“Hệ số mỗi giờ là 8, nên hệ số cho mỗi 20 phút là $\frac83$.” Điều này sai: ba bước với hệ số $\frac83$ cho $\left(\frac83\right)^3 \approx 19$, chứ không phải 8. Hệ số của các bước nhân với nhau, nên một bước dài một phần ba giờ có hệ số mà lập phương của nó bằng 8. Chia thời gian là chia số mũ, chứ không phải chia hệ số.
:::

::: check chk:dbl-back-in-time
1. Một đại lượng hiện bằng 640 và nhân đôi mỗi năm. Cách đây 4 năm nó bằng bao nhiêu?
2. Hãy viết $\left(\frac13\right)^{-2}$ và $3^{-2}$ dưới dạng phân số hoặc số tự nhiên.
3. Một giá tiền tăng 2 % mỗi tháng. Hãy viết hệ số của nó cho một năm 12 tháng, và tính hệ số đó với ba chữ số thập phân.
4. Một đám vi khuẩn tăng gấp ba sau mỗi 30 phút. Hệ số của nó cho mỗi 2 giờ là bao nhiêu? Cho mỗi 15 phút?
:::
