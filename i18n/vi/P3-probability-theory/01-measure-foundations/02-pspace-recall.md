---
title: Nhắc lại về không gian xác suất
source: content/P3-probability-theory/01-measure-foundations/02-pspace-recall.md
source_hash: "850ad90b"
translator: agent
reviewed_by: ""
---

P1, @thm:rv-uniqueness đã nói rằng một phân phối trên đường thẳng được xác định bởi hàm phân phối của nó. Hàm này chỉ cho xác suất của các nửa đường thẳng $(-\infty, x]$, còn phân phối cho xác suất của mọi tập Borel. Vì sao các nửa đường thẳng là đủ? Một ví dụ nhỏ cho thấy điều này cần có lý do.

::: example ex:pspace-two-sets (Hai tập không xác định được một xác suất)
Cho $\Omega = \{1, 2, 3, 4\}$ với mọi tập con đều là biến cố. Gọi $\mathbb{P}$ là xác suất đều, và cho $\mathbb{Q}$ gán khối lượng $\frac12$ cho mỗi điểm $1$ và $4$ và không gán gì cho $2$ và $3$. Hai tập $\{1, 2\}$ và $\{1, 3\}$ sinh ra mọi tập con của $\Omega$: giao của chúng là $\{1\}$, và nhờ phần bù và phép hợp ta được từng điểm. Thế nhưng
$$ \mathbb{P}(\{1, 2\}) = \mathbb{Q}(\{1, 2\}) = \tfrac12 , \qquad \mathbb{P}(\{1, 3\}) = \mathbb{Q}(\{1, 3\}) = \tfrac12 , $$
trong khi $\mathbb{P}(\{1\}) = \frac14$ và $\mathbb{Q}(\{1\}) = \frac12$. Hai xác suất trùng nhau trên một họ sinh ra σ-đại số, nhưng chúng khác nhau.
:::

Họ $\{ \{1, 2\}, \{1, 3\} \}$ không đóng với phép giao, và đó chính là chỗ hỏng. Các nửa đường thẳng thì đóng với phép giao, vì $(-\infty, x] \cap (-\infty, y] = (-\infty, \min(x, y)]$. Mục này nhắc lại các kết quả của N6 biến nhận xét đó thành một chứng minh. Trước hết, mục này nhắc lại chính không gian xác suất, cùng với các biến cố không đáng kể của nó.

## Không gian xác suất và biến cố không đáng kể

Một không gian xác suất $(\Omega, \mathcal{F}, \mathbb{P})$ gồm một tập $\Omega$, một [[sigma-algebra]] $\mathcal{F}$ các tập con của $\Omega$ và một hàm cộng tính đếm được $\mathbb{P} \colon \mathcal{F} \to [0, 1]$ với $\mathbb{P}(\Omega) = 1$ (P1, @def:probability-space). Theo ngôn ngữ của N6, đó là một không gian độ đo có tổng khối lượng $1$. Mọi kết quả của N6 về không gian độ đo đều áp dụng được cho nó, và cuốn sách gọi chúng theo tên khi dùng.

Một biến cố $N$ với $\mathbb{P}(N) = 0$ là một *biến cố không đáng kể*. Một tính chất của các kết quả đúng *hầu chắc chắn*, viết tắt là h.c.c., nếu tập các kết quả mà tại đó tính chất không đúng được chứa trong một biến cố không đáng kể. Đây là khái niệm “hầu khắp nơi” của N6, và của N3 với độ đo Lebesgue ([[almost-everywhere]]), nói theo ngôn ngữ xác suất. Trong @ex:pspace-first-head-even, mặt ngửa xuất hiện hầu chắc chắn: dãy toàn số không là kết quả duy nhất không có mặt ngửa, và nó là một biến cố không đáng kể.

Định nghĩa nói “được chứa trong một biến cố không đáng kể”, chứ không nói “là một biến cố không đáng kể”. Tập mà tại đó một tính chất không đúng không nhất thiết là một biến cố. Chẳng hạn, lấy hai biến ngẫu nhiên $X$ và $Y$ với $X = Y$ h.c.c., rồi thay đổi $Y$ trên một tập con của một biến cố không đáng kể mà bản thân tập con đó không phải là biến cố. Khi đó $Y$ mới có thể không còn đo được. Phép bổ sung đầy đủ loại bỏ phiền toái này. Nó thêm vào $\mathcal{F}$ mọi tập con của các biến cố không đáng kể.

::: proposition prop:pspace-complete (Bổ sung đầy đủ của một không gian xác suất)
Cho $(\Omega, \mathcal{F}, \mathbb{P})$ là một không gian xác suất, và gọi $\mathcal{N}$ là họ các tập con của các biến cố không đáng kể. Gọi $\bar{\mathcal{F}}$ là họ các tập $A \cup M$ với $A \in \mathcal{F}$ và $M \in \mathcal{N}$, và đặt $\bar{\mathbb{P}}(A \cup M) = \mathbb{P}(A)$. Khi đó:

