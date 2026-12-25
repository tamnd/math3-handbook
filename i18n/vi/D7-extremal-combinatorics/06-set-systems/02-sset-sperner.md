---
title: "Phản xích"
source: content/D7-extremal-combinatorics/06-set-systems/02-sset-sperner.md
source_hash: "391cfd0c"
translator: agent
reviewed_by: ""
---

Một **họ Sperner** là một họ $\mathcal{F}$ các tập sao cho không thành viên nào của $\mathcal{F}$ là tập con của một thành viên khác. Họ này còn được gọi là một [phản xích]{.idx}, vì các thành viên của nó không thể đứng nối tiếp nhau trong một xích các quan hệ bao hàm. Mỗi tầng $\binom{[n]}{k}$ là một họ Sperner. Họ rỗng cũng vậy, và mỗi họ chỉ có một thành viên cũng vậy.

Một *xích tối đại* trong $\mathcal{P}([n])$ là một dãy các tập
$$ \emptyset = C_0 \subset C_1 \subset \dots \subset C_n = [n] \quad \text{trong đó } \lvert C_i \rvert = i \text{ với mỗi } i . $$
Nó cũng chính là một thứ tự của $n$ phần tử: phần tử thứ $i$ là phần tử nằm trong $C_i \setminus C_{i-1}$. Vậy có $n!$ xích tối đại. Bất đẳng thức tiếp theo đếm chúng theo hai cách.

