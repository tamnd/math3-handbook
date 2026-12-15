---
title: "Số mũ không và số mũ âm"
source: content/S15-polynomials-and-quadratic-equations/01-exponents/03-exp-zero-negative.md
source_hash: "bd9884c7"
translator: agent
reviewed_by: ""
---

Hãy nhìn các lũy thừa của 2 trên một hàng, từ phải sang trái: $16, 8, 4, 2$. Mỗi bước sang trái chia cho 2. Nếu ta tiếp tục với cùng quy tắc đó, các số tiếp theo là $1, \frac{1}{2}, \frac{1}{4}, \frac{1}{8}$. Các số mũ giảm đi 1 sau mỗi bước: $4, 3, 2, 1$, rồi $0, -1, -2, -3$ (@fig:exp-ladder). Vậy quy luật này gợi ý rằng $2^0 = 1$, $2^{-1} = \frac{1}{2}$, $2^{-2} = \frac{1}{4}$ và $2^{-3} = \frac{1}{8}$.

::: figure fig:exp-ladder {fig=s15-exp-ladder width=1}
Các lũy thừa của 2 từ $2^{-3}$ đến $2^4$. Mỗi bước sang phải nhân với 2 và cộng 1 vào số mũ. Mỗi bước sang trái chia cho 2 và bớt 1 ở số mũ. Bước từ $2^1$ đến $2^0$ cho $2 \div 2 = 1$.
:::

Nhưng một quy luật không phải là một chứng minh. @def:exp-power không cho $2^0$ hay $2^{-3}$ một ý nghĩa nào: ta không thể nhân 0 thừa số, hay $-3$ thừa số. Vậy ta được tự do chọn một ý nghĩa. Ta chọn nó sao cho các [[laws-of-exponents|quy tắc tính lũy thừa]] vẫn đúng.

## Vì sao $a^0$ phải bằng 1

Giả sử $a \ne 0$, và quy tắc tích $a^m a^n = a^{m+n}$ cũng phải đúng với $n = 0$. Khi đó $a^1 \cdot a^0 = a^{1+0} = a^1$, nên $a \cdot a^0 = a$. Chia cả hai vế cho $a$, điều này được phép vì $a \ne 0$. Ta được $a^0 = 1$. Vậy chỉ có một cách chọn giữ được quy tắc tích.

::: definition def:exp-zero (Số mũ không)
Với mỗi số $a \ne 0$, lũy thừa với **số mũ không** là
$$ a^0 = 1. $$
:::

Vậy $5^0 = 1$, $(-3)^0 = 1$ và $\left(\frac{2}{7}\right)^0 = 1$. Cơ số phải khác 0; biểu thức $0^0$ được bàn đến trong @rem:exp-zero-zero.

## Vì sao $a^{-n}$ phải bằng $\frac{1}{a^n}$

Lại cho $a \ne 0$, và cho $n \ge 1$ là một số tự nhiên. Nếu quy tắc tích phải đúng với các số mũ $n$ và $-n$, thì $a^n \cdot a^{-n} = a^{n + (-n)} = a^0 = 1$. Chia cho $a^n$, số này khác 0. Ta được $a^{-n} = \frac{1}{a^n}$. Lại chỉ có một cách chọn.

::: definition def:exp-negative (Số mũ âm)
Cho $a \ne 0$ và $n \ge 1$ là một số tự nhiên. Lũy thừa với **số mũ âm** $-n$ là
$$ a^{-n} = \frac{1}{a^n}. $$
:::

Vậy một số mũ âm chỉ số nghịch đảo của một lũy thừa. Hai hàng của @fig:exp-halving cho thấy cùng các số đó dưới dạng diện tích: một hình vuông đơn vị được chia đôi một lần, hai lần và ba lần.

::: figure fig:exp-halving {fig=s15-exp-halving width=0.95}
Một hình vuông đơn vị được chia đôi lặp đi lặp lại. Các phần tô màu có diện tích $2^{-1} = \frac{1}{2}$, $2^{-2} = \frac{1}{4}$ và $2^{-3} = \frac{1}{8}$. Điều tương tự xảy ra với mặt trên của tờ giấy được gấp trong @fig:exp-opening.
:::

::: example ex:exp-negative
(a) $2^{-3} = \frac{1}{2^3} = \frac{1}{8}$.

(b) $10^{-2} = \frac{1}{100} = 0.01$.

(c) $(-4)^{-1} = \frac{1}{-4} = -\frac{1}{4}$.

