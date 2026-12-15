---
title: "Phân số âm"
source: content/S10-integers-and-rational-numbers/09-rational-numbers/01-negative-fractions.md
source_hash: "dd779f21"
translator: agent
reviewed_by: ""
---

Vào thứ Hai, mực nước của hồ là $-\tfrac{3}{4}$ mét. Số này nằm ở đâu trên trục số? Hãy bắt đầu với $\tfrac{3}{4}$. Nó ở bên phải 0 ba phần tư, giữa 0 và 1. [[opposite-number|Số đối]] $-\tfrac{3}{4}$ của nó là ảnh đối xứng của nó qua 0. Vậy nó ở bên trái 0 ba phần tư, giữa $-1$ và 0, như @fig:rq-opening cho thấy. Cùng ý tưởng đó giúp ta đặt mọi phân số âm.

::: definition def:rq-negative-fraction (Phân số âm) {lean="none: school language for the opposite of a positive fraction; in Mathlib it is the negation of a positive element of Rat"}
Một phân số âm là số đối của một phân số dương. Với các số tự nhiên $a$ và $b$ mà $a$ và $b$ lớn hơn 0, số $-\tfrac{a}{b}$ là điểm cách 0 một khoảng $\tfrac{a}{b}$, ở bên trái 0.
:::

Vậy $\lvert -\tfrac{a}{b} \rvert = \tfrac{a}{b}$, và $-\tfrac{a}{b} + \tfrac{a}{b} = 0$, như với mọi số và số đối của nó.

::: example ex:rq-negative-fractions (Các phân số âm trên trục số)
1. $-\tfrac{1}{2}$ nằm chính giữa $-1$ và 0.
2. $-\tfrac{5}{2} = -2\tfrac{1}{2}$ nằm chính giữa $-3$ và $-2$. Dưới dạng số thập phân, nó là $-2.5$.
3. $-\tfrac{6}{8} = -\tfrac{3}{4}$, vì $\tfrac{6}{8} = \tfrac{3}{4}$ và các số bằng nhau có các số đối bằng nhau.
4. $-\tfrac{8}{4} = -2$. Một số phân số âm là số nguyên.
:::

::: example ex:rq-negative-fractions-non (Một ví dụ sai)
Leo đặt $-\tfrac{3}{4}$ giữa $-3$ và $-4$, vì bạn ấy thấy các chữ số 3 và 4. Nhưng $\tfrac{3}{4}$ nhỏ hơn 1. Vậy ảnh đối xứng $-\tfrac{3}{4}$ của nó cách 0 chưa đến 1 đơn vị. Nó nằm giữa $-1$ và 0, không nằm giữa $-4$ và $-3$.
:::

## Ba cách viết một phân số âm

Gạch phân số có nghĩa là phép chia. Ở Chương 6 ta đã thấy $\tfrac{-12}{3} = (-12) \div 3 = -4$ và $\tfrac{12}{-3} = 12 \div (-3) = -4$. Điều này cũng đúng với mọi phân số. @fig:rq-share cho thấy $-\tfrac{3}{4}$ theo hai cách. Trên trục phía trên, nó là ba bước $-\tfrac{1}{4}$. Trên trục phía dưới, nó là một trong 4 phần bằng nhau của $-3$, nên nó là $(-3) \div 4$.

::: figure fig:rq-share {fig=s10-rq-share width=0.9}
Phía trên: ba bước $-\tfrac{1}{4}$ kết thúc tại $-\tfrac{3}{4}$. Phía dưới: 4 bước bằng nhau, mỗi bước $-\tfrac{3}{4}$, kết thúc tại $-3$, nên $(-3) \div 4 = -\tfrac{3}{4}$.
:::

::: proposition prop:rq-three-ways (Ba cách viết một phân số âm)
Với các số tự nhiên $a$ và $b$ mà $b$ khác 0,
$$-\frac{a}{b} = \frac{-a}{b} = \frac{a}{-b}, \qquad \frac{-a}{-b} = \frac{a}{b}.$$
:::

