---
title: "Hàm mũ, lôgarit và sự tăng trưởng có trần"
source: content/S24-precalculus/01-twelve-functions/02-twf-exp-log.md
source_hash: "52150057"
translator: agent
reviewed_by: ""
---

Mục này xét ba hàm số mô tả sự tăng trưởng: $e^x$, $\ln x$ và một hàm số mới tăng dần về phía một mức trần.

## Hàm mũ và lôgarit

Hàm số $e^x$ của S18 xác định với mọi số thực $x$, và các giá trị của nó đều dương. Nó đồng biến trên cả trục số. Đồ thị của nó cắt trục $y$ tại $(0, 1)$, vì $e^0 = 1$, và đi qua $(1, e)$ với $e \approx 2.718$. Ở xa về bên trái, các giá trị tiến gần 0. Ở xa về bên phải, chúng lớn lên không bị chặn, và lớn rất nhanh: $e^{10} \approx 22\,026$.

Lôgarit tự nhiên $\ln x$ là hàm số ngược của $e^x$. Với $x > 0$, số $\ln x$ là số mũ $y$ sao cho $e^y = x$. Vậy $\ln x$ chỉ xác định với $x > 0$, và nó nhận mọi giá trị thực. Đồ thị của nó cắt trục $x$ tại $(1, 0)$, vì $\ln 1 = 0$, và đi qua $(e, 1)$.

::: proposition prop:twf-mirror (Ảnh đối xứng)
Một điểm $(a, b)$ nằm trên đồ thị của $y = e^x$ khi và chỉ khi điểm $(b, a)$ nằm trên đồ thị của $y = \ln x$. Vậy hai đồ thị đối xứng với nhau qua đường thẳng $y = x$.
:::

::: proof
Điểm $(a, b)$ nằm trên đồ thị của $e^x$ khi $b = e^a$. Khi đó $b > 0$, và $a$ là số mũ biến $e$ thành $b$, nên $a = \ln b$. Điều này nói rằng $(b, a)$ nằm trên đồ thị của $\ln x$. Ngược lại, nếu $a = \ln b$ với $b > 0$ thì $e^a = b$ theo định nghĩa của lôgarit. Phép đối xứng qua đường thẳng $y = x$ biến mỗi điểm $(a, b)$ thành $(b, a)$, nên nó biến đồ thị này thành đồ thị kia.
:::

@fig:twf-exp-log vẽ cặp đồ thị này. Mỗi đặc điểm của đồ thị này có một đặc điểm đối xứng trên đồ thị kia. Hàm mũ tiến gần trục $x$ ở bên trái; lôgarit tiến gần trục $y$ từ phía dưới. Hàm mũ lớn lên nhanh ở bên phải, còn lôgarit lớn lên chậm. Để đạt giá trị 10, lôgarit cần $x = e^{10} \approx 22\,026$.

::: figure fig:twf-exp-log {fig=s24-twf-exp-log width=0.6}
Đồ thị của $y = e^x$ và $y = \ln x$ đối xứng với nhau qua đường nét đứt $y = x$. Các điểm $(0, 1)$ và $(1, 0)$ tương ứng với nhau, các điểm $(1, e)$ và $(e, 1)$ cũng vậy.
:::

Không hàm số nào trong hai hàm số này là chẵn hay lẻ. Lôgarit không chẵn không lẻ vì tập xác định của nó không đối xứng qua 0. Hàm mũ không chẵn không lẻ vì $e^{-1} \approx 0.368$ không bằng $e^1$ và cũng không bằng $-e^1$.

::: example ex:twf-exp-fast (Hàm mũ vượt hàm bậc ba)
So sánh $e^x$ và $x^3$. Tại $x = 2$ ta có $e^2 \approx 7.39 < 8$, và tại $x = 4$ ta có $e^4 \approx 54.6 < 64$. Nhưng tại $x = 5$ ta có $e^5 \approx 148.4 > 125$, và tại $x = 10$ ta có $e^{10} \approx 22\,026 > 1000$. Từ $x = 5$ trở đi, hàm mũ luôn dẫn trước. Cuốn N1 *Giải tích* chứng minh rằng $e^x$ cuối cùng sẽ vượt mọi lũy thừa của $x$, dù bậc cao đến đâu. Chương 8 của sách này cho thấy điều đó bằng các bảng số.
:::

## Tăng trưởng có trần

Một tin đồn lan ra trong một trường học có 1000 học sinh. Lúc đầu có một học sinh biết tin. Mỗi ngày, mỗi học sinh đã biết tin lại kể cho những người khác. Ban đầu số học sinh biết tin tăng như một hàm mũ, vì mỗi người nghe mới lại trở thành một người kể mới. Nhưng trường chỉ có 1000 học sinh. Về sau, phần lớn những người mà một người kể gặp đã biết tin rồi, nên sự tăng trưởng chậm lại. Số học sinh biết tin không thể vượt quá 1000.

Không lũy thừa, hàm mũ hay lôgarit nào có dáng điệu như vậy. Ta cần một hàm số lúc đầu tăng như $e^x$ rồi chững lại bên dưới một mức trần.

::: definition def:twf-logistic (Hàm logistic)
**Hàm logistic** là
$$ L(x) = \frac{1}{1 + e^{-x}}. $$
:::

Với mọi $x$, mẫu số $1 + e^{-x}$ lớn hơn 1, nên $L(x)$ xác định và nằm giữa 0 và 1. Tại $x = 0$ ta có $L(0) = \frac{1}{1 + 1} = \frac{1}{2}$. Một vài giá trị:

| $x$ | $-4$ | $-2$ | $-1$ | 0 | 1 | 2 | 4 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $L(x)$ | $0.0180$ | $0.1192$ | $0.2689$ | $0.5$ | $0.7311$ | $0.8808$ | $0.9820$ |

