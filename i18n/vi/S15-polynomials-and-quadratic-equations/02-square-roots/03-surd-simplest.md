---
title: "Rút gọn căn thức"
source: content/S15-polynomials-and-quadratic-equations/02-square-roots/03-surd-simplest.md
source_hash: "817404bd"
translator: agent
reviewed_by: ""
---

$\sqrt{8} + \sqrt{18}$ có bằng $\sqrt{50}$ không? Máy tính cho $2.828 + 4.243 = 7.071$ và $\sqrt{50} = 7.071$. Vậy có vẻ là bằng. Nhưng $\sqrt{8} + \sqrt{18}$ không phải là $\sqrt{8 + 18} = \sqrt{26} \approx 5.10$. Để thấy điều gì xảy ra, ta đưa thừa số chính phương lớn nhất ra khỏi mỗi căn: $\sqrt{8} = \sqrt{4 \cdot 2} = 2\sqrt{2}$, $\sqrt{18} = \sqrt{9 \cdot 2} = 3\sqrt{2}$ và $\sqrt{50} = \sqrt{25 \cdot 2} = 5\sqrt{2}$. Bây giờ tổng là $2\sqrt{2} + 3\sqrt{2} = 5\sqrt{2}$, giống như 2 quả táo và 3 quả táo là 5 quả táo.

@fig:surd-multiples cho thấy các số này dưới dạng độ dài. Đường chéo của một ô vuông trên lưới có độ dài $\sqrt{2}$. Một đường chéo đi qua 2 ô vuông có độ dài $\sqrt{2^2 + 2^2} = \sqrt{8}$, và nó gồm 2 đường chéo nhỏ. Vậy ta có thể nhìn thấy $\sqrt{8} = 2\sqrt{2}$.

::: figure fig:surd-multiples {fig=s15-surd-multiples width=0.85}
Các đường chéo trên một lưới. Đường chéo của một ô vuông có độ dài $\sqrt{2}$. Đường chéo của một hình vuông 2 nhân 2 đi qua một điểm lưới ở giữa nó và gồm 2 đoạn như thế, nên $\sqrt{8} = 2\sqrt{2}$. Các đường chéo của các hình vuông 3 nhân 3 và 5 nhân 5 cho $\sqrt{18} = 3\sqrt{2}$ và $\sqrt{50} = 5\sqrt{2}$.
:::

## Dạng tối giản

::: definition def:surd-simplest (Dạng căn thức tối giản)
Một căn thức $k\sqrt{n}$, với một số hữu tỉ $k$ và một số tự nhiên $n \ge 2$, ở **dạng căn thức tối giản** khi $n$ không có thừa số chính phương nào lớn hơn 1. Nghĩa là không có số chính phương nào trong các số $4, 9, 16, 25, \ldots$ chia hết $n$. Ngoài ra, không có phân số nào dưới dấu căn, và không có căn nào ở mẫu số.
:::

Vậy $5\sqrt{2}$, $3\sqrt{10}$ và $\frac{1}{2}\sqrt{3}$ ở dạng căn thức tối giản. Các căn thức $\sqrt{50}$, $2\sqrt{12}$ và $\sqrt{\frac{1}{2}}$ thì không: 25 chia hết 50, 4 chia hết 12, và $\sqrt{\frac{1}{2}}$ có một phân số dưới dấu căn.

Để đưa $\sqrt{n}$ về dạng tối giản, hãy viết $n$ thành một tích các số nguyên tố. Mỗi cặp số nguyên tố bằng nhau cho một số chính phương, và nó ra khỏi căn thành một thừa số.

::: example ex:surd-simplify
(a) $\sqrt{72} = \sqrt{2^3 \cdot 3^2} = \sqrt{2^2 \cdot 3^2} \cdot \sqrt{2} = 2 \cdot 3 \cdot \sqrt{2} = 6\sqrt{2}$.

(b) $\sqrt{300} = \sqrt{100 \cdot 3} = 10\sqrt{3}$.

