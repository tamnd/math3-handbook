---
title: Lời giải
source: content/F1-proofs/06-relations/solutions.md
source_hash: "a9116392"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rel-pairs
1. $R = \{(1, 2), (1, 3), (2, 3)\}$. Tích $A \times A$ có 9 cặp, và 3 cặp trong số đó thuộc $R$.
2. $A \times A$ có 4 cặp, và một quan hệ là một tập con bất kỳ của nó, nên có $2^4 = 16$ quan hệ.
3. $R^{-1} = \{(2, 1), (2, 2), (1, 3)\}$. $R$ là đồ thị của một hàm, vì mỗi số 1, 2, 3 là thành phần thứ nhất của đúng một cặp. $R^{-1}$ thì không: 2 là thành phần thứ nhất của hai cặp, còn 3 không là thành phần thứ nhất của cặp nào.
:::

::: answer chk:rel-properties
1. Nó phản xạ, đối xứng và bắc cầu, nhưng không phản đối xứng, vì cả $(1, 2)$ và $(2, 1)$ đều thuộc nó. Các lớp của nó là $\{1, 2\}$ và $\{3\}$.
2. Phản xạ: $a + a = 2a$ chẵn. Đối xứng: $b + a = a + b$. Bắc cầu: nếu $a + b$ và $b + c$ chẵn, thì $a + c = (a + b) + (b + c) - 2b$ chẵn.
3. Nó không phản xạ, vì $A$ có một phần tử $a$ và thiếu $(a, a)$. Nó đối xứng và bắc cầu, vì tiền đề của các phép kéo theo không bao giờ đúng.
:::

::: answer chk:rel-equivalence
1. $\{0\}$, $\{-1, 1\}$ và $\{-2, 2\}$.
2. $17 - 5 = 12$, $-3 - 5 = -8$, $29 - 5 = 24$ và $100 - 5 = 95$. Vậy 17 và 29 nằm trong $[5]$, còn $-3$ và 100 thì không.
3. Hai lớp: các số nguyên chẵn $[0]$ và các số nguyên lẻ $[1]$.
:::

::: answer chk:rel-partitions
1. Tập thứ nhất là một phân hoạch. Tập thứ hai thì không, vì hai khối $\{1, 4\}$ và $\{3, 4, 5\}$ có chung phần tử 4.
2. $\{(a, a), (b, b), (b, c), (c, b), (c, c)\}$.
3. Phân hoạch thành các số nguyên chẵn và các số nguyên lẻ.
:::

::: answer chk:rel-quotients
1. $[5] + [9] = [14] = [2]$ và $[5] \cdot [9] = [45] = [9]$, vì $45 = 3 \cdot 12 + 9$.
2. Quy tắc thứ nhất xác định tốt: nếu $a - a' = 6k$, thì $2a - 2a' = 6 \cdot 2k$. Quy tắc thứ hai thì không: $[0] = [6]$ trong $\mathbb{Z}_6$, nhưng $[0] \neq [6] = [2]$ trong $\mathbb{Z}_4$.
3. $(0, 5)$, vì $2 + 5 = 7 + 0$. Lớp này là số nguyên $-5$.
:::

::: answer chk:rel-orders
1. Có. Nó phản xạ nhờ “$a = b$”. Nó phản đối xứng, vì $a < b - 1$ và $b < a - 1$ không thể cùng đúng. Nó bắc cầu: nếu $a < b - 1$ và $b < c - 1$, thì $a < c - 2 < c - 1$, và các trường hợp có dấu bằng là hiển nhiên. Nó không toàn phần, vì 1 và 2 không so sánh được.
2. Các ước là $1, 2, 3, 6, 9, 18$. Ở dưới cùng là 1; phía trên nó là 2 và 3; phía trên 3 là số 9, và phía trên cả 2 và 3 là số 6; trên cùng là 18, nối với 6 và 9. Các đoạn thẳng là $(1, 2)$, $(1, 3)$, $(2, 6)$, $(3, 6)$, $(3, 9)$, $(6, 18)$ và $(9, 18)$.
3. $\varnothing$, $\{1\}$, $\{1, 2\}$, $\{1, 3\}$ và $\{1, 2, 3\}$.
:::

