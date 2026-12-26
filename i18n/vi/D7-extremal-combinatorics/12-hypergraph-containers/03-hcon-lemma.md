---
title: "Bổ đề container"
source: content/D7-extremal-combinatorics/12-hypergraph-containers/03-hcon-lemma.md
source_hash: "b0a9b90a"
translator: agent
reviewed_by: ""
---

## Tập độc lập và bậc

Một tam giác trong $K_n$ là một tập gồm ba cạnh. Vậy các đồ thị không chứa tam giác trên $[n]$ là các tập cặp không chứa tập nào trong một số tập nhất định có ba phần tử. Ta diễn đạt điều này bằng ngôn ngữ của các [[uniform-hypergraph|siêu đồ thị đều]] (@def:fmm-hypergraph). Với $k \ge 1$, một siêu đồ thị $k$-đều $\mathcal{H}$ có một tập hữu hạn $V(\mathcal{H})$ các đỉnh, và mỗi cạnh của nó là một tập gồm $k$ đỉnh. Ta viết $e(\mathcal{H})$ cho số cạnh. Với $k = 2$, đó là một đồ thị.

::: definition def:hcon-independent (Tập độc lập)
Cho $\mathcal{H}$ là một siêu đồ thị. Một **tập độc lập của siêu đồ thị** $\mathcal{H}$ là một tập $I \subseteq V(\mathcal{H})$ sao cho không cạnh nào của $\mathcal{H}$ là tập con của $I$.
:::

Mỗi tập con của một tập độc lập cũng độc lập. Với đồ thị, đây là khái niệm quen thuộc. Với $U \subseteq V(\mathcal{H})$, gọi $\mathcal{H}[U]$ là siêu đồ thị có tập đỉnh $U$ và có mọi cạnh của $\mathcal{H}$ nằm trong $U$. Vậy $U$ độc lập khi và chỉ khi $\mathcal{H}[U]$ không có cạnh nào.

::: definition def:hcon-codegree (Bậc chung lớn nhất)
Cho $\mathcal{H}$ là một siêu đồ thị $k$-đều và $T \subseteq V(\mathcal{H})$. *Bậc* $d_{\mathcal{H}}(T)$ là số cạnh của $\mathcal{H}$ chứa $T$. Với $1 \le \ell \le k$, **bậc chung lớn nhất**
$$ \Delta_\ell(\mathcal{H}) = \max \{ d_{\mathcal{H}}(T) : T \subseteq V(\mathcal{H}), \ \lvert T \rvert = \ell \} $$
là bậc lớn nhất của một tập có $\ell$ đỉnh. Nếu không có tập nào như vậy, ta đặt $\Delta_\ell(\mathcal{H}) = 0$.
:::

