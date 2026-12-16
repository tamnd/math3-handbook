---
title: Lời giải
source: content/D11-olympiad-combinatorics/03-monovariants/solutions.md
source_hash: "a7c808d8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mono-one-way
1. Hàng 2 có tổng $-2$; đổi dấu nó cho các hàng $-1, 2$ và $-3, 5$, với tổng 3. Bây giờ cột 1 có tổng $-4$; đổi dấu nó cho các hàng $1, 2$ và $3, 5$, với tổng 11. Các tổng là $-1$, $3$ và $11$, và quá trình dừng.
2. Tổng các số là một bất biến, vì $a + b$ đi ra và $a + b$ đi vào. Số lượng các số trên bảng giảm 1 ở mỗi nước đi, nên nó là một đơn biến ngặt.
3. Một đơn biến ngặt có $f(t) \ne f(s)$ với mọi nước đi từ $s$ tới $t$, và một bất biến có $f(t) = f(s)$. Cả hai không thể cùng đúng với cùng một nước đi.
:::

::: answer chk:mono-must-stop
1. Các trạng thái là $1, 1, 1, 1, -3$, rồi $-2, 1, 1, -2, 3$, rồi $2, -1, 1, -2, 1$, rồi $1, 1, 0, -2, 1$, rồi $1, 1, -2, 2, -1$, rồi $1, -1, 2, 0, -1$, rồi $0, 1, 1, 0, -1$, rồi $-1, 1, 1, -1, 1$, rồi $1, 0, 1, -1, 0$, rồi $1, 0, 0, 1, -1$, rồi $0, 0, 0, 0, 1$. Đó là 10 bước. Tổng là $S = 1$, và $f$ giảm từ 32 xuống 2.
2. Các trạng thái là các số thực dương, và một nước đi đưa $x$ tới $x/2$. Hàm $f(x) = x$ giảm ngặt ở mọi nước đi, và quá trình không bao giờ dừng.
3. Số đống tăng 1 ở mỗi nước đi, và nó nhiều nhất là $n$. Vậy quá trình dừng, theo @thm:mono-stops áp dụng cho $n$ trừ số đống. Nó chỉ dừng khi mỗi đống có một viên đá, tức là với $n$ đống, nên nó luôn đi đúng $n - 1$ nước.
:::

::: answer chk:mono-weights
1. Với hàng 1, đặt một người lính dưới một người lính khác, và cho người ở dưới nhảy lên. Với hàng 2, dùng các ô ở các cột $-1$, $0$, $1$ của hàng trên cùng dưới đường thẳng, và ô dưới cột $-1$. Người lính ở dưới nhảy lên qua láng giềng của nó vào hàng 1. Người lính ở cột 1 nhảy sang trái qua cột 0 vào cột $-1$ của hàng trên cùng. Người lính đó nhảy lên qua người lính ở hàng 1 và đáp xuống hàng 2.
2. Hàng trên cùng dưới đường thẳng bây giờ bắt đầu ở khoảng cách 1, nên nửa mặt phẳng nặng $x \cdot \frac{1 + x}{(1 - x)^2} = x \cdot x^{-1} \cdot x^{-4} = x^{-4} \approx 6.85$. Số này lớn hơn 1, nên một đội quân hữu hạn có thể nặng hơn 1, và chứng minh không cho mâu thuẫn nào.
3. Trọng số $x^2 + x^1$ đi ra và $x^0 = 1$ đi vào, và $x^2 + x = 1$. Vậy $W$ không thay đổi.
:::

::: answer chk:mono-lex
1. $(0, 9, 9) < (1, 4, 9) < (1, 5, 0) < (1, 5, 2)$.
2. Với 5 nước đi, thay quả bóng nhãn 3 bằng bốn quả bóng nhãn 1, và lấy chúng ra từng quả một. Với 101 nước đi, thay vào đó bỏ vào 100 quả bóng nhãn 1.
3. Mọi nước đi làm giảm cặp số theo thứ tự từ điển, nên mọi lần chạy dừng theo @thm:mono-lex-wellfounded. Không có cận nào: từ $(1, 0)$ đi tới $(0, N)$, và khi đó có thể đi thêm $N$ nước, với $N$ bất kỳ.
:::

