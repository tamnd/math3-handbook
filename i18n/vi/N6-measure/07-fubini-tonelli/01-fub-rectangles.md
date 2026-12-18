---
title: Hình chữ nhật và lát cắt
source: content/N6-measure/07-fubini-tonelli/01-fub-rectangles.md
source_hash: "a0f71be1"
translator: agent
reviewed_by: ""
---

Trong chương này $(X, \mathcal{A}, \mu)$ và $(Y, \mathcal{B}, \nu)$ là các không gian độ đo. Trên $X \times Y$ các tập đơn giản nhất là các hình chữ nhật $A \times B$, và diện tích của một hình chữ nhật nên là $\mu(A) \nu(B)$.

## σ-đại số tích

::: definition def:fub-product-sigma (σ-đại số tích)
Một **hình chữ nhật đo được** là một tập $A \times B$ với $A \in \mathcal{A}$ và $B \in \mathcal{B}$. **σ-đại số tích** $\mathcal{A} \otimes \mathcal{B}$ là σ-đại số trên $X \times Y$ sinh bởi các hình chữ nhật đo được.
:::

Các hình chữ nhật dễ làm việc, như @fig:fub-rectangles chỉ ra. Giao của hai hình chữ nhật là một hình chữ nhật,
$$ (A \times B) \cap (A' \times B') = (A \cap A') \times (B \cap B') , $$
nên các hình chữ nhật tạo thành một π-hệ. Phần bù của một hình chữ nhật là hợp rời của hai hình chữ nhật,
$$ (X \times Y) \setminus (A \times B) = \big((X \setminus A) \times Y\big) \cup \big(A \times (Y \setminus B)\big) . $$
Vậy các hợp rời hữu hạn của hình chữ nhật tạo thành một đại số (@exr:fub-rectangle-algebra).

::: figure fig:fub-rectangles {fig=n6-fub-rectangles width=0.95}
Trái: các hình chữ nhật $[0, 2] \times [0, 1.2]$ và $[1.2, 3] \times [0.6, 1.8]$. Hợp của chúng được cắt thành ba hình chữ nhật rời nhau, với các diện tích $1.44 + 1.44 + 1.2$ có tổng $4.08 = 2.4 + 2.16 - 0.48$. Phải: trong hình vuông $X \times Y = [0, 3]^2$, phần bù của $A \times B = [1, 2]^2$ là hợp rời của $(X \setminus A) \times Y$, tô một màu, và $A \times (Y \setminus B)$, tô màu kia.
:::

Với đường thẳng và mặt phẳng, σ-đại số tích là σ-đại số quen thuộc.

::: proposition prop:fub-borel-plane
Các tập Borel của $\mathbb{R}^2$ là các tập của $\mathcal{B}(\mathbb{R}) \otimes \mathcal{B}(\mathbb{R})$. Tương tự, $\mathcal{B}(\mathbb{R}^{j + k}) = \mathcal{B}(\mathbb{R}^j) \otimes \mathcal{B}(\mathbb{R}^k)$.
:::

::: proof
Mỗi tập mở của $\mathbb{R}^2$ là một hợp đếm được các hộp mở $(a, b) \times (c, d)$ có các đỉnh hữu tỉ. Các hộp này là hình chữ nhật của các tập Borel, nên mỗi tập mở, rồi mỗi tập Borel, nằm trong tích. Ngược lại, phép chiếu $p(x, y) = x$ liên tục, nên $A \times \mathbb{R} = p^{-1}(A)$ là một tập Borel khi $A$ là tập Borel (@prop:mfn-continuous-borel). Tương tự $\mathbb{R} \times B$ là một tập Borel, và $A \times B = (A \times \mathbb{R}) \cap (\mathbb{R} \times B)$ cũng vậy. Vậy các phần tử sinh của tích là các tập Borel. Chứng minh cho $\mathbb{R}^{j + k}$ cũng như vậy.
:::

## Lát cắt