Vậy $\Delta_1(\mathcal{H})$ là bậc lớn nhất của một đỉnh. Một cạnh chứa một tập thì cũng chứa mọi tập con của tập đó, nên
$$ \Delta_1(\mathcal{H}) \ge \Delta_2(\mathcal{H}) \ge \dots \ge \Delta_k(\mathcal{H}) , $$ {#eq:hcon-delta-falls}
và $\Delta_k(\mathcal{H}) = 1$ nếu có ít nhất một cạnh. Ta đếm các cặp gồm một cạnh và một đỉnh thuộc cạnh đó. Phép đếm này cho $\sum_v d_{\mathcal{H}}(\{v\}) = k\, e(\mathcal{H})$.

::: example ex:hcon-triangles (Siêu đồ thị của các tam giác)
Cho $n \ge 3$. Các đỉnh của $\mathcal{T}_n$ là $N = \binom n2$ cặp trong $[n]$, và các cạnh của nó là $\binom n3$ tập $\{xy, xz, yz\}$. Đây là một siêu đồ thị 3-đều. Một tập độc lập của $\mathcal{T}_n$ chính là tập cạnh của một đồ thị không chứa tam giác trên $[n]$.

Một cặp $xy$ cùng với mỗi đỉnh khác tạo thành đúng một tam giác, nên $\Delta_1 = n - 2$. Hai cặp cùng nằm trong không quá một tam giác: nếu chúng có một đỉnh chung, thì cạnh thứ ba đã được xác định, còn nếu không thì không có tam giác nào. Vậy $\Delta_2 = \Delta_3 = 1$.
:::

## Dấu vân tay và container

::: definition def:hcon-fingerprint (Dấu vân tay và container)
Cho $\mathcal{H}$ là một siêu đồ thị có tập đỉnh $V$. Giả sử với mỗi tập độc lập $I$ của $\mathcal{H}$, ta đã cho một tập $S(I) \subseteq I$, và giả sử có một hàm $f$ từ các tập con của $V$ đến các tập con của $V$ sao cho $I \subseteq f(S(I))$ với mỗi $I$. Khi đó $S(I)$ được gọi là **dấu vân tay của tập độc lập** $I$, và $f(S(I))$ được gọi là **container** của $I$.
:::

Hàm $f$ là điểm mấu chốt của định nghĩa: container chỉ phụ thuộc vào dấu vân tay mà không phụ thuộc vào gì khác. Vậy nếu mọi dấu vân tay có không quá $s$ phần tử, thì có không quá
$$ \sum_{j=0}^{s} \binom{\lvert V \rvert}{j} \le (\lvert V \rvert + 1)^s $$ {#eq:hcon-number-of-containers}
container. Cận ở vế phải đúng vì mỗi tập có không quá $s$ phần tử là tập các phần tử của $V$ xuất hiện trong một dãy có độ dài $s$ lấy từ $V \cup \{\ast\}$.

Có hai cực đoan vô ích. Ta có thể lấy $S(I) = I$ và $f(S) = S$. Khi đó các container nhỏ nhất có thể, nhưng có bao nhiêu tập độc lập thì có bấy nhiêu container. Hoặc ta có thể lấy $S(I) = \emptyset$ và $f(\emptyset) = V$. Khi đó chỉ có một container, nhưng nó quá lớn. Ta muốn các dấu vân tay nhỏ, và các container nhỏ hơn $V$ một tỉ lệ cố định. @fig:hcon-fingerprint cho thấy các tập này.

::: figure fig:hcon-fingerprint {fig=d7-hcon-fingerprint width=0.85}
Một tập độc lập $I$ trong tập đỉnh $V$, cùng với dấu vân tay $S$ và container $f(S)$ của nó. Dấu vân tay là một phần nhỏ của $I$. Phần màu xám của $V$ bị loại. Một tập độc lập thứ hai $I'$ (nét đứt) có cùng dấu vân tay nằm trong cùng container.
:::

## Bổ đề

::: lemma lem:hcon-container (Bổ đề container cho siêu đồ thị)
Cho $k \ge 2$, và cho $\mathcal{H}$ là một siêu đồ thị $k$-đều có tập đỉnh $V$, có $N$ đỉnh và ít nhất một cạnh. Cho $b$ và $r$ là các số nguyên dương thỏa mãn
$$ \Delta_\ell(\mathcal{H}) \le \Big( \frac bN \Big)^{\ell - 1} \frac{e(\mathcal{H})}{r} \qquad \text{với } \ell = 1, 2, \dots, k . $$ {#eq:hcon-condition}
Đặt $\delta = 2^{-k(k+1)}$. Khi đó có các dấu vân tay $S(I)$ và một hàm $f$ như trong @def:hcon-fingerprint, có các tính chất sau với mỗi tập độc lập $I$ của $\mathcal{H}$ và $S = S(I)$.

1. Ta có $S \subseteq I$ và $\lvert S \rvert \le (k-1) b$.
2. Ta có $S \subseteq I \subseteq f(S)$ và $\lvert f(S) \rvert \le N - \delta r$.
3. Nếu $S \subseteq I' \subseteq I$, thì $S(I') = S$. Vậy $I'$ có cùng container với $I$.
:::

Đây là **bổ đề container cho siêu đồ thị**, theo dạng trong bài tổng quan của Balogh, Morris và Samotij [@baloghmorris2018]. Chứng minh nằm trong @sec:hcon-proof. Trước hết, ta đọc kỹ phát biểu.

*Số $r$.* Từ $k e(\mathcal{H}) \le N \Delta_1(\mathcal{H})$ và @eq:hcon-condition với $\ell = 1$, ta có $r \le N/k$. Trường hợp tốt nhất là một siêu đồ thị mà mọi đỉnh có bậc gần bằng nhau. Khi đó $r$ có thể gần $N/k$, và bổ đề loại một tỉ lệ cố định của tất cả các đỉnh.

*Số $b$.* Với $\ell \ge 2$, điều kiện nói rằng các cạnh không nằm quá sát nhau. Nếu ta chọn các phần tử của một tập ngẫu nhiên $B$, mỗi phần tử với xác suất $b/N$, thì @eq:hcon-condition với $\ell = k$ nói rằng trung bình $B$ chứa ít nhất $r b/N$ cạnh, vì $\Delta_k = 1$. Đây là số phần tử trung bình trong giao của $B$ với một tập có $r$ phần tử. Vậy $b/N$ là mật độ mà tại đó số cạnh nằm trong một tập ngẫu nhiên trở nên xấp xỉ số phần tử của tập đó. Ta sẽ gặp lại mật độ này trong @sec:hcon-random-turan.

*Khi $b$ lớn.* Bổ đề cho phép $b > N$. Khi đó bổ đề nói được rất ít về $S$, nhưng vẫn đúng.

*Tính chất 3.* Với $I' = S$, tính chất này nói rằng tập $S$ là dấu vân tay của chính nó. Vậy ta có thể tìm $f(S)$ từ $S$: ta chạy thuật toán của chứng minh với $S$ làm tập độc lập. Tính chất này trở nên có ích khi ta áp dụng bổ đề nhiều lần (@cor:hcon-iterate).

::: example ex:hcon-numbers (Các số cho tam giác)
Cho $n \ge 3$ và lấy $\mathcal{T}_n$ từ @ex:hcon-triangles, với $N = \binom n2$ đỉnh và $\binom n3 = \frac{n-2}{3} N$ cạnh. Điều kiện @eq:hcon-condition với $\ell = 1$ là $n - 2 \le \frac{n-2}{3} \cdot \frac Nr$, tức là $r \le \frac N3$. Ta lấy $r = \lfloor \frac N3 \rfloor$. Khi đó $e(\mathcal{T}_n)/r \ge n - 2$. Các điều kiện với $\ell = 2$ và $\ell = 3$ đúng nếu
$$ \frac bN (n - 2) \ge 1 \quad \text{và} \quad \Big( \frac bN \Big)^2 (n - 2) \ge 1 . $$
Điều kiện thứ hai mạnh hơn, vì $b/N \le 1$ trong trường hợp ta quan tâm. Vậy ta lấy
$$ b = \Big\lceil \frac{N}{\sqrt{n-2}} \Big\rceil . $$
Số này vào khoảng $\frac12 n^{3/2}$. Với mỗi đồ thị không chứa tam giác $I$, bổ đề cho một dấu vân tay có không quá $2b \approx n^{3/2}$ cạnh và một container có không quá $N - 2^{-12} \lfloor \frac N3 \rfloor$ cạnh.

Hằng số này nhỏ. Với $n = 158$, ta có $N = 12\,403$, $r = 4134$ và $b = 994$. Khi đó $2^{-12} r = 1.009\ldots$, nên container ít hơn $K_{158}$ ít nhất hai cặp. Đây là $n$ đầu tiên mà với nó phải có nhiều hơn một cặp bị loại. Bổ đề là một công cụ cho $n$ lớn, và ta phải dùng bổ đề nhiều lần.
:::

::: pitfall pit:hcon-independent-large (Container không độc lập)
Container $f(S)$ có thể chứa các cạnh của $\mathcal{H}$, và thường thì nó chứa nhiều cạnh. Bổ đề không nói rằng $f(S)$ có ít cạnh. Bổ đề chỉ nói rằng $f(S)$ nhỏ hơn $V$. Muốn có ít cạnh, ta phải dùng bổ đề lặp lại nhiều lần.
:::

::: check chk:hcon-lemma
1. Cho $\mathcal{H}$ là một siêu đồ thị 3-đều có 7 đỉnh và một cạnh. Số $r$ lớn nhất trong @eq:hcon-condition là bao nhiêu, và có thể lấy những $b$ nào?
2. Bất đẳng thức nào trong @eq:hcon-condition nói rằng không đỉnh nào nằm trong quá nhiều cạnh?
3. Tại sao không thể định nghĩa $f$ là “container của $I$”, tức là một hàm của $I$?
:::
