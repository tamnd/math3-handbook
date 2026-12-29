---
title: "Định lý điểm bất động của Knaster và Tarski"
source: content/A14-lattices-universal-algebra/01-lattices-and-closure/05-ltc-knaster-tarski.md
source_hash: "c641cde2"
translator: agent
reviewed_by: ""
---

@sec:ltc-opening đã hỏi liệu mỗi ánh xạ bảo toàn thứ tự của một họ đóng đối với một quy tắc có một điểm bất động hay không. Các số nguyên cho thấy một dàn là không đủ. Mục này chứng minh rằng một dàn đầy đủ là đủ, và mục tìm điểm bất động nhỏ nhất và điểm bất động lớn nhất bằng một công thức. Chứng minh là chứng minh của Tarski [@tarski1955, Theorem 1].

## Định lý

Một [[fixed-point|điểm bất động]] của một ánh xạ $f : L \to L$ là một phần tử $x$ với $f(x) = x$. Ta viết $\operatorname{Fix} f$ cho tập các điểm bất động của $f$, sắp thứ tự như trong $L$.

::: theorem thm:ltc-knaster-tarski (Định lý Knaster-Tarski) {lean="none: Mathlib has OrderHom.lfp, OrderHom.isLeast_lfp and fixedPoints.completeLattice at commit fc4f59e577f; the tie waits for Math3/A14/Ch01Lattices.lean"}
Cho $L$ là một dàn đầy đủ, và cho $f : L \to L$ là một ánh xạ bảo toàn thứ tự.

1. Phần tử $a = \bigwedge \{x \in L : f(x) \le x\}$ là một điểm bất động của $f$, và $a \le z$ với mỗi điểm bất động $z$.
2. Phần tử $b = \bigvee \{x \in L : x \le f(x)\}$ là một điểm bất động của $f$, và $z \le b$ với mỗi điểm bất động $z$.
3. Tập $\operatorname{Fix} f$, với thứ tự của $L$, là một dàn đầy đủ.
:::

Ta gọi đây là **định lý Knaster-Tarski**. Trong phần 3, các điểm bất động lập thành một dàn đầy đủ, nhưng các hội trong $\operatorname{Fix} f$ không nhất thiết là các hội trong $L$. Chứng minh tìm hội của một tập điểm bất động theo một cách khác, và @ex:ltc-not-sublattice chỉ ra rằng hai hội có thể khác nhau.

::: proof
*Phần 1.* Cho $A = \{x \in L : f(x) \le x\}$. Với mỗi $x \in A$, ta có $a \le x$, nên $f(a) \le f(x) \le x$. Vậy $f(a)$ là một cận dưới của $A$, và $f(a) \le a$, vì $a$ là cận dưới lớn nhất. Vậy $a \in A$. Áp dụng $f$ cho $f(a) \le a$: khi đó $f(f(a)) \le f(a)$, nên $f(a) \in A$, và $a \le f(a)$. Vậy $f(a) = a$. Mỗi điểm bất động $z$ thuộc $A$, vì $f(z) = z \le z$. Vậy $a \le z$.

*Phần 2.* Đây là phần 1 cho dàn đối ngẫu. Ánh xạ $f$ cũng giữ nguyên thứ tự đối ngẫu, và cận dưới lớn nhất trong thứ tự đối ngẫu là cận trên nhỏ nhất trong $L$.

*Phần 3.* Theo @prop:ltc-all-joins, chỉ cần chứng minh rằng mỗi tập con $Y \subseteq \operatorname{Fix} f$ có một cận trên nhỏ nhất trong $\operatorname{Fix} f$. Đặt $u = \bigvee Y$, hội trong $L$, và cho $1$ là phần tử lớn nhất của $L$. Xét đoạn $[u, 1]$.

Ánh xạ $f$ biến $[u, 1]$ thành một tập con của chính nó. Cho $x \ge u$. Với mỗi $y \in Y$, ta có $y \le u \le x$, nên $y = f(y) \le f(x)$. Vậy $f(x)$ là một cận trên của $Y$, và $u \le f(x)$.

Đoạn $[u, 1]$ là một dàn đầy đủ. Một tập con khác rỗng $S$ của đoạn này có hội $\bigvee S$ và giao $\bigwedge S$ trong $L$ nằm giữa $u$ và $1$, và đó là hội và giao của nó trong $[u, 1]$. Tập rỗng có hội là $u$ và giao là $1$ trong $[u, 1]$.

Vậy phần 1 áp dụng được cho $f$ trên $[u, 1]$. Phần này cho một điểm bất động $v \ge u$ của $f$ nằm dưới mỗi điểm bất động trong $[u, 1]$. Khi đó $v$ là một cận trên của $Y$ trong $\operatorname{Fix} f$. Cho $z$ là một điểm bất động và là một cận trên của $Y$. Khi đó $u \le z$, nên $z \in [u, 1]$, và $v \le z$. Vậy $v$ là cận trên nhỏ nhất của $Y$ trong $\operatorname{Fix} f$.
:::

