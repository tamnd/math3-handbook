---
title: "Lời giải"
source: content/D7-extremal-combinatorics/02-erdos-stone-simonovits/solutions.md
source_hash: "0377e8cb"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:esst-opening
1. Nó có $3t$ đỉnh, $3t^2$ cạnh và $t^3$ tam giác.
2. Không. Một khối bát diện dùng 6 trong 7 đỉnh. Bỏ một đỉnh bất kỳ. Ít nhất hai cạnh của chu trình 4 đỉnh vẫn còn thiếu, và chúng có một đỉnh chung. Vậy 6 đỉnh còn lại không chứa khối bát diện theo @ex:esst-six.
3. Bước 1. Khi có thêm một cạnh so với $\lfloor n^2/4 \rfloor$, số tam giác có thể chỉ là $\lfloor n/2 \rfloor$, chẳng hạn nếu ta thêm một cạnh vào $T_2(n)$. Đây không phải là một tỉ lệ dương trong $\binom{n}{3}$ bộ ba.
:::

::: answer chk:esst-density
1. Theo @eq:esst-average, $\operatorname{ex}(8, \mathcal{H}) \le 8 \cdot 20/5 = 32$. Theo @prop:esst-density-exists, $\pi(\mathcal{H}) \le 20/35 = 4/7$.
2. Một tập $m$ đỉnh với $m < v$ không chứa bản sao nào của $\mathcal{H}$. Khi đó $\operatorname{ex}(m, \mathcal{H}) = \binom{m}{k}$, và không có tập giàu nào cho một bản sao.
3. Một bản sao được xác định bởi ảnh của $v(H)$ đỉnh, nên có nhiều nhất $n^{v(H)}$ bản sao. Điều này đúng với mọi đồ thị trên $n$ đỉnh, với $c = 1$. Vậy siêu bão hòa cho cấp lớn nhất có thể có.
:::

::: answer chk:esst-partite
1. Nó có $4^3 = 64$ cạnh. Mật độ là $64/\binom{12}{3} = 64/220 = 16/55 \approx 0.291$.
2. Nếu $S$ nằm trong một cặp với $T$, thì $S \cup \{x\}$ là một cạnh có $k$ đỉnh với mỗi $x \in T$. Vậy $x \notin S$.
3. Siêu đồ thị $K^{(k)}(1)$ là một cạnh, với $k$ lớp, mỗi lớp một đỉnh.
:::

::: answer chk:esst-blowup
1. Nó có $4 \cdot 3 = 12$ đỉnh và $2 \cdot 3^3 = 54$ cạnh.
2. Ở bước cuối. Lớp $W_i$ đóng vai trò của đỉnh $i$ của $\mathcal{H}$, nên mỗi màu phải thuộc về đúng một lớp. Nếu không có điều này, một đỉnh của $\mathcal{H}$ có thể không ứng với lớp nào cả.
3. Đường chéo và hai cạnh của mặt đó tạo thành một tam giác, nên $\chi(H) \ge 3$. Khối lập phương là đồ thị hai phía. Tô một đầu mút của đường chéo bằng màu thứ ba. Vậy $\chi(H) = 3$ và $\pi(H) = \frac{1}{2}$.
:::

::: answer chk:esst-logarithm
1. Ở bước về lớp mới. Đỉnh $u_i$ kề với mỗi đỉnh của mỗi $R_j$ với $j \in I$. Vậy nó kề với mọi đỉnh của bản sao của $K_{s-1}(a)$, và ta không cần các clique có các đỉnh lấy từ những $R_j$ khác nhau.
2. Số tập chỉ số có thể vào khoảng $2^{2 \log n} = n^{2 \log 2} > n$. Khi đó có nhiều tập hơn số đỉnh trong $L$, và có thể không tập $I$ nào xuất hiện nhiều hơn một lần.
3. Với $\varepsilon \ge \frac{1}{r}$, điều kiện đòi hỏi ít nhất $\frac{n^2}{2}$ cạnh, nhiều hơn $\binom{n}{2}$. Không đồ thị nào có nhiều cạnh như vậy.
:::

::: answer chk:esst-second-term
1. Cạnh nối hai đỉnh giữa. Khi đó hai đầu mút của đường đi thứ nhất, hai đầu mút của đường đi thứ hai và hai đỉnh giữa là ba cặp không kề nhau.
2. Nó cho $36 + 7 + 3 = 46$.
3. Định lý đó nói rằng $\frac{n^2}{4} + \varepsilon n^2$ cạnh là đủ với $n$ lớn. Vì $n^{3/2} = n^{-1/2} \cdot n^2$, số hạng thêm vào nhỏ hơn $\varepsilon n^2$ với $n$ lớn.
:::

::: answer chk:esst-tetrahedron
1. Lớp tiếp theo sau $V_2$ là $V_0$. Vậy các bộ ba có hai đỉnh trong $V_2$ và một đỉnh trong $V_0$ là cạnh, tức là $xyz$ và $xyw$. Các bộ ba $xzw$ và $yzw$ không phải là cạnh.
2. Khi mỗi tập $A \cup \{v\}$, với một cạnh $A$ và một đỉnh $v \notin A$, chứa đúng một bộ ba không phải là cạnh. Như vậy mỗi tập 4 đỉnh có chứa cạnh thì có đúng 3 cạnh.
3. Với $(3, 3, 1)$, số cạnh là $9 + 3 \cdot 3 + 3 \cdot 1 + 0 = 21$. Với $(3, 2, 2)$, số cạnh là $12 + 3 \cdot 2 + 1 \cdot 2 + 1 \cdot 3 = 23$.
:::

