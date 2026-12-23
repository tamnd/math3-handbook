---
title: "Bài tập"
source: content/D7-extremal-combinatorics/07-sunflowers/exercises.md
source_hash: "5ecac73c"
translator: agent
reviewed_by: ""
---

::: exercise exr:sunf-eight-triples {level=1}
Họ gồm các bộ ba $124$, $135$, $236$, $147$, $257$, $346$, $156$, $237$ trong $[7]$ có đúng hai hoa hướng dương có ba cánh hoa. Hãy tìm chúng, và cho biết các lõi. (Những điểm nào nằm trong nhiều thành viên nhất?)
:::

::: exercise exr:sunf-two-petals {level=1}
Cho $r = 2$.

1. @eq:sunf-erdos-rado và họ khối nói gì về $f_2(w)$? Hãy so sánh với giá trị thật.
2. Một họ các tập con của $[n]$ không chứa hoa hướng dương có hai cánh hoa có thể có bao nhiêu thành viên?
3. Cho $0 \le k < w$ và $n \ge 2w - k$. Họ gồm tất cả các tập $w$ phần tử trong $[n]$ có bao nhiêu hoa hướng dương có hai cánh hoa và lõi gồm $k$ điểm?
:::

::: exercise exr:sunf-four-values {level=1}
Cho $A$ là một thành viên ngẫu nhiên của họ $\emptyset$, $\{1\}$, $\{1, 2\}$, $\{1, 2, 3\}$, mỗi thành viên với xác suất $\frac 14$. Tính $H(A)$ bằng quy tắc 1. Sau đó tính $H(A_1)$, $H(A_2 \mid A_1)$ và $H(A_3 \mid A_1, A_2)$, và kiểm tra quy tắc dây chuyền. Trong hai số $H(A_2)$ và $H(A_2 \mid A_1)$, số nào lớn hơn?
:::

::: exercise exr:sunf-one-or-two {level=1}
Cho $n \ge 2$, và cho $\mathcal{F}$ là họ gồm tất cả các tập con của $[n]$ chứa 1 hoặc 2 (hoặc cả hai). Chứng minh rằng $\mathcal{F}$ đóng với phép hợp, đếm các thành viên của nó, và tìm mọi tần số.
:::

::: exercise exr:sunf-pairs-four {level=2}
Chứng minh rằng $f_4(2) = 10$.

1. Tìm hai họ khác nhau gồm 10 cặp không chứa hoa hướng dương có bốn cánh hoa. (Dùng một đồ thị có 7 đỉnh cho họ thứ nhất, và một đồ thị có một thành phần là tam giác cho họ thứ hai.)
2. Cho $G$ là một đồ thị có bậc lớn nhất không quá 3, và có không quá 3 cạnh đôi một rời nhau. Dùng công thức Tutte-Berge (@thm:gmat-tutte-berge) để chứng minh rằng $G$ có không quá 10 cạnh. (Với tập $S$ tốt nhất, hãy xét các thành phần của $G - S$. Một thành phần có 3, 5 hoặc 7 đỉnh có thể có bao nhiêu cạnh?)
:::

::: exercise exr:sunf-disjoint-spread {level=2}
Cho $w \ge 1$ và $r \ge 2$.

1. Cho $\mathcal{F}$ là một họ gồm $m$ tập $w$ phần tử đôi một rời nhau. Tìm $\tau$ nhỏ nhất để họ này là $\tau$-trải.
2. Cho $\kappa > (r-1)w$, và cho $\mathcal{H}$ là một họ $w$-đều và $\frac 1\kappa$-trải. Chứng minh rằng $\mathcal{H}$ có $r$ thành viên đôi một rời nhau.
3. Từ @lem:sunf-spread-link, hãy suy ra $f_r(w) \le ((r-1)w)^w$. So sánh cận này với @eq:sunf-erdos-rado.
:::

::: exercise exr:sunf-threshold-two {level=2 compute=true}
So sánh hai cận của @sec:sunf-history với $r = 2$.

1. Dùng $(w!)^{1/w} > \frac we$, hãy chứng minh bằng tay rằng cận của @thm:sunf-log-bound nhỏ hơn với mọi $w$ thỏa mãn $1914 \le w \le 2047$ và với mọi $w \ge 2088$.
2. Dùng một chương trình, tìm mọi $w$ mà tại đó cận tốt hơn thay đổi.
3. Giá trị thật của $f_2(w)$ là gì? Điều này nói gì về việc so sánh hai cận trên?
:::

