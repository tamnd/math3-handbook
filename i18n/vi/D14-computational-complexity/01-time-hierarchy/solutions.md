---
title: "Lời giải"
source: content/D14-computational-complexity/01-time-hierarchy/solutions.md
source_hash: "e4a047f0"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tihi-opening
1. Pal mất $\frac{101 \cdot 102}2 + 1 = 5152$ bước, và Pal2 mất $304$ bước.
2. Từ $n = 5$ trở đi, với $19$ bước so với $22$ bước. Bất đẳng thức $3n + 4 < \frac{(n+1)(n+2)}2 + 1$ tương đương với $(n - 4)(n + 1) > 0$. Với $n = 4$ cả hai máy mất $16$ bước.
3. Một máy khác cho cùng tập đó có thể nhanh hơn.
:::

::: answer chk:tihi-machines
1. Ta có $\langle 011, 0 \rangle = 001111\,01\,0$. Từ $001101\,01$ gồm các cặp chữ cái $00, 11, 01$, nên từ thứ nhất là $01$, và từ thứ hai là $01$. Từ $011$ có số thứ tự với cách viết nhị phân $1011$, tức là số $11$.
2. Cận của chứng minh là $n + \frac nm + \frac{240 n^2}m + c$. Với $m = 241$, cận này nhỏ hơn $n^2$ với mọi $n$ đủ lớn.
3. Khi bốn bước đọc kết thúc, trạng thái biết khối giữa và hai khối kề bên. Vì đầu đọc của $M$ bắt đầu ở khối giữa, nó không thể rời ba khối này trong $m$ bước, và không thể tới cả hai khối kề bên.
:::

::: answer chk:tihi-clocks
1. Ta có $T(n) = n + \ell(n + 1)$. Máy đếm đầu vào trong $O(n)$ bước, cộng $1$, đếm số chữ số của cách viết nhị phân, rồi cộng. Ta cũng có $T(n) \geq n + 1$.
2. Bằng số chữ số thay đổi khi đi từ $0$ lên $1024$, tức là $2 \cdot 1024 - 1 = 2047$.
3. Không. Ta cần mỗi tập của $\mathrm{P}$ xuất hiện, chứ không cần nó xuất hiện chỉ một lần.
:::

::: answer chk:tihi-universal
1. Sau vòng $5$, ba số là $1, 0, 1$. Sau vòng $6$, chúng là $0, 1, 1$, sau vòng $7$ là $1, 1, 1$, và sau vòng $8$ là $0, 0, 0$. Trong vòng $8$ có ba phép nhớ, và $e_3$ trở thành $1$.
2. Ở mỗi phía có $6(1 + 2 + 4 + 8 + 16) = 186$ ô, tổng cộng $372$ ô.
3. Giai đoạn 1 hỏng, vì máy không biết khi nào phải dừng. Máy $Z$ vẫn mô phỏng $M$ bằng các vùng, và các đầu đọc của nó dịch chuyển như nhau với mọi đầu vào có cùng độ dài. Nếu nó dừng khi $M$ dừng, số bước có thể phụ thuộc vào $x$.
:::

::: answer chk:tihi-hierarchy
1. Với $(n^2, n^2 \log n)$ thì không, vì $f \log f$ có cùng cấp độ lớn với $g$. Với $(n^2, n^2 \log^2 n)$ thì có. Với $(2^n, 2^{n+5})$ thì không, và hai lớp bằng nhau, vì hai cận chỉ khác nhau một hệ số hằng số.
2. Câu trả lời nào cũng được. Trong chứng minh, đồng hồ không hết giờ với từ $w$ cho mâu thuẫn, nên chứng minh vẫn đúng nếu $D$ chấp nhận khi đồng hồ hết giờ.
3. Chứng minh của @prop:tihi-exp-complete quyết định $K_{\mathrm{EXP}}$ trong thời gian $O(2^{3m})$, nên tập này thuộc $\mathrm{E}$. Một tập $A \in \mathrm{EXP}$ quy dẫn được về nó, nhưng ảnh của $x$ có thể dài hơn $x$ nhiều, khoảng $n^k$ chữ cái. Vậy phép quy dẫn cho thời gian $2^{O(n^k)}$ với $A$ chứ không cho $2^{O(n)}$.
:::

