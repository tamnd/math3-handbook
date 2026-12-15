---
title: Lời giải
source: content/T1-elementary-number-theory/06-sums-of-squares/solutions.md
source_hash: "2c51a0b7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sqs-two-primes
1. $29 = 5^2 + 2^2$, $37 = 6^2 + 1^2$ và $41 = 5^2 + 4^2$.
2. $x = 1$ và $y = 4$ thỏa mãn, vì $4 \cdot 1 = 4$. Khi đó $1^2 + 4^2 = 17$.
3. Bổ đề Thue vẫn đúng, nhưng không có $a$ nào thỏa $a^2 \equiv -1 \pmod p$, nên không có gì buộc $p \mid x^2 + y^2$.
:::

::: answer chk:sqs-two-all
1. Với $13 = 3^2 + 2^2$ và $17 = 4^2 + 1^2$, đẳng thức cho $(12 - 2)^2 + (3 + 8)^2 = 10^2 + 11^2$ và $(12 + 2)^2 + (3 - 8)^2 = 14^2 + 5^2$.
2. $90 = 2 \cdot 3^2 \cdot 5 = 9^2 + 3^2$ là tổng hai bình phương. $91 = 7 \cdot 13$ và $92 = 2^2 \cdot 23$ thì không, vì 7 và 23 xuất hiện với số mũ một.
3. $50 = 2 \cdot 5^2$, nên $r_2(50) = 4 \cdot 3 = 12$. Các cặp là $(7, 1)$, cho 8 dạng có dấu và có thứ tự, và $(5, 5)$, cho 4 dạng.
:::

::: answer chk:sqs-gaussian
1. $N(3 + 4i) = 25$, và $3 + 4i = (2 + i)^2$, trong đó $2 + i$ có chuẩn là số nguyên tố 5.
2. $2 = -i (1 + i)^2$ và $13 = (3 + 2i)(3 - 2i)$ không phải là số nguyên tố Gauss. 3 và 7 thì phải, vì chúng $\equiv 3 \pmod 4$.
3. $(7 + 5i)/(2 + i) = (19 + 3i)/5 = 3.8 + 0.6i$, nên $\kappa = 4 + i$, và $\rho = 7 + 5i - (4 + i)(2 + i) = -i$, có chuẩn $1 \leq 5/2$.
:::

::: answer chk:sqs-four
1. $15 = 3^2 + 2^2 + 1^2 + 1^2$, $23 = 3^2 + 3^2 + 2^2 + 1^2$ và $30 = 5^2 + 2^2 + 1^2 + 0^2$.
2. $x = 1$, $y = 3$ cho $1 + 9 + 1 = 11$.
3. $r_4(3) = 8(1 + 3) = 32$. Các bộ bốn là $(\pm 1, \pm 1, \pm 1, 0)$ với số 0 ở một trong bốn vị trí, và $4 \cdot 8 = 32$.
:::

## Bài tập

::: solution exr:sqs-write
$97 = 9^2 + 4^2$, $221 = 14^2 + 5^2 = 11^2 + 10^2$ và $1000 = 30^2 + 10^2 = 26^2 + 18^2$. Với bốn bình phương, $31 = 5^2 + 2^2 + 1^2 + 1^2$ và $60 = 7^2 + 3^2 + 1^2 + 1^2$.
:::

::: solution exr:sqs-criterion
$98 = 2 \cdot 7^2 = 7^2 + 7^2$ là tổng hai bình phương. $99 = 3^2 \cdot 11$ thì không, vì $11 \equiv 3$ xuất hiện một lần. $125 = 5^3 = 11^2 + 2^2 = 10^2 + 5^2$ là tổng hai bình phương. $147 = 3 \cdot 7^2$ và $1001 = 7 \cdot 11 \cdot 13$ thì không.
:::

::: solution exr:sqs-factor
$2 = -i (1 + i)^2$, $5 = (2 + i)(2 - i)$, $13 = (3 + 2i)(3 - 2i)$, và $65 = (2 + i)(2 - i)(3 + 2i)(3 - 2i)$. Một phần tử có chuẩn 65 lấy một nhân tử có chuẩn 5 và một nhân tử có chuẩn 13. Sai khác đơn vị và phép liên hợp, $(2 + i)(3 + 2i) = 4 + 7i$ và $(2 + i)(3 - 2i) = 8 - i$. Vậy $65 = 7^2 + 4^2 = 8^2 + 1^2$, và không có cách nào khác.
:::

::: solution exr:sqs-r2-325
$325 = 5^2 \cdot 13$, nên $r_2(325) = 4 \cdot 3 \cdot 2 = 24$. Các biểu diễn là $18^2 + 1^2$, $17^2 + 6^2$ và $15^2 + 10^2$. Mỗi biểu diễn có $x > y > 0$, nên cho 8 cặp có dấu và có thứ tự, và $3 \cdot 8 = 24$.
:::

