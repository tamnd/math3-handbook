---
title: Tập không và bổ sung
source: content/N6-measure/02-sigma-algebras/04-salg-complete.md
source_hash: "94f44f08"
translator: agent
reviewed_by: ""
---

Các tập có độ đo không không làm thay đổi tích phân, và nhiều định lý của cuốn sách này đúng "trừ trên một tập có độ đo không". Mục này định nghĩa các tập như vậy cho một độ đo bất kỳ và đặt ra một câu hỏi nghe có vẻ vô hại: một tập con của một tập có độ đo không có đo được không? Câu trả lời có thể là không, và bổ sung của một độ đo sửa chữa điều này.

## Tập không

N3 gọi một tập số thực là một [[measure-zero|tập có độ đo không]] nếu nó nằm trong các hợp của những khoảng có tổng độ dài nhỏ tùy ý (@def:leb-measure-zero). Với một độ đo tổng quát, ta dùng chính độ đo ấy.

::: definition def:salg-null-set (Tập không của một độ đo)
Cho $(X, \mathcal{A}, \mu)$ là một không gian độ đo. Một tập $Z \in \mathcal{A}$ với $\mu(Z) = 0$ là một **tập không của độ đo** $\mu$, hay một tập $\mu$-không. Một tính chất của các điểm của $X$ đúng $\mu$-hầu khắp nơi, viết là $\mu$-h.k.n., nếu tập các điểm mà tại đó nó không đúng nằm trong một tập $\mu$-không.
:::

Với độ đo Lebesgue, đây chính là [[almost-everywhere|hầu khắp nơi]] của N3 (@def:leb-almost-everywhere). Theo phần 3 của @prop:salg-subadditive, một hợp đếm được các tập không là một tập không, nên đếm được các tính chất, mỗi tính chất đúng h.k.n., thì cùng nhau đúng h.k.n. Với độ đo Dirac $\delta_a$, một tập là tập không khi và chỉ khi nó không chứa $a$, và một tính chất đúng $\delta_a$-h.k.n. khi và chỉ khi nó đúng tại $a$. Với độ đo đếm, chỉ có tập rỗng là tập không.

Định nghĩa nói "nằm trong một tập không", vì tập mà tại đó một tính chất không đúng có thể không đo được. Ví dụ tiếp theo cho thấy điều này trên ba điểm.

## Độ đo đầy đủ

::: definition def:salg-complete (Độ đo đầy đủ)
Một không gian độ đo $(X, \mathcal{A}, \mu)$, và độ đo $\mu$, là một **độ đo đầy đủ** nếu mọi tập con của một tập $\mu$-không đều thuộc $\mathcal{A}$.
:::

Khi đó một tập con $N$ của một tập không $Z$ cũng có độ đo $0$, vì $\mu(N) \le \mu(Z) = 0$. Mọi độ đo trên một tập lũy thừa đều đầy đủ, vì mọi tập đều đo được.

::: example ex:salg-not-complete (Một độ đo không đầy đủ)
Cho $X = \{1, 2, 3\}$ với σ-đại số $\mathcal{A} = \{\emptyset, \{1\}, \{2, 3\}, X\}$, gồm các hợp của các ô $\{1\}$ và $\{2, 3\}$, và cho $\mu = \delta_1$. Tập $\{2, 3\}$ là tập không, nhưng tập con $\{2\}$ của nó không thuộc $\mathcal{A}$. Vậy $\mu$ không đầy đủ. Hàm $f$ với $f(1) = f(2) = 0$ và $f(3) = 1$ bằng $0$ hầu khắp nơi, vậy mà tập $\{f = 0\} = \{1, 2\}$ lại không đo được.
:::

Đây chính là chỗ vướng. Trong Chương 4, một hàm là đo được khi các tập $\{f > t\}$ của nó đo được. Nếu $f$ đo được và $g = f$ hầu khắp nơi, ta muốn $g$ cũng đo được. Điều này đúng với một độ đo đầy đủ, và sai với $\mu$ ở trên.

## Bổ sung

Cách sửa là thêm vào mọi tập con của một tập không, và mọi tập khác một tập đo được bởi một tập con như vậy, như trong @fig:salg-completion.

::: figure fig:salg-completion {fig=n6-salg-completion width=0.7}
Một tập đo được $A$ và một tập không $Z$, vẽ thành một đường cong mảnh. Phần được đánh dấu $N$ của đường cong có thể không đo được. Bổ sung thêm vào tập $A \cup N$ và gán cho nó độ đo $\mu(A)$.
:::

::: theorem thm:salg-completion (Bổ sung của một độ đo)
Cho $(X, \mathcal{A}, \mu)$ là một không gian độ đo. Gọi $\overline{\mathcal{A}}$ là họ các tập $A \cup N$ với $A \in \mathcal{A}$ và $N \subseteq Z$ cho một tập $\mu$-không $Z$ nào đó. Khi đó

1. $\overline{\mathcal{A}}$ là một σ-đại số chứa $\mathcal{A}$;
2. $\bar\mu(A \cup N) = \mu(A)$ xác định một hàm trên $\overline{\mathcal{A}}$, tức là giá trị không phụ thuộc vào cách chọn $A$ và $N$;
3. $\bar\mu$ là một độ đo đầy đủ trên $\overline{\mathcal{A}}$ và bằng $\mu$ trên $\mathcal{A}$;
4. nếu $\nu$ là một độ đo đầy đủ trên một σ-đại số $\mathcal{B} \supseteq \mathcal{A}$ và bằng $\mu$ trên $\mathcal{A}$ thì $\overline{\mathcal{A}} \subseteq \mathcal{B}$ và $\nu = \bar\mu$ trên $\overline{\mathcal{A}}$.
:::

