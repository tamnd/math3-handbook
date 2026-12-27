---
title: "Bản đồ các lý thuyết"
source: content/F8-model-theory/12-stability-forking/08-stbl-map.md
source_hash: "f219c340"
translator: agent
reviewed_by: ""
---

Một lý thuyết không ổn định có những bậc thang dài. Có hai lý do khác nhau cho một bậc thang dài. Hoặc một công thức cắt ra mọi tập con của những tập hữu hạn lớn, hoặc một họ các tập định nghĩa được lớn dần từng bước. Hai lý do này cho ta một bản đồ có bốn vùng.

::: definition def:stbl-ip-sop (Tính chất độc lập và tính chất thứ tự chặt)
Cho $\varphi(x, y)$ là một công thức và $T$ là một lý thuyết đầy đủ.

1. Công thức $\varphi$ có **tính chất độc lập** (independence property) trong $T$ nếu điều sau đây đúng với mỗi $n$. Trong một mô hình của $T$ có các bộ $a_1, \dots, a_n$ và một bộ $b_S$ cho mỗi $S \subseteq \{1, \dots, n\}$ sao cho $\models \varphi(a_i, b_S)$ khi và chỉ khi $i \in S$.
2. Công thức $\varphi$ có **tính chất thứ tự chặt** (strict order property) trong $T$ nếu với mỗi $n$, trong một mô hình $\mathfrak{M}$ của $T$ có các bộ $b_1, \dots, b_n$ sao cho $\varphi(\mathfrak{M}, b_1) \subsetneq \varphi(\mathfrak{M}, b_2) \subsetneq \dots \subsetneq \varphi(\mathfrak{M}, b_n)$.

Lý thuyết $T$ có một trong hai tính chất này nếu một công thức nào đó có tính chất ấy trong $T$.
:::

Với mỗi $n$, cả hai điều kiện đều là các câu, nên việc chọn mô hình nào không quan trọng. Tên gọi “tính chất độc lập” không liên quan gì tới tính độc lập của Mục 12.7. Tên gọi ấy nói về $n$ tập gồm các bộ $b$ thỏa mãn $\varphi(a_i, b)$. Như trong một biểu đồ Venn, mọi tổ hợp của bên trong và bên ngoài đều xuất hiện.

::: lemma lem:stbl-two-reasons (Mỗi tính chất cho ta các bậc thang)
Một công thức có tính chất độc lập thì có tính chất thứ tự, và một công thức có tính chất thứ tự chặt cũng vậy.
:::

::: proof
Trong trường hợp thứ nhất, đặt $b_j = b_S$ với $S = \{1, \dots, j - 1\}$. Khi đó $\varphi(a_i, b_j)$ đúng khi và chỉ khi $i < j$. Trong trường hợp thứ hai, cho $n \geq 1$, lấy một xích có độ dài $n + 1$, và với $i \leq n$ cho $a_i$ là một bộ thuộc $\varphi(\mathfrak{M}, b_{i+1})$ nhưng không thuộc $\varphi(\mathfrak{M}, b_i)$. Khi đó $\varphi(a_i, b_j)$ đúng khi và chỉ khi $j \geq i + 1$.
:::

Không có lý do thứ ba.

::: theorem thm:stbl-dividing-line (Hai lý do)
Cho $T$ là một lý thuyết đầy đủ có mô hình vô hạn. Khi đó $T$ không ổn định khi và chỉ khi $T$ có tính chất độc lập hoặc tính chất thứ tự chặt.
:::

Một chiều chính là bổ đề trên. @exr:stbl-dividing-line dẫn bạn qua một chứng minh đầy đủ của chiều kia. Định lý này là của Shelah; có một chứng minh trong [@chernikov2015, Định lý 2.46]. @fig:stbl-map cho thấy bốn vùng.