::: solution exr:sqs-gcd
Phép chia thứ nhất cho $5 + 12i = (3 + i)(3 + 4i) - 3i$. Phép chia thứ hai cho $3 + 4i = (-1 + i)(-3i) + i$, rồi $-3i = -3 \cdot i$ với số dư 0. Vậy ước chung lớn nhất là $i$, một đơn vị, và hai số này nguyên tố cùng nhau. Điều này khớp với các phân tích: $3 + 2i$ và $2 + i$ có các chuẩn khác nhau là 13 và 5, nên chúng không liên kết với nhau, và hai số không có số nguyên tố Gauss chung nào.
:::

::: solution exr:sqs-rational
Viết $n = (a/c)^2 + (b/c)^2$ với các số nguyên $a, b$ và $c \geq 1$. Khi đó $n c^2 = a^2 + b^2$. Theo @thm:sqs-two-squares, mỗi số nguyên tố $q \equiv 3 \pmod 4$ chia $a^2 + b^2$ với số mũ chẵn. Nó cũng chia $c^2$ với số mũ chẵn, nên nó chia $n$ với số mũ chẵn. Theo cùng định lý đó, $n$ là tổng bình phương của hai số nguyên.
:::

::: solution exr:sqs-hypotenuse
Viết $p = x^2 + y^2$. Khi đó $p^2 = (x^2 - y^2)^2 + (2xy)^2$, và cả hai số hạng đều khác không, vì $p$ là số nguyên tố lẻ, nên $x \neq \pm y$ và $xy \neq 0$. Với $13 = 3^2 + 2^2$, tam giác là $5, 12, 13$. Với $29 = 5^2 + 2^2$, tam giác là $21, 20, 29$. Với 7, một tam giác như vậy sẽ cho $49 = a^2 + b^2$ với $a, b > 0$. Theo @lem:sqs-divides-both, $7 \mid a$ và $7 \mid b$, nên một trong hai số bằng 0. Vậy không có tam giác nào.
:::

::: solution exr:sqs-uniqueness
Với $p = 2$, khẳng định là hiển nhiên, nên giả sử $p$ lẻ. Chứng minh thứ nhất: $a + bi$ và $c + di$ có chuẩn là số nguyên tố $p$, nên chúng là số nguyên tố Gauss. Từ $(a + bi)(a - bi) = (c + di)(c - di)$ và tính phân tích duy nhất, $c + di$ bằng một đơn vị nhân với $a + bi$ hoặc $a - bi$. Nhân với $\pm 1$ và $\pm i$ chỉ đổi dấu và đổi chỗ phần thực với phần ảo, nên $\{c^2, d^2\} = \{a^2, b^2\}$.

Chứng minh thứ hai: theo modulo $p$ ta có $b^2 \equiv -a^2$ và $d^2 \equiv -c^2$, nên $(ac + bd)(ac - bd) = a^2 c^2 - b^2 d^2 \equiv a^2 c^2 - a^2 c^2 = 0$. Theo đẳng thức của @prop:sqs-brahmagupta, $p^2 = (ac + bd)^2 + (ad - bc)^2 = (ac - bd)^2 + (ad + bc)^2$. Giả sử $p \mid ac + bd$. Vì $|ac + bd| \leq p$, nên hoặc $ac + bd = \pm p$ và $ad = bc$, hoặc $ac + bd = 0$. Các vectơ $(a, b)$ và $(c, d)$ có cùng độ dài, nên trong trường hợp thứ nhất $(c, d) = \pm (a, b)$, và trong trường hợp thứ hai $(c, d) = \pm (-b, a)$. Trường hợp $p \mid ac - bd$ cũng vậy, với $d$ được thay bằng $-d$. Vậy $p$ có 8 biểu diễn $(\pm a, \pm b)$ và $(\pm b, \pm a)$, và không có biểu diễn nào khác; chúng phân biệt vì $a \neq \pm b$ và $ab \neq 0$.
:::

::: solution exr:sqs-x2-2y2
Nếu $p = x^2 + 2y^2$ lẻ, thì $x$ lẻ và $x^2 \equiv 1 \pmod 8$, còn $2y^2$ bằng $0$ hoặc $2$ theo modulo 8. Vậy $p \equiv 1$ hoặc $3 \pmod 8$. Ngược lại, với các $p$ này, các luật bổ sung cho $\left(\frac{-2}{p}\right) = \left(\frac{-1}{p}\right)\left(\frac{2}{p}\right) = 1$. Chọn $a$ với $a^2 \equiv -2$, và áp dụng bổ đề Thue: $ax \equiv y$ với $0 < |x|, |y| < \sqrt p$. Khi đó $y^2 + 2x^2 \equiv (a^2 + 2) x^2 \equiv 0 \pmod p$ và $0 < y^2 + 2x^2 < 3p$. Nếu nó bằng $p$, ta đã xong. Nếu nó bằng $2p$, thì $y$ chẵn, $y = 2y'$, và $p = x^2 + 2y'^2$.
:::