::: answer chk:tihi-ntime
1. Có $2^n$ nhánh, mỗi từ $y$ một nhánh, và một nhánh trong số đó chấp nhận.
2. Máy $D$ phải tính $L = i \cdot f(h)$ để biết có phải $|w| < L$ hay không, và đồng hồ chỉ cho nhiều nhất $g(n)$ bước để làm việc này. Trong định lý tất định, $D$ không bao giờ tính $f$.
3. Gốc $110\,10$ có $h = 5$, và $L = 2 \cdot 25 = 50$. Các lá có độ dài $55$.
:::

::: answer chk:tihi-gap
1. Ta có $a_0 = 3$ và $r(3) = 9$, rồi $a_1 = 10$ và $r(10) = 100$, rồi $a_2 = 101$ và $r(101) = 10\,201$. Vậy $I_0 = \{4, \dots, 9\}$, $I_1 = \{11, \dots, 100\}$ và $I_2 = \{102, \dots, 10\,201\}$.
2. Khoảng $I_0 = \{5, \dots, 16\}$ không chứa thời điểm nào trong ba thời điểm, vì $4$ không thuộc khoảng này. Vậy $t(3) = 4$.
3. Số $t(n)$ chỉ lo cho các máy $M_1, \dots, M_n$, nên máy $M_i$ không được xét với các độ dài $n < i$.
:::

::: answer chk:tihi-padding
1. Thêm $\sqrt{10^6} = 1000$ chữ số một.
2. Nếu $\mathrm{NP}$ cũng bằng $\mathrm{EXP}$, thì $\mathrm{P} = \mathrm{EXP}$, trái với @cor:tihi-p-exp.
3. Ta sẽ phải đổi mỗi từ $x$ thành một từ ngắn hơn nhiều. Số từ ngắn ít hơn số từ dài rất nhiều, nên những từ $x$ khác nhau sẽ nhận cùng một từ ngắn.
:::

::: answer chk:tihi-link-one-tape
1. Thời gian này không phải là $o(n \log n)$. Vậy có một hằng số $a > 0$ sao cho $T(n) \geq a \, n \log n$ với vô hạn $n$.
2. Ba lần. Số ký hiệu $0$ còn lại lần lượt là $5, 2, 1, 0$, và số ký hiệu $1$ còn lại cũng vậy.
:::

## Bài tập

::: solution exr:tihi-copy
Máy đọc $x$ và viết mỗi chữ cái lên băng đầu ra. Sau $n$ bước, đầu đọc của băng đầu vào ở trên ô $n + 1$. Tại ô này nó thấy ký hiệu trống và đi ngược về bên trái cho tới khi thấy ký hiệu trống trong ô $0$. Đó là $n + 1$ bước. Với một bước nữa, nó trở về ô $1$. Sau đó nó viết lại $x$ trong $n$ bước, và khi gặp ký hiệu trống lần thứ hai, nó dừng với một bước nữa. Tổng là $n + (n + 1) + 1 + n + 1 = 3n + 3$. Mỗi bước viết không quá một ký hiệu lên băng đầu ra, nên mọi máy đều cần ít nhất $2n$ bước.
:::

::: solution exr:tihi-cube
Đếm các chữ cái của đầu vào bằng một bộ đếm nhị phân. Việc này mất $O(n)$ bước, vì có ít hơn $2n$ chữ số thay đổi. Nhân $\operatorname{bin}(n)$ với chính nó, rồi nhân kết quả với $\operatorname{bin}(n)$ bằng phép nhân đặt tính. Các số có không quá $3\,\ell(n)$ chữ số, nên việc này mất $O(\ell(n)^2)$ bước, tức là $O(n + 1)$. Nếu $n \leq 1$, viết $\operatorname{bin}(n + 1)$. Tổng là $O(n^3 + 1)$. Với $n = 1000$, cách viết nhị phân của $1000$, $10^6$ và $10^9$ có $10$, $20$ và $30$ chữ số.
:::

