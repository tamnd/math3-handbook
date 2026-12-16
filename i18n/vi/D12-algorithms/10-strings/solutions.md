---
title: "Lời giải"
source: content/D12-algorithms/10-strings/solutions.md
source_hash: "0a9e0495"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:str-naive
1. Các tiền tố là $\varepsilon$, a, ab, aba, abab, và các hậu tố là $\varepsilon$, b, ab, bab, abab. Các từ con khác rỗng là a, b, ab, ba, aba, bab và abab, nên có 7 từ con khác rỗng phân biệt.
2. Mỗi độ dịch 0, 1 và 2 thực hiện 3 phép so sánh và thất bại ở chữ cái thứ ba. Độ dịch 3 thực hiện 3 phép so sánh và tìm thấy aab. Tổng cộng là 12.
3. Cận là $\frac{4}{3}(10^6 - 20 + 1) \approx 1{,}333{,}308$ phép so sánh, khoảng 1.33 cho mỗi chữ cái của văn bản.
:::

::: answer chk:str-rabin-karp
1. Theo quy tắc Horner modulo 7: $3$, rồi $31 \bmod 7 = 3$, rồi $34 \bmod 7 = 6$, rồi $61 \bmod 7 = 5$. Vậy $h_{10}(\text{3141}) = 5$, và quả thật $3141 = 7 \cdot 448 + 5$.
2. Ở đây $c = 10^2 \bmod 11 = 1$. Quy tắc cho $(10(6 - 1 \cdot 1) + 8) \bmod 11 = 58 \bmod 11 = 3$, và $828 = 11 \cdot 75 + 3$.
3. Định lý lấy xác suất trên cơ số ngẫu nhiên. Với một cơ số cố định, đối thủ có thể chọn một văn bản mà nhiều cửa sổ có dấu vân tay của $p$ nhưng khác nó. Mỗi cửa sổ như vậy là một lần khớp giả, và bộ so khớp có thể thực hiện khoảng $nm$ phép so sánh.
:::

::: answer chk:str-prefix-function
1. Các biên của aabaaab là aab và $\varepsilon$. Các biên của abcabcab là abcab, ab và $\varepsilon$.
2. $\pi = (0, 1, 0, 1, 2, 3, 4, 5, 2)$. Tại $q = 9$, giá trị $k = 5$ giảm xuống $\pi(5) = 2$, vì $p_5 = \text{b} \ne \text{a}$, rồi $p_2 = \text{b}$ lại không khớp; nó giảm xuống $\pi(2) = 1$, và $p_1 = \text{a}$ khớp.
3. $\pi(q) = q - 1$, vì $a^{q-1}$ là biên dài nhất của $a^q$. Phép thử $p_k \ne p_{q-1}$ luôn sai, nên vòng lặp của dòng 3 không bao giờ chạy.
:::

::: answer chk:str-kmp
1. Ở đây $\pi = (0, 0, 1)$. Sau các chữ cái a, b, a, trạng thái là 1, 2, 3. Bộ so khớp báo 0 và đặt $q = \pi(3) = 1$. Sau b và a, trạng thái là 2 rồi 3, và nó báo 2. Các lần xuất hiện là 0 và 2, và chúng chồng lên nhau.
2. Nó bỏ qua độ dịch 1. Một lần xuất hiện tại độ dịch 1 cần $t[1:5] = p[0:4]$, tức là một biên độ dài 4 của ababa. Nhưng $\pi(5) = 3$, và quả thật $t[1:5] = \text{baba} \ne \text{abab}$.
3. $\delta(5, a) = 1$, vì a là hậu tố dài nhất của ababaa là một tiền tố của $p$. $\delta(5, b) = 4$, từ hậu tố abab của ababab. $\delta(5, c) = 6$, một bước tiến.
:::

