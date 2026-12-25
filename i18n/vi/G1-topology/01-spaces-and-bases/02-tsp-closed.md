---
title: Tập đóng, bao đóng và phần trong
source: content/G1-topology/01-spaces-and-bases/02-tsp-closed.md
source_hash: "1e8b7515"
translator: agent
reviewed_by: ""
---

Trong mục này, $X$ là một không gian tôpô.

::: definition def:tsp-closed (Tập đóng)
Một tập $F \subseteq X$ là một **tập đóng** của $X$ khi $X \setminus F$ mở. Khi đó ta nói $F$ là **đóng**.
:::

::: lean def:tsp-closed
:::

Theo De Morgan, tập rỗng và $X$ là đóng, mỗi giao của các tập đóng là đóng, và mỗi hợp hữu hạn của các tập đóng là đóng. Một tập có thể vừa mở vừa đóng, như mỗi tập trong một không gian rời rạc, hoặc không mở cũng không đóng, như $[0, 1)$ trong $\mathbb{R}$. Trong tôpô đối hữu hạn, các tập đóng là $X$ và các tập hữu hạn.

::: definition def:tsp-closure (Bao đóng)
**Bao đóng** $\overline{A}$ của một tập $A \subseteq X$ là giao của mọi tập đóng chứa $A$.
:::

::: lean def:tsp-closure
:::

::: definition def:tsp-interior (Phần trong)
**Phần trong** $\operatorname{int} A$ của $A$ là hợp của mọi tập mở nằm trong $A$.
:::

::: lean def:tsp-interior
:::

::: definition def:tsp-boundary (Biên)
**Biên** của $A$ là $\partial A = \overline{A} \setminus \operatorname{int} A$.
:::

::: lean def:tsp-boundary
:::

Vậy $\overline{A}$ là tập đóng nhỏ nhất chứa $A$, và $\operatorname{int} A$ là tập mở lớn nhất nằm trong $A$. Một tập $F$ đóng đúng khi $\overline{F} = F$, và $U$ mở đúng khi $\operatorname{int} U = U$. Phép lấy phần bù biến cái này thành cái kia: $X \setminus \overline{A} = \operatorname{int}(X \setminus A)$, vì phần bù của một tập đóng $F \supseteq A$ là một tập mở nằm trong $X \setminus A$. @fig:tsp-closure-interior cho thấy ba tập này với một tập của mặt phẳng.

::: figure fig:tsp-closure-interior {fig=g1-tsp-closure-interior width=1.0}
Tập $A$ là hình tròn mở bỏ đi một khe đi từ tâm ra mép, cùng một sợi râu ở phía trên và một điểm $q$. Phần trong của nó là hình tròn có khe. Bao đóng của nó lấp đầy khe và đường tròn. Biên của nó là đường tròn, khe, sợi râu và $q$.
:::

::: definition def:tsp-limit-point (Điểm giới hạn)
Một điểm $x \in X$ là một **điểm giới hạn** của $A$ khi mỗi tập mở chứa $x$ đều chứa một điểm của $A$ khác $x$.
:::

::: lean def:tsp-limit-point
:::

::: proposition prop:tsp-closure-limit-points (Bao đóng và điểm giới hạn)
Một điểm $x$ nằm trong $\overline{A}$ đúng khi mỗi tập mở chứa $x$ đều gặp $A$. Vậy $\overline{A}$ là hợp của $A$ và tập các điểm giới hạn của nó.
:::

::: proof
Điểm $x$ không nằm trong $\overline{A}$ đúng khi có một tập đóng $F \supseteq A$ không chứa $x$, tức là khi tập mở $U = X \setminus F$ chứa $x$ và không gặp $A$. Điều này chứng minh khẳng định thứ nhất. Nếu $x \in A$ hay $x$ là một điểm giới hạn, mỗi tập mở quanh $x$ đều gặp $A$. Ngược lại, nếu $x \in \overline{A}$ và $x \notin A$, mỗi tập mở quanh $x$ gặp $A$ tại một điểm khác $x$.
:::

::: lean prop:tsp-closure-limit-points
:::

Trong một không gian mêtric, đây là @thm:mtop-closure-limits. Trong tôpô thô, bao đóng của mỗi tập khác rỗng là $X$. Trong không gian Sierpiński, $\overline{\{1\}} = \{0, 1\}$, vì tập mở duy nhất chứa $0$ là cả không gian, và $\overline{\{0\}} = \{0\}$.