::: figure fig:stbl-map {fig=f8-stbl-map width=0.95}
Bản đồ với các ví dụ trong mỗi vùng. Các lý thuyết ổn định không có tính chất nào trong hai tính chất này, và các lý thuyết ω-ổn định là một phần của chúng. Các không gian vectơ ở đây là trên một trường đếm được. Hình vẽ bỏ qua nhiều vùng nhỏ hơn, và diện tích các vùng không có ý nghĩa gì.
:::

## Bốn vùng

::: example ex:stbl-map-order (Các thứ tự trù mật)
Trong $(\mathbb{Q}, <)$, các tập $\{x : x < b\}$ tạo thành một xích, nên tính chất thứ tự chặt đúng. Không có công thức $\varphi(x, y)$ nào có tính chất độc lập. Cho $x$ có độ dài $n$ và $y$ có độ dài $m$, và lấy các bộ $a_1, \dots, a_N$ trong $\mathbb{Q}$. Các thành phần của chúng tạo thành một tập $F$ có nhiều nhất $nN$ số. Theo @thm:dfn-dlo-qe, tập $\{i : \mathbb{Q} \models \varphi(a_i, b)\}$ chỉ phụ thuộc vào vị trí của mỗi thành phần của $b$ trong thứ tự của $F$ và vào thứ tự giữa các thành phần của $b$ với nhau. Vậy có nhiều nhất $c_m (2nN + 1)^m$ tập như vậy, trong đó $c_m$ là số cách xếp thứ tự $m$ số, cho phép các số bằng nhau. Với $N$ lớn, số này nhỏ hơn $2^N$.
:::

::: example ex:stbl-map-random (Đồ thị ngẫu nhiên)
Cho $E$ là quan hệ cạnh của đồ thị ngẫu nhiên. Với các đỉnh khác nhau $a_1, \dots, a_n$ và mỗi $S$, tính chất mở rộng cho ta một đỉnh $b_S$ kề với mỗi $a_i$ có $i \in S$ và không kề với các đỉnh $a_i$ còn lại. Vậy $E(x, y)$ có tính chất độc lập.

*Không có công thức nào có tính chất thứ tự chặt.* Giả sử $\varphi(x, y)$ có tính chất ấy, trong đó $x$ có độ dài $n$ và $y$ có độ dài $m$. Đặt $D_i = \varphi(\mathfrak{R}, b_i)$ với $D_0 \subsetneq D_1 \subsetneq \dots \subsetneq D_{2n+1}$. Có hữu hạn kiểu không có lượng từ của $2m$ đỉnh. Vậy theo @cor:cpct-finite-ramsey, ta có thể chọn xích sao cho mọi cặp $(b_i, b_j)$ với $i < j$ có cùng kiểu không có lượng từ. Ta có thể lấy xích có ít nhất bốn số hạng. Khi đó mỗi tọa độ của các $b_i$ hoặc không đổi dọc theo xích, hoặc đỉnh của nó trong $b_i$ khác với mọi thành phần của các $b_j$ khác.

Cho $c \in D_{n+1} \setminus D_n$. Bộ $c$ có $n$ thành phần, và mỗi thành phần là một tọa độ thay đổi của nhiều nhất một $b_i$. Vậy có $i \leq n$ và $j \geq n + 1$ sao cho không có thành phần nào của $c$ là một tọa độ thay đổi của $b_i$ hoặc của $b_j$. Khi đó $c \in D_j$ và $c \notin D_i$. Tính chất mở rộng cho ta một bộ $c'$ có quan hệ với $b_i$ như $c$ với $b_j$, và có quan hệ với $b_j$ như $c$ với $b_i$. Ta giữ các thành phần của $c$ là các tọa độ không đổi, và lần lượt chọn các đỉnh mới cho các thành phần khác. Đồ thị ngẫu nhiên khử được lượng từ (@thm:frai-random-graph), nên $c' \in D_i$ và $c' \notin D_j$. Điều này mâu thuẫn với $D_i \subseteq D_j$.
:::