::: answer chk:str-periods
1. Với aabaab, $\pi(6) = 3$ và $\pi(3) = 0$, nên các chu kỳ là 3 và 6. Với abaababaab, $\pi = (0, 0, 1, 1, 2, 3, 2, 3, 4, 5)$, nên $\pi(10) = 5$, $\pi(5) = 2$ và $\pi(2) = 0$. Các chu kỳ là 5, 8 và 10.
2. Các biên của abaaba là aba và a, có độ dài 3 và 1, nên 3 và 5 là các chu kỳ. Định lý cần $n \ge 3 + 5 - 1 = 7$, và $n = 6$ thiếu 1. Từ này không có chu kỳ 1.
3. Ở đây $10 \ge 4 + 6 - 2 = 8$, nên từ có chu kỳ $\gcd(4, 6) = 2$.
:::

::: answer chk:str-suffix-array
1. Các hậu tố đã sắp xếp là aab, ab, abaab, b, baab, nên $\mathrm{sa} = (2, 3, 0, 4, 1)$.
2. Lúc bắt đầu cả bốn hạng bằng nhau. Vòng với $k = 1$ cho các cặp $(1, 1)$ với các vị trí 0, 1, 2 và $(1, 0)$ với 3, nên vị trí 3 nhận hạng 1 và các vị trí khác nhận hạng 2. Vòng với $k = 2$ cho các cặp $(2, 2)$, $(2, 1)$, $(2, 0)$, $(1, 0)$ với các vị trí 0 tới 3, và các hạng trở thành 4, 3, 2, 1. Chúng khác nhau, nên hai vòng là đủ, với $\mathrm{sa} = (3, 2, 1, 0)$.
3. Các hậu tố đã sắp xếp là a, ana, anana, banana, na, nana. Phép tìm kiếm thứ nhất dừng tại $\ell = 1$, vì a nhỏ hơn an còn ana thì không. Phép thứ hai dừng tại $h = 3$, tại banana. Khối là $[1, 3)$, và các lần xuất hiện là $\mathrm{sa}[1] = 3$ và $\mathrm{sa}[2] = 1$.
:::

::: answer chk:str-lcp
1. Với $\mathrm{sa} = (2, 3, 0, 4, 1)$, các cặp đứng cạnh nhau là aab và ab, ab và abaab, abaab và b, b và baab. Vậy $\mathrm{lcp} = (0, 1, 2, 0, 1)$, và từ con lặp lại dài nhất là ab.
2. Các từ con của $a^n$ là $a, a^2, \dots, a^n$, nên có $n$ từ con. Mảng hậu tố là $(n - 1, n - 2, \dots, 0)$, với $\mathrm{lcp} = (0, 1, \dots, n - 1)$. Công thức cho $n(n + 1)/2 - n(n - 1)/2 = n$.
3. Với $h(i) = 1$, khẳng định $h(i + 1) \ge 0$ đúng, nên không có gì để chứng minh. Lập luận cũng sẽ thất bại ở đó: nếu $s[j:]$ là một chữ cái, thì $s[j+1:]$ rỗng và không là một trong các hậu tố của mảng. Với $h(i) \ge 2$, hậu tố $s[j+1:]$ có một chữ cái, nên nó nằm trong mảng trước $s[i+1:]$, và $\mathrm{rank}[i + 1] > 0$.
:::

## Bài tập

::: solution exr:str-pi-hand
$\pi = (0, 0, 0, 1, 2, 0, 1, 2, 3, 4, 5, 3)$. Giá trị $\pi(12) = 3$ đến từ biên abc của toàn bộ mẫu. Trên văn bản abcabdabcabdabcabc gồm 18 chữ cái, bộ so khớp tìm thấy mẫu một lần, tại độ dịch 6. Nó thực hiện 19 phép so sánh chữ cái, trong giới hạn của cận $2n = 36$. Chỗ không khớp tại chữ cái 11, một chữ d, đưa $q$ từ 11 về $\pi(11) = 5$. Sau đó chữ d khớp $p_5$, và 6 chữ cái cuối hoàn thành lần khớp.
:::