::: answer chk:mono-how-long
1. Từ THH: THH, TTH, HTH, HHH, HHT, HTT, TTT, tức là 6 bước. Với $C' = \mathrm{TH}$, hàng $\overline{C'}$ lại là TH, và $L(\mathrm{TH}) = 3$ theo lần chạy TH, HH, HT, TT, nên công thức cho $3 + 3 = 6$. Từ HTHT: HTHT, HHHT, HHTT, HTTT, TTTT, tức là 4 bước.
2. $\operatorname{inv}(p) = 6 = \binom42$ nghĩa là mọi cặp vị trí đều là một nghịch thế, nên các số giảm từ trái sang phải, và hàng là $4, 3, 2, 1$.
3. $E_1 = \frac12$ và $E_2 = E_1 + 1 = \frac32$. Các trạng thái đầu TT, TH, HT, HH đi 0, 3, 1 và 2 bước, với trung bình $\frac64 = \frac32$.
:::

::: answer chk:mono-where-it-ends
1. ABABBABA, BBABAABA, AABBABBA, AAABBBBA, BBBBAAAA, với 7, 6, 5, 3 và 2 khối.
2. AABBAABB trở thành BBAABBAA rồi lại AABBAABB. Với $n = 5$ và $k = 9$: AAABBBAABB, BBAAABBBAA, AABBAAABBB, BBBAABBAAA, rồi lại AAABBBAABB.
3. Khối $X$ rời đi, và hai khối láng giềng của nó nhập lại, nên $c$ giảm 2. Ở đầu hàng, $X$ hoặc nhập vào khối đầu, hoặc đứng thành một khối mới, nên khi đó $c$ giảm thêm 0 hoặc tăng 1. Tổng cộng, $c$ giảm 2 hoặc 1. Một khối chỉ có thể nhập vào một khối khác ở đầu hàng, nên $c$ không bao giờ giảm 3.
:::

## Bài tập

::: solution exr:mono-ht
Đếm các cặp vị trí $i < j$ với một H tại $i$ và một T tại $j$. Một nước đi tại các vị trí $i$ và $i + 1$ xóa đi cặp $(i, i + 1)$. Với mọi vị trí $k$ khác, các cặp nối $k$ với $i$ và với $i + 1$ trao đổi đồng xu của chúng, nên số đếm của chúng không thay đổi. Vậy mọi nước đi làm giảm số đếm đúng 1. Quá trình dừng khi không có H nào đứng ngay trước một T, tức là khi hàng gồm toàn T rồi toàn H, và khi đó số đếm bằng 0. Vậy mọi lần chạy đi đúng số nước bằng số đếm ban đầu.
:::

::: solution exr:mono-signs-run
Hàng 2 có tổng $-1$; đổi dấu nó cho tổng 1. Khi đó cột 2 có tổng $-2$; đổi dấu nó cho các hàng $2, 3, 1$ và $1, -1, -1$, với tổng 5. Khi đó hàng 2 có tổng $-1$; đổi dấu nó cho các hàng $2, 3, 1$ và $-1, 1, 1$, với tổng 7, các tổng hàng 6 và 1, và các tổng cột 1, 4 và 2. Các tổng là $-1, 1, 5, 7$. Ở đây $A = 9$ và $T_0 = -1$, nên cận là 5 nước đi, và quá trình đi 3 nước.
:::

::: solution exr:mono-pentagon-run
Các trạng thái là $-1, 0, 0, 2, 0$, rồi $1, -1, 0, 2, -1$, rồi $0, 1, -1, 2, -1$, rồi $0, 0, 1, 1, -1$, rồi $-1, 0, 1, 0, 1$, rồi $1, -1, 1, 0, 0$, rồi $0, 1, 0, 0, 0$. Các giá trị của $f$ là 14, 12, 10, 8, 6, 4 và 2. Ở đây $S = 1$ và mọi bước tác động tại $y = -1$, nên mỗi bước làm $f$ giảm $2 \cdot 1 \cdot 1 = 2$, như các giá trị cho thấy.
:::

::: solution exr:mono-bag-which
Số quả bóng có thể tăng: một quả bóng nhãn 3 có thể trở thành mười quả bóng nhãn 2. Tổng các nhãn cũng vậy. Số đếm $c_3$ không bao giờ tăng, nhưng nó giữ nguyên khi một quả bóng nhãn 2 hoặc 1 bị lấy ra, nên nó không giảm ở mọi nước đi. Danh sách $(c_3, c_2, c_1)$ giảm ở mọi nước đi theo thứ tự từ điển, như Mục 4 cho thấy.
:::