::: answer chk:esst-jumps
1. Đó là khoảng mở từ 0 đến $\frac{5!}{5^5} = \frac{120}{3125} = 0.0384$.
2. Với $0.09$ thì không: theo @prop:esst-jump-zero, số 0 là một điểm nhảy cho $k = 4$ với $c = \frac{3}{32} = 0.09375$, và @prop:esst-jump-gap loại trừ mọi mật độ Turán nằm giữa 0 và $c$. Số $0.1$ lớn hơn $\frac{3}{32}$, và các kết quả của mục này không quyết định câu hỏi đó.
3. Khi đó định nghĩa được thỏa mãn với mọi $\alpha$. Theo @eq:esst-mean, một tập $m$ đỉnh nào đó có mật độ ít nhất $\alpha + \varepsilon > \alpha$. Số cạnh là số nguyên, nên mật độ là một trong hữu hạn số lớn hơn $\alpha$. Số nhỏ nhất trong các số đó cho một $c$ với $m$ này.
:::

::: answer chk:esst-computing
1. Dãy cận là $2$, $\lfloor \frac{4 \cdot 2}{2} \rfloor = 4$, $\lfloor \frac{5 \cdot 4}{3} \rfloor = 6$, $\lfloor \frac{6 \cdot 6}{4} \rfloor = 9$, $\lfloor \frac{7 \cdot 9}{5} \rfloor = 12$. Đây là các số $\lfloor n^2/4 \rfloor$, nên dãy cận chứng minh định lý Mantel với các $n$ này.
2. Một bản sao của $\mathcal{H}$ trong siêu đồ thị đó sẽ là một bản sao trong siêu đồ thị đầy đủ mà không thiếu cạnh nào.
3. Một bản sao được xác định bởi ba cặp đối diện của nó, nên có $5 \cdot 3 \cdot 1 = 15$ bản sao. Theo @ex:esst-six, tập cạnh còn thiếu nhỏ nhất có $\tau = 15 - 13 = 2$ cạnh.
:::

## Bài tập

::: solution exr:esst-three-densities
Đồ thị Petersen có sắc số 3. Nó chứa một chu trình 5 đỉnh, và chu trình 5 đỉnh ngoài cùng chu trình 5 đỉnh trong có chung một cách tô màu đúng bằng 3 màu. Chẳng hạn, tô các đỉnh ngoài lần lượt bằng $1, 2, 1, 2, 3$, và các đỉnh trong ở cùng các vị trí bằng $2, 1, 3, 3, 2$. Đỉnh trong ở vị trí $i$ kề với các vị trí $i + 2$ và $i - 2$, và năm cạnh trong nối các màu $2,3$ và $1,3$ và $3,2$ và $3,2$ và $2,1$. Vậy mật độ Turán của nó là $\frac{1}{2}$. Khối lập phương là đồ thị hai phía, nên mật độ Turán của nó là 0. Đồ thị $K_7$ có mật độ Turán $1 - \frac{1}{6} = \frac{5}{6}$.

Với mỗi $\varepsilon > 0$ và mọi $n$ đủ lớn, xét một đồ thị có $n$ đỉnh. Nếu mật độ của nó ít nhất là $\frac{1}{2} + \varepsilon$, $\varepsilon$ hoặc $\frac{5}{6} + \varepsilon$, thì nó lần lượt chứa đồ thị Petersen, khối lập phương hoặc $K_7$.
:::

::: solution exr:esst-five
1. Một bộ ba nằm trong đúng 2 trong năm tập 4 đỉnh. Mỗi tập trong năm tập đó cần một bộ ba còn thiếu. Với nhiều nhất 2 bộ ba còn thiếu, ta chỉ đạt tới nhiều nhất 4 tập, nên có ít nhất 3 bộ ba còn thiếu.
2. Thay mỗi bộ ba bằng cặp hai đỉnh còn lại, và thay mỗi tập 4 đỉnh bằng đỉnh duy nhất nằm ngoài nó. Bộ ba nằm trong tập 4 đỉnh khi và chỉ khi đỉnh nằm ngoài tập 4 đỉnh đó thuộc cặp. Vậy ta tìm 3 cặp phủ cả 5 đỉnh. Ba cạnh trên 5 đỉnh mà không có đỉnh cô lập tạo thành một đường đi 3 đỉnh và một cạnh riêng. Thật vậy, một đồ thị có 5 đỉnh và 3 cạnh có ít nhất 2 thành phần, và các kích thước 2 và 3 là khả năng duy nhất khi không có đỉnh cô lập. Có đúng một tập như vậy nếu không phân biệt các cách đặt lại tên đỉnh, và có tất cả $\binom{5}{2} \cdot 3 = 30$ tập.
:::

::: solution exr:esst-turan-ten
Số cạnh là $4 \cdot 3 \cdot 3 + \binom{4}{2} \cdot 3 + \binom{3}{2} \cdot 3 + \binom{3}{2} \cdot 4 = 36 + 18 + 9 + 12 = 75$. Mật độ là $75/120 = 0.625$. Thương $\operatorname{ex}(n, K_4^{(3)})/\binom{n}{3}$ giảm dần từ phía trên về giới hạn của nó (@pit:esst-below-limit). Vậy các giá trị với $n$ hữu hạn ít nhất là $\pi(K_4^{(3)}) \ge \frac{5}{9}$, còn giả thuyết nói về giới hạn.
:::