::: solution exr:str-sa-hand
Các hậu tố đã sắp xếp là a, abra, abracadabra, acadabra, adabra, bra, bracadabra, cadabra, dabra, ra, racadabra. Vậy
$$ \mathrm{sa} = (10, 7, 0, 3, 5, 8, 1, 4, 6, 9, 2), \qquad \mathrm{lcp} = (0, 1, 4, 1, 1, 0, 3, 0, 0, 0, 2) . $$
Phần tử lớn nhất, 4, thuộc về abra và abracadabra, nên abra là từ con lặp lại dài nhất. Tổng các giá trị lcp là 12, nên có $66 - 12 = 54$ từ con khác rỗng phân biệt.
:::

::: solution exr:str-rk-hand
Mẫu có $h(35) = 35 \bmod 7 = 0$. Các cửa sổ từ độ dịch 0 trở đi là 14, 41, 14, 42, 21, 13, 35, 56, 62, 23, 37, 73, 30. Các dấu vân tay của chúng là 0, 6, 0, 0, 0, 6, 0, 0, 6, 2, 2, 3, 2. Dấu vân tay 0 xuất hiện tại các độ dịch 0, 2, 3, 4, 6 và 7. Độ dịch 6 là lần xuất hiện, và các độ dịch 0, 2, 3, 4 và 7 là các lần khớp giả. Tất cả chúng đều là bội của 7, và 35 cũng vậy. Modulo 7 quá nhỏ cho các cửa sổ hai chữ số, và một số nguyên tố lớn hơn loại bỏ các lần khớp giả này.
:::

::: solution exr:str-shortest-border
Cho $v$ là một biên khác rỗng của $u$. Khi đó $v$ là một tiền tố của $u$ và do đó của $w$, và là một hậu tố của $u$ và do đó của $w$. Vậy $v$ là một biên khác rỗng của $w$ ngắn hơn $u$, mâu thuẫn với cách chọn $u$.

Giả sử $2|u| > n$. Khi đó các bản sao của $u$ ở đầu và cuối $w$ chồng lên nhau, và $u$ có chu kỳ $n - |u| < |u|$. Theo @prop:str-period-border, $u$ có một biên độ dài $|u| - (n - |u|) = 2|u| - n > 0$, điều mà phần thứ nhất loại trừ. Vậy $2|u| \le n$. Với $w = \text{abab}$, biên khác rỗng ngắn nhất là ab, và $2 \cdot 2 = 4 = n$.
:::

::: solution exr:str-pi-changes
Cho $k = \pi(q + 1) > 0$. Bỏ chữ cái cuối của biên độ dài $k$ của $p[0:q+1]$. Kết quả là một biên của $p[0:q]$ có độ dài $k - 1$, nên $k - 1 \le \pi(q)$.

Vậy mỗi lượng tăng $\pi(q + 1) - \pi(q) > 0$ bằng 1, và tổng các lượng tăng nhiều nhất là $m - 1$. Ngoài ra $\pi(m) - \pi(1) = R - F$, trong đó $R$ là tổng các lượng tăng và $F$ là tổng các lượng giảm. Vì $\pi(1) = 0$ và $\pi(m) \ge 0$, $F \le R \le m - 1 < m$. Khi đó tổng các $|\pi(q + 1) - \pi(q)|$ là $R + F \le 2(m - 1) < 2m$.
:::

::: solution exr:str-all-periods
(a) Hàm tiền tố của abaabaab là $(0, 0, 1, 1, 2, 3, 4, 5)$. Chuỗi $\pi(8) = 5$, $\pi(5) = 2$, $\pi(2) = 0$ cho các chu kỳ 3, 6 và 8.