::: solution exr:tihi-square-cube
Lấy $f(n) = \max(n^2, n + 1)$ và $g(n) = \max(n^3, n + 1)$. Khi đó $f(n) \geq n + 1$. Hàm $g$ dựng được theo thời gian theo @exr:tihi-cube. Với $n \geq 2$ ta có $f(n) \log f(n) = 2n^2 \log n$, và $\frac{2 n^2 \log n}{n^3} = \frac{2 \log n}n \to 0$. Vậy @thm:tihi-time-hierarchy cho $\mathrm{DTIME}(n^2) \subsetneq \mathrm{DTIME}(n^3)$.
:::

::: solution exr:tihi-p-closed
Giả sử $M$ quyết định $A$ trong thời gian $c \, T$ và $M'$ quyết định $B$ trong thời gian $c' \, T$. Đổi chỗ các trạng thái $q_{\mathrm{acc}}$ và $q_{\mathrm{rej}}$ của $M$. Máy mới quyết định phần bù của $A$ trong cùng thời gian. Cách này dùng được vì $M$ dừng trên mọi đầu vào.

Với hợp, lấy một máy có các băng làm việc của cả hai máy. Nó chạy $M$, đưa đầu đọc của băng đầu vào về ô $1$ trong không quá $n + 2$ bước, rồi chạy $M'$. Nó chấp nhận nếu một trong hai máy đã chấp nhận. Thời gian không vượt quá $c \, T(n) + c' \, T(n) + n + 2 = O(T(n))$. Với $\mathrm{P}$, lấy $T(n) = n^k$ với số lớn hơn trong hai số mũ.
:::

::: solution exr:tihi-composition
Giả sử $C_S$ và $C_T$ tính $\operatorname{bin}(S(n))$ và $\operatorname{bin}(T(n))$ trong $O(S(n))$ và $O(T(n))$ bước. Trên $x$ có độ dài $n$, chạy $C_S$. Sau đó viết từ $1^{S(n)}$ lên một băng làm việc: viết một ký hiệu $1$ và trừ $1$ khỏi số ở dạng nhị phân, cho tới khi số này bằng $0$. Như trong chứng minh của @lem:tihi-clock, việc này mất $O(S(n))$ bước. Bây giờ chạy $C_T$ với băng làm việc này thay cho băng đầu vào. Máy mất $O(T(S(n)))$ bước và viết $\operatorname{bin}(T(S(n)))$. Vì $T(m) \geq m + 1$, phần thứ nhất cũng là $O(T(S(n)))$, và $T(S(n)) \geq S(n) + 1 \geq n + 1$.
:::

::: solution exr:tihi-to-and-fro
1. Trong mỗi vòng lẻ, $e_0$ trở thành $1$, và trong mỗi vòng chẵn, nó trở thành $0$ ở lần dịch. Vậy khi tới bước nhớ của $0$, ta có $e_0 = 0$, và không có gì được nhớ. Vùng cuối cùng thay đổi là vùng $0$ trong mỗi vòng. Từ đó mỗi vòng có $2 \cdot 2^0 = 2$ ký hiệu.
2. Gọi $p$ là vị trí của đầu đọc của $M$, nếu điểm xuất phát là $0$. Nếu đầu đọc sang phải, thì ở bên trái có thêm một ký hiệu. Một phép nhớ giữ nguyên số ký hiệu ở bên trái. Vậy $p$ là số ký hiệu ở bên trái trừ đi số ký hiệu ở đó lúc đầu, và $p = \sum_i e_i 2^i$. Điều này cũng đúng ở giữa hai phép nhớ.

Giả sử có một vùng sau vùng $q$ thay đổi, và xét lần đầu tiên. Thay đổi này đến từ một bước nhớ, nên đó là thay đổi của vùng $q + 1$ trong bước nhớ của $q$. Tại thời điểm này mọi $e_i$ với $i > q$ bằng $0$, và $|e_q| \geq 2$. Các bước nhớ của mọi $i < q$ đã xong, nên $|e_i| \leq 1$ với các $i$ này. Do đó
$$ |p| \geq 2 \cdot 2^q - (2^{q-1} + \dots + 2 + 1) > 2^q , $$
trái với giả thiết. Vậy chỉ các vùng $0, \dots, q$ thay đổi. Vùng $v$ là vùng cuối cùng trong không quá $T / 2^v$ vòng, và mỗi vòng đó được tính $2 \cdot 2^v$ ký hiệu. Vậy mỗi $v \leq q$ cho không quá $2T$, và tổng không vượt quá $2(q + 1)T$. Với $q = 0$, đây là cận của Phần 1.
:::

