---
title: "Các tập cực tiểu mạnh"
source: content/F8-model-theory/10-morley-rank/05-morr-strongly-minimal.md
source_hash: "40b73930"
translator: agent
reviewed_by: ""
---

Các tập định nghĩa được vô hạn nhỏ nhất là các tập có hạng $1$ và bậc $1$. Mục này chỉ ra rằng chúng có một tính chất trao đổi giống như tính chất trao đổi của các không gian vectơ.

::: definition def:morr-strongly-minimal (Tập cực tiểu và tập cực tiểu mạnh)
Cho $\mathfrak{M}$ là một cấu trúc, và cho $\varphi(x, a)$ là một công thức với tham số $a$ trong $M$ định nghĩa một tập vô hạn $D \subseteq M^n$.

1. Tập $D$ là một **tập định nghĩa được cực tiểu** trong $\mathfrak{M}$ nếu mỗi tập con định nghĩa được của $D$ hữu hạn hoặc có phần bù hữu hạn trong $D$.
2. Tập $D$ là một **tập cực tiểu mạnh**, và $\varphi(x, a)$ là một *công thức cực tiểu mạnh*, nếu $\varphi(\mathfrak{N}, a)$ là cực tiểu trong $\mathfrak{N}$ với mỗi mở rộng sơ cấp $\mathfrak{N}$ của $\mathfrak{M}$.
3. Một lý thuyết $T$ có mô hình vô hạn là *cực tiểu mạnh* nếu nó đầy đủ và công thức $x = x$ theo một biến là cực tiểu mạnh trong các mô hình của nó.
:::

::: proposition prop:morr-sm-tests (Các tiêu chuẩn cho tập cực tiểu mạnh)
Cho $\varphi(x, a)$ định nghĩa một tập vô hạn trong $\mathfrak{M}$. Các khẳng định sau tương đương.

1. Công thức $\varphi(x, a)$ là cực tiểu mạnh.
2. Ta có $\operatorname{MR}(\varphi(x, a)) = 1$ và $\operatorname{MD}(\varphi(x, a)) = 1$.
3. Với mỗi $\mathcal{L}$-công thức $\psi(x, y)$, có một $k \in \mathbb{N}$ có tính chất sau. Với mỗi mở rộng sơ cấp $\mathfrak{N}$ của $\mathfrak{M}$ và mỗi $b$ trong $N$, một trong hai công thức $\varphi(x, a) \wedge \psi(x, b)$ và $\varphi(x, a) \wedge \neg \psi(x, b)$ có nhiều nhất $k$ nghiệm trong $\mathfrak{N}$.
4. Cho $\mathfrak{N}$ là một mở rộng sơ cấp của $\mathfrak{M}$ và $A \subseteq N$ là một tập chứa $a$. Khi đó tất cả các nghiệm của $\varphi(x, a)$ trong $\mathfrak{N}$ không đại số trên $A$ có cùng một kiểu trên $A$.
:::

::: proof
*Từ 1 suy ra 4.* Cho $\psi$ là một công thức trên $A$. Các nghiệm của $\varphi$ thỏa mãn $\psi$, hoặc các nghiệm không thỏa mãn $\psi$, tạo thành một tập hữu hạn định nghĩa được trên $A$. Vậy các nghiệm không đại số trên $A$ nằm về cùng một phía.

*Từ 4 suy ra 3.* Giả sử với $\psi(x, y)$ không có $k$ nào như vậy. Khi đó với mỗi $k$, có một mở rộng sơ cấp chứa một $b_k$ sao cho cả hai công thức đều có nhiều hơn $k$ nghiệm. Sự tồn tại của một phần tử như vậy là một tính chất bậc nhất của $a$. Vậy theo @prop:mtyp-realize, có một mở rộng sơ cấp $\mathfrak{N}$ chứa một $b$ sao cho cả hai công thức đều có vô hạn nghiệm. Cho $A$ gồm $a$ và $b$. Công thức $\varphi(x, a) \wedge \psi(x, b)$ cùng với các công thức “$x \notin F$”, với $F$ là các tập hữu hạn định nghĩa được trên $A$, tạo thành một kiểu bộ phận. Vậy một mở rộng tiếp theo có một nghiệm $c$ không đại số trên $A$, và cũng theo cách đó có một nghiệm $c'$ của $\varphi \wedge \neg \psi$ không đại số trên $A$. Điều này mâu thuẫn với 4.

*Từ 3 suy ra 2.* Trong một mở rộng $\aleph_0$-bão hòa, $\varphi(\mathfrak{N}, a)$ không có hai tập con định nghĩa được vô hạn nào rời nhau, và các tập vô hạn là các tập có hạng ít nhất là $1$.