1. $\bar{\mathcal{F}}$ là một σ-đại số chứa $\mathcal{F}$ và $\mathcal{N}$;
2. $\bar{\mathbb{P}}$ được định nghĩa đúng đắn, và nó là một xác suất trên $\bar{\mathcal{F}}$ mở rộng $\mathbb{P}$;
3. mọi tập con của một tập $\bar{\mathbb{P}}$-không đáng kể đều thuộc $\bar{\mathcal{F}}$, và $\bar{\mathbb{P}}$ là xác suất duy nhất trên $\bar{\mathcal{F}}$ mở rộng $\mathbb{P}$.
:::

::: proof
Mỗi $M \in \mathcal{N}$ nằm trong một biến cố không đáng kể $N$. Một hợp đếm được các tập $A_k \cup M_k$ là $(\bigcup A_k) \cup (\bigcup M_k)$, và $\bigcup M_k$ nằm trong biến cố không đáng kể $\bigcup N_k$. Với phần bù, khi $M \subseteq N$,
$$ (A \cup M)^c = (A^c \cap N^c) \cup (A^c \cap N \cap M^c) , $$
trong đó $A^c \cap N^c \in \mathcal{F}$ và $A^c \cap N \cap M^c \subseteq N$. Điều này chứng minh phần 1.

Nếu $A \cup M = A' \cup M'$, với $M \subseteq N$ và $M' \subseteq N'$, thì $A$ và $A'$ chỉ khác nhau bên trong $N \cup N'$. Vậy $|\mathbb{P}(A) - \mathbb{P}(A')| \le \mathbb{P}(N \cup N') = 0$, và $\bar{\mathbb{P}}$ được định nghĩa đúng đắn. Nếu các tập $A_k \cup M_k$ rời nhau thì các $A_k$ cũng rời nhau, và $\bar{\mathbb{P}}(\bigcup (A_k \cup M_k)) = \mathbb{P}(\bigcup A_k) = \sum \mathbb{P}(A_k)$. Điều này chứng minh phần 2.

Một tập $\bar{\mathbb{P}}$-không đáng kể $A \cup M$ có $\mathbb{P}(A) = 0$, nên nó nằm trong biến cố không đáng kể $A \cup N$, và các tập con của nó thuộc $\mathcal{N}$. Mọi mở rộng $\mathbb{Q}$ của $\mathbb{P}$ đều có $\mathbb{P}(A) \le \mathbb{Q}(A \cup M) \le \mathbb{P}(A \cup N) = \mathbb{P}(A)$. Điều này chứng minh phần 3.
:::

Bổ sung đầy đủ của các tập Borel của $[0, 1]$ theo $\lambda$ là σ-đại số các tập đo được Lebesgue. Nó lớn hơn nhiều. Vì [[cantor-set]] $K$ có độ đo $0$ và có nhiều điểm như $[0, 1]$, nó có $2^{\mathfrak{c}}$ tập con, và tất cả các tập con đó đều đo được Lebesgue. Chỉ có $\mathfrak{c}$ tập Borel, nên phần lớn các tập con của $K$ không phải là tập Borel. Phần lớn cuốn sách làm việc trên một không gian có thể đầy đủ hoặc không. Các kết quả không thay đổi, vì một biến cố và phiên bản của nó trong bổ sung đầy đủ chỉ sai khác nhau một tập không đáng kể. Chương 13 cần một không gian đầy đủ ở một chỗ, và sẽ nói rõ điều đó tại chỗ ấy.

## Định lý π-λ

Một họ $\mathcal{P}$ các tập con của $\Omega$ là một *π-hệ* nếu nó đóng với phép giao hữu hạn. Một họ $\mathcal{L}$ là một *λ-hệ*, hay hệ Dynkin, nếu nó chứa $\Omega$, chứa $B \setminus A$ mỗi khi nó chứa các tập $A \subseteq B$, và chứa hợp của mỗi dãy tăng các tập của nó. Hai thuật ngữ này lấy từ N6, Mục 2.5, và định lý π-λ của N6 (@thm:salg-pi-lambda) nối chúng với nhau: nếu một λ-hệ chứa một π-hệ $\mathcal{P}$ thì nó chứa σ-đại số $\sigma(\mathcal{P})$ sinh bởi $\mathcal{P}$.

Một xác suất cho ta ngay một λ-hệ: các biến cố mà trên đó hai xác suất trùng nhau. Các quy tắc cho $B \setminus A$ và cho hợp tăng chính là quy tắc $\mathbb{P}(B \setminus A) = \mathbb{P}(B) - \mathbb{P}(A)$ và tính liên tục của xác suất (P1, @thm:continuity-of-probability). Đó là toàn bộ chứng minh của định lý tiếp theo, dạng của N6, @thm:salg-uniqueness mà cuốn sách dùng.

::: theorem thm:pspace-law-unique (Một xác suất được xác định bởi giá trị trên một π-hệ)
Cho $\mu$ và $\nu$ là các xác suất trên một không gian đo được $(E, \mathcal{E})$, và cho $\mathcal{P}$ là một π-hệ với $\sigma(\mathcal{P}) = \mathcal{E}$. Nếu $\mu(A) = \nu(A)$ với mọi $A \in \mathcal{P}$ thì $\mu = \nu$ trên $\mathcal{E}$. Nói riêng:

