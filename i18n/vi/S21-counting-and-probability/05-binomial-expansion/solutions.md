---
title: Lời giải
source: content/S21-counting-and-probability/05-binomial-expansion/solutions.md
source_hash: "97365255"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bnt-expand
1. $(a + b)^5 = a^5 + 5a^4 b + 10a^3 b^2 + 10a^2 b^3 + 5ab^4 + b^5$.
2. $baaa$, $abaa$, $aaba$ và $aaab$. Có 4 xâu, nên hệ số là 4.
3. $2^6 = 64$ tích. Tích $a^3 b^3$ đến từ các xâu có ba chữ b, và có $\binom{6}{3} = 20$ xâu như vậy.
4. Không. $(x + 2)^2 = x^2 + 4x + 4$, và biểu thức này bằng $x^2 + 4$ chỉ khi $4x = 0$, tức là chỉ khi $x = 0$.
:::

::: answer chk:bnt-theorem
1. $(x + 1)^6 = x^6 + 6x^5 + 15x^4 + 20x^3 + 15x^2 + 6x + 1$.
2. $(x - 2)^3 = x^3 - 6x^2 + 12x - 8$ và $(3 + y)^4 = 81 + 108y + 54y^2 + 12y^3 + y^4$.
3. Số hạng $a \cdot 3ab^2$ từ $a(a + b)^3$ và số hạng $b \cdot 3a^2 b$ từ $b(a + b)^3$. Cộng lại, chúng cho $6a^2 b^2$, đúng như quy tắc Pascal $\binom{4}{2} = \binom{3}{2} + \binom{3}{1}$.
4. Với $x = 1$: $(-1)^3 = -1$ và $1 - 6 + 12 - 8 = -1$. Với $y = 1$: $4^4 = 256$ và $81 + 108 + 54 + 12 + 1 = 256$.
:::

::: answer chk:bnt-terms
1. Số hạng chứa $x^3$ trong $(x + 3)^6$ có $k = 3$: $\binom{6}{3} \cdot 3^3 = 20 \cdot 27 = 540$. Số hạng chứa $x^2$ trong $(1 - 2x)^7$ có $k = 2$: $\binom{7}{2}(-2)^2 = 21 \cdot 4 = 84$.
2. Số hạng thứ năm có $k = 4$: $\binom{9}{4} a^5 (-b)^4 = 126a^5 b^4$.
3. Số hạng tổng quát là $\binom{6}{k} x^{6-k} \left(\frac{2}{x}\right)^k = \binom{6}{k} 2^k x^{6 - 2k}$. Không có $x$ khi $k = 3$, và số hạng đó là $20 \cdot 8 = 160$.
4. $1.01^6 \approx 1 + 6 \cdot 0.01 + 15 \cdot 0.0001 = 1.0615$. Số hạng tiếp theo là $20 \cdot 0.000001 = 0.00002$, nên chữ số thập phân thứ tư là đúng.
5. $1$, $1 \cdot \frac{8}{1} = 8$, $8 \cdot \frac{7}{2} = 28$, $28 \cdot \frac{6}{3} = 56$, $56 \cdot \frac{5}{4} = 70$, và theo tính đối xứng là 56, 28, 8, 1.
:::

::: answer chk:bnt-sums
1. $2^7 = 128$, và theo @prop:bnt-alternating, tổng với các $k$ chẵn bằng một nửa số đó, tức là $2^6 = 64$.
2. $1 \cdot 3 + 2 \cdot 3 + 3 \cdot 1 = 12$ và $3 \cdot 2^2 = 12$.
3. $(100 + 1)^3 = 100^3 + 3 \cdot 100^2 + 3 \cdot 100 + 1 = 1\,000\,000 + 30\,000 + 300 + 1 = 1\,030\,301$.
4. Với $x = 0.1$ và $n = 20$: $1.1^{20} \ge 1 + 20 \cdot 0.1 = 3$.
:::

## Bài tập

