---
title: "Lớn hơn hay nhỏ hơn?"
source: content/S5-fractions/09-multiplying/05-bigger-or-smaller.md
source_hash: "5e983b20"
translator: agent
reviewed_by: ""
---

Với số tự nhiên, tích không bao giờ nhỏ hơn các số mà bạn nhân, nếu các số đó khác 0. Ví dụ, $3 \times 6 = 18$, và 18 lớn hơn 6. Với phân số, điều này không phải lúc nào cũng đúng.

## Ba thanh

Hãy nhìn @fig:mul-scaling. Thanh trên cùng là 6. Thanh thứ hai là $\frac{1}{2} \times 6 = 3$. Thanh này ngắn hơn 6. Thanh thứ ba là $\frac{3}{2} \times 6 = 9$. Thanh này dài hơn 6.

::: figure fig:mul-scaling {fig=s5-mul-scaling width=0.85}
Ba thanh trên cùng một thang đo: $1 \times 6 = 6$, $\frac{1}{2} \times 6 = 3$ và $\frac{3}{2} \times 6 = 9$. Đường nét đứt đánh dấu độ dài 6.
:::

Khi ta nhân 6 với một phân số, phân số cho ta biết ta lấy bao nhiêu của 6. Lấy ít hơn trọn số 6 thì được số nhỏ hơn 6. Lấy nhiều hơn trọn số 6 thì được số lớn hơn 6.

::: proposition prop:mul-scaling (Lớn hơn hay nhỏ hơn)
Cho $n$ là một số lớn hơn 0, và cho $f$ là một phân số.

- Nếu $f$ nhỏ hơn 1, thì $f \times n$ nhỏ hơn $n$.
- Nếu $f$ bằng 1, thì $f \times n$ bằng $n$.
- Nếu $f$ lớn hơn 1, thì $f \times n$ lớn hơn $n$.
:::

::: proof (Vì sao lại như vậy)
Hãy nhìn các thanh trong @fig:mul-scaling. Nếu $f$ nhỏ hơn 1, thì $f$ là $1$ bớt đi một phần, nên $f \times n$ là $n$ bớt đi một phần của $n$. Số đó nhỏ hơn $n$. Nếu $f$ lớn hơn 1, thì $f$ là 1 thêm một phần, nên $f \times n$ là $n$ thêm một phần của $n$. Số đó lớn hơn $n$. Ví dụ, $\frac{3}{2}$ là $1 + \frac{1}{2}$, nên $\frac{3}{2} \times 6 = 6 + 3 = 9$.
:::

::: example ex:mul-predict (Hãy nói trước khi tính)
$\frac{4}{5} \times \frac{7}{8}$ lớn hơn hay nhỏ hơn $\frac{7}{8}$? Phân số $\frac{4}{5}$ nhỏ hơn 1, nên tích nhỏ hơn $\frac{7}{8}$. Kiểm tra: $\frac{4}{5} \times \frac{7}{8} = \frac{28}{40} = \frac{7}{10}$, và $\frac{7}{10} = \frac{28}{40}$ nhỏ hơn $\frac{7}{8} = \frac{35}{40}$.
:::

Đây là một cách tốt để kiểm tra bài làm của bạn. Nếu bạn nhân với một phân số nhỏ hơn 1 mà được kết quả lớn hơn, hãy tìm lỗi sai.

::: pitfall pit:mul-always-bigger (Phép nhân không phải lúc nào cũng làm số lớn hơn)
Nhiều trẻ em và nhiều người lớn tin rằng phép nhân luôn làm một số lớn hơn. Điều đó đúng với các số tự nhiên lớn hơn 1. Điều đó không đúng với các phân số nhỏ hơn 1. Một nửa của 6 thì nhỏ hơn 6.
:::

::: check chk:mul-bigger-smaller
Hãy nói “lớn hơn”, “nhỏ hơn” hoặc “bằng nhau” trước khi tính.

1. $\frac{2}{3} \times 15$ so với 15.
2. $\frac{5}{4} \times 12$ so với 12.
3. $\frac{6}{6} \times \frac{2}{9}$ so với $\frac{2}{9}$.
:::

## Trò chơi: Lớn hơn hay nhỏ hơn

Trò chơi cho hai người chơi. Làm các thẻ số ghi 12, 20, 24, 30, 36 và 40, và các thẻ phân số ghi $\frac{1}{2}$, $\frac{1}{3}$, $\frac{3}{4}$, $\frac{5}{6}$, $\frac{5}{4}$, $\frac{3}{2}$, $\frac{4}{3}$ và $\frac{6}{6}$. @fig:mul-game-cards cho thấy một vài thẻ.

::: figure fig:mul-game-cards {fig=s5-mul-game-cards width=0.95}
Một vài thẻ cho trò chơi: thẻ số màu trắng và thẻ phân số tô màu.
:::

1. Úp hai chồng thẻ xuống.
2. Người chơi 1 lật một thẻ số. Người chơi 2 lật một thẻ phân số.
3. Cả hai người chơi cùng lúc nói “lớn hơn”, “nhỏ hơn” hoặc “bằng nhau”. Câu nói này so sánh tích của hai thẻ với số trên thẻ số.
4. Cùng nhau tính tích. Người chơi nói đúng được 1 điểm.
5. Người chơi tính đúng tích trước được thêm 1 điểm.
6. Chơi 8 lượt. Người chơi có nhiều điểm hơn thắng.