(b) Nếu $r < n$ và $r$ chia hết $n$, cho $u = w[0:r]$. Chu kỳ $r$ cho $w = u^{n/r}$ với $n/r \ge 2$. Ngược lại, cho $w = u^k$ với $k \ge 2$, và cho $d = |u|$. Khi đó $d$ là một chu kỳ và $n \ge 2d \ge r + d$. Theo @thm:str-fine-wilf, $\gcd(r, d)$ là một chu kỳ, nên $\gcd(r, d) = r$ vì $r$ là chu kỳ nhỏ nhất. Vậy $r$ chia hết $d$, số này chia hết $n$, và $r \le d < n$.

(c) Cho $d = s' - s$. Với $0 \le i < |p| - d$, cả $s + i + d$ và $s' + i$ đều nằm trong lần xuất hiện tại $s'$, nên $p_{i+d} = t_{s+i+d} = t_{s'+i} = p_i$. Vậy $d$ là một chu kỳ của $p$.

(d) Theo (c), $d = s' - s$ là một chu kỳ của $p$. Vì $|p| \ge d + r \ge d + r - \gcd(d, r)$, @thm:str-fine-wilf cho chu kỳ $\gcd(d, r)$. Nó không vượt quá $r$, nên nó bằng $r$, và $r$ chia hết $d$.
:::

::: solution exr:str-wildcard
(a) Cho $m_1 = |p'|$. Tìm tập $A$ các lần xuất hiện của $p'$ và tập $B$ các lần xuất hiện của $p''$ bằng @alg:str-kmp, và đánh dấu chúng trong hai mảng giá trị chân lý. Một độ dịch $s \le n - m$ là một lần xuất hiện của $p$ khi và chỉ khi $s \in A$ và $s + m_1 + 1 \in B$. Một $p'$ hay $p''$ rỗng xuất hiện tại mọi độ dịch. Việc này mất $O(n + m)$ bước.

(b) Cho $W$ là tập các vị trí của ? trong $p$, và cho $H(s) = \sum_{j \notin W} t_{s+j} \, b^{m-1-j} \bmod q$. Khi đó $H(s) = F(s) - \sum_{j \in W} t_{s+j} \, b^{m-1-j} \bmod q$, trong đó $F(s)$ là dấu vân tay của cả cửa sổ. Quy tắc trượt của @alg:str-rabin-karp cập nhật $F$ trong $O(1)$ bước. Các lũy thừa $b^{m-1-j}$ với $j \in W$ được tính một lần, và tổng trên $W$ mất $|W|$ bước cho mỗi cửa sổ. Với một số cố định dấu ?, đây là $O(1)$. Chứng minh của @thm:str-rabin-karp áp dụng cho các vị trí ngoài $W$, nên cận $(m - 1)/q$ vẫn đúng.
:::

::: solution exr:str-distinct-abab
Các hậu tố đã sắp xếp là ab, abab, b, bab, nên $\mathrm{sa} = (2, 0, 3, 1)$ và $\mathrm{lcp} = (0, 2, 0, 1)$. Công thức cho $10 - 3 = 7$. Các từ con là a, ab, aba, abab, b, ba, bab, như trong @chk:str-naive.
:::

::: solution exr:str-fine-wilf-sharp
(a) Cho $q < p$ và $n \ge p + q$, và cho $0 \le i < n - (p - q)$. Nếu $i + p < n$, thì $w_i = w_{i+p} = w_{i+p-q}$, theo chu kỳ $p$ rồi chu kỳ $q$. Ngược lại $i \ge n - p \ge q$, nên $w_i = w_{i-q} = w_{i-q+p}$, theo chu kỳ $q$ rồi chu kỳ $p$, vì $i - q + p < n$. Vậy $p - q$ là một chu kỳ. Bây giờ từ có các chu kỳ $q$ và $p - q$, và $n \ge p + q > q + (p - q)$. Lặp lại bước này như trong dạng trừ của thuật toán Euclid. Cặp chu kỳ đạt tới $(\gcd(p, q), \gcd(p, q))$, nên $\gcd(p, q)$ là một chu kỳ.

