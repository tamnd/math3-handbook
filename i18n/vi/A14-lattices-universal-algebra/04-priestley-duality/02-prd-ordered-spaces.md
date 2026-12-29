---
title: "Không gian có thứ tự"
source: content/A14-lattices-universal-algebra/04-priestley-duality/02-prd-ordered-spaces.md
source_hash: "1edab410"
translator: agent
reviewed_by: ""
---

Tập trên và tập dưới của một tập sắp thứ tự bộ phận được hiểu như trong Chương 1. Phần bù của một tập trên là một tập dưới.

::: definition def:prd-priestley-space (Không gian Priestley) {lean="none: Mathlib has PriestleySpace at commit fc4f59e577f, a class with the separation property and without compactness; the tie waits for Math3/A14/Ch04Priestley.lean"}
Một **không gian Priestley** là một không gian tôpô compact $X$ cùng với một thứ tự bộ phận $\le$ sao cho điều sau đúng. Với mọi $x, y \in X$ thỏa mãn $x \not\le y$, có một tập trên vừa mở vừa đóng $U$ với $x \in U$ và $y \notin U$.
:::

Khi đó $X \setminus U$ là một tập dưới vừa mở vừa đóng chứa $y$ và không chứa $x$. Vậy $X$ với thứ tự đảo ngược cũng là một không gian Priestley.

::: proposition prop:prd-hausdorff (Không gian Priestley là không gian Boole) {lean="none: Mathlib has PriestleySpace.toTotallySeparatedSpace at commit fc4f59e577f; the tie waits for Math3/A14/Ch04Priestley.lean"}
Mỗi không gian Priestley là một không gian Boole: nó compact, Hausdorff và không chiều.
:::

::: proof
Cho $x \ne y$ trong $X$. Theo tính phản đối xứng, $x \not\le y$ hoặc $y \not\le x$, và ta có thể giả sử $x \not\le y$. Có một tập trên vừa mở vừa đóng $U$ chứa $x$ và không chứa $y$. Khi đó $U$ và $X \setminus U$ là hai tập mở rời nhau, lần lượt chứa $x$ và $y$. Vậy $X$ là Hausdorff, và hai điểm phân biệt bất kỳ nằm trong hai tập vừa mở vừa đóng bù nhau.

Cho $O$ là một tập mở và $x \in O$. Với mỗi $y \in X \setminus O$, chọn một tập vừa mở vừa đóng $K_y$ với $x \in K_y$ và $y \notin K_y$. Các tập mở $X \setminus K_y$ phủ $X \setminus O$. Tập này đóng, nên nó compact (@thm:tcpt-closed-subset). Vậy hữu hạn tập $X \setminus K_{y_1}, \dots, X \setminus K_{y_n}$ phủ nó. Tập vừa mở vừa đóng $K = K_{y_1} \cap \dots \cap K_{y_n}$ chứa $x$ và nằm trong $O$, với $K = X$ khi $n = 0$. Vậy các tập vừa mở vừa đóng lập thành một cơ sở.
:::

Với $x \in X$, tập $\mathord{\uparrow} x$ là đóng. Thật vậy, nó là giao của các tập trên vừa mở vừa đóng chứa $x$, vì với mỗi $y \notin \mathord{\uparrow} x$, một trong các tập đó không chứa $y$. Tương tự, $\mathord{\downarrow} x$ là đóng.

::: example ex:prd-finite-poset (Tập sắp thứ tự hữu hạn)
Cho $P$ là một tập sắp thứ tự bộ phận hữu hạn với tôpô rời rạc. Nó compact, và mỗi tập con của nó đều vừa mở vừa đóng. Nếu $x \not\le y$, thì $\mathord{\uparrow} x$ là một tập trên chứa $x$ và không chứa $y$. Vậy $P$ là một không gian Priestley.
:::

::: example ex:prd-omega (Xích ω + 1)
Cho $\omega + 1 = \{0, 1, 2, \dots\} \cup \{\omega\}$ với thứ tự $0 < 1 < 2 < \dots < \omega$. Cho nó tôpô của $\mathbb{N}^*$ trong Chương 3, với $\omega$ là điểm ở vô cực. Với mỗi số $n$, đặt $[n, \omega] = \{n, n + 1, \dots\} \cup \{\omega\}$. Tập này mở, vì nó chứa $\omega$ và chỉ thiếu hữu hạn số. Phần bù của nó là một tập hữu hạn các điểm cô lập, nên $[n, \omega]$ cũng đóng. Cho $x \not\le y$, tức là $y < x$. Nếu $x = n$ là một số, thì $[n, \omega]$ chứa $x$ và không chứa $y$. Nếu $x = \omega$ và $y = m$, thì $[m + 1, \omega]$ cũng làm được như vậy. Vậy $\omega + 1$ là một không gian Priestley. @fig:prd-ordered-space vẽ không gian này.
:::

::: figure fig:prd-ordered-space {fig=a14-prd-ordered-space width=0.75}
Không gian Priestley $\omega + 1$. Các điểm $0, 1, 2, \dots$ tăng dần đến điểm $\omega$, theo cả thứ tự và tôpô. Các tập được đánh dấu $[2, \omega]$ và $[4, \omega]$ là các tập trên vừa mở vừa đóng.
:::

::: example ex:prd-cube (Khối lập phương)
Cho $S$ là một tập, và cho $2^S$ là khối lập phương Cantor của các ánh xạ $x \colon S \to \{0, 1\}$ (@def:tych-cantor-cube). Sắp thứ tự nó bởi $x \le y$ khi $x(s) \le y(s)$ với mọi $s \in S$. Nó compact theo @thm:tych-tychonoff. Với $s \in S$, đặt
$$ e(s) = \{x \in 2^S : x(s) = 1\} . $$ {#eq:prd-cube-e}
Tập này vừa mở vừa đóng, vì nó và phần bù của nó là ảnh ngược của các điểm qua một phép chiếu. Nó là một tập trên. Nếu $x \not\le y$, thì $x(s) = 1$ và $y(s) = 0$ với ít nhất một $s$, và $e(s)$ chứa $x$ và không chứa $y$. Vậy $2^S$ là một không gian Priestley.
:::

Thứ tự phải hợp với tôpô. Đoạn $[0, 1]$ với thứ tự và tôpô thông thường là compact. Nhưng nó liên thông, nên các tập vừa mở vừa đóng duy nhất của nó là $\varnothing$ và $[0, 1]$ (@prop:tcon-clopen). Không có tập trên vừa mở vừa đóng nào chứa $1$ và không chứa $0$, nên $[0, 1]$ không phải là một không gian Priestley.

Với một không gian Priestley $X$, gọi $\operatorname{ClopUp} X$ là tập các tập trên vừa mở vừa đóng của nó. Hợp và giao hữu hạn của các tập trên vừa mở vừa đóng là các tập trên vừa mở vừa đóng, và $\varnothing$ và $X$ cũng vậy. Vậy $\operatorname{ClopUp} X$ là một dàn con bị chặn của tập lũy thừa của $X$, và nó phân phối. Với một tập sắp thứ tự hữu hạn $P$ như trong @ex:prd-finite-poset, $\operatorname{ClopUp} P$ là dàn của mọi tập trên của $P$.

::: check chk:prd-ordered-spaces

1. Liệt kê các tập trên vừa mở vừa đóng của không gian Priestley $\omega + 1$.
2. Trong $\omega + 1$, tập các số chẵn cùng với $\omega$ có phải là một tập trên không? Tập $\{\omega\}$ có mở không?
:::