1. hai xác suất trên các tập Borel của $\mathbb{R}$ có cùng hàm phân phối thì bằng nhau;
2. hai xác suất trên các tập Borel của $\mathbb{R}^n$ có cùng hàm phân phối đồng thời thì bằng nhau;
3. hai xác suất trên σ-đại số tích của $\{0, 1\}^{\mathbb{N}}$ trùng nhau trên các tập trụ thì bằng nhau.
:::

::: proof
Đặt $\mathcal{L} = \{ A \in \mathcal{E} : \mu(A) = \nu(A) \}$. Họ này chứa $E$, vì cả hai xác suất đều có khối lượng $1$. Nếu $A \subseteq B$ thuộc $\mathcal{L}$ thì $\mu(B \setminus A) = \mu(B) - \mu(A) = \nu(B) - \nu(A) = \nu(B \setminus A)$. Nếu $A_1 \subseteq A_2 \subseteq \cdots$ thuộc $\mathcal{L}$ thì theo tính liên tục, $\mu(\bigcup A_k) = \lim \mu(A_k) = \lim \nu(A_k) = \nu(\bigcup A_k)$. Vậy $\mathcal{L}$ là một λ-hệ chứa $\mathcal{P}$, và theo định lý π-λ nó chứa $\sigma(\mathcal{P}) = \mathcal{E}$.

Với phần 1, các nửa đường thẳng $(-\infty, x]$ cùng với $\emptyset$ tạo thành một π-hệ. Chúng sinh ra các tập Borel của $\mathbb{R}$: từ chúng ta được $(a, b] = (-\infty, b] \setminus (-\infty, a]$, khoảng mở $(a, b)$ là hợp của các $(a, b - \frac1k]$, và mỗi tập mở là một hợp đếm được các khoảng mở có đầu mút hữu tỉ. Phần 2 cũng vậy, với các tập $(-\infty, x_1] \times \cdots \times (-\infty, x_n]$, đóng với phép giao bằng cách lấy $x_i$ nhỏ hơn ở mỗi tọa độ. Với phần 3, các tập trụ của @eq:pspace-cylinder cùng với $\emptyset$ tạo thành một π-hệ, vì hai tập trụ hoặc rời nhau hoặc lồng nhau, và theo định nghĩa chúng sinh ra σ-đại số tích.
:::

Chứng minh không dùng việc các độ đo có khối lượng $1$, mà chỉ dùng việc chúng hữu hạn và trùng nhau trên $E$. @exr:pspace-intervals yêu cầu dạng với các khoảng $(a, b]$. Định lý này là lý do một xác suất thường chỉ được cho trên một họ nhỏ các tập. Hàm phân phối, hàm phân phối đồng thời và xác suất của các tập trụ là những họ như vậy.

::: example ex:pspace-law-from-halflines (Một phân phối xác định từ các nửa đường thẳng)
Cho $U$ có phân phối đều trên $(0, 1)$, và đặt $X = -\ln U$. Khi đó $\mathbb{P}(X \le x) = \mathbb{P}(U \ge e^{-x}) = 1 - e^{-x}$ với $x \ge 0$, và bằng $0$ với $x < 0$. Đây là hàm phân phối của phân phối mũ với tốc độ $1$. Theo @thm:pspace-law-unique, phân phối của $X$ là phân phối mũ trên mọi tập Borel, chứ không chỉ trên các nửa đường thẳng. Chẳng hạn $\mathbb{P}(X \in \mathbb{Q}) = 0$, và $\mathbb{P}(X \in K) = \int_K e^{-x} \, dx$ với tập Cantor $K$, giá trị này bằng $0$. Không tập nào trong hai tập đó là một nửa đường thẳng hay một hợp hữu hạn các khoảng, vậy mà định lý vẫn cho ta xác suất của chúng.
:::

::: pitfall pit:pspace-pi-system (Họ sinh phải đóng với phép giao)
“$\mu$ và $\nu$ trùng nhau trên một họ sinh ra σ-đại số” là chưa đủ, như @ex:pspace-two-sets cho thấy. Hãy kiểm tra rằng họ đó là một π-hệ, hoặc thêm vào họ đó các giao hữu hạn của nó. Với các tập $\{1, 2\}$ và $\{1, 3\}$, ta phải thêm $\{1\}$. Một xác suất trùng với $\mathbb{P}$ trên $\{1, 2\}$, $\{1, 3\}$ và $\{1\}$ thì bằng $\mathbb{P}$.
:::

::: check chk:pspace-recall
1. Chứng tỏ rằng họ các khoảng $[a, b)$ của $[0, 1)$ với $0 \le a \le b \le 1$ là một π-hệ.
2. Cho $X = Y$ h.c.c. và $Y = Z$ h.c.c. Chứng tỏ rằng $X = Z$ h.c.c.
3. Trên $\{1, 2, 3, 4\}$, tìm một xác suất khác xác suất đều nhưng trùng với nó trên $\{1, 2\}$ và trên $\{2, 3\}$. Phải thêm tập nào vào hai tập đó để được một π-hệ?
:::
