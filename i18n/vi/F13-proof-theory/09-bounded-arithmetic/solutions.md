---
title: "Lời giải"
source: content/F13-proof-theory/09-bounded-arithmetic/solutions.md
source_hash: "36a018e9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:barm-opening

1. Nhiều nhất 15. Số $x \cdot x + x = x \cdot (x + 1)$ nhiều nhất là $99999 \cdot 100000$, nên nó có nhiều nhất mười chữ số, và thừa số cuối có năm chữ số.
2. Khẳng định nói về $x$ lớn. Với $x = 5$, các số mũ là 9 và 5. Nếu $x \ge 37$ thì $|x| \cdot |x|$ nhỏ hơn $x$, và $2^x$ là số lớn hơn.
3. Nó thực hiện nhiều nhất $x + 1$ bước, và đây là một đa thức theo $x$. Nếu $x$ có $n$ chữ số nhị phân thì $\sqrt{x}$ ít nhất là $2^{(n - 1) / 2}$. Số này tăng nhanh hơn mỗi đa thức theo $n$.
:::

::: answer chk:barm-parikh

1. Ta chỉ biết bước từ $\varphi(x)$ đến $\varphi(S(x))$ với $x$ thuộc $I$. Với các phần tử của $M$ nằm ngoài $I$, ta không biết gì. Khi có $x \le a$ ở phía trước, bước ấy đúng với chúng vì một lý do đơn giản: tiền đề $S(x) \le a$ sai.
2. Hạng thức $x$, vì $y \le y \cdot y \le x$.
3. Có. Bằng quy nạp theo $x$, ta chỉ ra rằng có một lũy thừa của hai là $y$ với $x < y \le 2x + 1$: nếu $y = S(x)$, hãy lấy $2y$ cho $S(x)$, còn nếu không thì giữ nguyên $y$. Theo định lý, không chứng minh nào cho một lũy thừa của hai lớn hơn mỗi đa thức theo $x$.
:::

::: answer chk:barm-smash