::: solution exr:mono-conway-rows
Với mục tiêu ở hàng $r$, ô của hàng trên cùng dưới đường thẳng ở cột của $T$ có khoảng cách $r$, và phép tính của Mục 3 cho trọng số $x^r (1 + x)/(1 - x)^2 = x^r \cdot x^{-1} \cdot x^{-4} = x^{r - 5}$. Với các hàng 4, 3, 2 và 1, giá trị này là $x^{-1} \approx 1.618$, $x^{-2} \approx 2.618$, $x^{-3} \approx 4.236$ và $x^{-4} \approx 6.854$. Mỗi giá trị đều lớn hơn 1, nên một đội quân hữu hạn đủ lớn có thể nặng ít nhất 1, và đơn biến không cho mâu thuẫn nào. Thật vậy, các đội quân gồm 2, 4, 8 và 20 người lính đạt tới các hàng này.
:::

::: solution exr:mono-parliament
Chia các thành viên thành hai viện theo cách bất kỳ, và gọi $E$ là số cặp kẻ thù trong cùng một viện. Nếu một thành viên nào đó có ít nhất hai kẻ thù trong cùng viện, thành viên đó có nhiều nhất một kẻ thù trong viện kia. Chuyển thành viên đó sang viện kia. Các cặp kẻ thù chứa thành viên này đi từ ít nhất 2 cặp trong cùng viện xuống nhiều nhất 1, và không cặp nào khác thay đổi. Vậy $E$ giảm ít nhất 1. Vì $E$ là một số tự nhiên, theo @thm:mono-stops điều này chỉ có thể xảy ra hữu hạn lần. Khi nó dừng, mỗi thành viên có nhiều nhất một kẻ thù trong cùng viện.
:::

::: solution exr:mono-sort-any
Cho $a$ ở vị trí $i$ và $b$ ở vị trí $j$, với $i < j$ và $a > b$. Cặp $(i, j)$ là một nghịch thế trước phép đổi chỗ và không phải sau đó. Với một vị trí $k$ nằm ngoài đoạn từ $i$ tới $j$, các cặp nối $k$ với $i$ và với $j$ trao đổi giá trị của chúng, nên chúng cho cùng số đếm. Với một vị trí $k$ nằm giữa $i$ và $j$ có giá trị $v$: nếu $v > a$ hoặc $v < b$, các cặp $(i, k)$ và $(k, j)$ cho một nghịch thế trước và một nghịch thế sau. Nếu $b < v < a$, chúng cho hai nghịch thế trước và không nghịch thế nào sau. Vậy số nghịch thế giảm 1 cộng hai lần số giá trị giữa $b$ và $a$ nằm ở giữa, ít nhất là 1. Theo @thm:mono-stops quá trình dừng.
:::

::: solution exr:mono-gcd-lcm
Cho $g = \gcd(a, b)$ và $l = \operatorname{lcm}(a, b)$, sao cho $gl = ab$. Không số nào chia hết số kia, nên $g < a$ và $g < b$. Khi đó
$$ (a - g)(b - g) = ab - g(a + b) + g^2 = g(l + g - a - b) > 0 , $$
nên $g + l > a + b$, và tổng các số trên bảng tăng ít nhất 1 ở mỗi nước đi. Gọi $M$ là bội chung nhỏ nhất của các số lúc bắt đầu. Mọi số lúc bắt đầu đều chia hết $M$, và nếu $a$ và $b$ chia hết $M$ thì ước chung lớn nhất và bội chung nhỏ nhất của chúng cũng vậy. Vậy mọi số trên bảng luôn chia hết $M$. Số lượng $N$ các số trên bảng không thay đổi, nên tổng nhiều nhất là $NM$. Một số nguyên tăng ở mọi bước và luôn nhiều nhất là $NM$ chỉ có thể tăng hữu hạn lần, nên quá trình dừng.
:::

::: solution exr:mono-lex-words
Trong một chuỗi giảm, độ dài không bao giờ tăng, nên mọi từ của chuỗi có độ dài nhiều nhất bằng độ dài $\ell$ của từ đầu tiên. Chỉ có $2 + 4 + \dots + 2^\ell$ từ có độ dài từ 1 tới $\ell$, và các từ của một chuỗi giảm đều khác nhau, nên chuỗi là hữu hạn. Nước đi “thay một ba nào đó bằng ab” giữ nguyên độ dài, và vị trí đầu tiên mà hai từ khác nhau là vị trí của chữ b cũ, trở thành a. Vậy từ giảm theo thứ tự, và quá trình dừng.
:::