::: answer chk:rel-bounds
1. Các cận trên là các số $u \geq 1$, và cận trên nhỏ nhất là 1. Tập này không có phần tử lớn nhất, vì $1 - \frac{1}{n} < 1 - \frac{1}{n + 1}$ với mọi $n$.
2. Cận trên nhỏ nhất là 6 và cận dưới lớn nhất là 1.
3. $[0, 1]$ có cận trên nhỏ nhất là 1, và 1 nằm trong tập. $[0, 1)$ có cận trên nhỏ nhất là 1, và 1 không nằm trong tập.
:::

## Bài tập

::: solution exr:rel-test-properties
1. Phản xạ, vì $a \leq a + 1$. Không đối xứng: $0 \leq 5 + 1$, nhưng không có $5 \leq 0 + 1$. Không phản đối xứng: $0 \leq 1 + 1$ và $1 \leq 0 + 1$, nhưng $0 \neq 1$. Không bắc cầu: $2 \leq 1 + 1$ và $1 \leq 0 + 1$, nhưng không có $2 \leq 0 + 1$.
2. Không phản xạ, vì $0 \cdot 0 = 0$. Đối xứng. Không phản đối xứng: $1 \cdot 2 > 0$ và $2 \cdot 1 > 0$. Bắc cầu: $xy > 0$ nghĩa là $x$ và $y$ khác không và cùng dấu, nên $xy > 0$ và $yz > 0$ cho thấy $x$, $y$ và $z$ cùng dấu, và $xz > 0$.
3. Phản xạ, vì $x^2 \geq 0$. Đối xứng. Không phản đối xứng, như ở phần 2. Không bắc cầu: $1 \cdot 0 \geq 0$ và $0 \cdot (-1) \geq 0$, nhưng $1 \cdot (-1) < 0$.
4. Đây là quan hệ đồng dư theo môđun 5: phản xạ, đối xứng và bắc cầu theo @ex:rel-congruence. Không phản đối xứng: $0$ và $5$ có quan hệ theo cả hai chiều.
5. Phản xạ, không đối xứng (vì thiếu $(3, 1)$), phản đối xứng và bắc cầu. Đường đi duy nhất gồm hai mũi tên giữa các phần tử khác nhau là $1 \to 3 \to 4$, và $(1, 4)$ có mặt. Vậy $R$ là một thứ tự bộ phận: chuỗi $1, 3, 4$ và phần tử 2 đứng riêng. Nó không toàn phần, vì 2 không so sánh được với 1.
6. Phản xạ, đối xứng và bắc cầu, vì mỗi người có đúng một con phố. Không phản đối xứng khi có hai người sống trên cùng một con phố.
:::

::: solution exr:rel-tables-graphs
1. Bảng có số 1 ở các ô $(1, 2)$, $(2, 2)$, $(2, 3)$, $(3, 4)$ và $(4, 1)$, và số 0 ở các ô còn lại. Đồ thị là chu trình $1 \to 2 \to 3 \to 4 \to 1$ với một khuyên tại 2.
2. $R^{-1} = \{(2, 1), (3, 2), (4, 3), (1, 4), (2, 2)\}$, cũng là chu trình đó nhưng đi theo chiều ngược lại, với khuyên tại 2.
3. Để phản xạ, thêm $(1, 1)$, $(3, 3)$ và $(4, 4)$. Để đối xứng, thêm $(2, 1)$, $(3, 2)$, $(4, 3)$ và $(1, 4)$.
4. Không: 2 là thành phần thứ nhất của hai cặp. $R^{-1}$ cũng không: 2 là thành phần thứ nhất của $(2, 1)$ và $(2, 2)$.
:::

::: solution exr:rel-classes-compute
1. $[0] = \{\dots, -5, 0, 5, 10, \dots\}$, $[1] = \{\dots, -4, 1, 6, 11, \dots\}$, và tương tự với $[2]$, $[3]$ và $[4]$.
2. $[0] = \mathbb{Z}$, $[\frac12] = \{n + \frac12 : n \in \mathbb{Z}\}$ và $[\pi] = \{n + \pi : n \in \mathbb{Z}\}$. Đại diện trong $[0, 1)$ của $[x]$ là $x - \lfloor x \rfloor$, nên các đại diện là $0$, $\frac12$ và $\pi - 3$.
3. Các lớp là các đường tròn có tâm tại gốc tọa độ, và tập $\{(0, 0)\}$ chỉ chứa gốc tọa độ.
4. $(0, 2)$, $(1, 3)$, $(2, 4)$ và $(3, 5)$.
:::