::: solution exr:bnt-expand
(a) $x^4 + 4x^3 + 6x^2 + 4x + 1$. (b) $x^4 - 8x^3 + 24x^2 - 32x + 16$. (c) $32 + 80y + 80y^2 + 40y^3 + 10y^4 + y^5$. Kiểm tra: với $x = 1$ và $y = 1$, các tổng là $2^4 = 16$, $(-1)^4 = 1$ và $3^5 = 243$.
:::

::: solution exr:bnt-six
Hàng 6 là 1, 6, 15, 20, 15, 6, 1. Vậy $(a + b)^6 = a^6 + 6a^5 b + 15a^4 b^2 + 20a^3 b^3 + 15a^2 b^4 + 6ab^5 + b^6$, và $(a - b)^6 = a^6 - 6a^5 b + 15a^4 b^2 - 20a^3 b^3 + 15a^2 b^4 - 6ab^5 + b^6$.
:::

::: solution exr:bnt-coefficients
(a) Lũy thừa của $x$ là $7 - k = 4$ khi $k = 3$, nên hệ số là $\binom{7}{3} 3^3 = 35 \cdot 27 = 945$. (b) $\binom{6}{2}(-2)^2 = 15 \cdot 4 = 60$.
:::

::: solution exr:bnt-third
Số hạng thứ ba có $k = 2$: $\binom{10}{2} x^8 (-2)^2 = 45 \cdot 4x^8 = 180x^8$.
:::

::: solution exr:bnt-estimate-two
$1.01^8 \approx 1 + 8 \cdot 0.01 + 28 \cdot 0.0001 + 56 \cdot 0.000001 = 1.082856$, nên $1.01^8 \approx 1.0829$. Tiếp theo, $0.98^5 = (1 - 0.02)^5 \approx 1 - 5 \cdot 0.02 + 10 \cdot 0.0004 - 10 \cdot 0.000008 = 0.90392$, nên $0.98^5 \approx 0.9039$. Máy tính cho $1.0828567\dots$ và $0.9039208\dots$.
:::

::: solution exr:bnt-hundred-one
$101^4 = (100 + 1)^4 = 100^4 + 4 \cdot 100^3 + 6 \cdot 100^2 + 4 \cdot 100 + 1 = 104\,060\,401$. Tương tự, $1001^3 = 1000^3 + 3 \cdot 1000^2 + 3 \cdot 1000 + 1 = 1\,003\,003\,001$.
:::

::: solution exr:bnt-no-x
(a) Số hạng tổng quát là $\binom{8}{k} x^{8-k} x^{-k} = \binom{8}{k} x^{8 - 2k}$. Không có $x$ khi $k = 4$, và số hạng đó là $\binom{8}{4} = 70$. (b) Số hạng tổng quát là $\binom{6}{k} (2x)^{6-k} (-x^{-2})^k = (-1)^k \binom{6}{k} 2^{6-k} x^{6 - 3k}$. Không có $x$ khi $k = 2$, và số hạng đó là $15 \cdot 16 = 240$.
:::

::: solution exr:bnt-plus-minus
Trong $(a - b)^4$, các số hạng chứa $b$ và $b^3$ đổi dấu, nên chúng triệt tiêu trong tổng: $(a + b)^4 + (a - b)^4 = 2a^4 + 12a^2 b^2 + 2b^4$. Với $a = \sqrt{2}$ và $b = 1$: $2 \cdot 4 + 12 \cdot 2 + 2 = 34$.
:::

::: solution exr:bnt-find-n
(a) $\binom{n}{2} = \frac{n(n - 1)}{2} = 45$ cho $n(n - 1) = 90 = 10 \cdot 9$, nên $n = 10$. (b) Hệ số của $x$ là $\binom{n}{1} \cdot 2 = 2n = 24$, nên $n = 12$. Hệ số của $x^2$ là $\binom{12}{2} \cdot 4 = 66 \cdot 4 = 264$.
:::

::: solution exr:bnt-middle
Có 11 số hạng, và số hạng ở giữa là số hạng thứ sáu, với $k = 5$: $\binom{10}{5} x^5 \left(-\frac{1}{x}\right)^5 = -252$.
:::