(d) $\left(\frac{2}{3}\right)^{-2} = \frac{1}{\left(\frac{2}{3}\right)^2} = \frac{1}{\frac{4}{9}} = \frac{9}{4}$.

(e) $\frac{1}{x^{-5}} = \frac{1}{\frac{1}{x^5}} = x^5$ với $x \ne 0$.
:::

Câu (d) cho thấy một cách làm tắt: một phân số với số mũ âm bằng số nghịch đảo của nó với số mũ dương, $\left(\frac{a}{b}\right)^{-n} = \left(\frac{b}{a}\right)^n$ với $a, b \ne 0$. Câu (e) cho thấy một thừa số có số mũ âm có thể chuyển từ mẫu số lên tử số, và dấu của số mũ đổi lại.

::: pitfall pit:exp-negative-sign ($2^{-3}$ có phải là một số âm không?)
Không. Dấu trừ nằm ở số mũ, không nằm trước số. $2^{-3} = \frac{1}{8}$ là số dương, và nó không bằng $-8$ hay $-6$. Một cơ số dương cho một lũy thừa dương với mọi số mũ.
:::

::: remark rem:exp-zero-zero (Các lũy thừa của 0)
Với $n \ge 1$, $0^n = 0$. Nhưng $0^{-1}$ sẽ là $\frac{1}{0}$, mà biểu thức này không có nghĩa, nên 0 không có lũy thừa với số mũ âm. Với $0^0$, lập luận ở trên không dùng được: từ $0 \cdot 0^0 = 0$ ta không tìm được $0^0$, vì ta không thể chia cho 0. Trong cuốn sách này ta không dùng $0^0$. Những cuốn sách sau đôi khi quy ước $0^0 = 1$, vì quy ước đó giữ cho một số công thức được ngắn gọn. Quy ước này là một sự lựa chọn, không phải một sự thật mà ta chứng minh.
:::

## Các quy tắc với mọi số mũ nguyên

Các định nghĩa đã được chọn để giữ quy tắc tích trong hai trường hợp đặc biệt. Bây giờ ta chứng minh rằng cả năm quy tắc đều đúng với mọi số mũ nguyên. Nhắc lại rằng các số nguyên là các số $\ldots, -2, -1, 0, 1, 2, \ldots$ (S10, Chương 1).

Trước hết là một sự thật nhỏ mà ta dùng trong mỗi trường hợp.

::: lemma lem:exp-reciprocal (Số nghịch đảo của một lũy thừa)
Cho $a \ne 0$. Khi đó $a^{-k} = \frac{1}{a^k}$ với mọi số nguyên $k$.
:::

::: proof
Có ba trường hợp. Nếu $k \ge 1$, đây là @def:exp-negative. Nếu $k = 0$, cả hai vế đều bằng 1, theo @def:exp-zero. Nếu $k \le -1$, đặt $j = -k$, nên $j \ge 1$. Theo @def:exp-negative, $a^{k} = a^{-j} = \frac{1}{a^j}$. Vậy $a^j = \frac{1}{a^k}$, và $a^{-k} = a^{j} = \frac{1}{a^k}$.
:::

::: theorem thm:exp-laws-integers (Các quy tắc tính lũy thừa với số mũ nguyên)
Cho $a \ne 0$ và $b \ne 0$, và cho $m$ và $n$ là các số nguyên. Khi đó
$$ a^m a^n = a^{m+n}, \qquad \frac{a^m}{a^n} = a^{m-n}, \qquad \left(a^m\right)^n = a^{mn}, \qquad (ab)^n = a^n b^n, \qquad \left(\frac{a}{b}\right)^n = \frac{a^n}{b^n}. $$
:::

::: proof
Ta chứng minh từng quy tắc một.

Quy tắc tích. Nếu $m \ge 1$ và $n \ge 1$, đây là @prop:exp-product. Nếu một trong hai số mũ bằng 0, chẳng hạn $n = 0$, thì $a^m a^0 = a^m \cdot 1 = a^m = a^{m+0}$. Nếu cả hai số mũ đều âm, đặt $m = -p$ và $n = -q$ với $p, q \ge 1$. Khi đó
$$ a^m a^n = \frac{1}{a^p} \cdot \frac{1}{a^q} = \frac{1}{a^p a^q} = \frac{1}{a^{p+q}} = a^{-(p+q)} = a^{m+n}. $$
Trường hợp cuối cùng là một số mũ dương và một số mũ âm, chẳng hạn $m = p \ge 1$ và $n = -q$ với $q \ge 1$. Khi đó $a^m a^n = \frac{a^p}{a^q}$. Nếu $p > q$, biểu thức này là $a^{p-q}$ theo @prop:exp-quotient. Nếu $p = q$, nó là $1 = a^0$. Nếu $p < q$, thì $\frac{a^q}{a^p} = a^{q-p}$ theo @prop:exp-quotient, nên $\frac{a^p}{a^q} = \frac{1}{a^{q-p}}$, và biểu thức này là $a^{p-q}$ theo @def:exp-negative. Trong mỗi trường hợp ta được $a^{p-q} = a^{m+n}$.

