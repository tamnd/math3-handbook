---
title: "Đa thức và giá trị theo vị trí"
source: content/S15-polynomials-and-quadratic-equations/03-polynomial-arithmetic/05-poly-place-value.md
source_hash: "984d6cd2"
translator: agent
reviewed_by: ""
---

Viết số 3572 theo giá trị của các chữ số ở từng hàng:
$$ 3572 = 3 \cdot 10^3 + 5 \cdot 10^2 + 7 \cdot 10 + 2. $$
Đây là giá trị tại $x = 10$ của đa thức $p(x) = 3x^3 + 5x^2 + 7x + 2$. Các chữ số của số này là các hệ số của đa thức. Vậy mỗi số tự nhiên viết trong hệ thập phân là một đa thức với số 10 ở vị trí của $x$. Trong mục này ta dùng mối liên hệ này theo cả hai chiều: các số giúp ta hiểu các đa thức, và các đa thức giải thích các quy tắc của số học.

## Nhân các số là nhân các đa thức

Ta hãy nhân $12 \cdot 13$ như nhân các đa thức. Các số này là giá trị tại $x = 10$ của $x + 2$ và $x + 3$, và
$$ (x + 2)(x + 3) = x^2 + 5x + 6. $$
Tại $x = 10$, ta được $100 + 50 + 6 = 156$, và đúng là $12 \cdot 13 = 156$. @fig:poly-blocks cho thấy cùng tích này dưới dạng một diện tích. Với $x = 10$, mô hình diện tích của Mục 4 là một hình chữ nhật 12 nhân 13 hình vuông nhỏ, gồm một hình vuông 100, năm dải 10 và sáu hình vuông nhỏ.

::: figure fig:poly-blocks {fig=s15-poly-blocks width=0.7}
Mô hình diện tích cho $(x + 2)(x + 3)$ vẽ với $x = 10$: một hình chữ nhật 12 nhân 13 hình vuông nhỏ. Nó được chia thành một hình vuông $10 \cdot 10 = 100$ (tô màu), $3 + 2 = 5$ dải 10, và $2 \cdot 3 = 6$ hình vuông nhỏ. Vậy $12 \cdot 13 = 100 + 50 + 6 = 156$, là giá trị của $x^2 + 5x + 6$ tại 10.
:::

Vì sao cách này đúng? Giá trị của một tích bằng tích các giá trị. Đây là cơ sở của mọi phép kiểm tra trong mục này, nên ta phát biểu và chứng minh nó.

::: proposition prop:poly-value-product (Giá trị của một tích)
Cho $p$ và $q$ là các đa thức, và cho $r$ là một số. Khi đó giá trị của $p + q$ tại $r$ là $p(r) + q(r)$, và giá trị của $pq$ tại $r$ là $p(r)\,q(r)$.
:::

::: proof
Một đa thức và dạng chuẩn của nó có cùng giá trị tại $r$, vì ta nhận được dạng này từ dạng kia bằng các quy tắc của các số. Vậy ta có thể tính $p + q$ và $pq$ ở dạng bất kì.

Với tổng: thay $r$ vào chỗ $x$ trong tổng của mọi hạng tử của $p$ và $q$. Các hạng tử của $p$ cho $p(r)$ và các hạng tử của $q$ cho $q(r)$. Vậy giá trị của $p + q$ tại $r$ là $p(r) + q(r)$.

Với tích: theo tính chất phân phối, $p(r)\,q(r)$ là tổng các tích của mỗi hạng tử của $p$ tại $r$ với mỗi hạng tử của $q$ tại $r$. Đây là các giá trị tại $r$ của các ô trong bảng cho $pq$. Tổng các ô là $pq$. Vậy giá trị của $pq$ tại $r$ là $p(r)\,q(r)$.
:::

## Nhớ sang hàng bên trái

Tích $23 \cdot 47$ cho thấy một bước mới. Các đa thức là $2x + 3$ và $4x + 7$, và
$$ (2x + 3)(4x + 7) = 8x^2 + 14x + 12x + 21 = 8x^2 + 26x + 21. $$
Tại $x = 10$, giá trị là $800 + 260 + 21 = 1081$. Nhưng các hệ số 26 và 21 không phải là chữ số. Để có các chữ số, ta *nhớ*: $21 = 2 \cdot 10 + 1$, nên 2 chục được chuyển sang hàng tiếp theo. @fig:poly-check cho thấy các bước.

::: figure fig:poly-check {fig=s15-poly-check width=0.9}
Từ tích các đa thức đến các chữ số của $23 \cdot 47$. Mỗi hàng liệt kê các hệ số của $x^3$, $x^2$, $x$ và 1. Hàng đầu tiên là $8x^2 + 26x + 21$. Mỗi mũi tên chuyển các chục của một hàng sang hàng tiếp theo ở bên trái. Hàng cuối cùng chỉ chứa các chữ số: $1081$.
:::

Bằng kí hiệu, với $x = 10$:
$$ 8x^2 + 26x + 21 = 8x^2 + 28x + 1 = 10x^2 + 8x + 1 = x^3 + 0x^2 + 8x + 1. $$
Vậy $23 \cdot 47 = 1081$. Mỗi bước dùng $x = 10$, nên các đẳng thức này chỉ đúng tại $x = 10$, không đúng với mọi $x$.

Vậy phép nhân nhiều chữ số ở trường là một phép nhân các đa thức, theo sau là phép nhớ. Các đa thức không cần nhớ, vì một hệ số có thể là số bất kì.