*Từ 2 suy ra 1.* Cho $\mathfrak{N}$ là một mở rộng sơ cấp của $\mathfrak{M}$, và $\mathfrak{N}'$ là một mở rộng sơ cấp $\aleph_0$-bão hòa của $\mathfrak{N}$. Với $b$ trong $N$, hai công thức $\varphi(x, a) \wedge \psi(x, b)$ và $\varphi(x, a) \wedge \neg \psi(x, b)$ không cùng có hạng $1$ trong $\mathfrak{N}'$. Vậy một trong hai công thức có hữu hạn nghiệm trong $\mathfrak{N}'$, và do đó trong $\mathfrak{N}$.
:::

Theo tiêu chuẩn 3, công thức $\varphi(x, a) \wedge \psi(x, b)$ có vô hạn nghiệm khi và chỉ khi nó có nhiều hơn $k$ nghiệm. Vậy “vô hạn” được diễn đạt bằng một công thức theo $b$.

::: example ex:morr-sm-examples (Bốn lý thuyết cực tiểu mạnh)
Trong mỗi trường hợp, cho $c, c'$ là hai phần tử không đại số trên $A$ của một mô hình $\mathfrak{N}$.

1. *Các tập vô hạn.* Ánh xạ đổi chỗ $c$ và $c'$ là một tự đẳng cấu giữ cố định mỗi phần tử của $A$, vì $c, c' \notin A$.
2. *Các không gian vectơ.* Cho $V$ là một không gian vectơ vô hạn trên một trường $K$, trong ngôn ngữ có $+$, $0$ và một hàm cho mỗi vô hướng. Các phần tử của bao tuyến tính $W$ của $A$ là các giá trị của các hạng thức, nên $c, c' \notin W$. Mở rộng một cơ sở của $W$ cùng với $c$ thành một cơ sở của $V$, và làm tương tự với $c'$. Trong cả hai trường hợp, số các vectơ cơ sở còn lại là $\dim(V/W) - 1$, hoặc là $\dim(V/W)$ nếu số chiều này vô hạn. Vậy có một tự đẳng cấu tuyến tính của $V$ giữ cố định mỗi phần tử của $W$ và đưa $c$ tới $c'$.
3. *Các trường đóng đại số.* Đây là @cor:acfm-line, áp dụng cho mỗi mô hình.
4. *Các số nguyên với hàm kế tiếp.* Cho $\mathfrak{N} \equiv (\mathbb{Z}, S)$. Khi đó $S$ là một song ánh của $N$ không có chu trình hữu hạn, nên $N$ là một hợp của các xích $\{S^k(u) : k \in \mathbb{Z}\}$. Nếu $c$ thuộc xích của một $u \in A$ nào đó, thì $\{c\}$ sẽ định nghĩa được trên $A$. Vậy các xích của $c$ và $c'$ không chứa phần tử nào của $A$. Nếu hai xích khác nhau, đổi chỗ chúng bằng $S^k(c) \leftrightarrow S^k(c')$. Nếu hai xích trùng nhau, tịnh tiến xích này. Mọi xích khác được giữ cố định.

Lý thuyết trong ví dụ 2 là đầy đủ: các không gian vectơ vô hạn trên $K$ có cùng cỡ $\kappa > \lvert K \rvert$ thì đẳng cấu với nhau, và @thm:mstr-vaught áp dụng được.
:::

::: example ex:morr-minimal-not-strongly (Cực tiểu nhưng không cực tiểu mạnh)
Cho $\mathfrak{M}$ là một cấu trúc có một quan hệ tương đương $E$, trong đó với mỗi $n \geq 1$ có đúng một lớp cỡ $n$, và không có lớp nào khác. Giả sử $X \subseteq M$ định nghĩa được trên một tập hữu hạn $A$, và giả sử $X$ và $M \setminus X$ đều vô hạn. Mỗi lớp đều hữu hạn. Vậy với mỗi $m$, cả $X$ lẫn phần bù của nó đều chứa những phần tử mà lớp của chúng có nhiều hơn $m$ phần tử. Theo @prop:mtyp-realize, có một mở rộng sơ cấp đếm được $\mathfrak{N}$ có các phần tử $c$ và $c'$ thuộc những lớp vô hạn sao cho $c$ thỏa mãn công thức của $X$ còn $c'$ thì không.

Mọi lớp vô hạn của $\mathfrak{N}$ có cỡ $\aleph_0$, và chúng không chứa phần tử nào của $M$. Vậy có một tự đẳng cấu của $\mathfrak{N}$ giữ cố định mỗi phần tử của $M$ và đưa $c$ tới $c'$, vô lý. Vậy $M$ là cực tiểu.