(b) Cho $w = a^{q-1} b \, a^{q-1}$, có độ dài $2q - 1 = p + q - \gcd(p, q) - 1$. Chu kỳ $q$ so sánh $w_i$ với $w_{i+q}$ với $i \le q - 2$, và chu kỳ $p$ so sánh $w_i$ với $w_{i+q+1}$ với $i \le q - 3$. Không cặp nào trong số này chứa vị trí $q - 1$ của chữ b, nên tất cả đều là các cặp chữ a. Vậy $p$ và $q$ là các chu kỳ. Vì $q \ge 2$, từ chứa cả a và b, nên 1 không là chu kỳ.
:::

::: solution exr:str-lcp-range
Cho $u = s[\mathrm{sa}[i]:]$ và $v = s[\mathrm{sa}[j]:]$, và cho $L$ là giá trị nhỏ nhất. Nếu mọi cặp đứng cạnh nhau từ $i$ tới $j$ có chung $L$ chữ cái đầu, thì mọi hậu tố từ $i$ tới $j$ bắt đầu bằng cùng $L$ chữ cái, nên $\operatorname{lcp}(u, v) \ge L$. Ngược lại, cho $x$ là tiền tố chung của $u$ và $v$. Mọi hậu tố nằm giữa $u$ và $v$ theo thứ tự đã sắp xếp đều bắt đầu bằng $x$, nên mỗi cặp đứng cạnh nhau có chung $x$, và $L \ge |x|$.

Một từ con $x$ xuất hiện ít nhất $k$ lần khi và chỉ khi $k$ phần tử liên tiếp $\mathrm{sa}[i], \dots, \mathrm{sa}[i + k - 1]$ bắt đầu bằng $x$. Theo phần thứ nhất, điều này đúng khi và chỉ khi $\min\{\mathrm{lcp}[i + 1], \dots, \mathrm{lcp}[i + k - 1]\} \ge |x|$. Vậy với $k \ge 2$, câu trả lời là giá trị lớn nhất theo $i$ của giá trị nhỏ nhất này, và từ con bắt đầu tại $\mathrm{sa}[i]$ với một $i$ tốt nhất. Mỗi cửa sổ mất $k - 1$ bước, nên toàn bộ lượt quét mất $O(nk)$ bước.
:::

::: solution exr:str-rk-false
(a) Với $a = 0$ và $b = 1$, $h_b(\text{baa}) = b^2 \bmod 11$ và $h_b(\text{aab}) = 1$. Các nghiệm của $b^2 \equiv 1 \pmod{11}$ là $b = 1$ và $b = 10$. Vậy xác suất là $2/11 = (m - 1)/q$, và cận đạt được.

(b) Với $q > nm^2$, số hạng thứ hai của cận trong @thm:str-rabin-karp là $(n - m + 1)(m - 1)m/q < nm^2/q < 1$. Vậy số phép so sánh kỳ vọng nhỏ hơn $mk + 1$.

(c) Đầu ra sai khi và chỉ khi có ít nhất một lần khớp giả. Theo bất đẳng thức Markov, xác suất của điều này không vượt quá số lần khớp giả kỳ vọng. Vậy nó nhiều nhất là $(n - m + 1)(m - 1)/q$.
:::

::: solution exr:str-min-rotation
Với $0 \le i < n$, từ con $(ww)[i:i+n]$ là $w[i:]$ theo sau bởi $i$ chữ cái đầu của bản sao thứ hai, tức là $w[i:] \, w[0:i]$. Dựng mảng hậu tố của $ww$ trong $O(n \log n)$ bước, và lấy phần tử đầu tiên $i$ có $i < n$. Hậu tố của nó có hơn $n$ chữ cái, và $n$ chữ cái đầu của nó là một phép quay. Nếu $(ww)[i:] < (ww)[j:]$ với một $j < n$ nào đó, thì $n$ chữ cái đầu của hai hậu tố so sánh theo $\le$. Vậy phép quay tại $i$ là một phép quay nhỏ nhất.
:::