::: solution exr:esst-partite-density
Mật độ là $a^3/\binom{3a}{3}$. Nó bằng $1$, $\frac{8}{20} = 0.4$, $\frac{27}{84} \approx 0.321$ và $\frac{1000}{4060} \approx 0.246$. Vì $\binom{3a}{3} = \frac{27}{6} a^3 + O(a^2)$, giới hạn là $\frac{6}{27} = \frac{2}{9}$.

Mật độ Turán của $K^{(3)}(a)$ là 0 theo @cor:esst-partite-zero. Hai con số trả lời hai câu hỏi khác nhau. Số thứ nhất là mật độ của chính siêu đồ thị đó. Số thứ hai là mật độ mà một siêu đồ thị chủ lớn cần có để buộc phải chứa một bản sao của siêu đồ thị cố định này.
:::

::: solution exr:esst-c4-quotient
1. Các thương là $\frac{4}{6} \approx 0.667$, $\frac{6}{10} = 0.6$, $\frac{7}{15} \approx 0.467$, $\frac{9}{21} \approx 0.429$ và $\frac{11}{28} \approx 0.393$. Chúng giảm dần.
2. Cận là $\lfloor \frac{(n+1) \operatorname{ex}(n, C_4)}{n - 1} \rfloor$. Từ $n = 4$: $\lfloor 20/3 \rfloor = 6$, cận đạt được. Từ $n = 5$: $\lfloor 36/4 \rfloor = 9$, còn giá trị đúng là 7. Từ $n = 6$: $\lfloor 49/5 \rfloor = 9$, cận đạt được. Từ $n = 7$: $\lfloor 72/6 \rfloor = 12$, còn giá trị đúng là 11.
3. Ta được $\operatorname{ex}(9, C_4) \le \lfloor 99/7 \rfloor = 14$, và $\pi(C_4) \le \frac{11}{28}$. Mật độ Turán đúng là 0, vì $C_4$ là đồ thị hai phía. Phép lấy trung bình từ một trường hợp nhỏ không cho thấy điều này.
:::

::: solution exr:esst-bipartite
1. Cho $H$ có hai phía $X$ và $Y$, và đặt $t = \max(\lvert X \rvert, \lvert Y \rvert, 1)$. Khi đó $H$ nằm trong $K_{t,t}$. Theo @thm:tur-kst, một đồ thị không chứa $K_{t,t}$ có không quá $\frac{1}{2} (t-1)^{1/t} n^{2 - 1/t} + \frac{1}{2}(t-1) n$ cạnh. Chia cho $n^2$, biểu thức này tiến tới 0. Vậy nó nhỏ hơn $\delta$ với mọi $n \ge n_0$, và một đồ thị có $\delta n^2$ cạnh chứa $K_{t,t}$ và chứa $H$.
2. Chu trình 6 đỉnh nằm trong $K_{3,3}$. Với $t = 3$, cận chia cho $n^2$ là $\frac{1}{2} \cdot 2^{1/3} n^{-1/3} + \frac{1}{n}$. Số này giảm theo $n$. Với $n = 300$ ta có $n^{1/3} > 6.69$, vì $6.69^3 < 299.5$, nên nó nhỏ hơn $0.63/6.69 + 0.0034 < 0.0976 < \frac{1}{10}$.
:::

::: solution exr:esst-delta-triangle
1. Ta cần $\lfloor m^2/4 \rfloor \le 0.55 \binom{m}{2}$. Với $m = 3, \dots, 10$, các vế trái là $2, 4, 6, 9, 12, 16, 20, 25$ và các vế phải là $1.65, 3.3, 5.5, 8.25, 11.55, 15.4, 19.8, 24.75$. Vậy điều kiện không đúng. Với $m = 11$, điều kiện là $30 \le 30.25$. Vậy $m = 11$.
2. Trong các tập 11 đỉnh, ít nhất một tỉ lệ $\frac{\varepsilon}{2} = \frac{1}{20}$ là tập giàu, và mỗi tập giàu có một tam giác. Một tam giác nằm trong $\binom{n-3}{8}$ tập 11 đỉnh. Vậy số tam giác ít nhất là $\frac{1}{20} \binom{n}{11}/\binom{n-3}{8} = \frac{1}{20} \binom{n}{3}/\binom{11}{3} = \binom{n}{3}/3300$.
3. Số cạnh là $e \ge \frac{3}{10} n(n-1)$. Cận $\frac{e(4e - n^2)}{3n}$ tăng theo $e$ khi $e \ge n^2/4$, và ở đây điều này đúng với $n \ge 6$. Vậy có ít nhất
$$ \frac{\frac{3}{10} n (n-1) \cdot \left( \frac{6}{5} n(n-1) - n^2 \right)}{3n} = \frac{n(n-1)(n-6)}{50} = \frac{3}{25} \cdot \frac{n-6}{n-2} \binom{n}{3} $$
tam giác. Với $n$ lớn, số này gấp khoảng 396 lần cận của phần 2.
:::

