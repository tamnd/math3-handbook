---
title: "Bảng của một biến ngẫu nhiên"
source: content/S21-counting-and-probability/11-numbers-from-chance/02-rvr-distribution.md
source_hash: "ebb58239"
translator: agent
reviewed_by: ""
---

Với nhiều câu hỏi, ta không cần biết kết quả nào đã xảy ra. Ta chỉ cần biết mỗi giá trị của biến ngẫu nhiên có khả năng xảy ra đến mức nào. Các xác suất này vừa trong một bảng ngắn.

## Phân phối

::: definition def:rvr-distribution (Phân phối xác suất) {lean="none: the school form of the law of a random variable with finitely many values, PMF.map in Mathlib"}
Cho $X$ là một biến ngẫu nhiên với các giá trị khác nhau $x_1, x_2, \dots, x_k$. **Phân phối xác suất** của $X$ là danh sách các giá trị cùng với các xác suất của chúng $P(X = x_1), P(X = x_2), \dots, P(X = x_k)$.
:::

Ta thường viết phân phối thành một bảng có hai hàng, hoặc vẽ nó thành một biểu đồ cột với một cột cao $P(X = x)$ trên mỗi giá trị $x$. Với bốn đồng xu của @ex:rvr-coins, số mặt ngửa $X$ nhận giá trị $k$ trên $\binom{4}{k}$ trong 16 kết quả:

| $x$ | 0 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- | --- |
| $P(X = x)$ | $\frac{1}{16}$ | $\frac{4}{16}$ | $\frac{6}{16}$ | $\frac{4}{16}$ | $\frac{1}{16}$ |

Các tử số 1, 4, 6, 4 và 1 là hàng 4 của tam giác Pascal.

::: example ex:rvr-dice-table (Tổng của hai con xúc xắc)
Tổng $S$ của hai con xúc xắc nhận các giá trị từ 2 đến 12. Giá trị $s$ đến từ các kết quả $(r, s - r)$ với cả hai số từ 1 đến 6. Với $s \le 7$ có $s - 1$ kết quả như vậy, và với $s \ge 7$ có $13 - s$ kết quả. Vậy
$$ P(S = s) = \frac{6 - |s - 7|}{36} \quad \text{với } s = 2, 3, \dots, 12. $$
@fig:rvr-dice cho thấy các cột. Chúng tăng từ $\frac{1}{36}$ đến $\frac{6}{36}$ tại $s = 7$ rồi lại giảm.
:::

::: figure fig:rvr-dice {fig=s21-rvr-dice width=0.8}
Phân phối của tổng hai con xúc xắc. Các cột có chiều cao $\frac{1}{36}, \frac{2}{36}, \dots, \frac{6}{36}, \dots, \frac{1}{36}$, và biểu đồ đối xứng qua tổng 7.
:::

::: theorem thm:rvr-sum-one (Các xác suất có tổng bằng 1)
Cho $X$ là một biến ngẫu nhiên với các giá trị khác nhau $x_1, \dots, x_k$. Khi đó mỗi $P(X = x_i)$ ít nhất bằng 0, và
$$ P(X = x_1) + P(X = x_2) + \dots + P(X = x_k) = 1. $$
:::

::: proof
Mỗi kết quả $\omega$ cho đúng một giá trị $X(\omega)$, nên nó thuộc đúng một trong các biến cố $\{X = x_1\}, \dots, \{X = x_k\}$. Vậy các biến cố này xung khắc, và hợp của chúng là $\Omega$. Theo công thức cộng (@thm:eql-model-rules), tổng các xác suất của chúng là $P(\Omega) = 1$. Mỗi xác suất ít nhất bằng 0 theo cùng định lý đó.
:::

Định lý này cho một cách kiểm tra mỗi bảng: các xác suất phải có tổng bằng 1. Nó cũng cho phép ta tìm một xác suất còn thiếu từ các xác suất khác.

::: example ex:rvr-aces (Số lá át trong hai lá bài)
Chia hai lá bài từ một cỗ bài 52 lá đã xáo. Gọi $A$ là số lá át. Có $\binom{52}{2} = 1326$ cặp lá bài đồng khả năng. Một cặp không có lá át là một cách chọn 2 lá từ 48 lá còn lại, nên có $\binom{48}{2} = 1128$ cặp như vậy. Một cặp có hai lá át là một cách chọn 2 lá át từ 4 lá, theo $\binom{4}{2} = 6$ cách. Một cặp có một lá át có $4 \cdot 48 = 192$ cách chọn. Vậy

| $a$ | 0 | 1 | 2 |
| --- | --- | --- | --- |
| $P(A = a)$ | $\frac{1128}{1326}$ | $\frac{192}{1326}$ | $\frac{6}{1326}$ |

Kiểm tra: $1128 + 192 + 6 = 1326$.
:::

## Các xác suất từ phân phối

Xác suất của một biến cố như $X \ge 3$ hay “$X$ chẵn” là tổng các xác suất của các giá trị làm biến cố đó xảy ra. Với bốn đồng xu, $P(X \ge 3) = \frac{4}{16} + \frac{1}{16} = \frac{5}{16}$ và $P(X \text{ chẵn}) = \frac{1 + 6 + 1}{16} = \frac{1}{2}$. Với tổng của hai con xúc xắc, $P(S \le 4) = \frac{1 + 2 + 3}{36} = \frac{1}{6}$.

::: example ex:rvr-max (Số lớn hơn)
Với hai con xúc xắc, gọi $M$ là số lớn hơn trong hai số, với $M(r, r) = r$. Biến cố $M \le m$ nói rằng cả hai số đều nhiều nhất là $m$, nên nó có $m^2$ kết quả. Biến cố $M = m$ là biến cố $M \le m$ bỏ đi biến cố $M \le m - 1$. Vậy
$$ P(M = m) = \frac{m^2 - (m - 1)^2}{36} = \frac{2m - 1}{36} \quad \text{với } m = 1, \dots, 6. $$
Các xác suất là $\frac{1}{36}, \frac{3}{36}, \frac{5}{36}, \frac{7}{36}, \frac{9}{36}$ và $\frac{11}{36}$, và các tử số có tổng bằng $36$.
:::

::: pitfall pit:rvr-same (Cùng một bảng, các biến ngẫu nhiên khác nhau)
Với bốn đồng xu, số mặt ngửa $X$ và số mặt sấp $Y = 4 - X$ có cùng một bảng: cả hai nhận mỗi giá trị $k$ với xác suất $\binom{4}{k}/16$. Nhưng $X$ và $Y$ là hai biến ngẫu nhiên khác nhau. Tại kết quả HHHH, $X = 4$ và $Y = 0$. Một phân phối cho biết mỗi giá trị có khả năng xảy ra đến mức nào. Nó không cho biết kết quả nào cho giá trị nào, và nó không cho biết hai biến ngẫu nhiên liên hệ với nhau ra sao.
:::

::: check chk:rvr-distribution
1. Gieo một con xúc xắc hai lần, và $N$ là số mặt 6. Lập bảng phân phối của $N$, và kiểm tra rằng các xác suất có tổng bằng 1.
2. Một biến ngẫu nhiên $X$ nhận các giá trị 1, 2, 3 và 4 với các xác suất 0.1, 0.3, 0.4 và $p$. Tìm $p$ và $P(X \ge 2)$.
3. Dùng bảng của @ex:rvr-dice-table để tìm $P(S \text{ là số nguyên tố})$.
4. Với hai con xúc xắc, gọi $L$ là số nhỏ hơn trong hai số. Tìm $P(L \ge m)$, rồi $P(L = m)$, với $m = 1, \dots, 6$.
:::
