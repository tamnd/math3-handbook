---
title: Tập thương và hàm xác định tốt
source: content/F1-proofs/06-relations/05-quotient-sets.md
source_hash: "a4f09251"
translator: agent
reviewed_by: ""
---

Một quan hệ tương đương cắt một tập thành các lớp. Bước tiếp theo là xem mỗi lớp như một đối tượng duy nhất. Mười hai giờ trên mặt đồng hồ là các lớp của tập số nguyên theo môđun 12, và bạn có thể cộng các giờ: 10 giờ cộng 4 giờ là 2 giờ. Mục này làm chính xác những tập các lớp như vậy và giải thích mối nguy duy nhất khi làm việc với chúng.

## Tập thương

::: definition def:quotient-set (Tập thương)
Cho $\sim$ là một quan hệ tương đương trên một tập $A$. **Tập thương** của $A$ theo $\sim$ là tập các lớp tương đương,
$$ A/{\sim} = \{[a] : a \in A\} . $$
Ánh xạ thương là hàm $q \colon A \to A/{\sim}$ cho bởi $q(a) = [a]$.
:::

::: lean def:quotient-set
:::

Các phần tử của $A/{\sim}$ là những tập hợp, tức là các lớp, nhưng ta xem mỗi lớp là một đối tượng. Ánh xạ thương là toàn ánh, vì mỗi lớp $[a]$ là giá trị $q(a)$. Hai phần tử có cùng giá trị đúng khi chúng tương đương với nhau, theo @prop:class-equal-or-disjoint.

::: example ex:rel-integers-mod-n (Các số nguyên theo môđun n)
Với quan hệ đồng dư theo môđun $n$ trên $\mathbb{Z}$, tập thương được viết là $\mathbb{Z}_n$, hoặc $\mathbb{Z}/n\mathbb{Z}$. Nó có đúng $n$ phần tử,
$$ \mathbb{Z}_n = \{[0], [1], \dots, [n - 1]\} . $$
Mỗi số nguyên đồng dư với số dư của nó khi chia cho $n$, nên mỗi lớp là một trong các lớp $[0], \dots, [n - 1]$. Đây là $n$ lớp khác nhau, vì hai số dư $r \neq s$ trong $\{0, \dots, n - 1\}$ hơn kém nhau ít hơn $n$, nên $n$ không chia hết $r - s$. Mười hai giờ của đồng hồ chính là $\mathbb{Z}_{12}$.
:::

## Hàm xác định tốt

Ta muốn định nghĩa các hàm trên một tập thương. Ý tưởng tự nhiên là lấy một lớp, chọn một đại diện và tính toán với đại diện đó. Để điều này có nghĩa, kết quả không được phụ thuộc vào đại diện mà ta chọn.

::: example ex:rel-not-well-defined (Một quy tắc không phải là hàm)
Thử định nghĩa $f \colon \mathbb{Z}_4 \to \mathbb{Z}$ bởi $f([a]) = a$. Khi đó $[0] = [4]$, nhưng quy tắc cho $f([0]) = 0$ và $f([4]) = 4$. Quy tắc gán hai giá trị khác nhau cho một phần tử của $\mathbb{Z}_4$, nên nó không định nghĩa một hàm. Thay vào đó, thử $g([a]) = a^2$ như một quy tắc từ $\mathbb{Z}_4$ đến $\mathbb{Z}_4$, với giá trị $[a^2]$. Lần này $[0] = [4]$ và $[0^2] = [0] = [16] = [4^2]$, và mệnh đề sau chỉ ra rằng quy tắc này cho một hàm.
:::

Một quy tắc trên một tập thương là xác định tốt nếu các đại diện tương đương với nhau luôn cho cùng một giá trị. Mệnh đề dưới đây nói rằng điều kiện này là tất cả những gì bạn cần.

::: proposition prop:well-defined-quotient-map (Hàm trên một tập thương)
Cho $\sim$ là một quan hệ tương đương trên $A$, và cho $g \colon A \to B$ là một hàm sao cho
$$ a \sim a' \implies g(a) = g(a') \qquad \text{với mọi } a, a' \in A . $$
Khi đó có đúng một hàm $\bar g \colon A/{\sim} \to B$ với $\bar g([a]) = g(a)$ cho mỗi $a \in A$. Nói cách khác, $\bar g \circ q = g$.
:::

