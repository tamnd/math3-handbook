---
title: Một công thức, và các trường hợp đặc biệt
source: content/S14-linear-functions/08-elimination-method/03-elm-special.md
source_hash: "c9677f7e"
translator: agent
reviewed_by: ""
---

Phương pháp cộng đại số có thể kết thúc bằng một phương trình như $0 = 5$ hay $0 = 0$, như phương pháp thế trong Chương 7. Nó cũng có thể dẫn tới một công thức cho nghiệm của mọi hệ $ax + by = c$, $dx + ey = f$. Trong mục này, ta tìm công thức và điều kiện để dùng nó, và ta đọc các trường hợp đặc biệt.

## Công thức

Ta loại $y$ khỏi hệ $ax + by = c$, $dx + ey = f$. Nhân phương trình thứ nhất với $e$ và phương trình thứ hai với $b$, rồi trừ: các hạng tử chứa $y$ là $bey$ và $bey$, nên chúng triệt tiêu nhau. Tương tự, ta loại $x$. Ta được định lý sau.

::: theorem thm:elm-formula (Nghiệm của một hệ)
Cho $a$, $b$, $c$, $d$, $e$ và $f$ là các số với $ae - bd \neq 0$. Hệ $ax + by = c$, $dx + ey = f$ có đúng một nghiệm:
$$x = \frac{ce - bf}{ae - bd}, \qquad y = \frac{af - cd}{ae - bd}.$$
:::

::: proof
Trước hết, cho $(x, y)$ là một nghiệm. Nhân phương trình thứ nhất với $e$ và phương trình thứ hai với $b$, rồi trừ:
$$(ae - bd)x = ce - bf.$$
Nhân phương trình thứ nhất với $d$ và phương trình thứ hai với $a$, rồi trừ kết quả thứ nhất khỏi kết quả thứ hai: $(ae - bd)y = af - cd$. Vì $ae - bd \neq 0$, ta có thể chia. Vậy một nghiệm chỉ có thể là cặp số trong định lý.

Bây giờ ta kiểm tra rằng cặp này là một nghiệm. Viết $D = ae - bd$. Khi đó $a(ce - bf) + b(af - cd) = ace - abf + abf - bcd = c(ae - bd) = cD$. Chia cho $D$: $ax + by = c$. Tương tự, $d(ce - bf) + e(af - cd) = cde - bdf + aef - cde = fD$, nên $dx + ey = f$. Vậy cặp này là một nghiệm, và là nghiệm duy nhất.
:::

Ví dụ, xét hệ $x + 2y = 7$, $3x - y = 7$. Ở đây $a = 1$, $b = 2$, $c = 7$, $d = 3$, $e = -1$ và $f = 7$. Khi đó $ae - bd = -1 - 6 = -7$, và
$$x = \frac{7 \times (-1) - 2 \times 7}{-7} = \frac{-21}{-7} = 3, \qquad y = \frac{1 \times 7 - 7 \times 3}{-7} = \frac{-14}{-7} = 2.$$
Đây là nghiệm $(3, 2)$ của Mục 2. Công thức có ích trong các chứng minh. Với một hệ cụ thể, các bước của phương pháp cộng đại số thường ngắn hơn và an toàn hơn.

## Khi công thức không dùng được

Nếu $ae - bd = 0$, định lý không nói gì. Mệnh đề sau xét trường hợp thường gặp, khi một vế trái là một bội của vế trái kia.

::: proposition prop:elm-zero (Các vế trái tỉ lệ)
Cho $k$ là một số, và xét hệ $ax + by = c$, $kax + kby = f$.

1. Nếu $f \neq kc$, hệ vô nghiệm.
2. Nếu $f = kc$, hệ có cùng các nghiệm với phương trình $ax + by = c$.
:::