::: solution exr:bnt-largest
Theo @prop:bnt-rise với $n = 15$ lẻ, hai hệ số ở giữa $\binom{15}{7}$ và $\binom{15}{8}$ là lớn nhất. Giá trị của chúng là $\binom{15}{7} = \frac{15 \cdot 14 \cdot 13 \cdot 12 \cdot 11 \cdot 10 \cdot 9}{7!} = 6435$.
:::

::: solution exr:bnt-three
Đặt $a = 1$ và $b = 2$ trong định lý nhị thức: $3^n = (1 + 2)^n = \sum_{k=0}^{n} \binom{n}{k} 2^k$. Để đếm: mỗi học sinh nhận một trong 3 huy hiệu, nên có $3^n$ cách. Đếm lại các cách này theo tập các học sinh nhận huy hiệu đỏ hoặc xanh. Nếu tập này có $k$ học sinh, có $\binom{n}{k}$ cách chọn nó, rồi $2^k$ cách phát cho mỗi học sinh trong đó huy hiệu đỏ hoặc xanh. Các học sinh còn lại nhận huy hiệu trắng. Cộng theo $k$, ta được vế trái.
:::

::: solution exr:bnt-odd-committee
Theo @prop:bnt-alternating, một nửa trong $2^{10}$ tập con có số phần tử lẻ, nên có $2^9 = 512$ ban.
:::

::: hint exr:bnt-two-chairs
Đếm số cách lập một ban rồi chọn một trưởng ban và một thư ký, là hai thành viên khác nhau của ban.
:::

::: solution exr:bnt-two-chairs
Một câu lạc bộ có $n$ thành viên. Đếm số cách chọn một ban có một trưởng ban và một thư ký, là hai thành viên khác nhau của ban. Một ban có $k$ thành viên có $k$ cách chọn trưởng ban rồi $k - 1$ cách chọn thư ký, nên số cách là $\sum_{k=2}^{n} k(k - 1) \binom{n}{k}$. Theo thứ tự kia: chọn trưởng ban theo $n$ cách và thư ký theo $n - 1$ cách, rồi mỗi thành viên trong $n - 2$ thành viên còn lại vào ban hoặc không, theo $2^{n-2}$ cách. Vậy số cách cũng bằng $n(n - 1) 2^{n-2}$.
:::

::: hint exr:bnt-thousand
Tất cả các số hạng của $(1 + 0.01)^{1000}$ đều dương. Hãy cộng sáu số hạng đầu.
:::

::: solution exr:bnt-thousand
Có. Tất cả các số hạng của $(1 + 0.01)^{1000}$ đều dương, nên $1.01^{1000}$ lớn hơn tổng sáu số hạng đầu của nó:
$$ 1 + 1000 \cdot 0.01 + \binom{1000}{2} 0.01^2 + \binom{1000}{3} 0.01^3 + \binom{1000}{4} 0.01^4 + \binom{1000}{5} 0.01^5. $$
Các số hạng là $1$, $10$, $49.95$, khoảng $166.2$, khoảng $414.2$ và khoảng $825.0$. Tổng của chúng lớn hơn 1400. Thật ra $1.01^{1000} \approx 20\,959$.
:::

::: hint exr:bnt-divisible
Viết $6 = 5 + 1$ và $9 = 8 + 1$.
:::

::: solution exr:bnt-divisible
$6^n = (1 + 5)^n = 1 + \binom{n}{1} 5 + \binom{n}{2} 5^2 + \dots + 5^n$. Vậy $6^n - 1$ là tổng của các số hạng mà mỗi số hạng đều chứa thừa số 5, nên nó chia hết cho 5. Tương tự, $9^n - 1 = \binom{n}{1} 8 + \binom{n}{2} 8^2 + \dots + 8^n$ chia hết cho 8.
:::

::: hint exr:bnt-last-digits
Viết $11 = 10 + 1$ và $9 = 10 - 1$. Những số hạng nào là bội của 100?
:::

