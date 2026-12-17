---
title: Bài tập
source: content/N6-measure/02-sigma-algebras/exercises.md
source_hash: "325b1a3a"
translator: agent
reviewed_by: ""
---

::: exercise exr:salg-two-sets {level=1}
Cho $X = \{1, 2, 3, 4, 5\}$, $A = \{1, 2, 3\}$ và $B = \{3, 4\}$. Hãy tìm các nguyên tử của $\{A, B\}$ và liệt kê mọi phần tử của $\sigma(\{A, B\})$. $\{1\}$ có phải là một phần tử không? $\{1, 2, 5\}$ thì sao?
:::

::: exercise exr:salg-which-families {level=1}
Cho $X = \{1, 2, 3, 4\}$. Với mỗi họ, hãy cho biết nó có phải là một π-hệ, một hệ Dynkin, một đại số hay không.

1. $\{\emptyset, \{1\}, \{2\}, \{1, 2\}\}$.
2. $\{\emptyset, X, \{1\}, \{2, 3, 4\}, \{1, 2\}, \{3, 4\}\}$.
3. $\{\emptyset, X, \{1, 2\}, \{3, 4\}, \{1, 3\}, \{2, 4\}\}$.
4. $\{\emptyset, X, \{1\}, \{2\}, \{1, 2\}, \{3, 4\}, \{2, 3, 4\}, \{1, 3, 4\}\}$.
:::

::: exercise exr:salg-three-sets {level=1}
Cho $\mu$ là một độ đo và $A$, $B$, $C$ là các tập đo được.

1. Nếu $A$, $B$, $C$ rời nhau với $\mu(A) = 0.2$, $\mu(B) = 0.3$ và $\mu(A \cup B \cup C) = 0.9$, hãy tìm $\mu(C)$ và $\mu(A \cup C)$.
2. Nếu mọi giá trị đều hữu hạn, chứng minh rằng $\mu(A \cup B \cup C) = \mu(A) + \mu(B) + \mu(C) - \mu(A \cap B) - \mu(A \cap C) - \mu(B \cap C) + \mu(A \cap B \cap C)$.
:::

::: exercise exr:salg-generators {level=2}
Chứng minh rằng mỗi họ sau sinh ra $\mathcal{B}(\mathbb{R})$:

1. các tập compact;
2. các khoảng $[a, b)$ với $a < b$ hữu tỉ.

Chứng minh rằng các đĩa mở sinh ra $\mathcal{B}(\mathbb{R}^2)$.
:::

::: exercise exr:salg-finite-or-uncountable {level=2}
Cho $\mathcal{A}$ là một σ-đại số vô hạn trên $X$.

1. Chứng minh rằng có một dãy các tập khác rỗng rời nhau $A_1, A_2, \dots$ trong $\mathcal{A}$. (Nếu một $E \in \mathcal{A}$ nào đó có $\{F \in \mathcal{A} : F \subseteq E\}$ vô hạn, hãy tách $E$ thành hai phần tử khác rỗng, trong đó một phần tử lại có vô hạn phần tử nằm dưới nó.)
2. Suy ra rằng $\mathcal{A}$ không đếm được. Vậy một σ-đại số hoặc hữu hạn hoặc không đếm được, và không σ-đại số nào có đúng $\aleph_0$ phần tử.
:::

::: exercise exr:salg-finitely-additive {level=2}
1. Trên $\mathcal{P}(\mathbb{N})$, đặt $\mu(E) = 0$ với $E$ hữu hạn và $\mu(E) = \infty$ với $E$ vô hạn. Chứng minh rằng $\mu$ cộng tính hữu hạn và không phải là một độ đo.
2. Trên đại số gồm các tập hữu hạn của $\mathbb{N}$ và phần bù của chúng, đặt $\nu(E) = 0$ với $E$ hữu hạn và $\nu(E) = 1$ với $E$ đối hữu hạn. Chứng minh rằng $\nu$ cộng tính hữu hạn nhưng không cộng tính đếm được.
:::

::: exercise exr:salg-countable-measure {level=2}
Cho $\mathcal{A}$ là σ-đại số gồm các tập con đếm được và đối đếm được của $\mathbb{R}$ (@ex:salg-examples). Đặt $\mu(E) = 0$ nếu $E$ đếm được và $\mu(E) = 1$ nếu $E^c$ đếm được. Chứng minh rằng $\mu$ là một độ đo. Nó có đầy đủ không?
:::