::: solution exr:str-common-substring
Cho $s = x\#y$. Một hậu tố bắt đầu trong $y$ không có $\#$. Vậy tiền tố chung của một hậu tố bắt đầu trong $x$ và một hậu tố bắt đầu trong $y$ không có $\#$. Nó là một từ con của $y$, và là một từ con của $x$ đứng trước $\#$. Ngược lại, một từ con chung $z$ xuất hiện trong $x$ và trong $y$, và hai hậu tố tại các vị trí này bắt đầu bằng $z$. Vậy từ con chung dài nhất là lcp lớn nhất của một cặp hậu tố từ hai phần.

Lấy một cặp như vậy tại các phần tử $i < j$ của mảng hậu tố. Ở đâu đó giữa $i$ và $j$, có hai hậu tố đứng cạnh nhau đến từ hai phần khác nhau. Theo @exr:str-lcp-range, lcp của chúng ít nhất bằng lcp của cặp. Vậy chỉ cần xét các cặp đứng cạnh nhau. Dựng $\mathrm{sa}$ trong $O(N \log N)$ bước, với $N = |x| + |y| + 1$, rồi $\mathrm{lcp}$ bằng @alg:str-kasai, và quét các cặp đứng cạnh nhau.
:::

::: solution exr:str-kmp-paper
Với hàm tiền tố thông thường, một chữ cái có thể gây ra $m - 1$ liên kết, như với $p = a^{m-1} b$ tại một chữ c. Bài báo tinh chỉnh hàm này: nó bỏ qua một liên kết tới $k$ khi $p_k = p_q$, vì phép so sánh đó chắc chắn lại thất bại. Với thay đổi này, số liên kết tại một chữ cái là lôgarit theo $m$. Các từ Fibonacci đạt trường hợp xấu nhất. Một phép đếm trực tiếp cho thấy trên $f_k$, với $m = F_k$ chữ cái, một chữ cái có thể gây ra $k - 3$ liên kết, khoảng $\log_\varphi m$ với $\varphi = (1 + \sqrt 5)/2$. Tổng vẫn nhiều nhất là $2n$, như trong @thm:str-kmp. Sự tinh chỉnh chặn độ trễ tại một chữ cái, chứ không chặn tổng.
:::

::: solution exr:str-fine-wilf-paper
Cho $w$ có các chu kỳ $p$ và $q$ và độ dài $n \ge p + q - \gcd(p, q)$. Mở rộng $w$ thành một dãy $f$ có chu kỳ $p$ và một dãy $g$ có chu kỳ $q$. Chúng trùng nhau trên $n$ số hạng của $w$, nên dạng của bài báo cho $f = g$. Khi đó $f$ có các chu kỳ $p$ và $q$, nên nó có chu kỳ $\gcd(p, q)$, và $w$ cũng vậy.

Ngược lại, cho $f$ và $g$ có các chu kỳ $p$ và $q$ và trùng nhau trên một đoạn $n = p + q - \gcd(p, q)$ số hạng. Từ trên đoạn đó có các chu kỳ $p$ và $q$, nên nó có chu kỳ $d = \gcd(p, q)$ theo @thm:str-fine-wilf. Đoạn đó chứa $p$ số hạng liên tiếp của $f$, và $d$ chia hết $p$, nên $f$ có chu kỳ $d$. Tương tự, $g$ có chu kỳ $d$. Vì $f$ và $g$ trùng nhau trên $d$ số hạng liên tiếp, $f = g$. Việc so sánh với các hàm của một biến thực dành cho bạn đọc, sau khi đọc bài báo.
:::