::: proof
Ta định nghĩa $\bar g$ qua đồ thị của nó, như trong @def:function: gọi $\Gamma$ là tập các cặp $([a], g(a))$ với $a \in A$. Ta kiểm tra rằng mỗi lớp $C \in A/{\sim}$ là thành phần thứ nhất của đúng một cặp của $\Gamma$. Có ít nhất một cặp như vậy, vì $C = [a]$ với một $a$ nào đó. Giả sử $([a], g(a))$ và $([a'], g(a'))$ là hai cặp của $\Gamma$ với $[a] = [a']$. Khi đó $a \sim a'$ theo @prop:class-equal-or-disjoint, nên $g(a) = g(a')$ theo giả thiết, và hai cặp bằng nhau. Vậy $\Gamma$ là đồ thị của một hàm $\bar g$, và $\bar g([a]) = g(a)$.

Nếu $h$ là một hàm khác với $h([a]) = g(a)$ cho mỗi $a$, thì $h$ và $\bar g$ trùng nhau tại mỗi lớp, vì mỗi lớp có dạng $[a]$. Vậy $h = \bar g$ theo @prop:fun-equal-functions.
:::

::: lean prop:well-defined-quotient-map
:::

Khi ta định nghĩa một hàm trên một tập thương bằng một công thức theo đại diện, chứng minh rằng công thức xác định tốt chính là việc kiểm tra giả thiết của @prop:well-defined-quotient-map.

::: example ex:rel-addition-mod-n (Phép cộng và phép nhân theo môđun n)
Ta định nghĩa tổng và tích của hai lớp trong $\mathbb{Z}_n$ bởi
$$ [a] + [b] = [a + b], \qquad [a] \cdot [b] = [ab] . $$
Ta kiểm tra rằng cả hai quy tắc đều xác định tốt. Giả sử $a \equiv a'$ và $b \equiv b' \pmod{n}$, tức là $a - a' = nk$ và $b - b' = nl$. Khi đó
$$ (a + b) - (a' + b') = n(k + l), \qquad ab - a'b' = a(b - b') + (a - a')b' = n(al + kb') . $$
Vậy $a + b \equiv a' + b'$ và $ab \equiv a'b' \pmod{n}$, và các lớp ở vế phải không phụ thuộc vào các đại diện. Trên đồng hồ, $[10] + [4] = [14] = [2]$ trong $\mathbb{Z}_{12}$.
:::

Các quy tắc này nhận hai lớp làm đầu vào, nên chúng là các hàm trên $\mathbb{Z}_n \times \mathbb{Z}_n$. Việc kiểm tra giống như trong @prop:well-defined-quotient-map, với một cặp đại diện thay cho một đại diện.

## Xây dựng tập số nguyên từ các cặp số tự nhiên

Giả sử bạn đã biết các số tự nhiên $\mathbb{N} = \{0, 1, 2, \dots\}$ cùng phép cộng của chúng, nhưng chưa biết các số âm. Một tập thương dựng nên các số nguyên. Ý tưởng là một cặp số tự nhiên $(a, b)$ đại diện cho hiệu $a - b$, và hiệu này có thể âm. Nhiều cặp đại diện cho cùng một hiệu: $(3, 1)$, $(4, 2)$ và $(7, 5)$ đều đại diện cho 2. Điều kiện $a - b = c - d$ dùng phép trừ, mà ta chưa có, nên ta viết nó thành $a + d = b + c$.

::: definition def:int-pair (Số nguyên là lớp các cặp)
Trên $\mathbb{N} \times \mathbb{N}$, cho $(a, b) \sim (c, d)$ nghĩa là $a + d = b + c$. Các số nguyên là các phần tử của tập thương $(\mathbb{N} \times \mathbb{N})/{\sim}$.
:::

::: lean def:int-pair
:::

Ta phải kiểm tra rằng $\sim$ là một quan hệ tương đương. Nó phản xạ, vì $a + b = b + a$, và đối xứng, vì từ $a + d = b + c$ ta có $c + b = d + a$. Với tính bắc cầu, giả sử $a + d = b + c$ và $c + f = d + e$. Cộng hai đẳng thức ta được
$$ a + d + c + f = b + c + d + e . $$
Bây giờ giản ước $c + d$ ở hai vế, điều được phép trong $\mathbb{N}$, và ta được $a + f = b + e$, tức là $(a, b) \sim (e, f)$. @fig:int-from-pairs vẽ các lớp: mỗi lớp là một đường chéo của lưới $\mathbb{N} \times \mathbb{N}$.

::: figure fig:int-from-pairs {fig=f1-int-from-pairs width=0.45}
Các cặp $(a, b)$ với $0 \leq a, b \leq 5$. Mỗi đường nét đứt nối các cặp của một lớp, và nhãn của nó là số nguyên $a - b$ mà lớp đại diện. Lớp của $(3, 1)$ là số nguyên 2.
:::

::: proposition prop:int-from-pairs (Số nguyên từ các cặp)
Cho $\sim$ là quan hệ của @def:int-pair.

1. Mỗi lớp chứa đúng một cặp có dạng $(m, 0)$ hoặc $(0, m)$ với $m \in \mathbb{N}$, trong đó $(0, 0)$ được tính một lần.
2. Quy tắc $[(a, b)] + [(c, d)] = [(a + c, b + d)]$ xác định tốt.
3. Ánh xạ $\mathbb{N} \to (\mathbb{N} \times \mathbb{N})/{\sim}$, $m \mapsto [(m, 0)]$, là đơn ánh và bảo toàn phép cộng: $[(m, 0)] + [(k, 0)] = [(m + k, 0)]$.
:::

::: proof
1. Cho $(a, b)$ là một cặp. Nếu $a \geq b$, đặt $m = a - b \in \mathbb{N}$. Khi đó $a + 0 = b + m$, nên $(a, b) \sim (m, 0)$. Nếu $a < b$, đặt $m = b - a$. Khi đó $a + m = b + 0$, nên $(a, b) \sim (0, m)$. Hai cặp khác nhau có dạng này thì không tương đương: $(m, 0) \sim (k, 0)$ nghĩa là $m = k$, $(0, m) \sim (0, k)$ nghĩa là $k = m$, và $(m, 0) \sim (0, k)$ nghĩa là $m + k = 0$, nên $m = k = 0$.

2. Giả sử $(a, b) \sim (a', b')$ và $(c, d) \sim (c', d')$, tức là $a + b' = b + a'$ và $c + d' = d + c'$. Cộng lại ta được $(a + c) + (b' + d') = (b + d) + (a' + c')$, và đẳng thức này nói rằng $(a + c, b + d) \sim (a' + c', b' + d')$.

3. Nếu $[(m, 0)] = [(k, 0)]$, thì $m + 0 = 0 + k$, nên $m = k$. Tổng bằng $[(m + k, 0 + 0)] = [(m + k, 0)]$ theo quy tắc ở phần 2.
:::

::: lean prop:int-from-pairs
:::

Như vậy lớp $[(m, 0)]$ có thể đóng vai số tự nhiên $m$, và ta viết $-m$ cho lớp $[(0, m)]$. Phần 1 nói rằng mỗi số nguyên là $m$ hoặc $-m$ với một số tự nhiên $m$, đúng như bạn mong đợi. Chương 11 hoàn tất cách xây dựng này: nó định nghĩa phép nhân và thứ tự, chứng minh các quy tắc số học, và dựng các số hữu tỉ từ các số nguyên theo cùng một cách.

::: check chk:rel-quotients
1. Hãy tính $[5] + [9]$ và $[5] \cdot [9]$ trong $\mathbb{Z}_{12}$, dưới dạng các lớp $[r]$ với $0 \leq r < 12$.
2. Quy tắc $f([a]) = [2a]$ từ $\mathbb{Z}_6$ đến $\mathbb{Z}_6$ có xác định tốt không? Còn quy tắc $h([a]) = [a]$ từ $\mathbb{Z}_6$ đến $\mathbb{Z}_4$ thì sao?
3. Cặp nào có dạng $(m, 0)$ hoặc $(0, m)$ nằm trong lớp của $(2, 7)$? Lớp này là số nguyên nào?
:::
