---
title: Các số của Plimpton 322
source: content/F12-history-of-mathematics/02-mesopotamia-and-egypt/05-meso-plimpton-numbers.md
source_hash: "874b2081"
translator: agent
reviewed_by: ""
---

Plimpton 322 có bốn cột, và Robson giải thích chúng từ phải sang trái [@robson2001, p. 173]. Cột IV có tiêu đề “tên của nó” và chứa số thứ tự của các hàng từ 1 đến 15. Tiêu đề của các cột III và II có nghĩa là cạnh hình vuông của đường chéo và cạnh hình vuông của chiều rộng (pp. 173-174). Vậy các cột này chứa đường chéo $d$ và cạnh ngắn $b$ của mười lăm tam giác vuông. Cột I bị vỡ ở mép trái. Mỗi hàng của nó chứa $(d/l)^2$ nếu hàng đó bắt đầu bằng một số 1 đã mất, hoặc $(b/l)^2$ nếu không, trong đó $l$ là cạnh dài. Theo cách đọc nào thì cột này cũng giảm dần từ hàng này sang hàng sau (p. 174). Chúng tôi dùng cách đọc thứ nhất, như trong @fig:meso-plimpton-columns.

Chương 1 đã dựng mỗi hàng từ một số $x$ (@sec:srcm-recompute). Định lý tiếp theo chỉ ra rằng mọi tam giác vuông có các cạnh hữu tỉ đều đến từ một số như vậy, và nó nói khi nào các cạnh nguyên không có thừa số chung.