::: solution exr:sqs-sqrt-minus-5
Chuẩn có tính nhân, giống như với $\mathbb{Z}[i]$. Các chuẩn là $N(2) = 4$, $N(3) = 9$ và $N(1 \pm \sqrt{-5}) = 6$. Một ước không phải $\pm 1$ và không phải $\pm$ chính số đó sẽ có chuẩn 2 hoặc 3. Nhưng $a^2 + 5b^2 = 2$ hoặc $3$ không có nghiệm, vì buộc phải có $b = 0$ và 2, 3 không phải là số chính phương. Số 2 không bằng $\pm (1 \pm \sqrt{-5})$, nên hai phân tích của 6 là khác nhau. Phép chia có dư không thực hiện được: với $\alpha = 1 + \sqrt{-5}$ và $\beta = 2$, bốn ứng viên gần nhất $\kappa = 0, 1, \sqrt{-5}, 1 + \sqrt{-5}$ đều cho số dư có chuẩn 6, lớn hơn $N(2) = 4$. Hình chữ nhật có các cạnh 1 và $\sqrt 5$ quá dài cho bước làm tròn.
:::

::: solution exr:sqs-descent
Ta chứng minh một điều mạnh hơn: với mỗi $k \geq 1$, mọi nghiệm của $x^2 + y^2 + z^2 = 2^k xyz$ đều có $x, y, z$ cùng chẵn. Vế phải chẵn, nên trong $x, y, z$ có một số chẵn các số lẻ. Nếu có hai số lẻ, vế trái đồng dư $2 \pmod 4$, còn vế phải chia hết cho $2^{k+1} \geq 4$, vì số thứ ba chẵn. Vậy cả ba số đều chẵn, và $(x/2, y/2, z/2)$ là nghiệm của phương trình với $2^{k+1}$. Bằng quy nạp, $2^m$ chia hết $x, y, z$ với mọi $m$, nên $x = y = z = 0$.
:::

::: solution exr:sqs-zagier
Viết $s' = \iota(s) = (x', y', z')$. Trong trường hợp thứ nhất, $x' = x + 2z > 2z = 2y'$, nên $s'$ thuộc trường hợp thứ ba. Trong trường hợp thứ ba, $x' = x - 2y < x - 2y + z = y' - z'$, nên $s'$ thuộc trường hợp thứ nhất. Trong trường hợp thứ hai, $x' = 2y - x < 2y = 2y'$ và $y' - z' = 2y - x - z < x'$, nên $s'$ thuộc trường hợp thứ hai. Bây giờ áp dụng các công thức hai lần. Từ trường hợp thứ nhất, $\iota(s') = (x' - 2y', x' - y' + z', y') = (x, y, z)$. Từ trường hợp thứ ba, $\iota(s') = (x' + 2z', z', y' - x' - z') = (x, y, z)$. Từ trường hợp thứ hai, $\iota(s') = (2y - (2y - x), y, (2y - x) - y + (x - y + z)) = (x, y, z)$.

Với $p = 29$, $S = \{(1, 1, 7), (1, 7, 1), (3, 1, 5), (3, 5, 1), (5, 1, 1)\}$. Phép đổi chỗ giữ cố định $(5, 1, 1)$, và $29 = 5^2 + 2^2$.
:::

::: solution exr:sqs-liouville
Vì $(a + b)^4 + (a - b)^4 = 2a^4 + 12 a^2 b^2 + 2b^4$, vế phải bằng $6 \sum a_i^4 + 12 \sum_{i < j} a_i^2 a_j^2$, do mỗi $a_i$ nằm trong ba cặp. Biểu thức này bằng $6 (\sum a_i^2)^2$. Vậy nếu $m$ là tổng của bốn bình phương, thì $6m^2$ là tổng của 12 lũy thừa bậc bốn. Bây giờ viết $n = 6N + r$ với $0 \leq r \leq 5$ và $N = m_1^2 + m_2^2 + m_3^2 + m_4^2$ theo @thm:sqs-four-squares. Mỗi $m_i$ lại là tổng của bốn bình phương, nên $6N = \sum 6 m_i^2$ là tổng của 48 lũy thừa bậc bốn, và $r$ là tổng của $r$ bản sao của $1^4$. Tổng cộng có nhiều nhất 53 lũy thừa bậc bốn.
:::

::: solution exr:sqs-count
Cả hai phương pháp đều tìm được 216.341 tổng hai bình phương không vượt quá $10^6$. Tiêu chuẩn cần ước nguyên tố nhỏ nhất của mỗi $n$, lấy từ một cái sàng, rồi đến số mũ của các số nguyên tố $\equiv 3 \pmod 4$. Phép thử `TestCount` của gói `squares` thực hiện cách đếm thứ nhất. Vì $10^6 / \sqrt{\log 10^6} \approx 269{,}040$, tỉ số xấp xỉ $0.80$. Vậy các tổng hai bình phương thưa dần nhanh hơn $x$ một chút, khoảng bằng thừa số $1/\sqrt{\log x}$.
:::
