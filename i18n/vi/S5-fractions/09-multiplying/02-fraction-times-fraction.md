---
title: "Nhân phân số với phân số"
source: content/S5-fractions/09-multiplying/02-fraction-times-fraction.md
source_hash: "c974ff71"
translator: agent
reviewed_by: ""
---

Bây giờ ta nhân các phân số không phải là phân số đơn vị. Hãy tìm $\frac{2}{3}$ của $\frac{4}{5}$.

## Mô hình diện tích trong ba bước

Hãy nhìn @fig:mul-area-steps. Ta dùng một hình vuông làm một cái nguyên.

1. Ở (a), cắt hình vuông thành 5 cột bằng nhau. Tô màu 4 cột. Đó là $\frac{4}{5}$.
2. Ở (b), cắt ngang cả hình vuông thành 3 hàng bằng nhau. Gạch chéo 2 hàng trên của các cột tô màu. Đó là $\frac{2}{3}$ của phần tô màu.
3. Ở (c), hãy đếm. Hình vuông có $3 \times 5 = 15$ ô bằng nhau. Các ô vừa được tô màu vừa được gạch chéo là $2 \times 4 = 8$ ô.

::: figure fig:mul-area-steps {fig=s5-mul-area-steps width=0.95}
$\frac{2}{3}$ của $\frac{4}{5}$. (a) Tô màu $\frac{4}{5}$. (b) Cắt thành 3 hàng và gạch chéo 2 hàng của phần tô màu. (c) 8 trong 15 ô thuộc cả hai.
:::

Vậy $\frac{2}{3} \times \frac{4}{5} = \frac{8}{15}$. Tử số 8 là $2 \times 4$. Mẫu số 15 là $3 \times 5$.

Hình này là mô hình diện tích. Hình vuông có cạnh 1, nên diện tích của nó là 1. Kết quả là diện tích của một hình chữ nhật rộng $\frac{4}{5}$ và cao $\frac{2}{3}$.

::: proposition prop:mul-fractions (Nhân hai phân số)
Với các phân số $\frac{a}{b}$ và $\frac{c}{d}$,
$$\frac{a}{b} \times \frac{c}{d} = \frac{a \times c}{b \times d}.$$
Nhân các tử số với nhau, và nhân các mẫu số với nhau.
:::

::: proof (Vì sao lại như vậy)
Dùng mô hình diện tích của @fig:mul-area-steps. Cắt một hình vuông thành $d$ cột bằng nhau và tô màu $c$ cột. Đó là $\frac{c}{d}$. Cắt ngang cả hình vuông thành $b$ hàng bằng nhau. Bây giờ hình vuông có $b \times d$ ô bằng nhau, nên mỗi ô là $\frac{1}{b \times d}$. Lấy $a$ trong $b$ hàng ở các cột tô màu. Các ô này tạo thành $a$ hàng, mỗi hàng $c$ ô, tức là $a \times c$ ô. Vậy $\frac{a}{b}$ của $\frac{c}{d}$ là $\frac{a \times c}{b \times d}$.
:::

Quy tắc này cũng đúng với số tự nhiên. Một số tự nhiên $n$ là $\frac{n}{1}$, nên $3 \times \frac{2}{5} = \frac{3}{1} \times \frac{2}{5} = \frac{6}{5}$. Đây là kết quả của Chương 8.

::: example ex:mul-three-quarters-five-sixths (Ba phần tư của năm phần sáu)
Tìm $\frac{3}{4} \times \frac{5}{6}$. Nhân các tử số: $3 \times 5 = 15$. Nhân các mẫu số: $4 \times 6 = 24$. Vậy tích là $\frac{15}{24}$. Cả 15 và 24 đều chia hết cho 3, nên $\frac{15}{24} = \frac{5}{8}$ dưới dạng tối giản.
:::

## Thứ tự không quan trọng