::: solution exr:mono-oslo-small
Các hàng là AABB, ABAB, ABBA, BAAB, BABA và BBAA, và mục tiêu là AABB hoặc BBAA. Với $k = 1$, hàng ABAB không bao giờ thay đổi, vì đồng xu đầu tiên của nó tự tạo thành một khối; vậy $k = 1$ thất bại. Với $k = 2$ mọi hàng đều được: ABAB đi tới BAAB rồi AABB, ABBA tới BBAA, BAAB tới AABB, và BABA tới ABBA rồi BBAA. Với $k = 3$ mọi hàng đều được trong một nước đi. Với $k = 4$, ABAB đi tới BABA và quay lại mãi mãi, nên $k = 4$ thất bại. Vậy các giá trị tốt là $k = 2$ và $k = 3$, chính là các giá trị với $n \le k \le \lceil 3n/2 \rceil = 3$ trong @prop:mono-oslo.
:::

::: solution exr:mono-process-code
Với mỗi $n$, lặp qua $2^n$ trạng thái đầu như `Total` làm, và giữ giá trị lớn nhất của `Steps` cùng các trạng thái đầu đạt tới nó. Chương trình tìm ra giá trị lớn nhất $n(n + 1)/2$, đạt tại một trạng thái đầu: H, TH, THH, TTHH, TTHHH, TTTHHH, và cứ thế, với $\lfloor n/2 \rfloor$ mặt sấp theo sau là $\lceil n/2 \rceil$ mặt ngửa. Với trò chơi ngũ giác, lần chạy dài nhất với các phần tử từ $-4$ tới $4$, luôn tại số âm đầu tiên, đi 36 bước. Hai mươi trạng thái đầu cho ra nó, trong đó có $4, 4, 1, -4, -4$, với $S = 1$ và $f = 226$, nên cận của @prop:mono-pentagon là 113 bước.
:::

::: solution exr:mono-lean
Lấy quan hệ `fun t s => step s t`, nói rằng $t$ đến sau $s$. Nó được chứa trong quan hệ `fun t s => f t < f s`, là quan hệ được sắp tốt (well-founded) vì là ảnh ngược của thứ tự trên ℕ qua `f`; Mathlib cho điều này dưới dạng `InvImage.wf f wellFounded_lt`, và `Subrelation.wf` chuyển nó sang quan hệ nhỏ hơn. Một lần chạy vô hạn `s` cho một dãy với mỗi số hạng có quan hệ với số hạng trước nó, và `WellFounded.not_rel_apply_succ` nói rằng một quan hệ được sắp tốt không có dãy như vậy. Với các cặp, instance `Prod.Lex.instWellFounded` trong `Mathlib/Order/RelClasses.lean` nói rằng thứ tự từ điển của hai quan hệ được sắp tốt là được sắp tốt.
:::

::: solution exr:mono-ngon
Đánh số các đỉnh theo môđun $m$ và cho bước tác động tại đỉnh 0, với $x_0 = y$. Nó cộng $y$ vào các đỉnh $-1$ và $1$, và thay $y$ bằng $-y$. Phân loại các cung.

- Một cung không chứa đỉnh nào trong các đỉnh $-1$, $0$, $1$, hoặc chứa cả ba, giữ nguyên tổng của nó, vì $y - 2y + y = 0$.
- Cung $\{0\}$ có tổng $y$ trước và $-y$ sau, với cùng giá trị tuyệt đối.
- Với $1 \le j \le m - 2$, cung từ 0 tới $j$ và cung từ 1 tới $j$ trao đổi tổng của chúng. Trước đó, chúng là $y + R$ và $R$ với $R$ là tổng các đỉnh 1 tới $j$; sau đó, chúng là $-y + (R + y) = R$ và $R + y$.
- Tương tự, các cung kết thúc tại 0 và chứa $-1$ trao đổi tổng của chúng với chính các cung đó bỏ đi đỉnh 0.
- Cung gồm mọi đỉnh trừ 0 chứa cả $-1$ và $1$ mà không chứa 0, nên tổng của nó đi từ $S - y$ tới $S - y + 2y = S + y$.

Mỗi cung thuộc đúng một trong các nhóm này, nên các giá trị tuyệt đối trước và sau là như nhau, trừ việc $\lvert S - y \rvert = S - y$ trở thành $\lvert S + y \rvert$. Vậy $g$ giảm $(S - y) - \lvert S + y \rvert$. Nếu $S + y \ge 0$ thì đó là $-2y \ge 2$, và nếu $S + y < 0$ thì đó là $2S \ge 2$. Vì $g$ là một số tự nhiên, quá trình dừng theo @thm:mono-stops.
:::