::: exercise exr:salg-dirac-completion {level=2}
Cho $\mu = \delta_0$ trên $\mathcal{B}(\mathbb{R})$. Hãy mô tả các tập không của $\mu$, chứng minh rằng $\mu$ không đầy đủ, và chứng minh rằng bổ sung của nó là $\delta_0$ trên mọi tập con của $\mathbb{R}$. Bạn có thể dùng sự kiện rằng có một tập con của $\mathbb{R}$ không phải là tập Borel.
:::

::: exercise exr:salg-restriction {level=2}
Cho $(X, \mathcal{A}, \mu)$ là một không gian độ đo và $E \in \mathcal{A}$.

1. Chứng minh rằng $\mu_E(A) = \mu(A \cap E)$ là một độ đo trên $\mathcal{A}$.
2. Chứng minh rằng $\mathcal{A}_E = \{A \cap E : A \in \mathcal{A}\}$ là một σ-đại số trên $E$, và nó gồm các phần tử của $\mathcal{A}$ nằm trong $E$.
3. Chứng minh rằng $\mu$ là σ-hữu hạn khi và chỉ khi $X$ là hợp của các tập tăng $X_n \in \mathcal{A}$ với $\mu(X_n) < \infty$.
:::

::: exercise exr:salg-compute {level=2 compute=true}
Hãy dùng gói `examples/N6/sigma` của @alg:salg-generate, hoặc chương trình của riêng bạn. Chọn $m$ tập con ngẫu nhiên của $X = \{0, \dots, 9\}$, đặt mỗi điểm vào mỗi tập với xác suất $\frac12$.

1. Với $m = 1, \dots, 6$, hãy tìm số nguyên tử trung bình qua $10\,000$ lần thử.
2. Chứng minh rằng số nguyên tử kỳ vọng là $2^m \left(1 - (1 - 2^{-m})^{10}\right)$, và so sánh.
3. Với $m = 6$, $\sigma$ của họ bằng toàn bộ tập lũy thừa thường xuyên đến mức nào?
:::

::: exercise exr:salg-lean {level=2 lean=true}
Trong Lean với Mathlib, `Measure.dirac a` là độ đo Dirac $\delta_a$ trên một không gian đo được. Hãy chứng minh:

1. `Measure.dirac a s = 1` mỗi khi `a ∈ s`, với mọi tập `s`;
2. `Measure.dirac a s = 0` mỗi khi `s` đo được và `a ∉ s`;
3. phần 1 của @thm:salg-continuity, cho một độ đo `μ` và một dãy tăng các tập `A : ℕ → Set α`, dưới dạng một phát biểu về `Filter.Tendsto`.
:::

::: exercise exr:salg-limits-of-sets {level=3}
Cho $(X, \mathcal{A}, \mu)$ là một không gian độ đo và $E_1, E_2, \dots \in \mathcal{A}$. Đặt $\limsup E_n = \bigcap_n \bigcup_{k \ge n} E_k$ và $\liminf E_n = \bigcup_n \bigcap_{k \ge n} E_k$.

1. Chứng minh rằng $\mu(\liminf E_n) \le \liminf \mu(E_n)$.
2. Nếu $\mu(X) < \infty$, chứng minh rằng $\limsup \mu(E_n) \le \mu(\limsup E_n)$. Hãy cho một ví dụ với $\mu(X) = \infty$ mà ở đó điều này sai.
3. Nếu $\sum_n \mu(E_n) < \infty$, chứng minh rằng $\mu(\limsup E_n) = 0$: hầu hết mọi điểm chỉ nằm trong hữu hạn tập $E_n$.
:::

::: exercise exr:salg-completion-sandwich {level=3}
Cho $(X, \mathcal{A}, \mu)$ là một không gian độ đo với bổ sung $(X, \overline{\mathcal{A}}, \bar\mu)$. Chứng minh rằng $E \in \overline{\mathcal{A}}$ khi và chỉ khi có $A, B \in \mathcal{A}$ với $A \subseteq E \subseteq B$ và $\mu(B \setminus A) = 0$, và khi đó $\bar\mu(E) = \mu(A) = \mu(B)$.
:::