::: solution exr:tihi-p-not-fixed
Đặt $f(n) = \max(n^k, n + 1)$ và $g(n) = \max(n^{k+1}, n + 1)$ với $k \geq 2$. Khi đó $g$ dựng được theo thời gian, và $f(n) \log f(n) = O(n^k \log n) = o(n^{k+1})$. Vậy có một tập thuộc $\mathrm{DTIME}(n^{k+1}) \subseteq \mathrm{P}$ mà không thuộc $\mathrm{DTIME}(n^k)$. Với $k = 1$, dùng $\mathrm{DTIME}(n) \subseteq \mathrm{DTIME}(n^2)$.

Về $\mathrm{NP}$, điều này chỉ nói rằng $\mathrm{NP} \not\subseteq \mathrm{DTIME}(n^k)$ với mỗi $k$, vì $\mathrm{P} \subseteq \mathrm{NP}$. Mọi tập này vẫn có thể thuộc $\mathrm{P}$.
:::

::: solution exr:tihi-e-exp
Với mỗi $c$ ta có $2^{cn} = O(2^{n^2})$, nên $\mathrm{E} \subseteq \mathrm{DTIME}(2^{n^2})$. Đặt $f(n) = \max(2^{n^2}, n + 1)$ và $g(n) = \max(2^{n^3}, n + 1)$. Để viết $\operatorname{bin}(2^{n^3})$, tính $\operatorname{bin}(n^3)$ rồi viết một chữ số $1$, sau đó viết một chữ số $0$ cho mỗi bước của một bộ đếm đi xuống $0$. Việc này mất $O(n^3 + 1)$ bước, nên $g$ dựng được theo thời gian. Với $n \geq 2$ ta có $f(n) \log f(n) = n^2 2^{n^2} = o(2^{n^3})$. Theo @thm:tihi-time-hierarchy, có một tập thuộc $\mathrm{DTIME}(2^{n^3}) \subseteq \mathrm{EXP}$ mà không thuộc $\mathrm{DTIME}(2^{n^2})$. Vậy tập này không thuộc $\mathrm{E}$.
:::

::: solution exr:tihi-e-not-closed
Cho $A \in \mathrm{EXP}$ với $A \notin \mathrm{E}$ (@exr:tihi-e-exp), và giả sử một máy quyết định $A$ trong thời gian $c \, 2^{n^k}$ với $k \geq 1$. Đặt
$$ B = \{ x \, 0 \, 1^{|x|^k} : x \in A \} . $$
Trên một đầu vào có độ dài $m$, tìm chữ số $0$ cuối cùng, kiểm tra số các chữ số một, rồi chạy máy cho $A$ trên $x$. Vì $|x|^k \leq m$, việc này mất $O(2^m)$ bước, nên $B \in \mathrm{E}$. Ánh xạ $x \mapsto x \, 0 \, 1^{|x|^k}$ tính được trong thời gian đa thức, và $x \in A$ khi và chỉ khi ảnh thuộc $B$. Vậy $A \le_p B$ và $B \in \mathrm{E}$, nhưng $A \notin \mathrm{E}$.
:::

::: solution exr:tihi-np-e
Lớp $\mathrm{NP}$ đóng với $\le_p$ theo @prop:npc-p-closed, còn $\mathrm{E}$ thì không, theo @exr:tihi-e-not-closed. Vậy hai lớp khác nhau. Chứng minh không nói lớp nào chứa một tập không thuộc lớp kia. Nếu $\mathrm{E} \subseteq \mathrm{NP}$, thì tập $A$ của lời giải trước thuộc $\mathrm{NP}$ và không thuộc $\mathrm{E}$. Nếu không, có một tập thuộc $\mathrm{E}$ và không thuộc $\mathrm{NP}$. Vào ngày 24 tháng 12 năm 2026, người ta vẫn chưa biết trường hợp nào xảy ra.
:::