::: theorem thm:meso-parametrization (Tam giác vuông từ một số) {lean="none: elementary algebra and Euclid's lemma"}
1. Cho $b$ và $d$ là các số hữu tỉ dương. Khi đó $d^2 - b^2 = 1$ khi và chỉ khi có một số hữu tỉ $x > 1$ với
$$ d = \frac{1}{2}\left(x + \frac{1}{x}\right), \qquad b = \frac{1}{2}\left(x - \frac{1}{x}\right), $$ {#eq:meso-from-x}
và khi đó $x = d + b$.
2. Cho $p > q \ge 1$ là các số nguyên không có thừa số chung, một số chẵn và một số lẻ. Khi đó $(p^2 - q^2, \, 2pq, \, p^2 + q^2)$ là một bộ ba Pythagore (@def:pyth-triple), và không có số nguyên tố nào chia hết cả ba số của nó.
:::

::: proof
1. Cho $x > 1$ là số hữu tỉ, và định nghĩa $d$ và $b$ bởi @eq:meso-from-x. Cả hai đều hữu tỉ, và $b > 0$ vì $x > 1 > 1/x$. Theo hiệu hai bình phương, $d^2 - b^2 = (d + b)(d - b) = x \cdot (1/x) = 1$. Ngược lại, cho $d^2 - b^2 = 1$ với các số hữu tỉ $d, b > 0$, và đặt $x = d + b$. Khi đó $x > 0$ và $(d - b)x = 1$, nên $d - b = 1/x$. Cộng và trừ hai phương trình $d + b = x$ và $d - b = 1/x$, và bạn được @eq:meso-from-x. Vì $b > 0$, ta có $x > 1/x$, nên $x > 1$.
2. Khai triển: $(p^2 - q^2)^2 + (2pq)^2 = p^4 + 2p^2q^2 + q^4 = (p^2 + q^2)^2$. Ba số này dương vì $p > q \ge 1$. Cho một số nguyên tố $r$ chia hết $p^2 - q^2$ và $p^2 + q^2$. Khi đó $r$ chia hết tổng $2p^2$ và hiệu $2q^2$ của chúng. Số $p^2 + q^2$ là số lẻ, vì một trong hai số $p, q$ chẵn và số kia lẻ. Vậy $r \ne 2$, và @thm:euclid-lemma cho trước hết $r \mid p^2$ rồi $r \mid p$. Tương tự $r \mid q$, điều này sai vì $p$ và $q$ không có thừa số chung. Vậy không có số nguyên tố nào chia hết cả ba số.
:::

Phần 1 cho tam giác có cạnh dài 1. Nếu $x = p/q$, thì @eq:meso-from-x cho $d = (p^2 + q^2)/(2pq)$ và $b = (p^2 - q^2)/(2pq)$, nên các cạnh theo tỉ số $p^2 - q^2 : 2pq : p^2 + q^2$, và phần 2 cho các số nguyên nhỏ nhất theo tỉ số này.

::: example ex:meso-row-one (Hàng 1 từ số của nó)
Lấy $x = 2;24 = 12/5$, nên $1/x = 0;25$. Khi đó $d/l = (2;24 + 0;25)/2 = 1;24,30 = 169/120$ và $b/l = (2;24 - 0;25)/2 = 0;59,30 = 119/120$. Nhân với $2,00 = 120$, và bạn được $b = 1,59$ và $d = 2,49$, các số của cột II và III. Cột I là $(1;24,30)^2 = 28561/14400 = 1;59,0,15$, và tấm đất sét ghi 59 00 15 sau vị trí đầu tiên bị hư hại. Phần 2 với $p = 12$ và $q = 5$ cho ngay bộ ba $(119, 120, 169)$.
:::

@ex:srcm-row-eleven làm điều tương tự cho hàng 11. Bảng cho số $x$ của mỗi hàng với các giá trị của Robson [@robson2001, p. 186], các số $p$ và $q$ của nó, và các cạnh theo quy tắc.

| Hàng | $x$ | $p$ | $q$ | $b$ | $d$ | $l$ |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | $2;24$ | 12 | 5 | 1 59 | 2 49 | 2 00 |
| 2 | $2;22,13,20$ | 64 | 27 | 56 07 | 1 20 25 | 57 36 |
| 3 | $2;20,37,30$ | 75 | 32 | 1 16 41 | 1 50 49 | 1 20 00 |
| 4 | $2;18,53,20$ | 125 | 54 | 3 31 49 | 5 09 01 | 3 45 00 |
| 5 | $2;15$ | 9 | 4 | 1 05 | 1 37 | 1 12 |
| 6 | $2;13,20$ | 20 | 9 | 5 19 | 8 01 | 6 00 |
| 7 | $2;9,36$ | 54 | 25 | 38 11 | 59 01 | 45 00 |
| 8 | $2;8$ | 32 | 15 | 13 19 | 20 49 | 16 00 |
| 9 | $2;5$ | 25 | 12 | 8 01 | 12 49 | 10 00 |
| 10 | $2;1,30$ | 81 | 40 | 1 22 41 | 2 16 01 | 1 48 00 |
| 11 | $2$ | 2 | 1 | 45 | 1 15 | 1 00 |
| 12 | $1;55,12$ | 48 | 25 | 27 59 | 48 49 | 40 00 |
| 13 | $1;52,30$ | 15 | 8 | 2 41 | 4 49 | 4 00 |
| 14 | $1;51,6,40$ | 50 | 27 | 29 31 | 53 49 | 45 00 |
| 15 | $1;48$ | 9 | 5 | 28 | 53 | 45 |

Hàng 11 gấp 15 lần bộ ba $(3, 4, 5)$, và ở hàng 15 cả $p$ và $q$ đều lẻ (@exr:meso-row-fifteen). Các hàng khác là các bộ ba của phần 2. Ở mọi hàng, $p$ và $q$ đều chính quy, nên $x$ và $1/x$ có khai triển hữu hạn (@thm:meso-regular). Bảng 1 của Robson thêm cột $l$; bảng này in 1 20 ở hàng 5 và 1 54 ở hàng 10, ở chỗ quy tắc cho 1 12 và 1 48 00 (p. 173). Bảng 6 của bà in 0;33 20 cho $(x - 1/x)/2$ ở hàng 15, ở chỗ giá trị đúng là 0;37 20 (p. 186). So với các giá trị này, tấm đất sét có bảy lỗi, và Chương 1 liệt kê chúng (@sec:srcm-recompute).

## Thứ tự của các hàng

Cột I giảm dần từ hàng này sang hàng sau, và $x$ cũng vậy. Lý do là $x + 1/x$ tăng với $x > 1$: nếu $1 < x < y$, thì
$$ \left(y + \frac{1}{y}\right) - \left(x + \frac{1}{x}\right) = (y - x)\left(1 - \frac{1}{xy}\right) > 0. $$
Vậy $(d/l)^2 = (x + 1/x)^2/4$ lớn hơn với $x$ lớn hơn, và sắp xếp cột I cũng là sắp xếp $x$.

Góc $\theta$ đối diện với $b$ có $\tan\theta = b/l$. @fig:meso-plimpton-triangles vẽ mười lăm tam giác với $l = 1$. Các góc giảm từ 44.76° ở hàng 1 xuống 31.89° ở hàng 15, và tất cả đều nhỏ hơn 45° (@exr:meso-under-45). Bước nhảy giữa các hàng đi từ 0.47° đến 1.89°, nên các góc không cách đều nhau.

::: figure fig:meso-plimpton-triangles {fig=f12-meso-plimpton-triangles width=0.6}
Mười lăm tam giác của Plimpton 322 với cạnh dài $l = 1$ và một đỉnh chung. Đường chéo của hàng $n$ kết thúc ở độ cao $b/l$. Các hàng 1, 11 và 15 được đánh dấu bằng góc của chúng; đường nét đứt ở góc 45°.
:::

::: check chk:meso-plimpton-numbers

1. Dựng hàng 13 từ $x = 1;52,30$: tìm $p$, $q$ và bộ ba.
2. Chỉ ra rằng $p$ và $q$ chính quy ở hàng 4, và tìm số vị trí của $1/54$ và của $1/125$ theo @eq:meso-places.
3. Vì sao thứ tự của cột I không phụ thuộc vào cách đọc vị trí đầu tiên đã mất của nó?
:::