::: exercise exr:sunf-lower-twelve {level=2}
1. So sánh các cận dưới của $f_3(12)$ có được từ các khối gồm hai điểm, từ 6 cặp và từ 20 bộ ba. So sánh chúng với cận trên @eq:sunf-erdos-rado.
2. Chứng minh rằng $f_3(w) \ge 0.73 \cdot 20^{w/3}$ với mọi $w \ge 1$.
3. Dùng $f_4(2) = 10$ để cải thiện cận dưới $3^w$ của $f_4(w)$ khi $w$ chẵn.
:::

::: exercise exr:sunf-small-member {level=2}
Cho $\mathcal{F}$ là một họ hữu hạn đóng với phép hợp.

1. Cho $\{a\} \in \mathcal{F}$. Chứng minh rằng $a$ có tần số ít nhất $\frac 12$.
2. Cho $\{a, b\} \in \mathcal{F}$ với $a \ne b$. Chứng minh rằng $a$ hoặc $b$ có tần số ít nhất $\frac 12$. (Hãy chia các thành viên theo giao của chúng với $\{a, b\}$.)
:::

::: exercise exr:sunf-union-entropy {level=2}
Cho $0 < p < 1$, và cho $A$ và $B$ là các tập con ngẫu nhiên độc lập của $[n]$, mỗi tập chứa mỗi điểm với xác suất $p$, một cách độc lập. Tính $H(A)$ và $H(A \cup B)$, và chứng minh rằng $H(A \cup B) > H(A)$ khi và chỉ khi $p < \psi$.
:::

::: exercise exr:sunf-small-n {level=2}
Cho $k \ge 2$ và $n \ge k + 1$. Chứng minh rằng một họ $(k-1)$-giao nhau gồm các tập $k$ phần tử trong $[n]$ có không quá $\max(n - k + 1, \, k + 1)$ thành viên, và cả hai số này đều xảy ra. Vậy với những $n$ nào thì hình sao của một tập $(k-1)$ phần tử không phải là họ lớn nhất? (Nếu họ không nằm trong một hình sao, hãy chứng minh rằng mọi thành viên của nó nằm trong một tập có $k + 1$ điểm.)
:::

::: exercise exr:sunf-intersections {level=2}
Một họ $\mathcal{G}$ các tập con của $[n]$ là đóng với phép giao nếu $A \cap B \in \mathcal{G}$ với mọi $A, B \in \mathcal{G}$. Cho $\mathcal{G}$ là một họ như vậy có ít nhất một thành viên khác $[n]$.

1. Chứng minh rằng có một điểm của $[n]$ nằm trong không quá $0.6181 \, \lvert \mathcal{G} \rvert$ thành viên.
2. Phát biểu một giả thuyết cho các họ như vậy tương đương với giả thuyết của Frankl, và chứng minh rằng nó tương đương.
:::

::: exercise exr:sunf-equality {level=3}
Tìm mọi cặp $(x, y)$ trong $[0, 1]^2$ cho đẳng thức trong @lem:sunf-two-variables.
:::

::: exercise exr:sunf-log-frequency {level=3}
Cho $\mathcal{F}$ là một họ đóng với phép hợp có $m \ge 2$ thành viên, tất cả đều hữu hạn. Không dùng entropy, hãy chứng minh rằng có một điểm nằm trong ít nhất $\frac{m - 1}{\log_2 m}$ thành viên. (Lấy một tập điểm $T$ nhỏ nhất giao với mỗi thành viên khác rỗng. Bạn có thể nói gì về các tập $A \cap T$ với $A \in \mathcal{F}$?)
:::

::: exercise exr:sunf-kernel-size {level=3}
Cho $0 \le l < k \le n$ và $r \ge 2$. Cho $\mathcal{F}$ là một họ các tập $k$ phần tử trong $[n]$ không chứa hoa hướng dương nào có $r$ cánh hoa và lõi gồm không quá $l$ điểm. (Các hoa hướng dương có lõi lớn hơn thì được phép.) Chứng minh rằng
$$ \lvert \mathcal{F} \rvert \le \frac{k!}{(k-l-1)!} \, (r-1)^{l+1} \binom{n-l-1}{k-l-1} . $$
Hãy cho một ví dụ chứng tỏ rằng với $k$, $l$ và $r$ cố định, cấp $n^{k-l-1}$ là đúng.
:::