$\frac{2}{3}$ của $\frac{4}{5}$ có bằng $\frac{4}{5}$ của $\frac{2}{3}$ không? Hãy nhìn @fig:mul-two-orders. Ở (a), hình vuông cho thấy $\frac{2}{3}$ của $\frac{4}{5}$, như trong @fig:mul-area-steps. Ở (b), ta đổi thứ tự: tô màu $\frac{2}{3}$ hình vuông theo cột, và gạch chéo $\frac{4}{5}$ của phần đó theo hàng. Cả hai hình vuông đều có 15 ô bằng nhau, và cả hai đều có 8 ô vừa tô màu vừa gạch chéo.

::: figure fig:mul-two-orders {fig=s5-mul-two-orders width=0.85}
(a) $\frac{2}{3}$ của $\frac{4}{5}$. (b) $\frac{4}{5}$ của $\frac{2}{3}$. Mỗi hình vuông có 8 trong 15 ô thuộc cả hai.
:::

Quy tắc cũng nói như vậy: $2 \times 4 = 4 \times 2$ và $3 \times 5 = 5 \times 3$. Vậy $\frac{2}{3} \times \frac{4}{5} = \frac{4}{5} \times \frac{2}{3}$. Giống như với số tự nhiên, bạn có thể nhân các phân số theo thứ tự nào cũng được. Hãy chọn thứ tự dễ hơn với bạn. Ví dụ, $\frac{3}{4}$ của $\frac{1}{2}$ cũng là $\frac{1}{2}$ của $\frac{3}{4}$, và một nửa của ba phần tư thì dễ thấy: đó là ba phần tám.

## Một dải ruy băng

Lan có $\frac{3}{4}$ m ruy băng. Lan dùng $\frac{2}{3}$ dải ruy băng đó để gói một món quà. Phần đó dài bao nhiêu? Hãy nhìn @fig:mul-ribbon. Một mét được cắt thành 4 phần tư, và Lan có 3 phần. Hai phần ba của 3 phần tư là 2 phần tư.

::: figure fig:mul-ribbon {fig=s5-mul-ribbon width=0.95}
Một mét chia thành các phần tư. Dải ruy băng của Lan là 3 phần tư tô màu. Hai phần ba của nó, tức là 2 phần tư gạch chéo, là $\frac{1}{2}$ m.
:::

Vậy Lan dùng $\frac{2}{4} = \frac{1}{2}$ m. Theo quy tắc: $\frac{2}{3} \times \frac{3}{4} = \frac{6}{12} = \frac{1}{2}$. Hình vẽ và quy tắc cho cùng một kết quả.

::: example ex:mul-garden (Một luống vườn)
Một khu vườn là hình vuông 1 m nhân 1 m. Ben trồng đậu trên một phần dài $\frac{3}{5}$ m và rộng $\frac{1}{2}$ m. Diện tích phần trồng đậu là bao nhiêu? Diện tích là $\frac{3}{5} \times \frac{1}{2} = \frac{3}{10}$ mét vuông.
:::

::: pitfall pit:mul-common-denominator (Không cần mẫu số chung)
Để cộng $\frac{2}{3} + \frac{4}{5}$, bạn cần một mẫu số chung (Chương 6). Để nhân, bạn không cần. Một số người đọc đổi $\frac{2}{3} \times \frac{4}{5}$ thành $\frac{10}{15} \times \frac{12}{15}$ rồi viết $\frac{120}{15}$. Như vậy là sai. Hãy nhân các tử số và các mẫu số của các phân số như chúng đang có.
:::

::: check chk:mul-fraction-times
1. Tìm $\frac{2}{3} \times \frac{2}{5}$. Hãy vẽ mô hình diện tích.
2. Tìm $\frac{3}{4}$ của $\frac{3}{4}$.
3. Một hình chữ nhật dài $\frac{5}{6}$ m và rộng $\frac{1}{3}$ m. Diện tích của nó là bao nhiêu?
:::