::: solution exr:bnt-last-digits
$11^{10} = (1 + 10)^{10} = 1 + 10 \cdot 10 + \binom{10}{2} 10^2 + \dots$, và tất cả các số hạng từ số hạng thứ ba trở đi là bội của 100. Vậy $11^{10}$ bằng $1 + 100$ cộng một bội của 100, và hai chữ số cuối của nó là 01. Tiếp theo, $9^{10} = (-1 + 10)^{10} = 1 - 10 \cdot 10 + \binom{10}{2} 10^2 - \dots$, tức là 1 cộng một bội của 100. Vậy hai chữ số cuối của nó cũng là 01. Máy tính xác nhận: $11^{10} = 25\,937\,424\,601$ và $9^{10} = 3\,486\,784\,401$.
:::

::: hint exr:bnt-vandermonde
Một số hạng chứa $x^r$ ở vế trái đến từ $x^k$ trong ngoặc thứ nhất và $x^{r-k}$ trong ngoặc thứ hai. Cho phần cuối, dùng $m = n = r$ và tính đối xứng của các hệ số nhị thức.
:::

::: solution exr:bnt-vandermonde
Theo @cor:bnt-special, $(1 + x)^m (1 + x)^n = \left(\sum_{k} \binom{m}{k} x^k\right) \left(\sum_{j} \binom{n}{j} x^j\right)$. Một tích $x^k \cdot x^j$ bằng $x^r$ khi $j = r - k$, nên hệ số của $x^r$ ở vế trái là $\sum_{k=0}^{r} \binom{m}{k} \binom{n}{r - k}$. Ở vế phải, hệ số đó là $\binom{m + n}{r}$. Hai đa thức bằng nhau với mọi $x$ thì có cùng các hệ số, nên hai số này bằng nhau.

Để đếm, chọn $r$ người từ $m$ nữ và $n$ nam. Có $\binom{m + n}{r}$ cách. Phân loại các ban theo số nữ $k$: có $\binom{m}{k}$ cách chọn các bạn nữ và $\binom{n}{r - k}$ cách chọn các bạn nam. Cộng theo $k$, ta được vế trái.

Với $m = n = r$ và $\binom{n}{n - k} = \binom{n}{k}$, công thức trở thành $\sum_{k=0}^{n} \binom{n}{k}^2 = \binom{2n}{n}$.
:::

::: hint exr:bnt-root-three
Khai triển cả hai lũy thừa. Điều gì xảy ra với các số hạng có lũy thừa lẻ của $\sqrt{3}$?
:::

::: solution exr:bnt-root-three
Theo định lý nhị thức, $\left(2 + \sqrt{3}\right)^n = \sum_k \binom{n}{k} 2^{n-k} \sqrt{3}^{\,k}$ và $\left(2 - \sqrt{3}\right)^n = \sum_k \binom{n}{k} 2^{n-k} \left(-\sqrt{3}\right)^k$. Trong tổng của hai số này, các số hạng có $k$ lẻ triệt tiêu, và các số hạng có $k$ chẵn xuất hiện hai lần. Với $k$ chẵn, $\sqrt{3}^{\,k} = 3^{k/2}$ là một số tự nhiên. Vậy tổng bằng 2 lần một số tự nhiên, tức là một số tự nhiên chẵn $S_n$.

Vì $0 < 2 - \sqrt{3} < 1$, số $\left(2 - \sqrt{3}\right)^n$ nằm giữa 0 và 1, và nó nhỏ đi rất nhanh. Vậy $\left(2 + \sqrt{3}\right)^n = S_n - \left(2 - \sqrt{3}\right)^n$ nhỏ hơn số tự nhiên $S_n$ một chút. Với $n = 5$, các số hạng với $k = 0, 2, 4$ cho $S_5 = 2\left(32 + 10 \cdot 8 \cdot 3 + 5 \cdot 2 \cdot 9\right) = 2 \cdot 362 = 724$. Vậy $\left(2 + \sqrt{3}\right)^5 \approx 723.9986$, nhỏ hơn 724 một chút.
:::