::: solution exr:tihi-exp-hard
Nếu $K \in \mathrm{P}$, thì mỗi tập $A \in \mathrm{EXP}$ thuộc $\mathrm{P}$ theo @prop:npc-p-closed, vì $A \le_p K$. Điều này trái với @cor:tihi-p-exp.

Với phần thứ hai, lấy một tập $A \in \mathrm{DTIME}(4^n)$ không thuộc $\mathrm{DTIME}(2^n)$, như trong chứng minh của @cor:tihi-p-exp. Gọi $\rho$ là một phép quy dẫn từ $A$ về $K$ mất không quá $n^k$ bước với $n \geq n_0$, trong đó $k \geq 1$. Vậy $|\rho(x)| \leq n^k$. Đặt $a = \frac 1{2k}$ và giả sử $K \in \mathrm{DTIME}(2^{n^a})$. Để quyết định $A$, tính $\rho(x)$ và quyết định xem nó có thuộc $K$ hay không. Với $n$ lớn, việc này mất không quá
$$ n^k + c \cdot 2^{(n^k)^a} + O(n^k) = O\bigl( n^k + 2^{\sqrt n} \bigr) = O(2^n) $$
bước. Vậy $A \in \mathrm{DTIME}(2^n)$, mâu thuẫn.
:::

::: solution exr:tihi-np-fixed
Giả sử thêm rằng $\mathrm{P} = \mathrm{NP}$. Khi đó $\mathrm{P} \subseteq \mathrm{DTIME}(n^{10})$, và do đó $\mathrm{P} = \mathrm{DTIME}(n^{10})$. Điều này sai theo @exr:tihi-p-not-fixed với $k = 10$.
:::

::: solution exr:tihi-one-tape-speedup
Cố định một số nguyên $m \geq \max(2, \frac 7\varepsilon)$. Như trong @thm:tihi-speedup, một ô phải chứa một khối gồm $m$ ô. Nhưng không có băng thứ hai, nên máy phải gom các khối ngay tại chỗ. Với $b = 1, 2, 3, \dots$, máy đi tới chữ cái đầu tiên còn lại, đọc $m$ chữ cái vào trạng thái của nó, xóa chúng, và xem còn chữ cái nào đứng sau không. Sau đó nó quay về ô $b$ và viết khối vào ô này dưới dạng một ký hiệu. Với khối $b$, đầu đọc đi không quá $2(bm + 1)$ bước. Có $\lceil \frac nm \rceil$ khối, nên tổng không vượt quá
$$ \sum_{b=1}^{\lceil n/m \rceil} 2(bm + 1) \leq \frac{n^2}m + O(n) . $$
Sau đó đầu đọc quay về khối thứ nhất, trong $O(n)$ bước. Bây giờ máy làm việc theo các giai đoạn, mỗi giai đoạn mất không quá bảy bước cho $m$ bước của $M$, như trong chứng minh của định lý. Cần bước thứ bảy vì một đầu đọc của F5 không thể đứng yên trên một ô: sau khi viết một khối kề bên, nó phải rời khối này rồi quay lại. Phần này mất không quá $\frac{7 T(n)}m + 7$ bước. Cuối cùng máy viết câu trả lời dưới đầu đọc của nó. Tổng số bước không vượt quá $\varepsilon \, T(n) + \varepsilon \, n^2 + O(n)$.

Số hạng $n^2$ là cái giá của việc dồn các chữ cái lại với nhau. Một chữ cái ở giữa từ phải được mang qua khoảng $\frac n2$ ô, và mỗi chuyến chỉ mang được $m$ chữ cái. Trong @thm:tihi-speedup, một đầu đọc đọc trong khi một đầu đọc khác viết, nên không phải mang chữ cái nào.
:::