::: solution exr:mono-ducci
Sau bước đầu tiên cả bốn số đều ít nhất bằng 0. Với $a, b \ge 0$ ta có $\lvert a - b \rvert \le \max(a, b)$, nên từ đó trở đi số lớn nhất $M$ không bao giờ tăng.

Theo môđun 2, $\lvert a - b \rvert \equiv a + b$. Vậy, theo môđun 2, một bước đưa $(a, b, c, d)$ tới $(a + b, b + c, c + d, d + a)$. Hai bước cho $(a + c, b + d, a + c, b + d)$, ba bước cho bốn bản sao của $a + b + c + d$, và bốn bước cho bốn bản sao của $2(a + b + c + d) \equiv 0$. Vậy sau bốn bước mọi số đều chẵn.

Nếu cả bốn số đều chẵn, chẳng hạn $2a', 2b', 2c', 2d'$, các bước từ chúng gấp đôi các bước từ $a', b', c', d'$. Áp dụng đoạn trước cho các nửa, sau bốn bước nữa mọi số đều chia hết cho 4, và sau $4j$ bước chúng đều chia hết cho $2^j$. Khi $2^j > M$, các số nằm giữa 0 và $M$ chia hết cho $2^j$ đều bằng 0.
:::

::: solution exr:mono-bath-max
Gọi $M_n$ là giá trị lớn nhất của $L$ với $n$ đồng xu. Theo @prop:mono-bath, một trạng thái đầu kết thúc bằng T có $L(C'\mathrm{T}) = L(C') \le M_{n-1}$, và một trạng thái đầu kết thúc bằng H có $L(C'\mathrm{H}) = L(\overline{C'}) + n \le M_{n-1} + n$. Khi $C'$ chạy qua mọi hàng, $\overline{C'}$ cũng vậy, nên đẳng thức xảy ra với một $C'$ nào đó. Do đó $M_n = M_{n-1} + n$, và với $M_1 = 1$ ta được $M_n = n(n + 1)/2$.

Giả sử có đúng một trạng thái đầu $U_{n-1}$ đạt tới $M_{n-1}$. Một trạng thái đầu kết thúc bằng T cho nhiều nhất $M_{n-1} < M_n$. Một trạng thái đầu $C'\mathrm{H}$ đạt tới $M_n$ khi và chỉ khi $\overline{C'} = U_{n-1}$, tức là khi $C' = \overline{U_{n-1}}$. Vậy $U_n = \overline{U_{n-1}}\,\mathrm{H}$ là trạng thái đầu duy nhất đạt tới $M_n$. Từ $U_1 = \mathrm{H}$ ta được TH, THH, TTHH, rồi $U_5 = \mathrm{TTHHH}$ và $U_6 = \mathrm{TTTHHH}$.
:::

::: solution exr:mono-signs-real
Tổng vẫn tăng ở mọi nước đi, nhưng có thể chỉ một lượng rất nhỏ, nên ta lập luận theo cách khác. Một nước đi chỉ đổi dấu, nên mọi phần tử luôn bằng $\pm$ giá trị ban đầu của nó. Do đó một bảng gồm $mn$ phần tử có nhiều nhất $2^{mn}$ trạng thái. Tổng $T$ tăng ngặt ở mỗi nước đi, nên không trạng thái nào xuất hiện hai lần, và quá trình dừng sau ít hơn $2^{mn}$ nước đi. Khi nó dừng, không hàng nào và không cột nào có tổng âm. Bảng cuối cùng là bảng ban đầu với dấu của một số hàng và cột đã được đổi, và điều này chứng minh khẳng định thứ hai.
:::

::: hint exr:mono-bulgarian
Sắp xếp các chồng từ lớn nhất xuống, và vẽ chồng $i$ thành một cột các lá bài ở các độ cao $1, 2, \dots$. Gán cho một lá bài ở chồng $i$ và độ cao $j$ năng lượng $i + j$. Trước khi sắp xếp, một nước đi đặt chồng mới lên đầu và dời các chồng khác sang phải một chỗ; chứng minh rằng mọi lá bài giữ nguyên năng lượng của nó. Việc sắp xếp chỉ có thể làm giảm tổng năng lượng, nên năng lượng là một đơn biến cuối cùng ổn định. Khi nó không còn thay đổi, việc sắp xếp không di chuyển lá bài nào, và các lá bài có cùng $i + j$ xoay vòng quanh đường chéo của chúng như một bánh xe. Chứng minh rằng với $n = 1 + 2 + \dots + k$ các đường chéo đầy đủ phải được lấp kín, và đó là phân hoạch $k, k - 1, \dots, 1$.
:::