Nhưng $M$ không cực tiểu mạnh. Trong $\mathfrak{N}$, lớp của $c$ vô hạn, và phần bù của lớp này cũng vô hạn, vì nó chứa các lớp hữu hạn.
:::

## Tính chất trao đổi

Một bộ $c \in M^n$ là *đại số trên* $A$ nếu nó thuộc một tập con hữu hạn của $M^n$ định nghĩa được trên $A$, hay nói cách khác, nếu mỗi thành phần của nó thuộc $\operatorname{acl}(A)$. Trong trường hợp này ta cũng viết $c \in \operatorname{acl}(A)$.

::: theorem thm:morr-exchange (Tính chất trao đổi)
Cho $D$ là một tập định nghĩa được cực tiểu trong $\mathfrak{M}$, định nghĩa được trên $A \subseteq M$, và cho $b, c \in D$. Nếu $c \in \operatorname{acl}(A \cup b)$ và $c \notin \operatorname{acl}(A)$, thì $b \in \operatorname{acl}(A \cup c)$.
:::

::: proof
Có một công thức $\theta(x, y)$ trên $A$ sao cho $\theta(c, b)$ đúng và $\theta(x, b)$ có đúng $n$ nghiệm trong $D$. Ta có thể giả sử rằng $\theta(x, y)$ kéo theo $x, y \in D$, và rằng với mỗi $y$, có nhiều nhất $n$ phần tử $x$ thỏa mãn $\theta(x, y)$: chỉ cần thêm các điều kiện này vào $\theta$.

Giả sử $b \notin \operatorname{acl}(A \cup c)$. Tập $\{y \in D : \theta(c, y)\}$ định nghĩa được trên $A \cup c$ và chứa $b$, nên tập này vô hạn. Vì $D$ là cực tiểu, phần bù của tập ấy trong $D$ là hữu hạn, chẳng hạn có $m$ phần tử. Cho $\chi(x)$ là công thức nói rằng $x \in D$ và có đúng $m$ phần tử $y \in D$ không thỏa mãn $\theta(x, y)$. Đây là một công thức trên $A$, và nó đúng tại $c$. Vì $c \notin \operatorname{acl}(A)$, công thức này có vô hạn nghiệm.

Chọn các nghiệm khác nhau $c_0, \dots, c_n$ của $\chi$. Mọi phần tử $y \in D$, trừ nhiều nhất $(n + 1) m$ phần tử, thỏa mãn tất cả các công thức $\theta(c_0, y), \dots, \theta(c_n, y)$. Tập $D$ vô hạn, nên có một $y$ như vậy. Nhưng khi đó $\theta(x, y)$ có ít nhất $n + 1$ nghiệm, vô lý.
:::

@fig:morr-exchange minh họa định lý trong hai ví dụ. Trong một không gian vectơ, cho $c = \lambda a + \mu b$ thuộc bao tuyến tính của $a$ và $b$ nhưng không thuộc bao tuyến tính của $a$. Khi đó $\mu \neq 0$, nên $b = \mu^{-1}(c - \lambda a)$.

::: figure fig:morr-exchange {fig=f8-morr-exchange width=0.95}
Trái: các vectơ $a$, $b$ và $c = a + \frac{1}{2} b$. Vectơ $c$ không nằm trên đường thẳng sinh bởi $a$, nên $b = 2c - 2a$ thuộc bao tuyến tính của $a$ và $c$. Phải: một tập không có cấu trúc. Ở đây $\operatorname{acl}(A) = A$ với mỗi tập $A$, nên một phần tử được thêm vào bao đóng cùng với $b$ thì chính là $b$. Hình bên trái chỉ cho thấy các vô hướng thực.
:::

Định lý không còn đúng với các tập lớn hơn. Trong $\mathbb{C}^2$, cho $b = (s, t)$ và $c = (s, 0)$ với $s$ và $t$ độc lập đại số. Khi đó $c \in \operatorname{acl}(b)$ và $c \notin \operatorname{acl}(\emptyset)$, nhưng $b \notin \operatorname{acl}(c)$.

::: check chk:morr-strongly-minimal

1. Hợp của hai tập cực tiểu mạnh rời nhau có cực tiểu mạnh không? Tìm hạng và bậc của nó.
2. Cho $D$ là một tập cực tiểu mạnh và $f \colon D \to D'$ là một toàn ánh định nghĩa được có các thớ hữu hạn. Chỉ ra rằng $D'$ là cực tiểu mạnh.
3. Trong $(\mathbb{Z}, S)$, tìm $\operatorname{acl}(\{5\})$, và kiểm tra tính chất trao đổi với $A = \emptyset$, $b = 5$ và $c = 9$.
:::