::: solution exr:tihi-not-constructible
Định lý khoảng trống nói rằng $t$ tính được, và $t(n) \geq n + 1$. Giả sử $t$ dựng được theo thời gian. Khi đó một máy tính $\operatorname{bin}(t(n))$ trong $O(t(n))$ bước. Với một bộ đếm đi xuống $0$, máy viết một chữ số $1$ và $t(n)$ chữ số không, trong $O(t(n))$ bước nữa. Đây là cách viết nhị phân của $2^{t(n)}$. Vậy $2^t$ dựng được theo thời gian. Ngoài ra $t(n) \to \infty$, nên $t(n) \log t(n) = o(2^{t(n)})$. Theo @thm:tihi-time-hierarchy, ta được $\mathrm{DTIME}(t) \neq \mathrm{DTIME}(2^t)$. Điều này trái với @eq:tihi-gap-classes. Vậy $t$ không dựng được theo thời gian, và chứng minh cũng cho thấy điều đó với $2^t$.
:::

::: solution exr:tihi-cook-padding
1. Đặt $n = |x|$. Thử lần lượt mọi từ lựa chọn có độ dài $n^3$, có $2^{n^3}$ từ như vậy, và mô phỏng $N_x$ trên $x$ theo mỗi từ đó trong không quá $n^3$ bước. Như trong chứng minh của @prop:tihi-exp-complete, mỗi phép mô phỏng mất thời gian đa thức theo $n$. Vậy tổng là $2^{O(n^3)}$.

2. Tập $B$ các từ mà $R$ chấp nhận thuộc $\mathrm{NTIME}(n^3)$, nhờ có đồng hồ. Các từ không có dạng $z(\alpha, x, N)$ bị bác bỏ. Trong trường hợp thứ hai, $R$ viết từ $z(\alpha, x, 2N)$, việc này mất $O(N)$ bước, rồi chạy máy $V$ của @lem:tihi-two-tape-ntime. Độ dài được nhân đôi nhiều nhất $|x|^4$ lần trước khi nó đạt ít nhất $2^{|x|^4}$.

3. Giả sử $N_\beta$ quyết định $B$ trong thời gian $c \max(n^2, n + 1)$. Ta khẳng định rằng với mọi $x$ đủ dài và mọi $N$ sao cho từ này tồn tại, $z(\beta, x, N) \in B$ khi và chỉ khi $x \in D_0$. Trong trường hợp thứ nhất, $N \geq 2^{|x|^4}$, việc quyết định tất định mất $2^{O(|x|^3)} \leq N$ bước với $x$ đủ dài. Vậy đồng hồ đủ dài và khẳng định đúng. Trong trường hợp thứ hai, $R$ mô phỏng $N_\beta$ trên một từ có độ dài $2N$. Một nhánh chấp nhận của $N_\beta$ có không quá $4cN^2$ bước, nên $V$ có một nhánh chấp nhận với $O(N^2)$ bước, với một hằng số chỉ phụ thuộc vào $\beta$. Với $x$ đủ dài, số bước này nhỏ hơn $N^3$, và đồng hồ lại đủ dài. Vậy $z(\beta, x, N) \in B$ khi và chỉ khi $N_\beta$ chấp nhận $z(\beta, x, 2N)$, tức là khi và chỉ khi $z(\beta, x, 2N) \in B$. Sau không quá $|x|^4$ bước như vậy, ta tới trường hợp thứ nhất. Điều này chứng minh khẳng định.

Lấy từ ngắn nhất $z(\beta, x, N)$, với $j = 0$. Khi đó $N = O(|x|)$. Để quyết định xem có $x \in D_0$ hay không, viết từ này và chạy $N_\beta$ trên đó. Việc này mất $O(|x|^2)$ bước, và hữu hạn từ $x$ ngắn được đưa vào một bảng. Vậy có một máy quyết định $D_0$ trong thời gian $c' \max(n^2, n + 1)$. Cho $x$ là một mã của máy này với $c' |x|^2 \leq |x|^3$ và $|x| \geq 2$. Theo định nghĩa của $D_0$, ta có $x \in D_0$ khi và chỉ khi $N_x$ không chấp nhận $x$ trong vòng $|x|^3$ bước. Nhưng mọi nhánh của $N_x$ trên $x$ đều dừng trong thời gian này, nên $x \in D_0$ khi và chỉ khi $N_x$ không chấp nhận $x$. Mà $N_x$ quyết định $D_0$. Đây là một mâu thuẫn.
:::