(c) $\sqrt{252} = \sqrt{2^2 \cdot 3^2 \cdot 7} = 6\sqrt{7}$.

(d) $5\sqrt{48} = 5\sqrt{16 \cdot 3} = 5 \cdot 4\sqrt{3} = 20\sqrt{3}$.

(e) $\sqrt{\dfrac{3}{4}} = \dfrac{\sqrt{3}}{\sqrt{4}} = \dfrac{\sqrt{3}}{2}$.
:::

::: example ex:surd-not-simplest
Căn thức $2\sqrt{18}$ không ở dạng căn thức tối giản, vì 9 chia hết 18. Bước đầu $2\sqrt{18} = 2\sqrt{9}\sqrt{2}$ là đúng, nhưng một số học sinh dừng lại ở $2 \cdot 9\sqrt{2}$. Dạng đúng là $2 \cdot 3\sqrt{2} = 6\sqrt{2}$, vì $\sqrt{9} = 3$, không phải 9.
:::

Một thói quen tốt là tìm thừa số chính phương lớn nhất trước. Nếu bạn lấy một thừa số nhỏ hơn, bạn phải làm tiếp: $\sqrt{72} = \sqrt{4 \cdot 18} = 2\sqrt{18} = 2 \cdot 3\sqrt{2} = 6\sqrt{2}$. Kết quả vẫn như thế, nhưng có nhiều bước hơn.

## Căn thức đồng dạng

::: definition def:surd-like (Căn thức đồng dạng)
Hai căn thức ở dạng căn thức tối giản là **căn thức đồng dạng** khi chúng có cùng một số dưới dấu căn. Vậy $k\sqrt{n}$ và $m\sqrt{n}$ là các căn thức đồng dạng.
:::

Vậy $2\sqrt{3}$ và $-7\sqrt{3}$ là các căn thức đồng dạng, còn $\sqrt{8}$ và $\sqrt{50}$ trở thành căn thức đồng dạng sau khi ta rút gọn chúng. Các căn thức $\sqrt{2}$ và $\sqrt{3}$ không đồng dạng.

Ta cộng các căn thức đồng dạng bằng tính chất phân phối, như khi cộng các hạng tử đồng dạng trong đại số: $k\sqrt{n} + m\sqrt{n} = (k + m)\sqrt{n}$. Các căn thức không đồng dạng thì giữ nguyên. Tổng $\sqrt{2} + \sqrt{3}$ không thể viết thành một căn thức $k\sqrt{n}$ duy nhất (@exr:surd-sum-not-one).

::: example ex:surd-add
(a) $3\sqrt{5} + 4\sqrt{5} - \sqrt{5} = (3 + 4 - 1)\sqrt{5} = 6\sqrt{5}$.

(b) $\sqrt{12} + \sqrt{27} = 2\sqrt{3} + 3\sqrt{3} = 5\sqrt{3}$.

(c) $\sqrt{50} - \sqrt{18} + \sqrt{3} = 5\sqrt{2} - 3\sqrt{2} + \sqrt{3} = 2\sqrt{2} + \sqrt{3}$.

(d) $\sqrt{20} + \sqrt{\dfrac{1}{5}}$. Trước hết, $\sqrt{20} = 2\sqrt{5}$. Tiếp theo, $\sqrt{\dfrac{1}{5}} = \dfrac{1}{\sqrt{5}} = \dfrac{\sqrt{5}}{5}$, theo phương pháp của mục sau. Vậy tổng bằng $2\sqrt{5} + \frac{1}{5}\sqrt{5} = \frac{11}{5}\sqrt{5}$.
:::

## Tích của các tổng

Tính chất phân phối khai triển các tích của các tổng có căn thức, như với các chữ. Sau đó quy tắc tích biến $\sqrt{a}\sqrt{b}$ thành $\sqrt{ab}$, và $\sqrt{a}\sqrt{a}$ thành $a$.

