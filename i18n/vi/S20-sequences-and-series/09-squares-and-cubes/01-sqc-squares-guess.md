---
title: "Một công thức từ một bảng"
source: content/S20-sequences-and-series/09-squares-and-cubes/01-sqc-squares-guess.md
source_hash: "3e3db384"
translator: agent
reviewed_by: ""
---

Ta viết $P_n$ cho tổng của $n$ số chính phương đầu tiên:
$$ P_n = 1^2 + 2^2 + \dots + n^2 = \sum_{k=1}^{n} k^2. $$
Chữ P ứng với cái tháp (pyramid) ở phần mở đầu. Ta cũng đặt $P_0 = 0$, tổng rỗng. Trước khi chứng minh điều gì, ta thu thập các số và tìm một quy luật.

## Một bảng các tổng

Mỗi tổng bằng tổng đứng trước nó cộng thêm một số chính phương: $P_n = P_{n-1} + n^2$. Vì vậy, bảng này dễ lập. Ta đặt các số tam giác $T_n = \frac{n(n + 1)}{2}$ của Chương 3 bên cạnh nó.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---|---|---|---|---|---|---|---|---|---|
| $n^2$ | 1 | 4 | 9 | 16 | 25 | 36 | 49 | 64 | 81 | 100 |
| $P_n$ | 1 | 5 | 14 | 30 | 55 | 91 | 140 | 204 | 285 | 385 |
| $T_n$ | 1 | 3 | 6 | 10 | 15 | 21 | 28 | 36 | 45 | 55 |

Cột cuối cùng trả lời câu hỏi ở phần mở đầu: tháp 10 tầng chứa 385 quả cam. Nhưng bảng không cho một quy tắc cho 30 tầng. Các tổng tăng nhanh, và không dễ thấy quy luật nào trong hàng $P_n$.

## Chia cho các số tam giác

Mỗi tổng các bình phương lớn hơn số tam giác ở ngay dưới nó. Lớn hơn bao nhiêu? Hãy chia:
$$ \frac{P_1}{T_1} = 1, \quad \frac{P_2}{T_2} = \frac53, \quad \frac{P_3}{T_3} = \frac{14}{6} = \frac73, \quad \frac{P_4}{T_4} = \frac{30}{10} = 3 = \frac93, \quad \frac{P_5}{T_5} = \frac{55}{15} = \frac{11}{3}. $$
Viết tất cả chúng dưới dạng phần ba: $\frac33, \frac53, \frac73, \frac93, \frac{11}{3}$. Các tử số là các số lẻ $3, 5, 7, 9, 11$, và tử số ứng với $n$ là $2n + 1$. Các cột khác cũng khớp: $\frac{P_{10}}{T_{10}} = \frac{385}{55} = 7 = \frac{21}{3}$. Trong @fig:sqc-ratio, cả mười tỉ số nằm trên một đường thẳng.

::: figure fig:sqc-ratio {fig=s20-sqc-ratio width=0.6}
Các tỉ số $\frac{P_n}{T_n}$ với $n = 1$ đến $10$. Chúng là $1, \frac53, \frac73, 3, \dots, 7$, và cả mười điểm nằm trên đường thẳng $y = \frac{2n + 1}{3}$.
:::

Vì vậy, ta đoán rằng $P_n = \frac{2n + 1}{3}\,T_n$ với mọi $n$. Với $T_n = \frac{n(n + 1)}{2}$, dự đoán trở thành
$$ P_n = \frac{n(n + 1)(2n + 1)}{6}. $$
Hãy thử nó ở một cột của bảng mà ta chưa dùng: với $n = 8$, nó cho $\frac{8 \cdot 9 \cdot 17}{6} = 204$, và bảng có 204.

## Bảng hiệu

Có một cách thứ hai để tìm cùng công thức này, với các hiệu của Chương 1. Các hiệu của các tổng là các số chính phương, $P_n - P_{n-1} = n^2$. Các hiệu của các số chính phương là các số lẻ $2n + 1$, và các hiệu của các số lẻ đều bằng 2. Vì vậy, các hiệu bậc ba của $(P_n)$ là hằng số (@fig:sqc-differences).

::: figure fig:sqc-differences {fig=s20-sqc-differences width=0.75}
Bảng hiệu của $P_0, P_1, \dots, P_7$. Mỗi số là hiệu của hai số ở ngay trên nó. Các hiệu bậc nhất là các số chính phương, các hiệu bậc hai là các số lẻ từ 3, và các hiệu bậc ba đều bằng 2.
:::

Hiệu bậc hai không đổi cho ta một công thức bậc hai trong @thm:npt-second. Tương tự, hiệu bậc ba không đổi cho ta một công thức bậc ba: đây là @exr:npt-third của Chương 1. Một đa thức bậc ba $an^3 + bn^2 + cn + d$ có hiệu bậc ba bằng $6a$, nên ở đây $6a = 2$ và $a = \frac13$. Ta tìm ba số còn lại từ bảng.

::: example ex:sqc-fit-cubic (Khớp một đa thức bậc ba)
Cho $P_n = \frac13 n^3 + bn^2 + cn + d$. Từ $P_0 = 0$, ta được $d = 0$. Từ $P_1 = 1$ và $P_2 = 5$, ta được
$$ \tfrac13 + b + c = 1, \qquad \tfrac83 + 4b + 2c = 5. $$
Vậy $b + c = \frac23$ và $4b + 2c = \frac73$. Lấy phương trình thứ hai trừ đi hai lần phương trình thứ nhất: $2b = 1$, nên $b = \frac12$ và $c = \frac16$. Khi đó
$$ P_n = \frac{n^3}{3} + \frac{n^2}{2} + \frac{n}{6} = \frac{2n^3 + 3n^2 + n}{6} = \frac{n(n + 1)(2n + 1)}{6}, $$
vì $(n + 1)(2n + 1) = 2n^2 + 3n + 1$. Đây lại là công thức có được từ các tỉ số.
:::

::: example ex:sqc-twenty (Hai mươi số chính phương)
Chương 6 mở đầu bằng tổng $\sum_{k=1}^{20} k^2$. Công thức cho $\frac{20 \cdot 21 \cdot 41}{6} = 2870$. Với 30 tầng của người bán hàng, nó cho $\frac{30 \cdot 31 \cdot 61}{6} = 9455$ quả cam.
:::

::: pitfall pit:sqc-ten-columns (Mười cột không phải là một chứng minh)
Sara thấy rằng công thức khớp với cả mười cột của bảng, và bạn ấy viết “vậy nó đúng với mọi $n$”. Đây không phải là một chứng minh, như @pit:npt-few-terms đã cảnh báo. Mười cột khớp với nhiều quy tắc: một quy tắc có thể đúng với mười cột và sai ở cột thứ mười một. Việc khớp một đa thức bậc ba là một chứng minh chỉ khi ta biết rằng các hiệu bậc ba bằng 2 với mọi $n$, và điều đó cần công thức $P_n - P_{n-1} = n^2$ với mọi $n$. Trong @sec:sqc-squares-proof, ta đưa ra các chứng minh đầy đủ.
:::

::: check chk:sqc-squares-guess
1. Tính $P_{11}$ từ $P_{10} = 385$, rồi tính bằng công thức.
2. Tính $\frac{P_{12}}{T_{12}}$ bằng công thức. Nó có bằng $\frac{25}{3}$ không?
3. Dùng công thức để tính $1^2 + 2^2 + \dots + 50^2$.
4. Số 1240 có phải là tổng của $n$ số chính phương đầu tiên với một $n$ nào đó không? Hãy thử $n = 15$.
:::