::: solution exr:tihi-crossing
Đầu vào nằm trong các ô $1, \dots, n$. Ranh giới $b$ là ranh giới giữa ô $b$ và ô $b + 1$, với mỗi số nguyên $b$. Trong mỗi bước đầu đọc vượt qua một ranh giới, nên thời gian là tổng độ dài của mọi dãy vượt qua.

1. Đầu đọc bắt đầu trên chữ cái đầu tiên của $w_1$, chữ cái này ở bên trái cả hai đầu của $w_2$. Vậy tại cả hai đầu, lần vượt qua thứ nhất đi sang phải, lần thứ hai đi sang trái, và cứ như thế. Gọi $S$ là dãy vượt qua chung. Nếu độ dài của $S$ là lẻ, lần vượt qua cuối cùng đi sang phải tại cả hai đầu, và $M$ dừng ở bên phải $w_2$. Nếu độ dài này chẵn, $M$ dừng ở bên trái $w_2$. Vậy $M$ không dừng bên trong $w_2$.

So sánh với lần chạy trên $w_1 w_3$, có một ranh giới thay cho hai ranh giới. Ở bên trái ranh giới này, $M$ làm như trên $w$ ở bên trái $w_2$ cho tới lần vượt qua thứ nhất, với trạng thái thứ nhất của $S$. Sau đó, ở bên phải, nó làm như trên $w$ ở bên phải $w_2$, vì nó vào với cùng trạng thái và gặp cùng băng. Nó trở lại với trạng thái thứ hai của $S$, và cứ như thế. Theo quy nạp trên các lần vượt qua, cả hai phía thấy đúng những gì đã thấy trước đây. Vậy $M$ dừng với cùng câu trả lời, và mọi ranh giới khác giữ nguyên dãy vượt qua của chúng.

2. Cho $w$ là một từ ngắn nhất có một dãy vượt qua có độ dài ít nhất là $K$, tại một ranh giới $b_0$. Đặt $n = |w|$. Giả sử các ranh giới $b_1 < b_2 < b_3$ trong số $1, \dots, n$ có cùng một dãy vượt qua. Ranh giới $b_0$ không nằm hẳn giữa $b_1$ và $b_2$, hoặc không nằm hẳn giữa $b_2$ và $b_3$. Theo Phần 1, ta có thể cắt bỏ đoạn giữa hai ranh giới có tính chất đó, và từ ngắn hơn vẫn có dãy vượt qua của $b_0$. Điều này trái với cách chọn $w$. Vậy mỗi dãy vượt qua xuất hiện nhiều nhất hai lần tại các ranh giới $1, \dots, n$.

Ta có thể lấy $q \geq 2$. Có không quá $q^s$ dãy ngắn hơn $s$. Đặt $s = \lfloor \log_q \frac n4 \rfloor$, với $n \geq 4q$. Khi đó không quá $2 q^s \leq \frac n2$ trong $n$ ranh giới có một dãy ngắn hơn $s$. Có ít nhất $\frac n2$ ranh giới có dãy dài ít nhất là $s$, nên $T(n) \geq \frac n2 \lfloor \log_q \frac n4 \rfloor$. Nếu $K$ tăng, thì $n$ tăng không bị chặn, vì $K \leq T(n)$. Vậy bất đẳng thức này đúng với vô hạn $n$, trái với $T(n) = o(n \log n)$.

3. Theo Phần 2, có một $K$ sao cho mọi dãy vượt qua trên mọi từ có độ dài không quá $K$. Với một từ $u \neq \varepsilon$, chỉ xét các ô cho tới đầu bên phải của $u$. Từ lúc bắt đầu, $M$ hoặc dừng trong phần này với một câu trả lời, hoặc chạy trong phần này mãi mãi, hoặc đi ra bên phải với một trạng thái $s_1$ nào đó. Nếu nó trở lại với một trạng thái $s_2$, thì lại có ba khả năng như trên, và cứ như thế. *Bảng* của $u$ cho biết, với mỗi danh sách $(s_2, s_4, \dots)$ gồm không quá $K$ trạng thái trở lại, điều gì xảy ra sau trạng thái cuối cùng. Có hữu hạn bảng.