Trong @ex:stbl-random-graph-order còn có một lời hứa: không có công thức $\rho(x, x')$ nào định nghĩa một thứ tự tuyến tính trên một tập vô hạn $X$ các đỉnh. Sai khác một phép tương đương, $\rho$ là một tổ hợp Boole của $x = x'$, $E(x, x')$ và hữu hạn công thức chỉ theo $x$ hoặc chỉ theo $x'$. Có vô hạn đỉnh của $X$ cho cùng kết quả ở tất cả các công thức loại cuối này. Với hai đỉnh $u$ và $v$ trong số đó, các công thức $\rho(u, v)$ và $\rho(v, u)$ tương đương, vì $E$ đối xứng.

::: example ex:stbl-map-arithmetic (Số học)
Cấu trúc $(\mathbb{N}, +, \cdot)$ có cả hai tính chất. Công thức $\exists z \, (x + z = y)$ định nghĩa thứ tự. Công thức $\exists z \, (x \cdot z = y)$ nói rằng $x$ là ước của $y$. Với các số nguyên tố khác nhau $a_1, \dots, a_n$, cho $b_S$ là tích của các $a_i$ với $i \in S$. Khi đó $a_i$ là ước của $b_S$ khi và chỉ khi $i \in S$.
:::

Các trường xuất hiện trong cả bốn vùng. Các trường đóng đại số là ω-ổn định. Trường sắp thứ tự của các số thực có tính chất thứ tự chặt. Nó không có tính chất độc lập; Mục 13.8 chứng minh điều này cho các tập trên một đường thẳng. Các trường vô hạn thỏa mãn mọi câu đúng trong tất cả các trường hữu hạn được gọi là *giả hữu hạn*. Chúng có tính chất độc lập [@chatzidakis2009, 6.7]. Theo một định lý của Julia Robinson, $\mathbb{N}$ định nghĩa được trong trường $\mathbb{Q}$ [@robinson1949]. Vậy trường này có cả hai tính chất.

## Số chiều Vapnik-Chervonenkis

Tính chất độc lập có một con số đi kèm. Một họ $\mathcal{S}$ các tập con của một tập $X$ *phá vỡ hoàn toàn* một tập hữu hạn $F \subseteq X$ nếu mỗi tập con của $F$ có dạng $F \cap S$ với $S \in \mathcal{S}$. *Số chiều VC* của $\mathcal{S}$ là cỡ lớn nhất của một tập hữu hạn mà $\mathcal{S}$ phá vỡ hoàn toàn, hoặc là $\infty$ nếu không có cỡ lớn nhất.

::: proposition prop:stbl-vc-dimension (Tính chất độc lập và số chiều VC)
Cho $\varphi(x, y)$ là một công thức, $\mathfrak{M} \models T$, và cho $d$ là số chiều VC của họ các tập $\varphi(\mathfrak{M}, b)$ với $b$ trong $M$.

1. Số $d$ như nhau với mọi mô hình của $T$, và $d$ hữu hạn khi và chỉ khi $\varphi$ không có tính chất độc lập.
2. Nếu $\varphi$ có một bậc thang dài nhất, thì $d$ không vượt quá độ dài của nó.
3. Nếu $d$ hữu hạn, thì số chiều VC $d^*$ của công thức đối $\varphi^*$ nhỏ hơn $2^{d + 1}$.
:::

::: proof
1. Các bộ $a_1, \dots, a_n$ và $b_S$ trong @def:stbl-ip-sop nói rằng $\{a_1, \dots, a_n\}$ bị phá vỡ hoàn toàn. Với mỗi $n$, đây là một câu.

2. Theo chứng minh của @lem:stbl-two-reasons, một tập bị phá vỡ hoàn toàn có $n$ phần tử cho ta một bậc thang độ dài $n$.

3. Giả sử $\varphi^*$ phá vỡ hoàn toàn một tập gồm $2^{d+1}$ bộ. Ta đánh số chúng là $b_S$ với $S \subseteq \{0, \dots, d\}$. Với mỗi $i \leq d$, có một bộ $a_i$ sao cho $\varphi(a_i, b_S)$ đúng với những $S$ chứa $i$ và chỉ với những $S$ ấy. Vậy các tập $\varphi(\mathfrak{M}, b_S)$ cắt ra mọi tập con của $\{a_0, \dots, a_d\}$. Các $a_i$ khác nhau, vì $S = \{i\}$ tách $a_i$ khỏi các bộ khác. Vậy có $d + 1$ phần tử bị phá vỡ hoàn toàn, vô lý.
:::

Vậy $\varphi$ có tính chất độc lập khi và chỉ khi $\varphi^*$ có tính chất ấy. Laskowski đã tìm ra mối liên hệ giữa hai khái niệm này [@laskowski1992].

## Tính độc lập khi không có tính ổn định

Đồ thị ngẫu nhiên không ổn định, nhưng nó có một khái niệm về tính độc lập thỏa mãn hầu hết các quy tắc. Một lý thuyết $T$ là *đơn giản* (simple) nếu mỗi kiểu $p \in S_n(A)$ không chia trên một $A_0 \subseteq A$ nào đó với $\lvert A_0 \rvert \leq \lvert \mathcal{L} \rvert$. Các lý thuyết ổn định là đơn giản, theo phần 4 của @thm:stbl-general-base. Đồ thị ngẫu nhiên và các trường giả hữu hạn có lý thuyết đơn giản ([@chernikov2015, Mục 3], [@chatzidakis2009, 6.12]). Các lý thuyết đơn giản không có tính chất thứ tự chặt [@casanovas2007, Mục 2].

Trong một lý thuyết đơn giản, một kiểu trên một mô hình có thể có nhiều mở rộng không rẽ nhánh. Điều vẫn giữ được là một quy tắc để ghép hai mở rộng như vậy với nhau. Xét một quan hệ $a \mathrel{\perp\!\!\!\perp}_C b$ giữa các bộ trên các tập nhỏ $C$. Nó thỏa mãn *định lý độc lập trên các mô hình* nếu điều sau đây đúng. Cho $a$ và $a'$ có cùng kiểu trên một mô hình $\mathfrak{M}$, và cho $a \mathrel{\perp\!\!\!\perp}_M b$, $a' \mathrel{\perp\!\!\!\perp}_M b'$ và $b \mathrel{\perp\!\!\!\perp}_M b'$. Khi đó có một $a''$ thỏa mãn $a'' \mathrel{\perp\!\!\!\perp}_M b b'$, có cùng kiểu với $a$ trên $Mb$ và có cùng kiểu với $a'$ trên $Mb'$.

::: theorem thm:stbl-kim-pillay (Kim và Pillay)
Cho $T$ là một lý thuyết đầy đủ có mô hình vô hạn. Khi đó $T$ đơn giản khi và chỉ khi có một quan hệ $\mathrel{\perp\!\!\!\perp}$ trong $\mathbb{U}$ thỏa mãn các tiên đề của một quan hệ độc lập [@casanovas2007, Định nghĩa 12.2] và định lý độc lập trên các mô hình. Nếu có một quan hệ như vậy, thì đó là quan hệ “không rẽ nhánh”.
:::

Các tiên đề là tính bất biến dưới các tự đẳng cấu, tính đơn điệu (cả đối với tập nền), tính chuẩn tắc, tính bắc cầu, tính mở rộng, tính hữu hạn và tính địa phương. Ta không chứng minh định lý này; xem [@casanovas2007, Định lý 12.21] và bài báo gốc [@kimpillay1997].

::: check chk:stbl-map

1. Lý thuyết của một quan hệ tương đương có vô hạn lớp vô hạn ở trong vùng nào?
2. Chỉ ra rằng $x = y$ trong một tập vô hạn có số chiều VC bằng $1$.
3. Cho $\varphi(x, y)$ có tính chất thứ tự chặt. Chỉ ra rằng công thức $\neg \varphi(x, y)$ cũng có tính chất ấy.
:::