::: exercise exr:sunf-infinite {level=3}
Một hoa hướng dương vô hạn là một họ vô hạn các tập trong đó mọi giao của hai thành viên phân biệt đều là cùng một tập.

1. Cho $w \ge 1$. Chứng minh rằng mọi họ vô hạn gồm các tập $w$ phần tử đều chứa một hoa hướng dương vô hạn.
2. Tìm một họ vô hạn gồm các tập hữu hạn không chứa hoa hướng dương có ba cánh hoa.
:::

::: exercise exr:sunf-nearly-closed {level=4 source=chaselovett2022}
Bài tập này cho thấy hằng số $\psi$ là tốt nhất có thể với các họ gần như đóng với phép hợp [@chaselovett2022]. Với $n$ lớn, đặt $m = \lceil \psi n + n^{2/3} \rceil$. Cho $\mathcal{F}_1$ là họ gồm tất cả các tập $m$ phần tử trong $[n]$, cho $\mathcal{F}_2$ là họ gồm tất cả các tập con của $[n]$ có ít nhất $(1 - \psi) n$ điểm, và đặt $\mathcal{F} = \mathcal{F}_1 \cup \mathcal{F}_2$.

1. Chứng minh rằng $\binom nm \ge \frac{1}{n+1} 2^{h(m/n) n}$. (Giá trị nào của một biến ngẫu nhiên nhị thức với các tham số $n$ và $\frac mn$ có xác suất lớn nhất?)
2. Chứng minh rằng $\lvert \mathcal{F}_2 \rvert / \lvert \mathcal{F}_1 \rvert \to 0$ khi $n \to \infty$.
3. Cho $A$ và $B$ là các thành viên ngẫu nhiên độc lập, có phân phối đều, của $\mathcal{F}$. Chứng minh rằng $\mathbb{P}(A \cup B \in \mathcal{F}) \to 1$. (Trước hết lấy $A$ và $B$ trong $\mathcal{F}_1$. Tìm giá trị trung bình của $\lvert A \cup B \rvert$, và dùng bất đẳng thức Chebyshev.)
4. Chứng minh rằng mọi điểm có cùng một tần số trong $\mathcal{F}$, và tần số này tiến đến $\psi$.
:::

::: exercise exr:sunf-six-points {level=2 compute=true}
Cho $\mathcal{F}$ là một họ các bộ ba trong $[6]$ không chứa hoa hướng dương có ba cánh hoa.

1. Chứng minh bằng tay rằng $\lvert \mathcal{F} \rvert \le 10$. (Một cặp điểm có thể nằm trong bao nhiêu thành viên?)
2. Dùng một chương trình, tìm một họ có 10 thành viên. Có bao nhiêu họ như vậy? Hãy kiểm tra rằng trong họ của bạn, hai thành viên bất kỳ có giao khác rỗng.
3. Dùng @prop:sunf-copies để chứng minh $f_3(3) \ge 20$.
:::

::: exercise exr:sunf-lean {level=2 lean=true}
Cho `X : Finset α`. Phát biểu và chứng minh trong Lean với Mathlib:

1. Họ `X.powerset` đóng với phép hợp.
2. Nếu `a ∈ X` thì đúng một nửa số thành viên của `X.powerset` chứa `a`. (Tránh phép chia: hãy nói rằng hai lần một số bằng một số khác.)
:::

## Cùng trao đổi

- Vì sao lập luận entropy cho các hợp dừng lại ở 0.38196, trong khi mọi ví dụ đều chỉ về một nửa? Một chứng minh cho một nửa phải nhìn thấy điều gì mà chứng minh này không thấy?
- *Dạy lại.* Phát cho mỗi học sinh một tấm thẻ có một cặp hoặc một bộ ba số. Cho cả lớp tìm ba tấm thẻ tạo thành một hoa hướng dương, và đếm xem các bạn cần bao nhiêu tấm thẻ để luôn luôn tìm được.
- Dự án: Tìm các họ đóng với phép hợp có tần số lớn nhất gần $\frac 12$, nhưng không phải là tập lũy thừa. Bắt đầu với các tập sinh ngẫu nhiên, và mỗi lần thay đổi một tập sinh. Trong các họ của bạn, những họ nào là tích của các họ nhỏ hơn?