::: example ex:poly-carry
Tính $34 \cdot 56$ như nhân các đa thức. Ta có $(3x + 4)(5x + 6) = 15x^2 + 18x + 20x + 24 = 15x^2 + 38x + 24$. Nhớ từ hàng đơn vị: $24 = 2 \cdot 10 + 4$, nên ta được $15x^2 + 40x + 4$. Nhớ từ hàng chục: $40 = 4 \cdot 10$, nên ta được $19x^2 + 0x + 4$. Nhớ từ hàng trăm: $19 = 1 \cdot 10 + 9$. Kết quả là $x^3 + 9x^2 + 0x + 4$, và $34 \cdot 56 = 1904$.
:::

## Kiểm tra một phép khai triển bằng các giá trị

@prop:poly-value-product cho một cách thử nhanh một phép khai triển. Nếu hai đa thức bằng nhau thì chúng có cùng giá trị tại mọi số. Vậy ta có thể chọn một số, tính cả hai vế, rồi so sánh. Số 1 là lựa chọn dễ nhất, vì giá trị tại 1 là tổng các hệ số:
$$ p(1) = a_n + a_{n-1} + \cdots + a_1 + a_0. $$
Số $-1$ là lựa chọn thứ hai tốt: $p(-1) = a_0 - a_1 + a_2 - a_3 + \cdots$, là tổng các hệ số với dấu đổi luân phiên.

::: example ex:poly-check-values
Có phải $(2x - 1)(x^2 + 3x - 2) = 2x^3 + 5x^2 - 7x + 2$ không?

Tại $x = 1$: vế trái là $1 \cdot 2 = 2$, và vế phải là $2 + 5 - 7 + 2 = 2$. Hai vế bằng nhau.

Tại $x = -1$: vế trái là $(-3)(-4) = 12$, và vế phải là $-2 + 5 + 7 + 2 = 12$. Hai vế bằng nhau.

Tại $x = 2$: vế trái là $3 \cdot 8 = 24$, và vế phải là $16 + 20 - 14 + 2 = 24$. Hai vế lại bằng nhau. Phép khai triển là đúng, như một bảng cho thấy.
:::

::: pitfall pit:poly-one-value
Một phép kiểm tra bằng giá trị có thể cho thấy một phép khai triển là sai. Nó không thể chứng minh một phép khai triển là đúng. Khẳng định sai $(x + 1)^2 = x^2 + 1$ vượt qua phép thử tại $x = 0$: cả hai vế đều bằng 1. Khẳng định sai $x^2 = x$ vượt qua các phép thử tại $x = 0$ và tại $x = 1$. Vậy một phép kiểm tra thành công làm cho lỗi ít có khả năng xảy ra hơn, còn một chứng minh thì cần chính phép khai triển. Trong Chương 6 ta thấy rằng hai đa thức bậc hai khác nhau có giá trị bằng nhau tại nhiều nhất hai số. Vậy nếu hai đa thức có bậc nhiều nhất là 2 có giá trị bằng nhau tại ba số, thì chúng bằng nhau.
:::

## Vì sao dấu hiệu chia hết cho 9 đúng

Một dấu hiệu quen thuộc nói rằng: một số tự nhiên chia hết cho 9 khi và chỉ khi tổng các chữ số của nó chia hết cho 9. Chẳng hạn 3572 có tổng các chữ số $3 + 5 + 7 + 2 = 17$, không chia hết cho 9, nên 3572 không chia hết cho 9. Các đa thức cho một chứng minh ngắn.

::: proposition prop:poly-nine (Một số và tổng các chữ số của nó)
Cho $N$ là một số tự nhiên có tổng các chữ số là $s$. Khi đó $N - s$ chia hết cho 9. Vậy $N$ và $s$ có cùng số dư khi ta chia chúng cho 9.
:::

::: proof
Gọi các chữ số của $N$ là $a_n, \ldots, a_1, a_0$, và đặt $p(x) = a_nx^n + \cdots + a_1x + a_0$. Khi đó $N = p(10)$ và $s = p(1)$. Ta trừ từng hạng tử:
$$ N - s = a_n\left(10^n - 1\right) + \cdots + a_2\left(10^2 - 1\right) + a_1\left(10 - 1\right). $$
Mỗi số $10^k - 1$ được viết bằng $k$ chữ số 9, $99\ldots9$, nên nó bằng 9 nhân với số $11\ldots1$ gồm $k$ chữ số 1. Vậy mỗi hạng tử chia hết cho 9, và tổng $N - s$ của chúng chia hết cho 9.
:::

Với 3572, ta được $3572 - 17 = 3555 = 9 \cdot 395$. Vì 17 chia cho 9 dư 8, nên 3572 chia cho 9 cũng dư 8.

Mệnh đề này cho một cách kiểm tra phép nhân có từ lâu, gọi là *phép thử với số 9*. Thay mỗi số bằng số dư của tổng các chữ số của nó khi chia cho 9, rồi nhân các số dư. Với $23 \cdot 47 = 1081$: các số dư là 5 với 23 và 2 với 47, và $5 \cdot 2 = 10$ chia cho 9 dư 1. Tích 1081 có tổng các chữ số là 10, cũng dư 1. Phép kiểm tra thành công. Giống như mọi phép kiểm tra bằng giá trị, nó có thể phát hiện một lỗi, nhưng không thể chứng minh một kết quả: tích sai 1018 có cùng tổng các chữ số và cũng vượt qua phép kiểm tra.

::: check chk:poly-place-value
1. Đa thức nào có các hệ số là chữ số và có giá trị 4027 tại $x = 10$?
2. Tính $(x + 4)(x + 5)$, và dùng kết quả để tìm $14 \cdot 15$.
3. Kiểm tra $(x - 2)(x^2 + 2x + 4) = x^3 - 8$ tại $x = 1$ và tại $x = -1$.
4. Khi chia 123456 cho 9, ta được số dư bằng bao nhiêu?
:::