Giả sử $u$ và $u'$ có cùng bảng, và cho $v$ là một từ. Các lần chạy trên $uv$ và $u'v$ có cùng dãy vượt qua tại đầu bên phải của $u$ và của $u'$: phía phải là như nhau, và phía trái trả lời theo cùng một bảng. Bảng đủ dài, vì dãy vượt qua trên $uv$ có không quá $K$ phần tử. Vậy hai lần chạy kết thúc ở cùng một phía với cùng câu trả lời. Do đó $uv \in A$ khi và chỉ khi $u'v \in A$.

Đặt $S(u) = \{ v : uv \in A \}$. Ta đã chỉ ra rằng $S(u)$ chỉ phụ thuộc vào bảng của $u$ nếu $u \neq \varepsilon$. Vậy có hữu hạn tập $S(u)$. Chúng là các trạng thái của một ôtômat hữu hạn. Trạng thái bắt đầu là $S(\varepsilon) = A$. Chữ cái $a$ dẫn từ $S(u)$ tới $S(ua) = \{ v : av \in S(u) \}$, tập này chỉ phụ thuộc vào $S(u)$. Một trạng thái là chấp nhận nếu nó chứa $\varepsilon$. Sau từ $u$, ôtômat ở trạng thái $S(u)$, và nó chấp nhận khi và chỉ khi $\varepsilon \in S(u)$, tức là khi và chỉ khi $u \in A$. Vậy $A$ là chính quy.
:::

::: solution exr:tihi-random-walk
Phép kiểm thử `TestRandomWalk` thực hiện ba lần chạy cho mỗi số vòng. Số ký hiệu được dời trung bình mỗi vòng, cắt còn ba chữ số sau dấu chấm, như sau.

| Số vòng | Lần chạy 1 | Lần chạy 2 | Lần chạy 3 | Một hướng |
|---|---|---|---|---|
| $2^{10}$ | $2.914$ | $2.888$ | $2.916$ | $12$ |
| $2^{13}$ | $3.034$ | $3.088$ | $3.051$ | $15$ |
| $2^{16}$ | $3.054$ | $3.074$ | $3.049$ | $18$ |
| $2^{19}$ | $3.059$ | $3.069$ | $3.075$ | $21$ |

Để có một phép nhớ vào vùng $v$, đầu đọc phải dịch khoảng $2^v$ ô theo một hướng, và một bước ngẫu nhiên cần khoảng $4^v$ vòng cho việc này. Vậy vùng $v$ là vùng cuối cùng trong khoảng $T / 4^v$ vòng của $T$ vòng, và mỗi vòng đó dời $2 \cdot 2^v$ ký hiệu. Tổng theo $v$ không vượt quá một hằng số nhân với $T$. Đây là một phép đếm heuristic, không phải một chứng minh, và các lần chạy phù hợp với nó. Máy lãng quên của @lem:tihi-zones không được lợi gì, vì các đầu đọc của nó vẫn đi tới các vùng, dù có ký hiệu được dời hay không.
:::

::: solution exr:tihi-lean
Lấy $d(n) = \neg \, e(n, n)$. Hàm này tính được, vì $e$ tính được theo cả hai biến và phép phủ định của một giá trị Boole là đệ quy nguyên thủy. Nếu $d = e(i)$, thì giá trị tại $i$ cho $\neg \, e(i, i) = e(i, i)$, điều này không thể xảy ra.

```lean
import Mathlib.Computability.Partrec

theorem diagonal (e : ℕ → ℕ → Bool) (he : Computable₂ e) :
    ∃ d : ℕ → Bool, Computable d ∧ ∀ i, d ≠ e i := by
  refine ⟨fun n => !e n n, ?_, fun i h => ?_⟩
  · exact Primrec.not.to_comp.comp (he.comp Computable.id Computable.id)
  · have h' := congrFun h i
    simp at h'
```
:::