::: example ex:surd-expand
(a) $\sqrt{2}\left(3 + \sqrt{2}\right) = 3\sqrt{2} + 2$.

(b) $\left(2 + \sqrt{3}\right)\left(1 + \sqrt{3}\right) = 2 + 2\sqrt{3} + \sqrt{3} + 3 = 5 + 3\sqrt{3}$.

(c) $\left(1 + \sqrt{2}\right)^2 = \left(1 + \sqrt{2}\right)\left(1 + \sqrt{2}\right) = 1 + \sqrt{2} + \sqrt{2} + 2 = 3 + 2\sqrt{2}$.

(d) $\left(\sqrt{5} - \sqrt{2}\right)\left(\sqrt{5} + \sqrt{2}\right) = 5 + \sqrt{10} - \sqrt{10} - 2 = 3$.
:::

Trong (d), các căn thức triệt tiêu nhau và còn lại một số tự nhiên. Đây là ý tưởng của mục sau.

## Tổng của các căn không phải là căn của tổng

::: pitfall pit:surd-sum ($\sqrt{a} + \sqrt{b} = \sqrt{a + b}$ có đúng không?)
Không. Với $a = 9$ và $b = 16$ ta được $\sqrt{9} + \sqrt{16} = 3 + 4 = 7$, nhưng $\sqrt{9 + 16} = \sqrt{25} = 5$. Quy tắc tích $\sqrt{a}\sqrt{b} = \sqrt{ab}$ là đúng, nhưng không có quy tắc như thế cho tổng. Tương tự, $\sqrt{x^2 + 9}$ không phải là $x + 3$.
:::

Ví dụ $3 + 4 > 5$ là một tam giác vuông có các cạnh 3, 4 và 5. @fig:surd-triangle cho thấy cùng hình vẽ đó đúng với mọi $a$ và $b$ dương.

::: figure fig:surd-triangle {fig=s15-surd-triangle width=0.6}
Một tam giác vuông có các cạnh góc vuông $\sqrt{a}$ và $\sqrt{b}$ có cạnh huyền $\sqrt{a + b}$, theo định lí Pythagoras. Đường đi dọc theo hai cạnh góc vuông dài hơn cạnh huyền thẳng, nên $\sqrt{a} + \sqrt{b} > \sqrt{a + b}$. Ở đây $a = 9$ và $b = 16$.
:::

Hình vẽ dùng sự kiện rằng đường thẳng là đường ngắn nhất. Đây là một chứng minh chỉ dùng các số.

::: proposition prop:surd-sum (Một tổng của các căn)
Cho $a > 0$ và $b > 0$. Khi đó $\sqrt{a} + \sqrt{b} > \sqrt{a + b}$.
:::

::: proof
Cho $s = \sqrt{a} + \sqrt{b}$, một số dương. Khai triển ra, ta được
$$ s^2 = \left(\sqrt{a} + \sqrt{b}\right)^2 = a + 2\sqrt{a}\sqrt{b} + b = a + b + 2\sqrt{ab}. $$
Vì $ab > 0$, số $2\sqrt{ab}$ là số dương, nên $a + b < s^2$. Cả hai số đều dương, nên @prop:surd-increasing cho $\sqrt{a + b} < \sqrt{s^2}$. Cuối cùng, $\sqrt{s^2} = s$ theo @prop:surd-sqrt-square, vì $s > 0$. Vậy $\sqrt{a + b} < \sqrt{a} + \sqrt{b}$.
:::

::: check chk:surd-simplest
1. Viết dưới dạng căn thức tối giản: $\sqrt{45}$, $\sqrt{98}$, $3\sqrt{24}$, $\sqrt{\dfrac{7}{9}}$.
2. Tính $\sqrt{27} + \sqrt{75} - \sqrt{48}$.
3. Khai triển $\left(3 - \sqrt{2}\right)^2$.
4. $\sqrt{16 + 9} = 4 + 3$ có đúng không? Hãy nêu lí do.
:::