Để cắt một tập bằng một đường thẳng đứng, ta cố định $x$ và giữ các điểm $y$ với $(x, y) \in E$.

::: definition def:fub-section (Lát cắt)
Cho $E \subseteq X \times Y$, $x \in X$ và $y \in Y$. Các **lát cắt của tập hợp** $E$ tại $x$ và tại $y$ là
$$ E_x = \{ y \in Y : (x, y) \in E \}, \qquad E^y = \{ x \in X : (x, y) \in E \} . $$
Với một hàm $f$ trên $X \times Y$, các lát cắt là $f_x(y) = f(x, y)$ và $f^y(x) = f(x, y)$.
:::

Vậy $E_x$ là một tập con của $Y$ và $E^y$ là một tập con của $X$, như @fig:fub-sections chỉ ra. Lát cắt của một hình chữ nhật thì dễ: $(A \times B)_x$ là $B$ khi $x \in A$ và là tập rỗng khi $x \notin A$.

::: figure fig:fub-sections {fig=n6-fub-sections width=0.95}
Trái: một miền $E$ nằm giữa hai đồ thị. Lát cắt thẳng đứng $E_x$ của nó tại $x = 1.6$ là một khoảng, được vẽ lại trên trục $y$. Lát cắt nằm ngang $E^y$ của nó tại $y = 0.8$ là hai khoảng, bị cắt bởi chỗ gồ của đường cong dưới, và được vẽ lại trên trục $x$. Phải: hình chữ nhật $A \times B$ với $A = [0.4, 1] \cup [1.4, 1.9]$ và $B = [0.5, 1.3]$. Mỗi lát cắt thẳng đứng là $B$ hoặc rỗng, và mỗi lát cắt nằm ngang là $A$ hoặc rỗng.
:::

::: proposition prop:fub-sections
Nếu $E \in \mathcal{A} \otimes \mathcal{B}$, thì $E_x \in \mathcal{B}$ với mọi $x \in X$ và $E^y \in \mathcal{A}$ với mọi $y \in Y$. Nếu $f : X \times Y \to \overline{\mathbb{R}}$ là $\mathcal{A} \otimes \mathcal{B}$-đo được, thì mọi $f_x$ là $\mathcal{B}$-đo được và mọi $f^y$ là $\mathcal{A}$-đo được.
:::

::: proof
Cố định $x$, và gọi $\mathcal{G}$ là họ các tập $E \subseteq X \times Y$ với $E_x \in \mathcal{B}$. Nó chứa mọi hình chữ nhật. Nó là một σ-đại số, vì lát cắt giao hoán với phần bù và với hợp:
$$ \big((X \times Y) \setminus E\big)_x = Y \setminus E_x, \qquad \Big(\bigcup_n E_n\Big)_x = \bigcup_n (E_n)_x . $$
Vậy $\mathcal{G}$ chứa $\mathcal{A} \otimes \mathcal{B}$. Với một hàm, $\{f_x > t\} = \{f > t\}_x$, tập này nằm trong $\mathcal{B}$. Chứng minh cho $E^y$ và $f^y$ cũng như vậy.
:::

Chứng minh này là một trường hợp của một phương pháp hay gặp: để chỉ ra rằng mọi tập của một σ-đại số có một tính chất, hãy chỉ ra rằng các tập có tính chất đó tạo thành một σ-đại số chứa các phần tử sinh.

::: check chk:fub-rectangles
1. Tìm các lát cắt $E_x$ và $E^y$ của tam giác $E = \{(x, y) : 0 \le y \le x \le 1\}$.
2. Chỉ ra rằng đường chéo $\{(x, x) : x \in \mathbb{R}\}$ nằm trong $\mathcal{B}(\mathbb{R}) \otimes \mathcal{B}(\mathbb{R})$.
3. Cho $f(x, y) = \mathbf{1}_{\mathbb{Q}}(x - y)$. Hàm $f$ có đo được Borel trên $\mathbb{R}^2$ không? Các lát cắt $f_x$ của nó là gì?
:::