Quy tắc thương. Theo @lem:exp-reciprocal, $\frac{1}{a^n} = a^{-n}$. Vậy $\frac{a^m}{a^n} = a^m a^{-n} = a^{m + (-n)} = a^{m-n}$, theo quy tắc tích.

Lũy thừa của một lũy thừa. Nếu $n \ge 1$, thì $\left(a^m\right)^n$ là một tích của $n$ thừa số $a^m$, nên theo quy tắc tích (dùng $n - 1$ lần) nó là $a^{m + m + \ldots + m} = a^{mn}$. Nếu $n = 0$, cả hai vế đều bằng 1. Nếu $n = -q$ với $q \ge 1$, thì $\left(a^m\right)^{-q} = \frac{1}{\left(a^m\right)^q} = \frac{1}{a^{mq}} = a^{-mq} = a^{mn}$, theo @lem:exp-reciprocal.

Lũy thừa của một tích. Với $n \ge 1$ đây là @prop:exp-product-base, và với $n = 0$ cả hai vế đều bằng 1. Với $n = -q$ và $q \ge 1$, $(ab)^{-q} = \frac{1}{(ab)^q} = \frac{1}{a^q b^q} = \frac{1}{a^q} \cdot \frac{1}{b^q} = a^{-q} b^{-q}$.

Lũy thừa của một thương. Viết $\frac{a}{b} = a \cdot b^{-1}$. Theo quy tắc lũy thừa của một tích và lũy thừa của một lũy thừa, $\left(a b^{-1}\right)^n = a^n \left(b^{-1}\right)^n = a^n b^{-n} = \frac{a^n}{b^n}$.
:::

Định lí có một hệ quả hữu ích. Trong @prop:exp-quotient ta cần $m > n$. Bây giờ điều kiện này không còn nữa: $\frac{a^3}{a^5} = a^{-2} = \frac{1}{a^2}$, và $\frac{a^4}{a^4} = a^0 = 1$. Cả hai kết quả đều khớp với điều ta được khi giản ước các thừa số.

::: example ex:exp-integer-laws
Rút gọn, với $x, y \ne 0$, và viết kết quả chỉ với các số mũ dương.

(a) $x^{-3} \cdot x^5 = x^{2}$.

(b) $\left(x^{-2}\right)^3 = x^{-6} = \frac{1}{x^6}$.

(c) $\frac{x^2 y^{-1}}{x^{-3} y^2} = x^{2 - (-3)} y^{-1 - 2} = x^5 y^{-3} = \frac{x^5}{y^3}$.

(d) $\left(\frac{2x^{-1}}{y^2}\right)^{-2} = \frac{2^{-2} x^{2}}{y^{-4}} = \frac{x^2 y^4}{4}$.
:::

::: example ex:exp-compute-integer
Tính $\frac{6^{-2} \cdot 4^3}{2^5 \cdot 3^{-3}}$ mà không dùng máy tính. Viết mỗi cơ số thành một tích các số nguyên tố: $6^{-2} = 2^{-2} 3^{-2}$ và $4^3 = \left(2^2\right)^3 = 2^6$. Khi đó biểu thức là
$$ \frac{2^{-2} \cdot 3^{-2} \cdot 2^6}{2^5 \cdot 3^{-3}} = 2^{-2 + 6 - 5} \cdot 3^{-2 - (-3)} = 2^{-1} \cdot 3^{1} = \frac{3}{2}. $$
:::

::: check chk:exp-zero-negative
1. Tính $7^0$, $3^{-2}$, $(-2)^{-3}$ và $\left(\frac{1}{5}\right)^{-2}$.
2. Viết chỉ với các số mũ dương: $a^{-4} b^{2}$ và $\frac{1}{c^{-3}}$ (với $a, b, c \ne 0$).
3. Rút gọn $\frac{x^{-2} \cdot x^{7}}{x^{3}}$ với $x \ne 0$.
4. Một học sinh nói: “$2^0 = 0$, vì 0 thừa số thì không cho gì cả.” Bạn sẽ trả lời thế nào?
:::