::: proof
1. Mỗi $A \in \mathcal{A}$ là $A \cup \emptyset$, nên $\mathcal{A} \subseteq \overline{\mathcal{A}}$, và $X \in \overline{\mathcal{A}}$. Cho $E = A \cup N$ với $N \subseteq Z$. Khi đó
$$ E^c = A^c \cap N^c = (A^c \cap Z^c) \cup (A^c \cap Z \cap N^c) . $$
Tập thứ nhất thuộc $\mathcal{A}$ và tập thứ hai nằm trong $Z$, nên $E^c \in \overline{\mathcal{A}}$. Cho $E_n = A_n \cup N_n$ với $N_n \subseteq Z_n$ và $\mu(Z_n) = 0$. Khi đó $\bigcup_n E_n = \bigcup_n A_n \cup \bigcup_n N_n$, và $\bigcup_n N_n$ nằm trong $\bigcup_n Z_n$, là một tập không theo phần 3 của @prop:salg-subadditive. Vậy $\bigcup_n E_n \in \overline{\mathcal{A}}$.
2. Cho $A \cup N = A' \cup N'$ với các tập không $Z \supseteq N$ và $Z' \supseteq N'$. Khi đó $A \subseteq A' \cup N' \subseteq A' \cup Z'$, nên $\mu(A) \le \mu(A') + \mu(Z') = \mu(A')$. Tương tự, $\mu(A') \le \mu(A)$.
3. Ta có $\bar\mu(\emptyset) = \mu(\emptyset) = 0$ và $\bar\mu = \mu$ trên $\mathcal{A}$. Cho các $E_n = A_n \cup N_n$ rời nhau. Khi đó các $A_n$ rời nhau, và theo phần 2,
$$ \bar\mu\left(\bigcup_n E_n\right) = \mu\left(\bigcup_n A_n\right) = \sum_n \mu(A_n) = \sum_n \bar\mu(E_n) . $$
Vậy $\bar\mu$ là một độ đo. Để chứng minh tính đầy đủ, cho $S \subseteq E = A \cup N$ với $\bar\mu(E) = 0$, và $N \subseteq Z$. Khi đó $\mu(A) = 0$, nên $A \cup Z$ là một tập $\mu$-không chứa $S$. Vậy $S = \emptyset \cup S$ thuộc $\overline{\mathcal{A}}$.
4. Cho $A \cup N \in \overline{\mathcal{A}}$ với $N \subseteq Z$. Khi đó $\nu(Z) = \mu(Z) = 0$, và $\nu$ đầy đủ, nên $N \in \mathcal{B}$ và $\nu(N) = 0$. Vậy $A \cup N \in \mathcal{B}$, và $\mu(A) = \nu(A) \le \nu(A \cup N) \le \nu(A) + \nu(N) = \mu(A)$.
:::

Không gian độ đo $(X, \overline{\mathcal{A}}, \bar\mu)$, và độ đo $\bar\mu$, là **bổ sung của độ đo** $\mu$. Theo phần 4, nó là độ đo đầy đủ nhỏ nhất mở rộng $\mu$. Trong @ex:salg-not-complete, bổ sung thêm vào $\{2\}$ và $\{3\}$, nên $\overline{\mathcal{A}}$ là tập lũy thừa của $\{1, 2, 3\}$ và $\bar\mu = \delta_1$ trên mọi tập con.

Bổ sung có quan trọng đối với những độ đo mà ta quan tâm không? Chương 3 xây dựng độ đo Lebesgue $m$ trên các tập Borel của $\mathbb{R}$ và chứng minh rằng tập Cantor $K$ có độ đo $0$ và có nhiều điểm bằng $\mathbb{R}$. Khi đó $K$ có nhiều tập con hơn số điểm của $\mathbb{R}$ (@thm:cantor-power-set), trong khi chỉ có continuum tập Borel, như đã phát biểu trong @sec:salg-generated. Vậy có một tập con của $K$ không phải là tập Borel, và $m$ trên $\mathcal{B}(\mathbb{R})$ không đầy đủ. Bổ sung của nó là độ đo Lebesgue trên các tập đo được Lebesgue, và Chương 3 gặp nó dưới dạng này.

::: check chk:salg-complete
1. Cho $\mu = \delta_0$ trên $\mathcal{B}(\mathbb{R})$. Những tập Borel nào là tập không? $x^2 > 0$ có đúng $\mu$-h.k.n. không? Còn $x^2 \ge 0$ thì sao?
2. Cho $X = \{1, 2, 3, 4\}$, $\mathcal{A} = \{\emptyset, \{1, 2\}, \{3, 4\}, X\}$ và $\mu(\{1, 2\}) = 0$, $\mu(\{3, 4\}) = 1$. Hãy liệt kê $\overline{\mathcal{A}}$.
3. Chứng minh rằng một không gian độ đo là đầy đủ khi và chỉ khi $\overline{\mathcal{A}} = \mathcal{A}$.
:::