::: solution exr:rel-hasse-draw
1. Các ước là $1, 2, 3, 5, 6, 10, 15, 30$. Biểu đồ là một hình lập phương: 1 ở dưới cùng, rồi đến 2, 3, 5, rồi đến 6, 10, 15, rồi đến 30. Nó có hình dạng của @fig:hasse-subsets, vì mỗi ước của $30 = 2 \cdot 3 \cdot 5$ là tích của một tập con của $\{2, 3, 5\}$, và $d \mid d'$ đúng khi tập con ứng với $d$ chứa trong tập con ứng với $d'$.
2. Các quan hệ phủ là $(1, 2)$, $(1, 3)$, $(1, 5)$, $(1, 7)$, $(2, 4)$, $(2, 6)$, $(3, 6)$ và $(4, 8)$. Các phần tử tối đại là 5, 6, 7 và 8, và phần tử tối tiểu duy nhất là 1, cũng là phần tử nhỏ nhất. Không có phần tử lớn nhất.
3. Một chuỗi thẳng đứng $1, 2, 3, 4$.
:::

::: solution exr:rel-bounds-compute
1. Các cận trên $u \geq 1$, các cận dưới $\ell \leq 0$; $\sup = 1$ là phần tử lớn nhất; $\inf = 0$, và không có phần tử nhỏ nhất.
2. Các cận trên $u \geq 1$, các cận dưới $\ell \leq 0$; $\sup = 1$, là phần tử lớn nhất; $\inf = 0$, và không có phần tử nhỏ nhất, vì $\frac{1}{n + 1} < \frac{1}{n}$.
3. Tập này là $(-2, 2)$: $\sup = 2$ và $\inf = -2$, và không có phần tử lớn nhất cũng không có phần tử nhỏ nhất.
4. Tập này là $\{-1, 1\}$: $\sup = 1$ và $\inf = -1$, đó cũng là phần tử lớn nhất và phần tử nhỏ nhất của nó.
5. $\mathbb{Z}$ không có cận trên và không có cận dưới, nên không có cận trên đúng và không có cận dưới đúng.
:::

::: solution exr:rel-five-equivalences
1. Mỗi quan hệ chứa ba cặp $(a, a)$. Phân hoạch $\{\{1\}, \{2\}, \{3\}\}$ chỉ cho các cặp này. Phân hoạch $\{\{1, 2\}, \{3\}\}$ thêm $(1, 2), (2, 1)$; $\{\{1, 3\}, \{2\}\}$ thêm $(1, 3), (3, 1)$; $\{\{2, 3\}, \{1\}\}$ thêm $(2, 3), (3, 2)$; và $\{\{1, 2, 3\}\}$ cho cả 9 cặp.
2. Cỡ $4$: một phân hoạch. $3 + 1$: bốn phân hoạch, mỗi phân hoạch ứng với một cách chọn phần tử đứng riêng. $2 + 2$: ba phân hoạch, vì khối chứa 1 có một trong ba bạn cùng khối, và các phần tử còn lại tạo thành khối kia. $2 + 1 + 1$: sáu phân hoạch, mỗi phân hoạch ứng với một cặp. $1 + 1 + 1 + 1$: một phân hoạch. Tổng cộng $1 + 4 + 3 + 6 + 1 = 15$.
3. Một quan hệ phản xạ chứa 3 cặp $(a, a)$ và một tập con bất kỳ của 6 cặp còn lại: $2^6 = 64$ quan hệ. Với quan hệ vừa phản xạ vừa đối xứng, các cặp còn lại đi thành 3 cặp đối xứng nhau, và với mỗi cặp đối xứng nhau, bạn chọn lấy hoặc không lấy: $2^3 = 8$ quan hệ.
:::

