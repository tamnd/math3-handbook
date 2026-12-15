---
title: "Chia bằng cách nhân"
source: content/S5-fractions/10-dividing/04-multiply-by-reciprocal.md
source_hash: "0071d521"
translator: agent
reviewed_by: ""
---

Bây giờ ta đã có mọi phần của một quy tắc để chia cho một phân số bất kì.

## Hai bước

Trong 2 có bao nhiêu lần $\frac{2}{3}$? Hãy nhìn @fig:fdiv-two-steps.

1. Trước hết hãy đếm các phần ba trong 2. Mỗi cái nguyên có 3 phần ba, nên 2 có $2 \times 3 = 6$ phần ba.
2. Rồi xếp các phần ba thành nhóm, mỗi nhóm 2 phần ba. Có $6 \div 2 = 3$ nhóm.

::: figure fig:fdiv-two-steps {fig=s5-div-two-steps width=0.9}
Hai cái nguyên là 6 phần ba. Xếp thành các nhóm 2 phần ba, chúng tạo thành 3 nhóm.
:::

Vậy $2 \div \frac{2}{3} = 3$. Hãy nhìn hai bước. Ta đã nhân với 3, rồi chia cho 2. Điều đó giống như nhân với $\frac{3}{2}$, số nghịch đảo của $\frac{2}{3}$:

$$2 \div \frac{2}{3} = 2 \times \frac{3}{2} = 3.$$

::: proposition prop:fdiv-invert-multiply (Chia bằng cách nhân với số nghịch đảo)
Với một số $p$ và một phân số $\frac{a}{b}$ có $a$ và $b$ khác 0,
$$p \div \frac{a}{b} = p \times \frac{b}{a}.$$
:::

::: proof (Vì sao lại như vậy)
$p \div \frac{a}{b}$ hỏi trong $p$ có bao nhiêu nhóm $a$ phần cỡ $\frac{1}{b}$. Bước 1: $p$ là $p \times b$ phần cỡ $\frac{1}{b}$, vì mỗi cái nguyên là $b$ phần. Bước 2: các nhóm $a$ phần tạo thành $(p \times b) \div a$ nhóm. Nhân với $b$ rồi chia cho $a$ là nhân với $\frac{b}{a}$, như ở Chương 8. Vậy kết quả là $p \times \frac{b}{a}$. @fig:fdiv-two-steps cho thấy hai bước với $p = 2$ và $\frac{a}{b} = \frac{2}{3}$.
:::

Nói ngắn gọn: để chia cho một phân số, hãy nhân với số nghịch đảo của nó. Số thứ nhất giữ nguyên. Chỉ số thứ hai, số mà ta chia cho, được lật ngược.

::: example ex:fdiv-fraction-by-fraction (Phân số chia cho phân số)
Tìm $\frac{3}{5} \div \frac{3}{10}$. Nhân với số nghịch đảo: $\frac{3}{5} \times \frac{10}{3} = \frac{30}{15} = 2$. Kiểm tra bằng cách dùng cùng mẫu số: $\frac{3}{5} = \frac{6}{10}$, và $\frac{6}{10} \div \frac{3}{10} = 6 \div 3 = 2$.
:::

## Một bài toán cho một phép chia

Trong một nghiên cứu về giáo viên, Liping Ma đã đề nghị họ tính $1\frac{3}{4} \div \frac{1}{2}$ và đặt một bài toán cho phép chia đó [@ma1999, Chapter 3]. Nhiều người tìm ra kết quả bằng quy tắc. Nhưng nhiều bài toán của họ là bài toán cho một phép chia khác, như "chia $1\frac{3}{4}$ cái bánh pizza cho 2 người". Bài toán đó là $1\frac{3}{4} \div 2$.

Một bài toán đúng hỏi trong $1\frac{3}{4}$ có bao nhiêu nửa. Ví dụ: "Kim có $1\frac{3}{4}$ kg gạo. Kim cho $\frac{1}{2}$ kg vào mỗi túi. Kim đổ đầy được bao nhiêu túi?" Hãy nhìn @fig:fdiv-ma. Mỗi nửa là 2 phần tư. Có 3 nửa đủ, và còn lại 1 phần tư. Phần tư đó là một nửa của một nửa.

::: figure fig:fdiv-ma {fig=s5-div-ma width=0.9}
$1\frac{3}{4}$ chia thành các nửa: 3 nửa và $\frac{1}{2}$ của một nửa.
:::

Vậy Kim đổ đầy 3 túi, và túi thứ tư đầy một nửa. Kết quả là $3\frac{1}{2}$. Theo quy tắc:

$$1\tfrac{3}{4} \div \frac{1}{2} = \frac{7}{4} \times \frac{2}{1} = \frac{14}{4} = 3\tfrac{1}{2}.$$

::: example ex:fdiv-mixed-by-mixed (Hỗn số chia cho hỗn số)
Kim có $2\frac{1}{2}$ l nước. Một chai chứa $1\frac{2}{3}$ l. Kim rót đầy được bao nhiêu chai? Trước hết hãy viết các hỗn số thành phân số: $2\frac{1}{2} = \frac{5}{2}$ và $1\frac{2}{3} = \frac{5}{3}$. Rồi nhân với số nghịch đảo:
$$\frac{5}{2} \div \frac{5}{3} = \frac{5}{2} \times \frac{3}{5} = \frac{15}{10} = 1\tfrac{1}{2}.$$
Kim rót đầy 1 chai, và chai thứ hai đầy một nửa. Kiểm tra: $1\frac{1}{2} \times 1\frac{2}{3} = \frac{3}{2} \times \frac{5}{3} = \frac{5}{2} = 2\frac{1}{2}$.
:::

## Kết quả có hợp lí không?

Trước khi chia, hãy nghĩ về độ lớn của kết quả.

- Nếu bạn chia cho một số nhỏ hơn 1, thì mỗi cái nguyên chứa vừa nhiều hơn một phần. Kết quả lớn hơn số thứ nhất: $6 \div \frac{2}{3} = 9$.
- Nếu bạn chia cho 1, thì kết quả là số thứ nhất: $6 \div 1 = 6$.
- Nếu bạn chia cho một số lớn hơn 1, thì kết quả nhỏ hơn số thứ nhất: $6 \div \frac{3}{2} = 4$.

Điều này giống như ở Chương 9, vì chia cho $\frac{2}{3}$ là nhân với $\frac{3}{2}$, một số lớn hơn 1. Hãy dùng điều này để kiểm tra bài làm của bạn. Nếu bạn tìm được $6 \div \frac{2}{3} = 4$, thì kết quả quá nhỏ: bạn đã nhân với $\frac{2}{3}$, không phải với số nghịch đảo của nó.

::: pitfall pit:fdiv-flip-wrong (Chỉ lật số chia)
Một số người đọc lật ngược phân số thứ nhất, hoặc lật cả hai phân số. Trong $\frac{2}{3} \div \frac{4}{5}$, hãy giữ $\frac{2}{3}$ và lật $\frac{4}{5}$: $\frac{2}{3} \times \frac{5}{4} = \frac{10}{12} = \frac{5}{6}$. Hãy kiểm tra xem kết quả có hợp lí không: $\frac{4}{5}$ lớn hơn $\frac{2}{3}$ một chút, nên nó vừa trong $\frac{2}{3}$ ít hơn một lần.
:::

::: check chk:fdiv-invert
1. Tìm $3 \div \frac{3}{5}$.
2. Tìm $\frac{5}{6} \div \frac{1}{3}$.
3. Hãy đặt một bài toán cho $2 \div \frac{1}{4}$. Rồi tìm kết quả.
:::