::: proof
Theo @thm:elm-add với bội $-k$, hệ có cùng các nghiệm với hệ $ax + by = c$, $0 = f - kc$. Nếu $f \neq kc$, phương trình thứ hai sai, nên không cặp nào là nghiệm. Nếu $f = kc$, phương trình thứ hai là $0 = 0$, mà mọi cặp đều thỏa mãn. Khi đó các nghiệm của hệ là các nghiệm của $ax + by = c$.
:::

Trong mệnh đề này, $ae - bd = a \times kb - b \times ka = 0$. Nếu $a$ hoặc $b$ khác 0, phương trình $ax + by = c$ là một đường thẳng, nên Trường hợp 2 cho vô số nghiệm. @fig:elm-cases cho thấy hai trường hợp.

::: figure fig:elm-cases {fig=s14-elm-cases width=0.85}
Bên trái: $x + 2y = 5$ và $2x + 4y = 7$ là hai đường thẳng song song, và phương pháp cộng đại số cho $0 = -3$. Bên phải: $3x - y = 2$ và $6x - 2y = 4$ là cùng một đường thẳng, và phương pháp cộng đại số cho $0 = 0$.
:::

::: example ex:elm-none (Vô nghiệm)
Giải hệ $x + 2y = 5$, $2x + 4y = 7$.

Bước 1. Nhân phương trình thứ nhất với 2: $2x + 4y = 10$.

Bước 2. Trừ nó khỏi phương trình thứ hai: $0 = 7 - 10 = -3$.

Điều này sai, nên hệ vô nghiệm. Vế trái của phương trình thứ hai gấp đôi vế trái của phương trình thứ nhất, nhưng $7 \neq 2 \times 5$. Đây là Trường hợp 1 của @prop:elm-zero với $k = 2$.
:::

::: example ex:elm-many (Vô số nghiệm)
Giải hệ $3x - y = 2$, $6x - 2y = 4$.

Nhân phương trình thứ nhất với 2 rồi trừ nó khỏi phương trình thứ hai: $0 = 0$. Vậy các nghiệm là các nghiệm của $3x - y = 2$, tức là các cặp $(x, 3x - 2)$. Chẳng hạn, $(0, -2)$, $(1, 1)$ và $(2, 4)$ là các nghiệm.
:::

::: example ex:elm-right-sides (Một phản ví dụ: các vế phải bằng nhau)
Tuan nhìn hệ $x + y = 2$, $3x + 4y = 6$. Bạn ấy thấy $6 = 3 \times 2$, và nói rằng hệ có vô số nghiệm. Nhưng vế trái $3x + 4y$ không bằng 3 lần $x + y$. Ở đây $ae - bd = 4 - 3 = 1 \neq 0$, nên hệ có đúng một nghiệm. Trừ 3 lần phương trình thứ nhất khỏi phương trình thứ hai: $y = 0$, và khi đó $x = 2$. Nghiệm là $(2, 0)$.
:::

::: pitfall pit:elm-all-pairs (Không phải mọi cặp)
Bao giải hệ $3x - y = 2$, $6x - 2y = 4$ và được $0 = 0$. Bạn ấy viết “mọi cặp $(x, y)$ đều là nghiệm”. Nhưng $(0, 0)$ không phải là nghiệm: $3 \times 0 - 0 = 0$, không phải 2. Phương trình $0 = 0$ có nghĩa là phương trình thứ hai không thêm điều gì. Các cặp vẫn phải thỏa mãn phương trình thứ nhất, nên các nghiệm là các cặp $(x, 3x - 2)$.
:::

::: check chk:elm-special
1. Giải hệ $2x - 3y = 4$, $4x - 6y = 9$.
2. Giải hệ $x + 3y = 6$, $3x + 9y = 18$.
3. Dùng @thm:elm-formula để giải hệ $2x + y = 7$, $3x - y = 8$, và thử lại đáp số.
4. Với số $k$ nào thì hệ $2x + ky = 3$, $4x + 6y = 5$ vô nghiệm?
:::