::: theorem thm:sset-lym (Bất đẳng thức Lubell, Yamamoto và Meshalkin)
Cho $n \ge 1$, và cho $\mathcal{F}$ là một họ Sperner gồm các tập con của $[n]$. Khi đó
$$ \sum_{F \in \mathcal{F}} \binom{n}{\lvert F \rvert}^{-1} \le 1 . $$ {#eq:sset-lym}
Đẳng thức xảy ra khi và chỉ khi mọi xích tối đại chứa một thành viên của $\mathcal{F}$.
:::

::: proof
Cho $F$ là một tập có $k$ phần tử. Một xích tối đại đi qua $F$ trước hết thêm $k$ phần tử của $F$ theo một thứ tự nào đó, rồi thêm $n - k$ phần tử còn lại theo một thứ tự nào đó. Vậy có đúng $k! \, (n-k)!$ xích tối đại chứa $F$.

Một xích không thể chứa hai thành viên của $\mathcal{F}$, vì khi đó một trong hai sẽ là tập con của tập kia. Vậy các tập gồm các xích ứng với những thành viên khác nhau thì rời nhau, và tổng cộng chúng có không quá $n!$ xích:
$$ \sum_{F \in \mathcal{F}} \lvert F \rvert! \, (n - \lvert F \rvert)! \le n! . $$
Ta chia cho $n!$ và được @eq:sset-lym. Đẳng thức có nghĩa là không còn thừa xích nào.
:::

Đây là **bất đẳng thức LYM**, đặt theo tên của Lubell, Yamamoto và Meshalkin. @fig:sset-lym cho thấy các xích tối đại đi qua hai thành viên của một họ Sperner trong $\mathcal{P}([4])$.

::: figure fig:sset-lym {fig=d7-sset-lym width=1}
Các xích tối đại trong $\mathcal{P}([4])$, vẽ thành các đường đi từ $\emptyset$ đến $[4]$. Hai tập $\{1, 2\}$ và $\{3\}$ không chứa nhau. (a) Có $2! \cdot 2! = 4$ xích đi qua $\{1, 2\}$. (b) Có $1! \cdot 3! = 6$ xích đi qua $\{3\}$. Không xích nào nằm trong cả hai hình. Tổng cộng chúng dùng 10 trong 24 xích, nên $\frac{1}{6} + \frac{1}{4} = \frac{10}{24}$.
:::

Có một chứng minh thứ hai, dùng bất đẳng thức cho các cặp tập của D4. Gọi $F_1, \dots, F_h$ là các thành viên của $\mathcal{F}$, và đặt $B_i = [n] \setminus F_i$. Khi đó $F_i \cap B_j = \emptyset$ có nghĩa là $F_i \subseteq F_j$. Trong một họ Sperner, điều này xảy ra khi và chỉ khi $i = j$. Vậy các cặp $(F_i, B_i)$ thỏa mãn giả thiết của @eq:fmm-lym. Với $\lvert F_i \rvert + \lvert B_i \rvert = n$, bất đẳng thức này là @eq:sset-lym. Chứng minh trong D4 lấy một thứ tự ngẫu nhiên của các phần tử, và biến cố $F_i$ đứng trước $B_i$ là biến cố xích của thứ tự này chứa $F_i$. Vậy hai chứng minh cùng một ý tưởng, nhưng bất đẳng thức cho các cặp không cần một tập nền chung.

## Các họ Sperner lớn nhất

Số $\binom{n}{k}$ lớn nhất khi $k = \lfloor n/2 \rfloor$. Với $n$ chẵn, đây là vị trí duy nhất của giá trị lớn nhất. Với $n$ lẻ, giá trị lớn nhất xuất hiện hai lần, tại $k = \frac{n-1}{2}$ và $k = \frac{n+1}{2}$. Trong cả hai trường hợp, lý do nằm ở tỉ số $\binom{n}{k+1}/\binom{n}{k} = \frac{n-k}{k+1}$. Tỉ số này lớn hơn 1 với $k < \frac{n-1}{2}$, bằng 1 với $k = \frac{n-1}{2}$, và nhỏ hơn 1 với $k > \frac{n-1}{2}$.

::: theorem thm:sset-sperner (Sperner)
Cho $n \ge 1$, và cho $\mathcal{F}$ là một họ Sperner gồm các tập con của $[n]$. Khi đó
$$ \lvert \mathcal{F} \rvert \le \binom{n}{\lfloor n/2 \rfloor} . $$
Đẳng thức xảy ra khi và chỉ khi $\mathcal{F}$ là một tầng có kích thước lớn nhất: $\binom{[n]}{n/2}$ với $n$ chẵn, và $\binom{[n]}{(n-1)/2}$ hoặc $\binom{[n]}{(n+1)/2}$ với $n$ lẻ.
:::

::: proof
Đặt $N = \binom{n}{\lfloor n/2 \rfloor}$. Mỗi số hạng trong @eq:sset-lym ít nhất là $1/N$, nên $\lvert \mathcal{F} \rvert / N \le 1$. Đây chính là cận cần chứng minh. Các tầng trong định lý là các họ Sperner có $N$ thành viên.

Bây giờ cho $\lvert \mathcal{F} \rvert = N$. Khi đó mỗi số hạng bằng $1/N$, nên mỗi thành viên nằm trong một tầng có kích thước lớn nhất. Nếu $n$ chẵn thì có một tầng như vậy, và $\mathcal{F}$ là tầng này.

Cho $n = 2m + 1$ là số lẻ. Các thành viên có $m$ hoặc $m + 1$ phần tử. Ta cũng có đẳng thức trong @eq:sset-lym, nên mọi xích tối đại chứa một thành viên của $\mathcal{F}$. Giả sử $\mathcal{F}$ chứa một tập $A$ có $m$ phần tử, nhưng không chứa mọi tập $m$ phần tử. Khi đó có một tập $B \notin \mathcal{F}$ có $m$ phần tử. Ta đi từ $A$ đến $B$ bằng cách thay mỗi lần một phần tử. Mọi tập trên đường đi là các tập $m$ phần tử, và hai tập liên tiếp trên đường đi khác nhau một phép đổi. Vậy trên đường đi có hai tập liên tiếp $A' \in \mathcal{F}$ và $B' \notin \mathcal{F}$. Tập $D = A' \cup B'$ có $m + 1$ phần tử.

Lấy một xích tối đại đi qua $B'$ và $D$. Nó chứa một thành viên của $\mathcal{F}$. Trên xích này, các tập có kích thước $m$ và $m + 1$ chỉ là $B'$ và $D$, và $B' \notin \mathcal{F}$. Vậy $D \in \mathcal{F}$. Nhưng $A' \subset D$ và $A' \in \mathcal{F}$, mâu thuẫn.

Vậy $\mathcal{F}$ chứa mọi tập $m$ phần tử hoặc không chứa tập nào trong số đó. Nếu chứa tất cả thì họ này không chứa tập $(m+1)$ phần tử nào, vì mỗi tập $(m+1)$ phần tử chứa một tập $m$ phần tử. Nếu không chứa tập nào thì tất cả $N$ thành viên của họ này là các tập $(m+1)$ phần tử, và có đúng $N$ tập như vậy.
:::

Đây là **định lý Sperner**. Với $n = 4$ nó cho 6 cặp của mục đầu tiên, và với $n = 5$ nó cho 10 tập. Cận này lớn đến mức nào so với tất cả $2^n$ tập con? Theo công thức Stirling, thương $\binom{n}{\lfloor n/2 \rfloor} / 2^n$ gần bằng $\sqrt{2/(\pi n)}$ khi $n$ lớn. Vậy với $n = 100$, một họ Sperner chứa nhiều nhất khoảng 8 phần trăm của tất cả các tập con.

::: example ex:sset-mixed (Một họ có hai kích thước)
Cho $n = 5$ và lấy các cặp $12, 13, 14, 15$. Ta thêm các bộ ba sao cho họ này vẫn là một họ Sperner. Một bộ ba chứa 1 thì chứa một trong các cặp này. Vậy chỉ có thể dùng các bộ ba trong $\{2, 3, 4, 5\}$, và thêm được cả bốn bộ ba đó. Họ này có 8 thành viên, và tổng trong @eq:sset-lym là $\frac{4}{10} + \frac{4}{10} = \frac{4}{5}$.

Những xích nào còn thừa? Đó là các xích không chứa thành viên nào của họ này. Cho một xích như vậy có các tập $C_2$ và $C_3$ với kích thước 2 và 3. Nếu $1 \in C_2$ thì $C_2$ là một trong bốn cặp. Nếu $1 \notin C_3$ thì $C_3$ là một trong bốn bộ ba. Vậy phần tử 1 đứng ở vị trí thứ ba. Có $4! = 24$ xích như vậy, và đó là một phần năm của 120.
:::

::: pitfall pit:sset-lym-converse (Bất đẳng thức này không phải là phép kiểm tra cho các họ Sperner)
Bất đẳng thức LYM là một điều kiện cần. Nó không nói rằng những kích thước có tổng nhỏ thì đạt được. Với $n = 3$, các kích thước $1, 2, 2$ cho tổng $\frac{1}{3} + \frac{2}{3} = 1$. Nhưng nếu một họ Sperner chứa một tập một phần tử $\{x\}$ thì chỉ còn một cặp dùng được, là cặp không chứa $x$. Ngoài ra, một họ có tổng nhỏ vẫn có thể chứa một quan hệ bao hàm, chẳng hạn $\{1\}$ và $\{1, 2\}$ trong $[4]$.
:::

::: check chk:sset-sperner
1. Những tập con nào của $[n]$ có thể nằm trong một họ Sperner cùng với $\emptyset$? Bất đẳng thức LYM cho biết điều gì trong trường hợp này?
2. Cho biết kích thước lớn nhất của một họ Sperner gồm các tập con của $[7]$. Có bao nhiêu họ như vậy?
3. Một họ Sperner gồm các tập con của $[6]$ có 5 thành viên có kích thước 2. Theo @eq:sset-lym, họ này có thể có nhiều nhất bao nhiêu thành viên có kích thước 3?
:::