::: proof
Phân số $\tfrac{-a}{b}$ có nghĩa là $(-a) \div b$. Ở Chương 6, thương $(-a) \div b$ là số $c$ duy nhất sao cho $c \times b = -a$. Hãy thử $c = -\tfrac{a}{b}$. Một số âm nhân một số dương cho một số âm, nên $(-\tfrac{a}{b}) \times b = -(\tfrac{a}{b} \times b) = -a$. Vậy $c = -\tfrac{a}{b}$ thỏa mãn, và chỉ có một thương. Vậy $\tfrac{-a}{b} = -\tfrac{a}{b}$. Tương tự, $(-\tfrac{a}{b}) \times (-b) = \tfrac{a}{b} \times b = a$, vì hai thừa số âm cho một tích dương. Vậy $\tfrac{a}{-b} = -\tfrac{a}{b}$. Cuối cùng, $\tfrac{a}{b} \times (-b) = -a$, nên $\tfrac{-a}{-b} = \tfrac{a}{b}$.
:::

Vậy một dấu âm có thể chuyển từ phía trước phân số lên tử số hoặc xuống mẫu số. Hai dấu âm trong một phân số triệt tiêu nhau. Trong cuốn sách này, ta đặt dấu âm ở phía trước hoặc ở tử số, và ta giữ cho mẫu số dương.

::: example ex:rq-three-ways (Chuyển dấu âm)
1. $\tfrac{-5}{8} = \tfrac{5}{-8} = -\tfrac{5}{8}$.
2. $\tfrac{-6}{-10} = \tfrac{6}{10} = \tfrac{3}{5}$.
3. $\tfrac{7}{-21} = -\tfrac{7}{21} = -\tfrac{1}{3}$. Để rút gọn, hãy chia cho $\gcd(7, 21) = 7$, như ở Chương 8.
4. $-\tfrac{-2}{3} = \tfrac{2}{3}$, vì số đối của $-\tfrac{2}{3}$ là $\tfrac{2}{3}$.
:::

## Cách làm: đặt một phân số âm lên trục số

::: example ex:rq-method-place (Đặt một phân số âm)
Đặt $-\tfrac{7}{3}$ lên trục số.

Bước 1. Tạm quên dấu, và viết $\tfrac{7}{3}$ thành hỗn số: $7 = 2 \times 3 + 1$, nên $\tfrac{7}{3} = 2\tfrac{1}{3}$.

Bước 2. Đặt $\tfrac{7}{3}$: nó nằm giữa 2 và 3, cách 2 một phần ba quãng đường từ 2 đến 3.

Bước 3. Lấy ảnh đối xứng qua 0. Vậy $-\tfrac{7}{3}$ nằm giữa $-3$ và $-2$, ở một phần ba quãng đường từ $-2$ đến $-3$.

Bước 4. Kiểm tra: $-\tfrac{7}{3} = -2\tfrac{1}{3}$, và $-3 < -2\tfrac{1}{3} < -2$.
:::

::: pitfall pit:rq-mixed (Một hỗn số âm)
Hỗn số $-2\tfrac{1}{3}$ là số đối của $2\tfrac{1}{3}$. Vậy $-2\tfrac{1}{3} = -(2 + \tfrac{1}{3}) = -2 - \tfrac{1}{3}$. Nó không phải là $-2 + \tfrac{1}{3}$, số này bằng $-1\tfrac{2}{3}$. Dấu âm thuộc về cả hỗn số, cả phần nguyên lẫn phần phân số.
:::

::: check chk:rq-negative-fractions
1. $-\tfrac{11}{4}$ nằm giữa hai số nguyên nào? Viết nó thành hỗn số.
2. Viết $\tfrac{9}{-12}$ với dấu âm ở phía trước, dưới dạng tối giản.
3. $\tfrac{-4}{-5}$ là số dương hay số âm?
4. $-1\tfrac{1}{2}$ là số nào: $-\tfrac{1}{2}$ hay $-\tfrac{3}{2}$?
:::