::: solution exr:str-manber-paper
Cho $L$ và $R$ là độ dài các tiền tố chung của $p$ với các hậu tố ở đầu trái và đầu phải của khoảng. Mọi hậu tố giữa chúng bắt đầu bằng $\min(L, R)$ chữ cái đầu của đầu trái, theo lập luận của @exr:str-lcp-range. Các chữ cái này cũng là các chữ cái đầu của $p$. Vậy phép so sánh $p$ với hậu tố ở giữa có thể bắt đầu tại vị trí $\min(L, R)$. Riêng điều này không cho $O(m + \log n)$ bước khi $L$ và $R$ khác nhau. Bài báo lưu lcp của điểm giữa của mỗi khoảng với hai đầu của nó, và nó chỉ so sánh khi lcp này bằng giá trị lớn hơn trong $L$ và $R$. Khi đó mỗi chữ cái của $p$ khớp nhiều nhất một lần, và mỗi lần dò thêm $O(1)$ bước khác.
:::

::: solution exr:str-kasai-paper
Một từ con độ dài $\ell$ xuất hiện ít nhất hai lần là tiền tố chung của một khối cực đại gồm ít nhất hai hậu tố liên tiếp, trong đó mọi lcp của các cặp đứng cạnh nhau ít nhất là $\ell$. Vậy số đếm cho $\ell$ là số các dãy cực đại các chỉ số liên tiếp $i \ge 1$ có $\mathrm{lcp}[i] \ge \ell$. Một dãy bắt đầu tại $i$ khi và chỉ khi $\mathrm{lcp}[i - 1] < \ell \le \mathrm{lcp}[i]$. Vậy mỗi $i \ge 1$ cộng 1 vào các số đếm cho $\ell = \mathrm{lcp}[i - 1] + 1, \dots, \mathrm{lcp}[i]$. Một mảng hiệu gom các khoảng này trong $O(n)$ bước. Trong bài báo, các dãy là các nút trong của cây hậu tố, và một ngăn xếp thăm chúng từ các lá lên.
:::

::: solution exr:str-karp-rabin-paper
Cho cửa sổ và mẫu là các số $X \ne Y$ trong cơ số $b$, với $X, Y < 2^k$. Một lần khớp giả xảy ra khi số nguyên tố chia hết $|X - Y|$. Số này có nhiều nhất $k$ ước nguyên tố phân biệt. Nếu số nguyên tố phân phối đều trong các số nguyên tố không vượt quá $M$, mà có khoảng $M/\ln M$ số, thì xác suất của một lần khớp giả nhiều nhất khoảng $k \ln M / M$. Trong @thm:str-rabin-karp, số nguyên tố cố định và cơ số là ngẫu nhiên, và một đa thức bậc nhiều nhất $m - 1$ có nhiều nhất $m - 1$ nghiệm. Cả hai cận đều có dạng “số lựa chọn xấu chia cho số lựa chọn”. Cận của họ đếm các ước nguyên tố, và cận của chúng ta đếm các nghiệm.
:::

::: solution exr:str-doubling-compute
Trên một máy chủ, văn bản ngẫu nhiên mất khoảng 7 s với `SuffixArray`, 1.3 s với `sort.Slice` và 0.17 s với `suffixarray.New`. Từ con lặp lại dài nhất của nó có 21 chữ cái, nên phép nhân đôi dừng sau vòng với $2k = 32$, sau 5 vòng. Hai hậu tố ngẫu nhiên khác nhau sau khoảng $\log_4 n \approx 10$ chữ cái, nên `sort.Slice` đọc ít chữ cái cho mỗi phép so sánh. Các phép sắp xếp đếm của phép nhân đôi đọc các mảng theo một thứ tự không có tính cục bộ, và điều này tốn hơn.

Với $a^{10^6}$, đoạn lặp dài nhất có $n - 1$ chữ cái, nên phép nhân đôi cần 20 vòng. Nó mất 2.6 s, vì giờ việc truy cập bộ nhớ của nó theo thứ tự. `suffixarray.New` mất 0.03 s. `sort.Slice` thực hiện khoảng $2 \cdot 10^7$ phép so sánh, mỗi phép khoảng $3 \cdot 10^5$ chữ cái, tổng cộng chừng $10^{12}$ chữ cái. Nó quá chậm, như trong @sec:str-suffix-array. Phương pháp của thư viện mất $O(n)$ bước trên cả hai văn bản.
:::