## Toán tử bao đóng

::: definition def:tsp-kuratowski (Toán tử bao đóng Kuratowski)
Một **toán tử bao đóng Kuratowski** trên một tập $X$ là một ánh xạ $c$ đưa mỗi tập $A \subseteq X$ tới một tập $c(A) \subseteq X$, có bốn tính chất với mọi $A, B \subseteq X$.

1. $c(\varnothing) = \varnothing$.
2. $A \subseteq c(A)$.
3. $c(c(A)) = c(A)$.
4. $c(A \cup B) = c(A) \cup c(B)$.
:::

::: lean def:tsp-kuratowski
:::

::: theorem thm:tsp-closure-axioms (Toán tử bao đóng và tôpô) {lean="none: thư viện này chỉ có việc bao đóng là toán tử Kuratowski, chưa có việc một toán tử như vậy cho ra một tôpô"}
1. Trong mỗi không gian tôpô, ánh xạ $A \mapsto \overline{A}$ là một toán tử bao đóng Kuratowski.
2. Cho $c$ là một toán tử bao đóng Kuratowski trên $X$. Khi đó các tập $F$ với $c(F) = F$ là các tập đóng của đúng một tôpô trên $X$, và bao đóng trong tôpô này là $c$.
:::

::: proof
Với phần 1, tập rỗng là đóng, nên nó là bao đóng của chính nó. Tính chất 2 đúng theo định nghĩa, và tính chất 3 đúng vì $\overline{A}$ đóng. Nếu $A \subseteq B$, thì mỗi tập đóng chứa $B$ đều chứa $A$, nên $\overline{A} \subseteq \overline{B}$. Điều này cho $\overline{A} \cup \overline{B} \subseteq \overline{A \cup B}$. Tập $\overline{A} \cup \overline{B}$ đóng và chứa $A \cup B$, và điều này cho bao hàm thức còn lại.

Với phần 2, trước hết $c$ giữ quan hệ bao hàm: nếu $A \subseteq B$, thì $c(B) = c(A \cup B) = c(A) \cup c(B) \supseteq c(A)$. Cho $\mathcal{F}$ là họ các tập $F$ với $c(F) = F$. Họ này chứa $\varnothing$ theo tính chất 1, và chứa $X$ vì $X \subseteq c(X) \subseteq X$. Nó đóng với các hợp hữu hạn theo tính chất 4. Cho $F$ là giao của một họ các phần tử $F_i$ của $\mathcal{F}$. Với mỗi $i$, $c(F) \subseteq c(F_i) = F_i$, nên $c(F) \subseteq F$, và $F \subseteq c(F)$ theo tính chất 2. Theo De Morgan, các phần bù của các phần tử của $\mathcal{F}$ tạo thành một tôpô, và $\mathcal{F}$ là họ các tập đóng của nó.

Trong tôpô này, $c(A)$ đóng theo tính chất 3 và chứa $A$, nên $\overline{A} \subseteq c(A)$. Mỗi tập đóng $F \supseteq A$ có $c(A) \subseteq c(F) = F$, nên $c(A) \subseteq \overline{A}$. Một tôpô có bao đóng $c$ thì có các tập đóng là các tập với $c(F) = F$, nên nó chính là tôpô này.
:::

Vậy một tôpô có thể được cho bởi các tập mở, bởi các tập đóng, hay bởi toán tử bao đóng của nó.

## Mười bốn tập

Viết $c(A) = \overline{A}$ và $k(A) = X \setminus A$, và viết các ánh xạ thành các từ, sao cho $ck A = \overline{X \setminus A}$. Khi đó $\operatorname{int} A = kck A$, vì $X \setminus \overline{X \setminus A} = \operatorname{int} A$.

::: theorem thm:tsp-fourteen (Định lý mười bốn tập của Kuratowski)
Bao đóng và phần bù, áp dụng cho một tập $A$ của một không gian tôpô theo thứ tự bất kỳ và với số lần bất kỳ, cho nhiều nhất 14 tập khác nhau. Trong $\mathbb{R}$, tập $A = (0, 1) \cup (1, 2) \cup \{3\} \cup ([4, 5] \cap \mathbb{Q})$ cho đúng 14 tập.
:::