Khi $x$ lớn lên, $e^{-x}$ tiến gần 0, nên $L(x)$ tiến gần $\frac{1}{1 + 0} = 1$. Khi $x$ đi xa về bên trái, $e^{-x}$ lớn lên không bị chặn, nên $L(x)$ tiến gần 0. Các đường thẳng $y = 0$ và $y = 1$ là các tiệm cận ngang của đồ thị, theo nghĩa của S17. Khi $x$ tăng, $e^{-x}$ giảm, mẫu số giảm, và phân số tăng. Vậy $L$ đồng biến trên cả trục số.

::: proposition prop:twf-logistic (Tính đối xứng của hàm logistic)
Với mọi số thực $x$, $L(-x) = 1 - L(x)$. Vậy đồ thị của $L$ biến thành chính nó qua phép quay nửa vòng quanh điểm $(0, \frac{1}{2})$.
:::

::: proof
Nhân tử số và mẫu số của $L(-x) = \frac{1}{1 + e^{x}}$ với $e^{-x}$:
$$ L(-x) = \frac{e^{-x}}{e^{-x} + 1} = \frac{(1 + e^{-x}) - 1}{1 + e^{-x}} = 1 - \frac{1}{1 + e^{-x}} = 1 - L(x). $$
Phép quay nửa vòng quanh $(0, \frac{1}{2})$ biến điểm $(x, y)$ thành $(-x, 1 - y)$. Nếu $y = L(x)$ thì theo đẳng thức trên $1 - y = L(-x)$, nên điểm ảnh lại nằm trên đồ thị.
:::

Vậy hàm logistic không chẵn và không lẻ, nhưng nó có một tính đối xứng riêng: đồ thị của nó trông y như cũ sau phép quay nửa vòng quanh điểm chính giữa. @fig:twf-logistic cho thấy hình chữ S. Với $x$ nhỏ hơn 0 rất nhiều, số hạng $e^{-x}$ lớn hơn 1 rất nhiều, nên $L(x) = \frac{1}{1 + e^{-x}}$ gần bằng $\frac{1}{e^{-x}} = e^x$. Ở xa về bên trái, đường logistic và đường mũ gần như trùng nhau. Mức trần bắt đầu chi phối ở gần $x = 0$.

::: figure fig:twf-logistic {fig=s24-twf-logistic width=0.85}
Hàm logistic $L(x) = \frac{1}{1 + e^{-x}}$ nằm giữa hai tiệm cận $y = 0$ và $y = 1$, và đi qua $(0, \frac{1}{2})$. Đường mảnh $y = e^x$ bám theo nó ở bên trái và rời khỏi nó ở gần $x = -1$.
:::

::: example ex:twf-rumour (Tin đồn)
Một mô hình cho tin đồn là
$$ N(t) = \frac{1000}{1 + 999 e^{-t}}, $$
trong đó $N(t)$ là số học sinh biết tin sau $t$ ngày. Lúc đầu $N(0) = \frac{1000}{1000} = 1$. Một vài giá trị, đã làm tròn:

| $t$ (ngày) | 0 | 2 | 4 | 6 | 8 | 10 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $N(t)$ | 1 | 7.3 | 51.8 | 287.7 | 749.0 | 956.6 | 993.9 |
| $e^t$ | 1 | 7.4 | 54.6 | 403.4 | 2981 | 22026 | 162755 |

Trong bốn ngày đầu, $N(t)$ và $e^t$ gần nhau. Sau đó hàm mũ tăng vọt, còn $N(t)$ chững lại bên dưới 1000. Một nửa trường biết tin khi $999 e^{-t} = 1$, tức là tại $t = \ln 999 \approx 6.9$ ngày. Chương 2 chỉ ra rằng $N(t) = 1000\,L(t - \ln 999)$: đồ thị của $N$ là đồ thị của $L$ tịnh tiến sang phải $\ln 999$ và kéo giãn lên trên theo hệ số 1000.
:::

Các đường logistic mô tả nhiều quá trình tăng lên rồi dừng lại: một quần thể động vật trên một hòn đảo có nguồn thức ăn hạn chế, doanh số của một mẫu điện thoại mới, sự lây lan của một bệnh trong một thị trấn. Trong sinh học, mức trần được gọi là sức chứa của môi trường. Trong mỗi trường hợp, giai đoạn tăng trưởng ban đầu trông giống hàm mũ, và một dự báo lập bằng hàm mũ sẽ vượt quá thực tế.

::: pitfall pit:twf-never-reaches (Không bao giờ chạm tới mức trần)
$L(x) < 1$ với mọi $x$, vì mẫu số $1 + e^{-x}$ luôn lớn hơn 1. Vì vậy câu “hàm logistic đạt 1 tại $x = 10$” là sai, dù $L(10) \approx 0.99995$. Trong mô hình tin đồn, $N(t)$ tiến gần 1000 nhưng không bao giờ bằng 1000. Một trường học thật thì khác: sau vài ngày mọi học sinh đều biết. Mô hình mô tả xu hướng, chứ không mô tả học sinh cuối cùng.
:::

::: check chk:twf-exp-log
1. Giải $e^x = 5$ và $\ln x = -2$. Đánh dấu hai nghiệm trên các đồ thị của @fig:twf-exp-log.
2. Tính $L(3)$ và $L(-3)$ đến bốn chữ số thập phân, và kiểm tra rằng tổng của chúng bằng 1.
3. Chứng minh rằng $L(x) = \frac{e^x}{e^x + 1}$.
4. Trong mô hình tin đồn, sau bao nhiêu ngày thì có 900 học sinh biết tin?
:::