::: solution exr:esst-finite-family
1. Một đồ thị không chứa thành viên nào của $\mathcal{F}$ thì không chứa $H$ với mỗi $H \in \mathcal{F}$. Vậy $\pi(\mathcal{F}) \le \pi(H)$ với mỗi $H$. Với bất đẳng thức còn lại, gọi $r + 1 \ge 2$ là sắc số nhỏ nhất trong $\mathcal{F}$. Đồ thị Turán $T_r(n)$ không chứa thành viên nào của $\mathcal{F}$. Vậy $\pi(\mathcal{F}) \ge 1 - \frac{1}{r}$, và đây là giá trị $\pi(H)$ nhỏ nhất theo @eq:esst-chromatic.
2. Có. Các sắc số là số nguyên dương, nên trong một họ vô hạn cũng có một sắc số nhỏ nhất, và chứng minh vẫn như cũ.
3. Bất đẳng thức $\pi(\mathcal{F}) \le \min \pi(H)$ đúng với mọi $k$. Phần thứ hai dùng điều sau: một dãy đồ thị duy nhất, là các $T_r(n)$, vừa không chứa thành viên nào vừa có mật độ lớn nhất. Với $k \ge 3$, các siêu đồ thị chủ tốt cho từng thành viên có thể là những siêu đồ thị khác nhau.
:::

::: solution exr:esst-unequal-parts
Cho $\beta < 1$, và chọn $\eta$ với $0 < \eta < 1 - \beta$ và $\eta \le \frac{1}{3}$. Theo @thm:esst-supersaturation, đồ thị có ít nhất $\alpha n^{r+1}$ clique gồm $r + 1$ đỉnh, trong đó $0 < \alpha \le 1$ phụ thuộc vào $r$ và $\varepsilon$. Gọi $\mathcal{M}$ là tập các clique này, và làm theo bước quy nạp trong chứng minh của @lem:esst-covered với $s = r + 1$ và với $c' \le \eta$.

Chứng minh đó cho các clique rời nhau $R_j$ gồm $r$ đỉnh với $j \in I$, trong đó $\lvert I \rvert = a \ge \frac{\alpha}{4} c' \log n$, và chúng tạo thành một bản sao của $K_r(a)$. Nó cũng cho một tập đỉnh $W$ sao cho $R_j \cup \{v\}$ là một clique với mỗi $v \in W$ và $j \in I$. Vậy mỗi $v \in W$ nằm ngoài các $R_j$ và kề với mọi đỉnh của chúng. Có không quá $2^m \le 2 n^{c' \log 2} \le 2 n^{\eta}$ tập chỉ số, nên
$$ \lvert W \rvert \ge \frac{\alpha n/4}{2 n^{\eta}} = \frac{\alpha}{8} n^{1 - \eta} \ge n^{\beta} $$
với $n$ lớn. Các phần cần tìm là $r$ lớp của $K_r(a)$ và tập $W$. Với $\beta = \frac{1}{2}$, ta có thể lấy $\eta = \frac{1}{3}$, như trong @eq:esst-last-part. Ta không nói rằng $W$ không có cạnh bên trong, và ta không cần điều đó.
:::

::: solution exr:esst-inside-edges
1. Cho $G$ chứa một khối bát diện với tập đỉnh $X$. Nếu $\lvert X \cap A \rvert \ge 4$, thì $G_A$ chứa $C_4$, như trong chứng minh của @thm:esst-octahedron. Điều tương tự đúng với $B$. Trong trường hợp cuối, $\lvert X \cap A \rvert = \lvert X \cap B \rvert = 3$. Trong ba đỉnh của khối bát diện có nhiều nhất một cặp không kề nhau. Vậy mỗi tập trong hai tập đó chứa một đường đi 3 đỉnh. Bây giờ cho $G_A$ chứa một chu trình 4 đỉnh $x y x' z$, và cho $b, b' \in B$. Các cặp $\{x, x'\}$, $\{y, z\}$ và $\{b, b'\}$ là các cặp đối diện của một khối bát diện. Nếu cả hai đồ thị đều chứa một đường đi 3 đỉnh, ta dùng @pit:esst-both-parts.
2. Mỗi phần có ít nhất 4 đỉnh. Theo phần 1 của lời giải, 4 cạnh đó là một chu trình 4 đỉnh bên trong một phần, hoặc là một đường đi 3 đỉnh trong mỗi phần.
:::

::: solution exr:esst-decaen-five
1. Cho $Q$ là một bản sao và $v \notin Q$. Năm đỉnh $Q \cup \{v\}$ không tạo thành một $K_5^{(3)}$, nên một bộ ba $\{v, x, y\}$ nào đó với $x, y \in Q$ không phải là cạnh. Hai trong số các tập 4 đỉnh nằm trong $Q \cup \{v\}$ chứa bộ ba này. Chúng không phải là bản sao, và mỗi tập có 3 đỉnh chung với $Q$. Các $v$ khác nhau cho các tập $Q'$ khác nhau. Vậy có ít nhất $2 (n - 4) q$ cặp. Với một cạnh $T$, gọi $c(T)$ là số bản sao của $K_4^{(3)}$ chứa $T$. Khi đó $\sum_T c(T) = 4q$. Bộ ba chung $T = Q \cap Q'$ của một cặp là một cạnh, và có $n - 3$ tập 4 đỉnh chứa nó. Vậy số cặp là
$$ \sum_T c(T) (n - 3 - c(T)) \le 4 (n - 3) q - \frac{16 q^2}{e} . $$
Nếu $q > 0$, ta chia cho $q$ và được $\frac{16 q}{e} \le 4(n - 3) - 2(n - 4) = 2(n - 2)$.
2. Xét các cặp gồm một cạnh $A$ và một đỉnh $v \notin A$. Có $(n - 3) e$ cặp như vậy. Trong $4q$ cặp trong số đó, $A \cup \{v\}$ là một bản sao của $K_4^{(3)}$. Mỗi cặp còn lại cho một bộ ba $B$ không phải là cạnh, như trong chứng minh của @thm:esst-decaen.
3. Cùng với cận trên của $\lvert P \rvert$ trong chứng minh đó, ta có
$$ (n - 3) e - \frac{n - 2}{2} e \le (n - 3) e - 4q \le 3(n-2) e - \frac{9 e^2}{\binom{n}{2}} . $$
Vậy $9e \le \left( 3(n - 2) - (n - 3) + \frac{n-2}{2} \right) \binom{n}{2} = \frac{5n - 8}{2} \binom{n}{2}$. Vì $\binom{n}{2} = \frac{3}{n-2} \binom{n}{3}$, ta được $e \le \frac{5n - 8}{6(n - 2)} \binom{n}{3}$, và $1 - \frac{n-4}{6(n-2)} = \frac{5n - 8}{6(n-2)}$. Thừa số này tiến tới $\frac{5}{6}$.
:::