::: exercise exr:salg-monotone-class {level=3}
Một họ $\mathcal{M}$ các tập con của $X$ là một lớp đơn điệu nếu nó chứa hợp của mỗi dãy tăng và giao của mỗi dãy giảm các phần tử của nó. Cho $\mathcal{A}_0$ là một đại số trên $X$.

1. Chứng minh rằng một lớp đơn điệu đồng thời là một đại số thì là một σ-đại số.
2. Cho $\mathcal{M}$ là lớp đơn điệu nhỏ nhất chứa $\mathcal{A}_0$. Bằng hai bước của chứng minh @thm:salg-pi-lambda, hãy chứng minh rằng $\mathcal{M}$ là một đại số.
3. Kết luận rằng $\mathcal{M} = \sigma(\mathcal{A}_0)$. Đây là định lý lớp đơn điệu.
:::

::: exercise exr:salg-four-points {level=3}
Cho $X = \{1, 2, 3, 4\}$.

1. Hãy tìm hai độ đo xác suất khác nhau trên $\mathcal{P}(X)$ bằng nhau trên $\{1, 2\}$ và $\{1, 3\}$. Hai tập này có sinh ra $\mathcal{P}(X)$ không?
2. Chứng minh rằng hai độ đo xác suất bằng nhau trên $\{1, 2\}$, $\{1, 3\}$ và $\{1\}$ thì bằng nhau.
3. Cho $\mu$ và $\nu$ là độ đo đếm và hai lần độ đo đếm trên $\mathcal{P}(\mathbb{Q})$. Chứng minh rằng chúng bằng nhau trên π-hệ gồm các tập $(a, b] \cap \mathbb{Q}$ với $a < b$, π-hệ này sinh ra $\mathcal{P}(\mathbb{Q})$. Giả thiết nào của @prop:salg-sigma-finite-uniqueness không thỏa mãn?
:::

::: exercise exr:salg-translation {level=3}
Cho $\mu$ là một độ đo trên $\mathcal{B}(\mathbb{R})$ với $\mu((0, 1]) = 1$ và bất biến qua phép tịnh tiến: $\mu(B + x) = \mu(B)$ với mọi tập Borel $B$ và $x \in \mathbb{R}$.

1. Chứng minh rằng $\mu((0, \frac1q]) = \frac1q$ với mỗi số nguyên $q \ge 1$, và $\mu((a, b]) = b - a$ với $a < b$ hữu tỉ.
2. Bằng @thm:salg-continuity, chứng minh rằng $\mu((a, b]) = b - a$ với mọi $a < b$.
3. Kết luận rằng có nhiều nhất một độ đo như vậy.
:::

::: exercise exr:salg-borel-1898 {level=4 source=borel1898}
Trong các bài giảng năm 1898, Borel nói ông sẽ đo những tập nào của $[0, 1]$. Đó là các khoảng và các tập đạt được từ chúng bằng hai phép toán. Phép thứ nhất là hợp của đếm được các tập rời nhau, với tổng các độ đo của chúng. Phép thứ hai là hiệu $E \setminus F$ của hai tập với $F \subseteq E$, với hiệu các độ đo của chúng. Hãy đọc đoạn văn ấy. Bằng @thm:salg-pi-lambda, chứng minh rằng họ nhỏ nhất các tập con của $[0, 1]$ chứa các khoảng và đóng với hai phép toán này là $\mathcal{B}([0, 1])$. Borel còn phải chứng minh điều gì để biết rằng độ đo của ông được định nghĩa đúng đắn?
:::

::: exercise exr:salg-dynkin-1961 {level=4 source=dynkin1961}
Cuốn sách của Dynkin về các quá trình Markov dùng các hệ tập chứa $X$ và đóng với các hiệu thực sự $B \setminus A$ với $A \subseteq B$ và với hợp của các dãy tăng. Chứng minh rằng đây chính xác là các hệ Dynkin của @def:salg-dynkin. Sau đó hãy phát biểu định lý π-λ theo ngôn ngữ của ông, và điều chỉnh chứng minh của @thm:salg-pi-lambda cho phù hợp.
:::