::: solution exr:rel-congruence-classes
1. Viết $a = qn + r$ và $b = q'n + r'$ với $0 \leq r, r' < n$. Khi đó $a - b = (q - q')n + (r - r')$. Nếu $r = r'$, thì $n \mid a - b$. Ngược lại, nếu $n \mid a - b$, thì $n \mid r - r'$. Nhưng $-n < r - r' < n$, và bội duy nhất của $n$ trong khoảng này là 0, nên $r = r'$.
2. Các hàng ứng với $[0], [1], [2], [3]$ lần lượt là $[0], [0], [0], [0]$; rồi $[0], [1], [2], [3]$; rồi $[0], [2], [0], [2]$; rồi $[0], [3], [2], [1]$.
3. Theo bảng, $[a]^2$ là $[0]$ hoặc $[1]$ với mỗi lớp trong bốn lớp, nên $a^2 \equiv 0$ hoặc $1 \pmod{4}$. Do đó tổng của hai số chính phương đồng dư với $0$, $1$ hoặc $2$ theo môđun 4, không bao giờ đồng dư với 3.
:::

::: solution exr:rel-kernel-equivalence
1. Quan hệ bằng nhau trong $B$ phản xạ, đối xứng và bắc cầu, nên điều đó cũng đúng với $f(a) = f(a')$.
2. $x \in [a]$ nghĩa là $f(x) = f(a)$, tức là $f(x) \in \{f(a)\}$, tức là $x \in f^{-1}(\{f(a)\})$.
3. Giả thiết của @prop:well-defined-quotient-map chính là định nghĩa của $\sim$, nên $\bar f$ là một hàm. Nếu $\bar f([a]) = \bar f([a'])$, thì $f(a) = f(a')$, nên $a \sim a'$ và $[a] = [a']$.
4. Tập giá trị của $\bar f$ là tập các giá trị $f(a)$, tức là $f(A)$. Vậy $\bar f$, với tập đích $f(A)$, là đơn ánh và toàn ánh.
:::

::: solution exr:rel-intersection-union
1. Mỗi tính chất đúng với $R$ và với $S$, nên nó đúng với $R \cap S$. Chẳng hạn, nếu $(a, b)$ và $(b, c)$ thuộc $R \cap S$, thì $(a, c)$ thuộc $R$ và thuộc $S$. Lớp của $a$ theo $R \cap S$ là giao của lớp của nó theo $R$ và lớp của nó theo $S$.
2. Cho $R$ có các lớp $\{1, 2\}, \{3\}$ và $S$ có các lớp $\{1\}, \{2, 3\}$. Khi đó $(1, 2)$ và $(2, 3)$ thuộc $R \cup S$, nhưng $(1, 3)$ thì không. Tính bắc cầu không thỏa mãn, còn tính phản xạ và tính đối xứng thì luôn đúng với hợp.
3. Có. Tính phản xạ và tính bắc cầu được giữ nguyên như ở phần 1, và tính phản đối xứng được giữ nguyên vì $R \cap S \subseteq R$.
:::

::: solution exr:rel-well-defined
1. Xác định tốt: nếu $6 \mid a - a'$, thì $3 \mid a - a'$.
2. Không xác định tốt: $[0] = [3]$ trong $\mathbb{Z}_3$, nhưng $[0] \neq [3]$ trong $\mathbb{Z}_6$.
3. Xác định tốt: nếu $a - a' = 6k$, thì $3a - 3a' = 6 \cdot 3k$.
4. Xác định tốt, theo các quy tắc của @ex:rel-addition-mod-n: $a^3 + 2a$ được dựng từ $a$ bằng tổng và tích.
5. Không xác định tốt: $[0] = [4]$ trong $\mathbb{Z}_4$, nhưng $2^0 = 1$ và $2^4 = 16$, và $[1] \neq [16] = [0]$.
:::

::: solution exr:rel-lean-equivalence
Dòng còn thiếu là `exact hab.trans hbc`. Ở đây `hab : a % 3 = b % 3` và `hbc : b % 3 = c % 3`, và `hab.trans hbc` nối chúng thành `a % 3 = c % 3`. Với số dư khi chia cho 7, hãy đổi `3` thành `7` ở dòng đầu tiên; phần còn lại của chứng minh giữ nguyên, vì nó không hề dùng đến con số này.
:::

## Gợi ý

::: hint exr:rel-rationals-quotient
1. Tính phản xạ và tính đối xứng là hiển nhiên. Với tính bắc cầu, giả sử $ad = bc$ và $cf = de$. Khi đó $adf = bcf = bde$, nên $d(af - be) = 0$, và $d \neq 0$ cho $af = be$.
2. $bd \neq 0$ vì $b \neq 0$ và $d \neq 0$. Thay đổi một cặp: giả sử $ab' = a'b$. Hãy chứng tỏ $(ad + bc)b'd = (a'd + b'c)bd$ bằng cách khai triển.
3. Nếu $ab' = a'b$, thì $(ac)(b'd) = (a'c)(bd)$.
4. $(1, 2) \sim (2, 4)$, nhưng các giá trị là 1 và 2.
:::

::: hint exr:rel-maximal-finite
1. Mỗi bước chuyển sang một phần tử lớn hơn thực sự. Theo tính bắc cầu và tính phản đối xứng, không phần tử nào xuất hiện hai lần trong quá trình đi, nên quá trình dừng sau nhiều nhất $\lvert S \rvert$ bước, tại một phần tử tối đại.
2. Gọi $m$ là phần tử tối đại duy nhất và lấy $x \in A$. Đi lên từ $x$ như ở phần 1. Quá trình kết thúc tại một phần tử tối đại, tức là tại $m$, nên $x \preceq m$ theo tính bắc cầu.
3. Mỗi $n \in \mathbb{N}$ có $n < n + 1$, nên nó không tối đại. Không có gì nằm trên $m$, nên $m$ tối đại. Phần tử $m$ không lớn nhất, vì $0 \not\preceq m$.
:::

::: hint exr:rel-int-pairs-multiplication
1. $(a - b)(c - d) = (ac + bd) - (ad + bc)$, nên $(e, f) = (ac + bd, ad + bc)$.
2. Giả sử $(a, b) \sim (a', b')$, tức là $a + b' = b + a'$. Nhân đẳng thức này với $c$ và với $d$, rồi cộng các kết quả theo hai cách, để được $(ac + bd) + (a'd + b'c) = (ad + bc) + (a'c + b'd)$. Sau đó thay đổi cặp thứ hai theo cùng cách.
3. $(e, f) = (0 \cdot 0 + 1 \cdot 1, 0 \cdot 1 + 1 \cdot 0) = (1, 0)$.
:::

::: hint exr:rel-lub-lcm
1. Gọi $m$ là bội chung nhỏ nhất. Nó là một cận trên của $\{a, b\}$. Mỗi cận trên là một bội chung, do đó là một bội của $m$, nên $m$ chia hết nó.
2. Một cận trên sẽ là một số nguyên dương chia hết cho mọi số nguyên dương, đặc biệt là chia hết cho chính nó cộng một. Không có số nào như vậy, nên không có cận trên nhỏ nhất.
3. Một tập hữu hạn khác rỗng các số nguyên dương có cận trên nhỏ nhất là bội chung nhỏ nhất. Một tập chứa 0, và một tập vô hạn, có 0 là cận trên duy nhất. Tập rỗng có cận trên nhỏ nhất là 1.
:::

::: hint exr:rel-lean-dvd-trans
Viết `obtain ⟨l, hl⟩ := h2`, để có `hl : c = b * l`. Thừa số của mục tiêu là `k * l`: `exact ⟨k * l, by rw [hl, hk, Nat.mul_assoc]⟩`. Các phép viết lại biến mục tiêu `c = a * (k * l)` thành `a * k * l = a * (k * l)`, và đây chính là `Nat.mul_assoc`. Chứng minh một dòng là `dvd_trans h1 h2`.
:::

::: hint exr:rel-szpilrajn
1. Theo @exr:rel-maximal-finite, với thứ tự đảo ngược lại, mỗi tập hữu hạn khác rỗng có một phần tử tối tiểu, nên danh sách $a_1, \dots, a_n$ tồn tại. Nếu $a_i \preceq a_j$ với $i > j$, thì $a_i$ nằm trong $A \setminus \{a_1, \dots, a_{j - 1}\}$ và $a_i \prec a_j$, nên $a_j$ không phải là phần tử tối tiểu ở đó. Do đó $a_i \preceq a_j$ kéo theo $i \leq j$.
2. Mỗi thứ tự bắt đầu bằng 1 và kết thúc bằng 12. Ở giữa, 2 đứng trước 4 và 6, và 3 đứng trước 6. Có năm thứ tự: $2, 3, 4, 6$; $2, 3, 6, 4$; $2, 4, 3, 6$; $3, 2, 4, 6$; $3, 2, 6, 4$.
3. Cho $S$ đứng trước $T$ khi $S \neq T$ và phần tử lớn nhất của $(S \setminus T) \cup (T \setminus S)$ nằm trong $T$. Cách này so sánh các số nhị phân $\sum_{i \in S} 2^i$ và $\sum_{i \in T} 2^i$. Nếu $S \subsetneq T$, thì mọi phần tử của hiệu đối xứng đều nằm trong $T$. Định lý đầy đủ của Szpilrajn cần tiên đề chọn, dưới dạng bổ đề Zorn.
:::