::: solution exr:esst-linear
1. Mỗi cạnh chứa 3 cặp, và không cặp nào được đếm hai lần. Vậy $3 e(\mathcal{G}) \le \binom{n}{2}$. Trong mặt phẳng Fano, hai điểm bất kỳ nằm trên đúng một đường thẳng, nên đẳng thức xảy ra: $7 = \frac{7 \cdot 6}{6}$.
2. Theo @cor:esst-jump, chỉ cần chỉ ra rằng mặt phẳng Fano không phải là 3-phần. Giả sử có ba lớp sao cho mỗi đường thẳng có một điểm trong mỗi lớp, và gọi $V_1$ là một trong ba lớp đó. Mỗi điểm nằm trên 3 đường thẳng, và mỗi đường thẳng có đúng một điểm trong $V_1$. Vậy số đường thẳng là $3 \lvert V_1 \rvert$. Nhưng 7 không phải là bội của 3. Vậy mật độ Turán ít nhất là $\frac{2}{9}$. Việc $\mathcal{H}$ có ít cạnh không làm cho $\pi(\mathcal{H})$ nhỏ. Điều quyết định là $\mathcal{H}$ có thể được chia thành các lớp như thế nào.
:::

::: solution exr:esst-search-six
Chương trình tìm tập nhỏ nhất gồm các bộ ba giao với cả 15 tập 4 đỉnh, theo nghĩa mỗi tập 4 đỉnh chứa ít nhất một bộ ba của nó. Các tập gồm 4 hoặc 5 bộ ba không bao giờ đủ, còn 6 bộ ba thì có thể đủ, nên $\operatorname{ex}(6, K_4^{(3)}) = 20 - 6 = 14$. Trong $\binom{20}{6} = 38\,760$ tập gồm 6 bộ ba, có đúng 30 tập thỏa mãn. Một trong số đó là
$$ 012, \; 123, \; 034, \; 035, \; 145, \; 245 . $$
Ta áp dụng cả 720 hoán vị của các đỉnh cho tập này và tìm được cả 30 tập, nên chỉ có một lời giải nếu không phân biệt các cách đặt lại tên đỉnh. Đó là tập các bộ ba còn thiếu của cách dựng Turán với các lớp $\{0, 3\}$, $\{1, 2\}$, $\{4, 5\}$. Con số này khớp: cách dựng với ba lớp kích thước 2 có $3 \cdot 2^3 = 24$ phép đối xứng, và $720/24 = 30$.
:::

::: solution exr:esst-lean-density
Với phần 1, một cách tô màu đúng bằng 3 màu đặt $H$ vào đồ thị 3-phần đầy đủ có $\lvert V(H) \rvert$ đỉnh trong mỗi phần. Định lý trong Mathlib với $r = 2$ cho đồ thị này. Với phần 2, đồ thị Turán `turanGraph n 2` có một cách tô màu đúng bằng 2 màu, nên nó không chứa $H$. Vậy $\operatorname{ex}(n, H) \ge \lfloor n^2/4 \rfloor$, số này ít nhất là $\frac{1}{2} \binom{n}{2}$ với $n \ge 3$, và giới hạn ít nhất là $\frac{1}{2}$.

```lean
import Mathlib.Combinatorics.SimpleGraph.Coloring.Constructions
import Mathlib.Combinatorics.SimpleGraph.Extremal.ErdosStoneSimonovits
import Mathlib.Combinatorics.SimpleGraph.Extremal.Turan
import Mathlib.Combinatorics.SimpleGraph.Extremal.TuranDensity

open Filter Finset SimpleGraph

variable {W : Type*} [Fintype W] {H : SimpleGraph W}

/-- A large smallest degree gives a copy of a graph with a proper 3-coloring. -/
example (hH : H.Colorable 3) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ n in atTop, ∀ {G : SimpleGraph (Fin n)} [DecidableRel G.Adj],
      G.minDegree ≥ (1 / 2 + ε) * n → H ⊑ G := by
  obtain ⟨C⟩ := hH
  have hC : H ⊑ completeEquipartiteGraph 3 (Fintype.card W) :=
    isContained_completeEquipartiteGraph_of_colorable C _ fun _ ↦ Fintype.card_subtype_le _
  filter_upwards [eventually_completeEquipartiteGraph_isContained_of_minDegree hε 2
    (Fintype.card W)] with n hn G _ hG
  refine hC.trans (hn ?_)
  norm_num at hG ⊢
  linarith

/-- Without a proper 2-coloring the density is at least 1/2. -/
example (hH : ¬ H.Colorable 2) : 1 / 2 ≤ turanDensity H := by
  refine ge_of_tendsto (tendsto_turanDensity H) ?_
  filter_upwards [eventually_ge_atTop 3] with n hn
  have hfree : H.Free (turanGraph n 2) := fun h ↦
    hH ((Colorable.turanGraph n 2).of_hom h.some.toHom)
  have hle : turanNumber n 2 ≤ extremalNumber n H := by
    simpa using card_edgeFinset_le_extremalNumber hfree
  rw [turanNumber_two] at hle
  have h4 : n ^ 2 ≤ 4 * extremalNumber n H + 3 := by lia
  have h4' : (n : ℝ) ^ 2 ≤ 4 * extremalNumber n H + 3 := by exact_mod_cast h4
  have hn' : (3 : ℝ) ≤ n := by exact_mod_cast hn
  rw [Nat.cast_choose_two, le_div_iff₀ (by nlinarith)]
  linarith
```