Chứng minh của phần 1 chỉ dùng thứ tự và giao của một tập. Nó không lặp $f$, và nó không dùng tiên đề chọn. Tarski chứng minh phần 3 theo cùng cách, với đoạn nằm trên hội [@tarski1955, pp. 286-288].

## Một ví dụ chi tiết trên năm phần tử

::: example ex:ltc-not-sublattice (Các điểm bất động không lập thành một dàn con)
Cho $L = \{0, a, b, d, 1\}$, với $0 < a < d < 1$ và $0 < b < d < 1$, và với $a$ và $b$ không so sánh được. Đây là một dàn: $a \vee b = d$, $a \wedge b = 0$, và các cặp khác so sánh được. Định nghĩa $f$ bởi
$$ f(0) = 0, \quad f(a) = a, \quad f(b) = b, \quad f(d) = 1, \quad f(1) = 1 . $$ {#eq:ltc-five-map}
Ánh xạ $f$ bảo toàn thứ tự: nó giữ cố định mỗi phần tử trừ $d$, và nó đưa $d$ lên $1$, phần tử nằm trên mọi ảnh của các phần tử dưới $d$. Vậy $\operatorname{Fix} f = \{0, a, b, 1\}$, như @fig:ltc-fixed-points cho thấy.

Trong $\operatorname{Fix} f$, cận trên nhỏ nhất của $a$ và $b$ là $1$, vì $1$ là điểm bất động duy nhất nằm trên cả hai. Chứng minh của phần 3 tìm nó theo cách này: $u = a \vee b = d$, đoạn $[d, 1]$ là $\{d, 1\}$, và điểm bất động nhỏ nhất trong đoạn đó là $1$. Trong $L$, hội của $a$ và $b$ là $d$. Vậy $\operatorname{Fix} f$ là một dàn trong thứ tự của $L$, nhưng nó không phải là một dàn con của $L$.
:::

::: figure fig:ltc-fixed-points {fig=a14-ltc-fixed-points width=0.6}
Dàn $L = \{0, a, b, d, 1\}$ và ánh xạ $f$ của @eq:ltc-five-map. Mũi tên cho thấy $f(d) = 1$; ánh xạ giữ cố định bốn phần tử còn lại, và các phần tử này được đánh dấu. Trong $L$, hội của $a$ và $b$ là $d$; trong $\operatorname{Fix} f$, hội đó là $1$.
:::

Ánh xạ $f$ cũng có $f(x) \ge x$ và $f(f(x)) = f(x)$ với mỗi $x$. @sec:ltc-closure-operators nghiên cứu các ánh xạ như vậy trên các tập lũy thừa, tức là các toán tử bao đóng. Các điểm bất động của chúng lập thành một dàn đầy đủ trong đó các giao là các giao tập hợp, còn các hội không nhất thiết là các hợp.

## Điểm bất động nhỏ nhất bằng phép lặp

Có một cách thứ hai để tìm điểm bất động nhỏ nhất. Bắt đầu tại $0$ và áp dụng $f$ lặp đi lặp lại. Vì $0 \le f(0)$ và $f$ giữ nguyên thứ tự, phép quy nạp cho xích
$$ 0 \le f(0) \le f(f(0)) \le \dots \le f^n(0) \le \dots $$ {#eq:ltc-kleene}
Cho $a$ là điểm bất động nhỏ nhất. Khi đó $0 \le a$, và nếu $f^n(0) \le a$, thì $f^{n+1}(0) \le f(a) = a$. Vậy mỗi $f^n(0)$ nằm dưới $a$. Nếu xích dừng lại, tức là nếu $f^{n+1}(0) = f^n(0)$ với một $n$ nào đó, thì $f^n(0)$ là một điểm bất động nằm dưới $a$, nên nó là $a$. Trong một dàn hữu hạn, xích luôn dừng lại. Chương trình `fixpoint.go` trong `examples/A14/lattices/` đi theo xích này.

::: example ex:ltc-even (Các số chẵn như một điểm bất động nhỏ nhất)
Cho $L = \mathcal{P}(\mathbb{N})$, và cho
$$ f(X) = \{0\} \cup \{x + 2 : x \in X\} . $$ {#eq:ltc-even-map}
Ánh xạ này giữ nguyên quan hệ bao hàm. Theo công thức của phần 1, điểm bất động nhỏ nhất là giao của mọi $X$ với $f(X) \subseteq X$. Một tập $X$ như vậy chứa $0$, và nó chứa $x + 2$ với mỗi $x \in X$. Theo quy nạp, nó chứa mỗi số chẵn. Tập $E$ các số chẵn có $f(E) = E$. Vậy $E$ là tập $X$ nhỏ nhất với $f(X) \subseteq X$, và $E$ là điểm bất động nhỏ nhất.

Phép lặp từ $\varnothing$ cho cùng tập đó. Nó cho $\varnothing$, $\{0\}$, $\{0, 2\}$, $\{0, 2, 4\}$, và cứ thế tiếp tục, nên $f^n(\varnothing) = \{0, 2, \dots, 2n - 2\}$. Xích này không dừng lại, nhưng hợp của nó là $E$, và $f(E) = E$.

Ở đây $E$ cũng là điểm bất động lớn nhất. Cho $f(X) = X$. Khi đó $1 \notin X$, vì $1 \ne 0$ và $1$ không có dạng $x + 2$. Nếu $2k - 1 \notin X$, thì $2k + 1 \notin X$, vì $2k + 1 \in f(X)$ sẽ cần $2k - 1 \in X$. Vậy $X$ không có số lẻ nào, và $X \supseteq E$, nên $X = E$. Ánh xạ chỉ có đúng một điểm bất động.
:::

## Định lý Schröder-Bernstein

Knaster và Tarski chứng minh định lý lần đầu cho các tập lũy thừa, vào năm 1927. Tarski nói rằng bài viết ngắn của Knaster công bố định lý đó có đưa ra một ứng dụng vào một tổng quát hóa của định lý Cantor-Bernstein [@tarski1955, p. 286, footnote 2]. Đây là định lý mà F1 gọi là định lý Schröder-Bernstein, và F1 chứng minh nó bằng các xích ảnh (@thm:schroeder-bernstein). Dưới đây là chứng minh bằng một điểm bất động.

::: proposition prop:ltc-schroder-bernstein (Định lý Schröder-Bernstein từ một điểm bất động) {lean="none: Mathlib has Function.Embedding.schroeder_bernstein at commit fc4f59e577f; the tie waits for Math3/A14/Ch01Lattices.lean"}
Cho $A$ và $B$ là các tập, và cho $f : A \to B$ và $g : B \to A$ là các đơn ánh. Khi đó có một song ánh $h : A \to B$.
:::

::: proof
Với $X \subseteq A$, đặt
$$ \Phi(X) = A \setminus g(B \setminus f(X)) . $$ {#eq:ltc-sb-map}
Ánh xạ $\Phi$ từ $\mathcal{P}(A)$ vào chính nó giữ nguyên quan hệ bao hàm. Nếu $X \subseteq Y$, thì $f(X) \subseteq f(Y)$, nên $B \setminus f(X) \supseteq B \setminus f(Y)$. Khi đó $g(B \setminus f(X)) \supseteq g(B \setminus f(Y))$, và $\Phi(X) \subseteq \Phi(Y)$.

Theo @thm:ltc-knaster-tarski, $\Phi$ có một điểm bất động $X$. Khi đó $A \setminus X = g(B \setminus f(X))$. Định nghĩa $h(x) = f(x)$ với $x \in X$. Với $x \in A \setminus X$, có một $y \in B \setminus f(X)$ duy nhất với $g(y) = x$, vì $g$ là đơn ánh; định nghĩa $h(x) = y$.

Ánh xạ $h$ biến $X$ thành $f(X)$. Nó biến $A \setminus X$ thành $B \setminus f(X)$, vì mỗi $y \in B \setminus f(X)$ bằng $h(g(y))$. Nó là đơn ánh trên $X$, vì $f$ là đơn ánh. Nó là đơn ánh trên $A \setminus X$, vì $h(x) = h(x')$ kéo theo $x = g(h(x)) = g(h(x')) = x'$. Hai ảnh $f(X)$ và $B \setminus f(X)$ rời nhau, và hợp của chúng là $B$. Vậy $h$ là một song ánh.
:::

@exr:ltc-schroder-bernstein tìm điểm bất động nhỏ nhất của $\Phi$ và so sánh nó với các xích của F1.

::: check chk:ltc-knaster-tarski

1. Trên xích $3 = \{0, 1, 2\}$, tìm mọi ánh xạ bảo toàn thứ tự $f$ với $f(0) = 1$. Tìm điểm bất động nhỏ nhất của mỗi ánh xạ bằng công thức của phần 1 và bằng phép lặp.
2. Cho $f(X) = X \cup \{1\}$ trên $\mathcal{P}(\{1, 2, 3\})$. Tìm $\operatorname{Fix} f$. Nó có phải là một dàn con của $\mathcal{P}(\{1, 2, 3\})$ không?
3. Cho $f(X) = \{1\} \cup \{2x : x \in X\}$ trên $\mathcal{P}(\mathbb{N})$. Tìm điểm bất động nhỏ nhất và điểm bất động lớn nhất.
:::