1. Ta có $|12| = 4$ và $|16| = 5$, nên $12 \mathbin{\#} 16 = 2^{20} = 1048576$.
2. Không. Số thứ nhất có số mũ $(|x| \cdot |y| + 1) \cdot |z|$, và số thứ hai có số mũ $|x| \cdot (|y| \cdot |z| + 1)$. Chúng khác nhau khi $|x| \ne |z|$. Với $x = 1$, $y = 0$, $z = 0$, ta được $2^0 = 1$ và $1 \mathbin{\#} 1 = 2$.
3. Không. Một chứng minh sẽ cho một hạng thức $t$ với $2^x \le t(x)$. Theo @prop:barm-growth, độ dài của $t(x)$ nhiều nhất là một đa thức theo $|x|$, nhưng độ dài của $2^x$ là $x + 1$.
:::

::: answer chk:barm-cobham

1. Trong hệ nhị phân, $6 = 110$ và $7 = 111$. Các tổng là 0, rồi $0 + 1 + 1 = 2$, rồi $4 + 1 + 1 = 6$, rồi $12 + 0 + 1 = 13$.
2. Ta có $f(z) = 2^{|z|}$, nên độ dài của nó là $|z| + 1$. Một cận là $z \mathbin{\#} 1$, và ở đây cận này bằng $f(z)$.
3. Trong phép đệ quy. Không có $k$ thì độ dài của $v$ có thể tăng gấp đôi trong mỗi vòng, như trong @ex:barm-unbounded. Khi đó không đa thức nào chặn thời gian của các vòng cuối.
:::

::: answer chk:barm-formulas

1. Công thức này có hai lượng từ và bắt đầu bằng $\exists$, nên nó thuộc $\Sigma^b_2$. Phủ định của nó là $\forall y \le x \, \exists z \le y \; \mathrm{rem}(x, z + \bar{2}) = 0$, và công thức này thuộc $\Pi^b_2$.
2. Một số không có chữ số 0 nào ở đầu, nhưng từ $v$ có thể có chúng. Không có chữ số 1 ấy thì các từ 1, 01 và 001 sẽ là cùng một số.
3. Công thức $\exists y \le x \; \bigl( y \cdot y \le x \wedge z \cdot z = x \mathbin{\dot{-}} y \cdot y \bigr)$, trong đó $z$ thay cho hạng thức “căn bậc hai nguyên của $x \mathbin{\dot{-}} y \cdot y$”.
:::

::: answer chk:barm-theories

1. Các số $0, 1, 3, 6, 12, 25, 50, 100$. Đó là bảy bước.
2. Bước quy nạp cần căn của $\lfloor x / 4 \rfloor$, và quy nạp đa thức chỉ cho những gì ta biết về $\lfloor x / 2 \rfloor$. Phần thứ hai của $B$ mang theo căn cũ hơn.
3. Bước nhảy thứ hai xuất phát từ $x + e$, không phải từ $x$. Vì vậy ta cũng phải biết $C(e)$ cho điểm xuất phát này.
:::

::: answer chk:barm-witnessing

1. Trong định nghĩa của $h$ ở @eq:barm-witness-recursion. Cận $s(y)$ làm cho nó trở thành một phép đệ quy bị chặn theo ký hiệu. Chứng minh dùng cận ấy một lần nữa ở chỗ chỉ ra rằng phép cắt giá trị không làm gì cả: một nhân chứng cho $E$ nhiều nhất là $s(t_{u + 1})$.
2. Sẽ có một hàm thuộc $\mathsf{FP}$ tìm ra một số nguyên tố lớn hơn $x$. Ta không biết thuật toán nào cho việc này mà trong mọi trường hợp chỉ cần thời gian đa thức theo độ dài của $x$.
3. Các số là $0, 1, 2, 4, 9, 18, 37$, và các cặp là $(0, 0)$, $(1, 0)$, $(1, 1)$, $(2, 1)$, $(3, 2)$, $(4, 3)$, $(6, 4)$. Trong bước cuối, $b = 3$ và $7^2 > 37$.
:::

::: answer chk:barm-complexity

1. Bước thứ nhất. Khi đó câu $\forall x \, \exists w \, (\dots)$ đúng, nhưng ta không có chứng minh nào của câu ấy trong $\mathsf{S}^1_2$. Vì vậy định lý nhân chứng không cho hàm nào.
2. Quan hệ bao hàm $\mathsf{T}^i_2 \subseteq \mathsf{S}^{i + 1}_2$ với mỗi $i \ge 1$, theo phần 1 của @thm:barm-collapse. Với các quan hệ bao hàm $\mathsf{S}^i_2 \subseteq \mathsf{T}^i_2$, ta không biết thêm được gì.
3. Người ta chưa biết điều này. Nếu $\mathrm{P} = \mathrm{NP}$ đúng thì các công thức $\Sigma^b_1$ chỉ định nghĩa các tập thuộc P. Nhưng $\mathsf{S}^1_2$ không nhất thiết chứng minh được rằng chúng tương đương với các công thức không có lượng từ.
:::

::: answer chk:barm-computing

1. Hàm ấy cần 1000 vòng. Căn của $2^{1000} - 1$ là $2^{500} - 1$, nên phép tìm kiếm cần $2^{500}$ phép thử.
2. Hai phần có $s = 1$, $p = 2$ và $s = 2$, $p = 1$. Các số lớn hơn là $s = p = 2$.
3. Trong dòng 2. Độ dài của $v$ tăng gấp đôi trong mỗi vòng, nên việc đọc và viết $v$ mất khoảng $2^j$ bước trong vòng $j$.
:::

## Bài tập

::: solution exr:barm-five-lengths
Các độ dài là $0, 1, 5, 5, 10$. Vì $x \mathbin{\#} 1 = 2^{|x|}$ nên chỉ có 17 và 31 có cùng giá trị, là 32.
:::

::: solution exr:barm-seven
Ta có $|7| = 3$, nên $7 \mathbin{\#} 7 = 2^9 = 512$, một số có 10 chữ số. Chỉ có độ dài của $y$ là quan trọng, nên $y$ có thể là 4, 5, 6 hoặc 7.
:::

::: solution exr:barm-four-growths

1. Bản thân hàm này là một hạng thức: $S(x) \cdot S(x) \cdot S(x) \cdot S(x) \cdot S(x)$.
2. Hạng thức $x \mathbin{\#} (x \mathbin{\#} x)$ là $2^{n \cdot (n^2 + 1)}$ với $n = |x|$, và số này ít nhất là $2^{n^3}$.
3. Từ $x < 2^{|x|}$ ta được $x^{|x|} \le 2^{|x| \cdot |x|} = x \mathbin{\#} x$.
4. Không có hạng thức nào. Nếu $x$ có $n \ge 1$ chữ số thì $y \ge 2^{(n - 1) / 2} - 1$. Vì vậy độ dài của $2^y$ lớn hơn mỗi đa thức theo $n$, và @prop:barm-growth không cho phép một hạng thức làm điều này.
:::

::: solution exr:barm-thousand
Các số là $0, 1, 3, 7, 15, 31, 62, 125, 250, 500, 1000$. Đó là mười bước, bằng đúng $|1000|$. Trong hệ nhị phân, 1000 là 1111101000. Các bước đến 1, 3, 7, 15, 31 và 125 cộng thêm một, vì chúng đọc một chữ số 1.
:::

::: solution exr:barm-smash-digit
Ta có $|2y + 1| = |y| + 1$ với mọi $y$. Vậy số mũ của $x \mathbin{\#} (2y + 1)$ là $|x| \cdot |y| + |x|$, và $x \mathbin{\#} 1 = 2^{|x|}$. Với $2y$, độ dài là $|y| + 1$ nếu $y > 0$, và đẳng thức đúng. Với $y = 0$, vế trái là $x \mathbin{\#} 0 = 1$ và vế phải là $2^{|x|}$. Hai số này chỉ bằng nhau khi $x = 0$.
:::

::: solution exr:barm-multiplication
Đặt $m(x, 0) = 0$ và $m(x, z) = 2 \cdot m(x, \lfloor z / 2 \rfloor) + c(z \bmod 2, 0, x)$. Điều này đúng, vì $z = 2 \lfloor z / 2 \rfloor + (z \bmod 2)$. Tổng ở đây là hàm của @ex:barm-addition. Làm cận, hãy lấy $k(x, z) = (2x + 1) \mathbin{\#} (2z + 1)$. Bước đệ quy cho $x \cdot z$, và
$$ x \cdot z < 2^{|x| + |z|} \le 2^{(|x| + 1) \cdot (|z| + 1)} = k(x, z) . $$
Vậy bằng quy nạp theo các chữ số của $z$, phép cắt giá trị không bao giờ tác động. Với $z = 5$, ta đi qua $0, 1, 2, 5$. Các giá trị là $0$, $0 + 6 = 6$, $12 + 0 = 12$ và $24 + 6 = 30$.
:::

::: solution exr:barm-no-smash

1. Ta quy nạp theo hạng thức, với các bất đẳng thức trong chứng minh của @prop:barm-growth. Với $0$ và $x$, lấy $c = 1$. Nếu $c$ ứng với $t$ và $d$ ứng với $s$, thì $|S(t)| \le |t| + 1$ dùng được với $c + 1$, còn $t + s$ và $t \cdot s$ thì với $c + d + 1$.
2. Ta có $|x \mathbin{\#} x| = |x|^2 + 1$. Nếu $|x| \ge 2c$ thì $c |x| + c \le 2c |x| \le |x|^2$ với $|x| \ge 1$. Vậy $t(x)$ có ít chữ số hơn $x \mathbin{\#} x$.
3. Không. Theo @thm:barm-parikh, sẽ có một hạng thức $t$ với $+$ và $\cdot$ sao cho $x \mathbin{\#} x \le t(x)$ với mọi $x$, trái với phần 2.
:::

::: solution exr:barm-mod-three
Ta dùng quy nạp cho công thức
$$ \exists q \le x \; \bigl( x = 3q \; \vee \; x = 3q + 1 \; \vee \; x = 3q + 2 \bigr) . $$
Với $x = 0$, lấy $q = 0$. Với bước quy nạp, nếu $x = 3q$ hoặc $x = 3q + 1$ thì cùng số $q$ ấy dùng được cho $S(x)$. Nếu $x = 3q + 2$ thì $S(x) = 3 (q + 1)$, và $q + 1 \le S(x)$.

Bây giờ giả sử $3q + r = 3q' + r'$ với $r, r' \le 2$. Nếu $q < q'$ thì $q + 1 \le q'$, và $3q + r < 3q + 3 \le 3q' + r'$, mâu thuẫn. Tương tự, không thể có $q' < q$. Vậy $q = q'$, và khi đó $r = r'$.
:::

::: solution exr:barm-two-variables
Theo @thm:barm-parikh, có một hạng thức $t(x_1, x_2)$ sao cho $\exists y \le t(x_1, x_2) \, \theta$ chứng minh được, và do đó đúng với mọi số. Bằng quy nạp theo hạng thức, có một $k$ với $t(a, b) \le (a + b + 2)^k$. Với $0$, $x_1$ và $x_2$, lấy $k = 1$. Nếu $k$ và $l$ ứng với $t$ và $s$, thì $k + l$ dùng được cho tích. Và $k + 1$ dùng được cho $S(t)$, còn $k + l + 1$ thì cho $t + s$, vì $u^k + u^l \le 2 u^{k + l} \le u^{k + l + 1}$ với $u \ge 2$.

Không phải lúc nào cũng có một cận chỉ phụ thuộc vào $a$. Hãy lấy công thức $y = x_2$ làm $\theta$.
:::

::: solution exr:barm-prime

1. Công thức $\forall y \le x \; \bigl( \bar{1} < x \wedge (y \le \bar{1} \vee y = x \vee \mathrm{rem}(x, y) \ne 0) \bigr)$. Với $x = 0$ và $x = 1$, phần $\bar{1} < x$ sai. Với $x = 2$, mỗi $y \le 2$ thỏa mãn phần trong ngoặc.
2. Gọi $P(x)$ là công thức của phần 1. Lấy $\exists u \le x \; \bigl( \mathrm{rem}(x, u) = 0 \wedge P(u) \wedge P(\mathrm{div}(x, u)) \bigr)$, trong đó $\mathrm{div}$ là ký hiệu cho thương. Phần trong ngoặc thuộc $\Pi^b_1$ theo @lem:barm-closure, nên công thức này thuộc $\Sigma^b_2$. Nếu phép thử số nguyên tố là một ký hiệu hàm thì phần trong ngoặc không có lượng từ và công thức thuộc $\Sigma^b_1$.
:::

::: solution exr:barm-one-quantifier
Một số $w = \langle u, v \rangle$ chứa cả hai nhân chứng.

1. Công thức $\exists w \le \langle x, y \rangle \; \bigl( \ell(w) \cdot \ell(w) = x \wedge r(w) \cdot r(w) \cdot r(w) = y \bigr)$. Nhân chứng là $\langle 6, 3 \rangle = 9^2 + 6 = 87$, và cận là $\langle 36, 27 \rangle = 63^2 + 36 = 4005$.
2. Cùng công thức ấy với $\vee$. Bây giờ $\langle 0, 3 \rangle = 9$ là một nhân chứng, và cận là $\langle 35, 27 \rangle = 62^2 + 35 = 3879$. Chỉ đòi hỏi một $w \le x + y$ với $w \cdot w = x$ hoặc $w \cdot w \cdot w = y$ cũng đủ, và khi đó 3 là một nhân chứng.
3. Công thức $\exists w \le \langle x, x \rangle \; \bigl( r(w) \le \ell(w) \wedge \ell(w)^3 + r(w)^3 = x \bigr)$, trong đó $u^3$ là cách viết ngắn của $u \cdot u \cdot u$. Vì $35 = 27 + 8$ nên nhân chứng là $\langle 3, 2 \rangle = 5^2 + 3 = 28$. Cận là $70^2 + 35 = 4935$.
:::

::: solution exr:barm-other-proofs

1. Gọi $D(y)$ là $\forall x \le y \, A(x)$. Công thức $D(0)$ là $A(0)$. Giả sử $D(y)$ đúng. Khi đó $A(x)$ đúng với mọi $x \le y$, và nói riêng đúng với $\lfloor S(y) / 2 \rfloor$, số này nhiều nhất là $y$. Vậy $A(S(y))$ đúng, và cùng với nó là $D(S(y))$. Công thức $D$ thuộc $\Pi^b_{i + 1}$. Quy nạp thông thường cho nó suy ra từ quy nạp thông thường cho $\Sigma^b_{i + 1}$, bằng cách đi xuống từ một chỗ mà $D$ sai. Vậy đây là một chứng minh trong $\mathsf{T}^{i + 1}_2$, còn @prop:barm-s-in-t chỉ cần $\mathsf{T}^i_2$.
2. Giả sử $C(0)$ đúng, giả sử $C(\lfloor x / 2 \rfloor)$ kéo theo $C(x)$ với mọi $x$, và giả sử $C(a)$ sai. Gọi $D(u)$ là $\neg C(\mathrm{top}(a, |a| \mathbin{\dot{-}} u))$. Công thức này thuộc $\Sigma^b_i$. Công thức $D(0)$ đúng, vì $\mathrm{top}(a, |a|) = a$. Giả sử $D(u)$ đúng. Nếu $u < |a|$ thì $\mathrm{top}(a, |a| \mathbin{\dot{-}} S(u))$ là một nửa của $\mathrm{top}(a, |a| \mathbin{\dot{-}} u)$. Nếu $C$ sai với một số thì nó sai với một nửa của số ấy, nên $D(S(u))$ đúng. Nếu $u \ge |a|$ thì cả hai số đều là 0. Theo quy nạp, $D(|a|)$ đúng, và nó nói rằng $C(0)$ sai. Đây là một mâu thuẫn.
:::

::: solution exr:barm-needs-smash

1. Ta quy nạp theo định nghĩa của $f$. Với các hàm cơ sở, điều này đúng: $|x + y| \le |x| + |y| + 1$ và $|x \cdot y| \le |x| + |y|$, còn các hàm khác thêm nhiều nhất một chữ số. Với một phép hợp, hãy thay các bất đẳng thức cho các hàm bên trong vào bất đẳng thức cho hàm bên ngoài. Kết quả lại là một hằng số nhân với $|x_1| + \dots + |x_k|$, cộng với một hằng số. Một giá trị của một phép đệ quy là một giá trị của $g$ hoặc nhiều nhất là một giá trị của $k$. Vậy chỉ cần lấy hằng số lớn hơn trong hai hằng số ấy.
2. Hàm $x \mathbin{\#} x$ thuộc $\mathsf{FP}$, và độ dài $|x|^2 + 1$ của nó không nằm dưới $c |x| + c$ với $x$ lớn. Ta đã dùng cận $k$ cho phép đệ quy. Không có cận ấy thì @ex:barm-unbounded chỉ cần $\cdot$ và cho các giá trị có $2^{|z|}$ chữ số.
3. Phần 1 là một mệnh đề về độ dài của các giá trị. Các giá trị 0 và 1 có độ dài nhiều nhất là 1, nên trong mọi trường hợp chúng đều thỏa mãn mệnh đề này. Để chỉ ra rằng một hàm như vậy không thuộc $\mathcal{C}_0$, ta sẽ cần một lập luận về con đường đi đến giá trị.
:::

::: solution exr:barm-parikh-cuts

1. Các công thức chính của các tiên đề cơ bản và của quy tắc quy nạp đều bị chặn, nên chúng thuộc $\Phi$. Tập $\Phi$ chứa các literal và đóng đối với phép phủ định, đối với việc lấy công thức con và đối với phép thế. Theo phần 1 của @thm:frag-free-cut, có một phép suy dẫn trong đó mọi công thức cắt đều thuộc $\Phi$. Mỗi công thức trong đó là một phần của dãy suy diễn cuối hay của một công thức cắt, hoặc nó thuộc về một tiên đề hay một phép quy nạp. Vậy nó bị chặn hoặc nó là $\exists y \, \theta(\vec{x}, y)$.
2. Ta quy nạp theo chiều cao. Mọi hạng thức đều tăng theo các đối số của chúng, nên ta luôn được phép lấy một hạng thức lớn hơn.
   - *Tiên đề.* Lấy $t = 0$. Các công thức chính bị chặn và ở lại trong dãy suy diễn.
   - *Quy tắc cho $\exists$ với công thức chính $\exists y \, \theta$.* Tiền đề là $\Delta, \theta(\vec{x}, s), \exists y \, \theta$ với một hạng thức $t$. Khi đó $t + s$ dùng được.
   - *Các quy tắc khác cho $\exists$, và các quy tắc cho $\wedge$ và $\vee$.* Lấy hạng thức của tiền đề, hoặc tổng các hạng thức của hai tiền đề. Một phép cắt trên một công thức bị chặn được xử lý theo cùng cách ấy. Nếu một biến không xuất hiện trong kết luận, hãy đặt 0 vào chỗ của nó.
   - *Quy tắc cho $\forall$.* Công thức chính là $\forall u \, (u \le s \rightarrow B(u))$, và tiền đề có một hạng thức $t(u)$. Lấy $t(s)$. Nếu công thức chính sai thì có một $u \le s$ với $\neg B(u)$. Với $u$ này, tiền đề cho một công thức của $\Delta$, hoặc cho một $y \le t(u) \le t(s)$ với $\theta$.
   - *Quy nạp.* Tiền đề là $\Delta, \neg A(z), A(S(z)), \exists y \, \theta$ với một hạng thức $t(z)$, và kết luận có $\neg A(0), A(r)$. Lấy $t(r)$. Giả sử không có công thức nào của $\Delta$ đúng và không có $y \le t(r)$ nào thỏa mãn $\theta$. Với $z < r$, ta có $t(z) \le t(r)$, nên tiền đề nói rằng $A(z)$ kéo theo $A(S(z))$. Theo quy nạp cho công thức bị chặn $z \le r \rightarrow A(z)$, công thức $A(0)$ kéo theo $A(r)$.

   Ở cuối, $\Delta$ rỗng, và $\exists y \le t \, \theta(\vec{x}, y)$ chứng minh được.
:::

::: solution exr:barm-shortest-witness
Gọi $D(w)$ là $\exists y \le t \; \bigl( B(y) \wedge |y| \le |t| \mathbin{\dot{-}} |w| \bigr)$. Đây là một công thức $\Sigma^b_1$. Công thức $D(0)$ đúng, vì có một nhân chứng $y \le t$, và khi đó $|y| \le |t|$.

Nếu $D(t)$ đúng thì có một nhân chứng với $|y| \le 0$. Đó là $y = 0$, và không có độ dài nào nhỏ hơn. Bây giờ giả sử $D(t)$ sai. Khi đó bước của quy nạp đa thức thất bại ở một chỗ nào đó: có một $w$ sao cho $D(w')$ đúng với $w' = \lfloor w / 2 \rfloor$, và $D(w)$ sai. Ở đây $w > 0$, nên $|w| = |w'| + 1$. Cho $y$ là một nhân chứng với $|y| \le |t| \mathbin{\dot{-}} |w'|$. Với mỗi $z \le t$ mà $B(z)$ đúng, ta có $|z| > |t| \mathbin{\dot{-}} |w|$, vì $D(w)$ sai. Do đó $|z| \ge |t| \mathbin{\dot{-}} |w'| \ge |y|$.

Phép quy nạp đi qua các độ dài có thể có, và chỉ có $|t| + 1$ độ dài như vậy. Để tìm $y$ nhỏ nhất theo cùng cách ấy, ta sẽ phải đi qua mọi giá trị cho đến $t$, và đó là một phép quy nạp thông thường. Trong $\mathsf{T}^1_2$, cách này làm được.
:::

::: solution exr:barm-linear-memory

1. Mỗi lượng từ có một cận $s$, là một hạng thức theo $x$ và theo các biến ở phía ngoài hơn. Trong mọi hạng thức, hãy thay mỗi biến bằng cận của nó, đi từ trong ra ngoài. Ta được hữu hạn hạng thức chỉ có biến $x$ và nằm trên mọi giá trị. Như trong chứng minh của @cor:barm-no-exponential, mỗi hạng thức nhiều nhất là $(x + 2)^k$ với một $k$ nào đó, và ta lấy $k$ lớn nhất. Vì $x + 2 \le 2^{|x| + 1} = 2^n$ nên các giá trị nhiều nhất là $2^{kn}$ và có nhiều nhất $k n + 1$ chữ số.
2. Với một tổng và với một phép so sánh, máy giữ hai số và một số nhớ. Với tích của $a$ và $b$, máy đi qua các chữ số của $b$, nhân đôi kết quả từng phần, và cộng $a$ nếu chữ số là 1. Nó cần $a$, $b$, một số có nhiều nhất $2m$ chữ số và một dấu đánh vị trí trong $b$.
3. Với một công thức nguyên tử, hãy tính các hạng thức, phép tính này sau phép tính kia, rồi so sánh. Với $\neg$, $\wedge$ và $\vee$, hãy tìm giá trị chân lý của các phần, phần này sau phần kia trong cùng một chỗ nhớ, và giữ một chữ số cho kết quả. Với $\exists y \le s \, \psi$, hãy tính giá trị của $s$. Sau đó cho $y$ chạy từ 0 đến giá trị này, và mỗi lần tìm giá trị chân lý của $\psi$, lại trong cùng một chỗ nhớ. Với $\forall$, hãy làm như vậy. Tại mỗi thời điểm, máy nhớ một giá trị và một cận cho mỗi lượng từ bao quanh chỗ hiện tại, và một số cố định các kết quả từng phần. Số này chỉ phụ thuộc vào $\varphi$. Vậy $O(n)$ ô là đủ.
4. Một lượng từ có nhiều nhất $2^{kn} + 1$ vòng. Nếu có nhiều nhất $q$ lượng từ đứng lồng trong nhau thì một công thức nguyên tử được thử nhiều nhất $r \cdot (2^{kn} + 1)^q$ lần, trong đó $r$ là số các công thức nguyên tử. Mỗi phép thử mất thời gian đa thức. Tất cả nhiều nhất là $2^{dn}$ với một $d$ nào đó.
5. Trong phần 1, các độ dài của các giá trị bây giờ nhiều nhất là một đa thức theo $n$, theo @prop:barm-growth. Máy của phần 3 vẫn như cũ, nhưng nó cần một bộ nhớ có độ lớn đa thức, và thời gian có thể là $2^{p(n)}$ với một đa thức $p$.
:::

::: solution exr:barm-gcd-steps

1. Các cặp là $(99, 37)$, $(37, 25)$, $(25, 12)$, $(12, 1)$, $(1, 0)$, với các thương $2, 1, 2, 12$. Vậy $g = 1$. Mỗi bước thay $(p, q)$ bằng $(p k + q, p)$. Từ $(1, 0)$, ta được $(2, 1)$, $(3, 2)$, $(8, 3)$, $(99, 8)$, và với $(p', q')$, từ $(0, 1)$ ta được các cặp $(1, 0)$, $(1, 1)$, $(3, 1)$, $(37, 3)$. Đẳng thức là $3 \cdot 99 = 8 \cdot 37 + 1$.
2. Với `GCD` và một đồng hồ đo, ta được bảng sau. Các vòng sau phép chia cuối cùng chỉ giữ nguyên các số. Vậy ta có 4 phép chia so với cận 12, và 17 phép chia so với cận 24.

| $a, b$ | Số vòng | Số phép chia | Số bước |
| --- | --- | --- | --- |
| 99, 37 | 12 | 4 | 3693 |
| 4181, 2584 | 24 | 17 | 13484 |

Cặp thứ hai gồm hai số đứng cạnh nhau trong dãy Fibonacci. Mọi thương trừ thương cuối cùng đều là 1, và vì vậy các số giảm chậm nhất có thể.
:::

::: solution exr:barm-lean-binary
Các số `a / 2 ^ (a - u)` bắt đầu bằng 0 với `u = 0`, vì `a < 2 ^ a`. Chừng nào `u < a`, mỗi số là một nửa của số tiếp theo, và số cuối cùng là `a`. Chứng minh trong bài chỉ cần $|a|$ bước, còn chứng minh này mất `a` bước. Đối với một chứng minh trong Lean, điều này không tạo ra sự khác nhau nào.

```lean
theorem binary_induction (A : ℕ → Prop) (zero : A 0)
    (step : ∀ x, A (x / 2) → A x) (a : ℕ) : A a := by
  have climb : ∀ u, u ≤ a → A (a / 2 ^ (a - u)) := by
    intro u
    induction u with
    | zero =>
      intro _
      rw [Nat.sub_zero, Nat.div_eq_of_lt Nat.lt_two_pow_self]
      exact zero
    | succ u ih =>
      intro hu
      apply step
      rw [Nat.div_div_eq_div_mul, ← pow_succ]
      have h : a - (u + 1) + 1 = a - u := by omega
      rw [h]
      exact ih (by omega)
  simpa using climb a le_rfl
```
:::