::: proof
Viết $i = kck$ cho phần trong. Trước hết, $cicU = cU$ với mỗi tập mở $U$. Thật vậy, $icU \subseteq cU$ cho $cicU \subseteq ccU = cU$. Ngoài ra $U = iU \subseteq icU$, vì $U \subseteq cU$ và $i$ giữ quan hệ bao hàm, nên $cU \subseteq cicU$. Với mọi $B$, tập $iB$ là mở, nên $ciciB = ciB$. Viết theo $c$ và $k$, điều này nói rằng $ckckckck = ckck$. Áp dụng hai vế cho $kB$ và dùng $kk B = B$: ta được $ckckckc = ckc$.

Mỗi tập xuất hiện đều là $wA$ với một từ $w$ gồm các chữ $c$ và $k$. Vì $kk$ là ánh xạ đồng nhất và $cc = c$, ta có thể rút ngắn $w$ cho tới khi các chữ của nó xen kẽ nhau. Một từ xen kẽ có từ tám chữ trở lên chứa bảy chữ $ckckckc$, và ta thay chúng bằng $ckc$. Những gì còn lại là từ rỗng, hai từ xen kẽ có mỗi độ dài từ 1 đến 6, và $kckckck$. Đó là 14 từ.
:::

@fig:tsp-fourteen cho thấy 14 tập của tập $A$ trong định lý, và @exr:tsp-fourteen-distinct chứng minh rằng chúng khác nhau.

::: figure fig:tsp-fourteen {fig=g1-tsp-fourteen width=1.0}
Mười bốn tập tạo ra từ tập $A$ của Kuratowski bằng bao đóng $c$ và phần bù $k$. Cột bên trái bắt đầu từ $A$ và cột bên phải từ $kA$. Một vạch chấm đánh dấu các điểm hữu tỉ của $(4, 5)$, một vạch nét đứt đánh dấu các điểm vô tỉ của nó, và một chấm rỗng là một điểm bị bỏ đi.
:::

## Quỹ đạo trong không gian hữu hạn

Trong một không gian hữu hạn, mỗi điểm $x$ có một tập mở nhỏ nhất $U_x$, giao của hữu hạn tập mở chứa $x$. Theo @prop:tsp-closure-limit-points, $x \in \overline{A}$ đúng khi $U_x$ gặp $A$. Vậy bao đóng dễ tính, và quỹ đạo của một tập cũng vậy: đó là họ mọi tập mà bao đóng và phần bù tạo ra từ nó.

::: algorithm alg:tsp-orbit (Quỹ đạo của một tập dưới bao đóng và phần bù)
1. cho một không gian hữu hạn qua các tập $U_x$ của nó, và một tập $A$
2. đặt $A$ vào một danh sách $L$
3. với mỗi tập $B$ của $L$, theo thứ tự
4. | tính $\overline{B} = \{ x : U_x \cap B \ne \varnothing \}$ và $X \setminus B$, và thêm mỗi tập vào cuối $L$ nếu nó chưa có trong $L$
5. trả về $L$
:::

Theo @thm:tsp-fourteen, danh sách có nhiều nhất 14 phần tử. Gói Go lưu một tập các điểm $0, \dots, n - 1$ dưới dạng các bit của một số, sao cho một phép hợp là một phép hoặc theo bit. Vòng lặp là:

```go file=examples/G1/finitetop/finitetop.go region=orbit
for i := 0; i < len(queue); i++ {
    for _, b := range [2]uint32{s.Closure(queue[i]), s.Complement(queue[i])} {
        if !contains(queue, b) {
            queue = append(queue, b)
        }
    }
}
```

Cùng với phép đếm của @sec:tsp-bases, chương trình chạy qua tất cả 209 527 tôpô trên sáu điểm và mỗi tập của mỗi tôpô. Trên $n \le 6$ điểm, quỹ đạo lớn nhất có $2n$ phần tử. Không gian đầu tiên có một quỹ đạo gồm 14 tập có bảy điểm (@exr:tsp-count-compute).

::: check chk:tsp-closed
1. Tìm bao đóng, phần trong và biên của $\{1\}$ và của $\{0\}$ trong không gian Sierpiński.
2. Chứng tỏ rằng $\partial A$ đóng, và $\partial A = \overline{A} \cap \overline{X \setminus A}$.
3. Trong $\mathbb{R}$, tìm một tập $A$ với $\overline{\operatorname{int} A} \ne \overline{A}$.
:::