Mã này đã được kiểm tra với Lean 4.36.0 và Mathlib.

Với phần 3, cho $0 < \varepsilon \le \frac{1}{2}$ và đặt $\gamma = \frac{1}{2} + \frac{\varepsilon}{4}$. Chừng nào đồ thị còn lại, có $j$ đỉnh, vẫn có một đỉnh với bậc nhỏ hơn $\gamma j$, ta bỏ đỉnh đó đi. Gọi $n'$ là số đỉnh khi quá trình này dừng, với $n' = 0$ nếu mọi đỉnh đều bị bỏ. Ta đã bỏ đi không quá $\gamma \sum_{j \le n} j = \gamma \binom{n+1}{2} = \gamma \binom{n}{2} + \gamma n$ cạnh, và còn lại không quá $\frac{n'^2}{2}$ cạnh. Vậy
$$ \frac{n'^2}{2} \ge \left( \frac{1}{2} + \varepsilon - \gamma \right) \binom{n}{2} - \gamma n = \frac{3 \varepsilon}{4} \binom{n}{2} - \gamma n \ge \frac{\varepsilon}{8} n^2 $$
với $n$ lớn, vì $\frac{3\varepsilon}{8} > \frac{\varepsilon}{8}$. Vậy $n' \ge \frac{\sqrt{\varepsilon}}{2} n$. Đồ thị còn lại có bậc nhỏ nhất ít nhất $\gamma n'$, và $n'$ tiến tới vô cùng cùng với $n$. Theo phần 1 với $\frac{\varepsilon}{4}$, nó chứa $H$ với $n$ lớn. Vậy $\pi(H) \le \frac{1}{2} + \varepsilon$ với mỗi $\varepsilon$ như vậy, và cùng với phần 2 ta được $\pi(H) = \frac{1}{2}$.
:::

::: solution exr:esst-random-partite
Đặt $N = \binom{n}{k}$. Lấy mỗi cạnh trong $N$ cạnh có thể có một cách độc lập với xác suất $p = a \, n^{-\beta}$, trong đó $a = (2 k^k)^{-1/(t^k - 1)} < 1$. Gọi $X$ là số cạnh và $Y$ là số bản sao của $K^{(k)}(t)$. Có không quá $n^{kt}$ bản sao có thể có, và mỗi bản sao có $t^k$ cạnh. Vì $\beta (t^k - 1) = k(t-1)$, ta có
$$ \mathbb{E}[Y] \le n^{kt} p^{t^k} = p \cdot n^{kt} a^{t^k - 1} n^{-k(t-1)} = \frac{p \, n^k}{2 k^k} \le \frac{pN}{2} = \frac{\mathbb{E}[X]}{2} , $$
bởi vì $N \ge (n/k)^k$ với $n \ge k$. Vậy một kết cục nào đó có $X - Y \ge \frac{pN}{2}$. Bỏ một cạnh khỏi mỗi bản sao. Siêu đồ thị thu được không chứa $K^{(k)}(t)$, và nó có ít nhất
$$ \frac{pN}{2} \ge \frac{a}{2 k^k} \, n^{k - \beta} $$
cạnh. Vậy $c = \frac{a}{2 k^k}$ thỏa mãn yêu cầu. Với $k = 3$ và $t = 2$ ta có $\beta = \frac{3}{7}$, và số mũ là $\frac{18}{7} \approx 2.571$. Số mũ trong @thm:esst-erdos-partite là $2.75$.
:::

::: solution exr:esst-minus-edge
1. Một tập không chứa $\infty$ là $\{0, \dots, 4\}$ bỏ đi một số $j$. Mỗi số nằm trong 3 trong 5 bộ ba $\{i, i+1, i+3\}$, nên có 2 bộ ba không chứa $j$. Một tập chứa $\infty$ có ba số. Sai khác một phép tịnh tiến modulo 5, chúng là $\{0, 1, 2\}$ hoặc $\{0, 1, 3\}$. Trong trường hợp thứ nhất, có hai cặp số liên tiếp, là $01$ và $12$, còn $012$ không phải là một trong các bộ ba $\{i, i+1, i+3\}$. Trong trường hợp thứ hai, có một cặp số liên tiếp, là $01$, và $013$ là một trong các bộ ba đó. Vậy cả hai loại tập đều chứa đúng 2 bộ ba.
2. Ta quy nạp theo $j$. Với $j = 0$, chỉ có một đỉnh. Cho $j \ge 1$ và lấy 4 đỉnh. Nếu chúng nằm trong 4 lớp, chúng chứa 2 cạnh theo phần 1. Nếu có đúng hai đỉnh nằm trong cùng một lớp và hai đỉnh kia nằm trong hai lớp khác nữa, thì mỗi cạnh phải lấy một trong hai đỉnh cùng lớp. Vậy có nhiều nhất 2 cạnh. Nếu các lớp có $2 + 2$ đỉnh, thì không có cạnh nào. Nếu các lớp có $3 + 1$ đỉnh, chỉ bộ ba nằm trong một lớp mới có thể là cạnh. Nếu cả 4 đỉnh nằm trong một lớp, ta dùng giả thiết quy nạp. Vậy không có 4 đỉnh nào chứa 3 cạnh.
3. Gọi $f_j$ là số cạnh trên $n = 6^j$ đỉnh. Khi đó $f_0 = 0$ và $f_j = 10 \cdot 6^{3(j-1)} + 6 f_{j-1}$. Đặt $g_j = f_j/6^{3j}$. Khi đó $g_j = \frac{10}{216} + \frac{g_{j-1}}{36}$, nên $g_j$ tiến tới nghiệm $g$ của phương trình $g = \frac{10}{216} + \frac{g}{36}$. Nghiệm đó là $g = \frac{10}{216} \cdot \frac{36}{35} = \frac{1}{21}$. Mật độ tiến tới $6g = \frac{2}{7}$. Các giá trị đầu tiên là 10 trong 20 bộ ba với $n = 6$ và 2220 trong 7140 bộ ba với $n = 36$. Cách dựng này là của Frankl và Füredi [@franklfuredi1984].
:::

::: solution exr:esst-graph-jumps
1. Cho $r \ge 1$ là số nguyên với $1 - \frac{1}{r} \le \alpha < 1 - \frac{1}{r+1}$, và đặt $c = 1 - \frac{1}{r+1} - \alpha > 0$. Cho $\varepsilon > 0$ và $m \ge 2$. Một đồ thị trên $n$ đỉnh có mật độ ít nhất $\alpha + \varepsilon$ thì có ít nhất $(1 - \frac{1}{r} + \varepsilon) \binom{n}{2} \ge (1 - \frac{1}{r} + \frac{\varepsilon}{2}) \frac{n^2}{2}$ cạnh với $n$ lớn. Theo @thm:esst-erdos-stone nó chứa $K_{r+1}(m)$, và đồ thị này chứa $T_{r+1}(m)$. Trên $m$ đỉnh của $T_{r+1}(m)$ có ít nhất $t_{r+1}(m) = \operatorname{ex}(m, K_{r+2})$ cạnh. Theo @prop:esst-density-exists, số này ít nhất là $\pi(K_{r+2}) \binom{m}{2} = (1 - \frac{1}{r+1}) \binom{m}{2}$. Vậy mật độ trên các đỉnh này ít nhất là $\alpha + c$.
2. Cho $H \in \mathcal{F}$ có $v$ đỉnh. Khi đó $\pi(\mathcal{F}) \le \pi(H) \le \pi(K_v) = 1 - \frac{1}{v-1} < 1$. Vậy có một $r \ge 1$ với $1 - \frac{1}{r} \le \pi(\mathcal{F}) < 1 - \frac{1}{r+1}$. Theo phần 1, $\alpha = 1 - \frac{1}{r}$ là một điểm nhảy với $c = \frac{1}{r} - \frac{1}{r+1}$. Theo @prop:esst-jump-gap, mật độ này không nằm giữa $\alpha$ và $\alpha + c$. Vậy nó bằng $1 - \frac{1}{r}$.
:::

::: solution exr:esst-larger-tripartite
1. Giả sử $G$ chứa $K_3(t)$ với các lớp $X_1, X_2, X_3$. Mỗi đỉnh của các lớp này nằm trong $B$ có nhiều nhất một láng giềng trong $B$. Nếu cả ba lớp đều có đỉnh nằm trong $B$, thì một trong các đỉnh đó có hai láng giềng trong $B$, và điều này không thể xảy ra. Vậy một lớp, chẳng hạn $X_3$, nằm trong $A$. Nếu chỉ một trong hai lớp $X_1$ và $X_2$ giao với $B$, thì lớp kia nằm trong $A$. Cùng với $X_3$, nó cho một $K_{t,t}$ trong $A$, mâu thuẫn. Nếu cả hai lớp đều giao với $B$, thì mỗi lớp có đúng một đỉnh trong $B$, vì hai đỉnh của $X_1$ trong $B$ sẽ là láng giềng của một đỉnh của $X_2$ trong $B$. Vậy $X_1 \cup X_2$ có $2t - 2 \ge t$ đỉnh trong $A$, và tất cả đều kề với $t$ đỉnh của $X_3$. Một lần nữa $A$ chứa $K_{t,t}$. Trường hợp không lớp nào trong hai lớp giao với $B$ cũng tương tự.
2. Cho $\lvert A \rvert = \lceil n/2 \rceil$ và $\lvert B \rvert = \lfloor n/2 \rfloor$. Trong @exr:esst-random-partite với $k = 2$ ta có $\beta = \frac{2(t-1)}{t^2 - 1} = \frac{2}{t+1}$. Vậy có một đồ thị không chứa $K_{t,t}$ trên $A$ với ít nhất $c' (n/2)^{2 - 2/(t+1)}$ cạnh. Với cặp ghép rỗng, đồ thị nối có ít nhất
$$ \left\lfloor \frac{n^2}{4} \right\rfloor + c' \left( \frac{n}{2} \right)^{2 - 2/(t+1)} \ge \frac{n^2}{4} - \frac{1}{4} + c' \left( \frac{n}{2} \right)^{2 - 2/(t+1)} $$
cạnh. Số mũ dương, nên với $n$ lớn, số này ít nhất là $\frac{n^2}{4} + c \, n^{2 - 2/(t+1)}$ với $c = c'/8$.
:::

::: solution exr:esst-second-construction
1. Mọi tổng $x + y$ đều âm. Vậy mọi mũi tên đi từ $V_i$ đến $V_{i+1}$. Trong một bộ ba có một đỉnh trong mỗi lớp, các mũi tên tạo thành một chu trình có hướng, và mỗi đỉnh có một mũi tên đi ra. Hai đỉnh trong $V_i$ và một đỉnh trong $V_{i+1}$ có hai mũi tên đi ra từ hai đỉnh khác nhau. Hai đỉnh trong $V_i$ và một đỉnh trong $V_{i-1}$ có hai mũi tên đi ra từ cùng một đỉnh, nên chúng không tạo thành cạnh. Ba đỉnh trong cùng một lớp không có mũi tên nào. Đây chính là cách dựng Turán.
2. Cho $Q$ là bốn đỉnh sao cho cả bốn bộ ba đều là cạnh. Không có ba đỉnh nào nằm trong cùng một lớp. Giả sử $u, u'$ nằm trong một lớp và $v$, $w$ nằm trong hai lớp kia. Bộ ba $\{u, v, w\}$ có ba mũi tên, và không đỉnh nào có hai mũi tên đi ra trong đó, nên nó là một chu trình có hướng. Điều tương tự đúng với $\{u', v, w\}$. Do tính đối xứng, ta có thể giả sử $v \to w$. Khi đó $w \to u$ và $w \to u'$, nên $\{u, u', w\}$ không phải là cạnh, mâu thuẫn. Vậy $Q$ có hai đỉnh $u, u' \in V_i$ và hai đỉnh $w, w' \in V_{i+1}$ với một $i$ nào đó. Có bốn mũi tên. Bộ ba $\{u, u', w\}$ là một cạnh, nên $w$ có nhiều nhất một mũi tên đi ra. Điều tương tự đúng với mỗi đỉnh trong bốn đỉnh, nên mỗi đỉnh có đúng một mũi tên đi ra và đúng một mũi tên đi vào. Đặt tên các đỉnh sao cho $u \to w$. Khi đó $w \to u'$, $u' \to w'$ và $w' \to u$. Gọi $x, x'$ là các số của $u, u'$, và $y, y'$ là các số của $w, w'$. Các mũi tên từ $V_i$ đến $V_{i+1}$ cho $x + y < 0$ và $x' + y' < 0$. Hai mũi tên kia cho $x' + y > 0$ và $x + y' > 0$. Vậy $x + x' + y + y'$ vừa âm vừa dương, mâu thuẫn.
3. Cho $u \in V_i$ có số $x$. Có một mũi tên từ $u$ đến mỗi đỉnh của $V_{i+1}$ mà số $y$ của nó thỏa mãn $x + y < 0$, và đến mỗi đỉnh của $V_{i-1}$ mà số $y$ của nó thỏa mãn $x + y > 0$. Cả hai lớp có cùng danh sách $S$, và $x + y \ne 0$. Vậy $u$ có đúng $m$ mũi tên đi ra. Các bộ ba có ít nhất hai cặp mang mũi tên là $m^3$ bộ ba nằm trong ba lớp và $3 \cdot 2 \cdot \binom{m}{2} m$ bộ ba nằm trong hai lớp. Một bộ ba như vậy không phải là cạnh khi và chỉ khi một trong các đỉnh của nó có hai mũi tên đi ra trong bộ ba. Khi đó đỉnh này là duy nhất. Vậy ta trừ đi $\binom{m}{2}$ với mỗi đỉnh trong $3m$ đỉnh:
$$ m^3 + 6m \binom{m}{2} - 3m \binom{m}{2} = m^3 + \frac{3}{2} m^2 (m - 1) = \frac{1}{2} (5m^3 - 3m^2) . $$
4. Trong cách dựng Turán với các lớp kích thước $m$, hai đỉnh cùng lớp nằm chung trong đúng $m$ cạnh. Hai đỉnh $u \in V_i$ và $w \in V_{i+1}$ nằm chung trong $m$ cạnh có đỉnh thứ ba thuộc $V_{i+2}$ và trong $m - 1$ cạnh có đỉnh thứ ba thuộc $V_i$, tức là trong $2m - 1$ cạnh. Bây giờ, trong siêu đồ thị mới, lấy các đỉnh $u$ và $u'$ trong $V_0$ với các số $1$ và $-2$. Từ một đỉnh trong $V_1$ có số $y$, có một mũi tên đến $u$ nếu $1 + y > 0$ và đến $u'$ nếu $-2 + y > 0$. Điều kiện thứ hai không bao giờ đúng, nên cả $m$ đỉnh của $V_1$ đều cho một cạnh. Từ một đỉnh trong $V_2$ có số $y$, có một mũi tên đến $u$ nếu $1 + y < 0$ và đến $u'$ nếu $-2 + y < 0$. Điều kiện thứ hai luôn đúng, và điều kiện thứ nhất đúng với $y = -2$. Vậy chỉ đỉnh có $y = 1$ cho một cạnh. Cặp $u, u'$ nằm trong $m + 1$ cạnh, và $m < m + 1 < 2m - 1$ với $m \ge 3$. Vậy hai siêu đồ thị không đẳng cấu. Với $m = 3$, cả hai đều có 54 cạnh.
:::
