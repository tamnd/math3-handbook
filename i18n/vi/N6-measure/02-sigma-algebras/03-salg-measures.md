---
title: Độ đo
source: content/N6-measure/02-sigma-algebras/03-salg-measures.md
source_hash: "afc8def1"
translator: agent
reviewed_by: ""
---

Một độ đo gán cho mỗi tập đo được một kích thước, và kích thước của một hợp đếm được các tập rời nhau là tổng các kích thước. Mục này bắt đầu với các trọng số trên một tập hữu hạn, đưa ra định nghĩa và các ví dụ chính, rồi chứng minh các quy tắc mà giới hạn của các tập tuân theo.

## Trọng số trên một tập hữu hạn

Đặt một trọng số lên mỗi điểm của $X = \{a, b, c, d, e\}$:
$$ w(a) = 0.10, \quad w(b) = 0.30, \quad w(c) = 0.15, \quad w(d) = 0.25, \quad w(e) = 0.20 . $$
Với $E \subseteq X$, gọi $\mu(E)$ là tổng trọng số của các điểm thuộc $E$, như trong @fig:salg-weights. Vậy $\mu(\{b, d\}) = 0.30 + 0.25 = 0.55$, $\mu(\emptyset) = 0$ và $\mu(X) = 1$. Nếu $E$ và $F$ rời nhau thì các điểm của $E \cup F$ là các điểm của $E$ cùng với các điểm của $F$, nên $\mu(E \cup F) = \mu(E) + \mu(F)$. Chẳng hạn $\mu(\{a, c\}) + \mu(\{b, d\}) = 0.25 + 0.55 = 0.80 = \mu(\{a, b, c, d\})$. Nếu $E$ và $F$ chồng lên nhau thì các trọng số của $E \cap F$ được đếm hai lần trong $\mu(E) + \mu(F)$, nên $\mu(E \cup F) \le \mu(E) + \mu(F)$.

::: figure fig:salg-weights {fig=n6-salg-weights width=0.7}
Một độ đo trên năm điểm $a, \dots, e$, vẽ thành các cột có chiều cao $0.10$, $0.30$, $0.15$, $0.25$ và $0.20$. Độ đo của một tập là tổng chiều cao các cột của nó. Các cột trên $b$ và $d$ được đánh dấu: $\mu(\{b, d\}) = 0.55$.
:::

Trên một tập vô hạn, ta đòi hỏi cùng quy tắc ấy cho đếm được các tập. Kích thước có thể vô hạn, nên một độ đo nhận giá trị trong $[0, \infty]$, gồm các số $t \ge 0$ và một ký hiệu $\infty$ lớn hơn tất cả các số đó, với $t + \infty = \infty + t = \infty$. Một chuỗi có các số hạng trong $[0, \infty]$ luôn có tổng: tổng là $\infty$ nếu có một số hạng bằng $\infty$ hoặc các tổng riêng không bị chặn, và là giới hạn của các tổng riêng trong trường hợp còn lại. Ta có thể cộng một chuỗi như vậy theo thứ tự bất kỳ. Ta cũng có thể cộng một chuỗi kép $\sum_{m, n} t_{mn}$ theo $m$ trước hoặc theo $n$ trước, vì mọi tổng riêng theo thứ tự này đều không vượt quá tổng đầy đủ theo thứ tự kia.

::: definition def:salg-measure (Độ đo)
Cho $(X, \mathcal{A})$ là một không gian đo được. Một **độ đo** trên $\mathcal{A}$ là một hàm $\mu : \mathcal{A} \to [0, \infty]$ thỏa mãn

1. $\mu(\emptyset) = 0$;
2. $\mu\left(\bigcup_{n=1}^\infty E_n\right) = \sum_{n=1}^\infty \mu(E_n)$ mỗi khi $E_1, E_2, \dots \in \mathcal{A}$ rời nhau.

Bộ ba $(X, \mathcal{A}, \mu)$ là một **không gian độ đo**. Độ đo $\mu$ là một **độ đo hữu hạn** nếu $\mu(X) < \infty$, và là một **độ đo σ-hữu hạn** nếu $X = \bigcup_n X_n$ với các tập $X_n \in \mathcal{A}$ thỏa $\mu(X_n) < \infty$.
:::

Quy tắc 2 là tính cộng tính đếm được, quy tắc thứ ba của Lebesgue trong Chương 1. Lấy $E_n = \emptyset$ với $n > N$ ta được tính cộng tính hữu hạn: $\mu(E_1 \cup \dots \cup E_N) = \mu(E_1) + \dots + \mu(E_N)$ với $E_1, \dots, E_N$ rời nhau. Một độ đo có $\mu(X) = 1$ chính là xác suất của P1, và độ đo của @fig:salg-weights là một độ đo như thế.

## Ví dụ

::: example ex:salg-measure-examples (Độ đo đếm, độ đo Dirac và khối lượng điểm)
Cho $X$ là một tập với σ-đại số $\mathcal{P}(X)$.

1. **Độ đo đếm** gán cho một tập hữu hạn $E$ số điểm $\#E$ của nó, và gán cho một tập vô hạn giá trị $\infty$. Cho $E_1, E_2, \dots$ rời nhau. Nếu tất cả đều hữu hạn và chỉ có hữu hạn tập khác rỗng thì số điểm của hợp bằng tổng các số điểm. Trong trường hợp còn lại, hợp là vô hạn và tổng các số điểm bằng $\infty$, vì hoặc có một $E_n$ vô hạn, hoặc có vô hạn số hạng không nhỏ hơn $1$.
2. Cố định $a \in X$. **Độ đo Dirac** tại $a$ là $\delta_a(E) = 1$ nếu $a \in E$ và $\delta_a(E) = 0$ nếu $a \notin E$. Với các tập rời nhau $E_n$, điểm $a$ thuộc nhiều nhất một trong số chúng, nên đúng một số hạng của $\sum \delta_a(E_n)$ bằng $1$ nếu $a$ thuộc hợp, và không có số hạng nào như vậy nếu ngược lại.
3. Cho $x_1, x_2, \dots$ là các điểm của $X$ và $w_1, w_2, \dots \ge 0$. Khi đó $\mu = \sum_i w_i \delta_{x_i}$, tức là $\mu(E) = \sum_{i : x_i \in E} w_i$, là một độ đo. Tính cộng tính đếm được chính là việc đổi thứ tự hai tổng trong $\sum_n \sum_i w_i \delta_{x_i}(E_n)$. Các trọng số của @fig:salg-weights là trường hợp năm điểm.
:::

Độ đo đếm trên $\mathbb{N}$ là σ-hữu hạn, vì $\mathbb{N}$ là hợp của các tập $\{n\}$ có độ đo $1$. Độ đo đếm trên $\mathbb{R}$ thì không: một tập có độ đo đếm hữu hạn là tập hữu hạn, và một hợp đếm được các tập hữu hạn là tập đếm được, trong khi $\mathbb{R}$ không đếm được. Độ đo Lebesgue trên $\mathbb{R}$ (Chương 3) là σ-hữu hạn, vì $\mathbb{R} = \bigcup_n [-n, n]$.

## Các quy tắc của độ đo

::: proposition prop:salg-subadditive (Đơn điệu và nửa cộng tính đếm được)
Cho $(X, \mathcal{A}, \mu)$ là một không gian độ đo và $E, F, E_1, E_2, \dots \in \mathcal{A}$.

1. Nếu $E \subseteq F$ thì $\mu(E) \le \mu(F)$, và $\mu(F \setminus E) = \mu(F) - \mu(E)$ khi $\mu(E) < \infty$.
2. $\mu(E \cup F) + \mu(E \cap F) = \mu(E) + \mu(F)$.
3. $\mu\left(\bigcup_n E_n\right) \le \sum_n \mu(E_n)$.
:::

::: proof
1. Các tập $E$ và $F \setminus E$ rời nhau và có hợp là $F$, nên $\mu(F) = \mu(E) + \mu(F \setminus E) \ge \mu(E)$. Nếu $\mu(E)$ hữu hạn thì trừ nó đi.
2. Ba tập rời nhau $E \setminus F$, $E \cap F$ và $F \setminus E$ có hợp là $E \cup F$, nên vế trái bằng $\mu(E \setminus F) + 2 \mu(E \cap F) + \mu(F \setminus E)$. Vế phải cũng vậy, vì $\mu(E) = \mu(E \setminus F) + \mu(E \cap F)$ và tương tự cho $F$.
3. Làm cho các tập rời nhau: đặt $F_1 = E_1$ và $F_n = E_n \setminus (E_1 \cup \dots \cup E_{n-1})$ với $n \ge 2$. Một điểm $x$ của $\bigcup_n E_n$ thuộc $F_n$ với $n$ nhỏ nhất sao cho $x \in E_n$, và không thuộc $F_m$ nào khác. Vậy các $F_n$ rời nhau, có cùng hợp với các $E_n$, và $F_n \subseteq E_n$. Theo quy tắc 2 của @def:salg-measure và phần 1, $\mu\left(\bigcup_n E_n\right) = \sum_n \mu(F_n) \le \sum_n \mu(E_n)$.
:::

## Tính liên tục

Giờ đến quy tắc mà các giới hạn cần, được vẽ trong @fig:salg-continuity. Giả sử độ dài là một độ đo trên một σ-đại số chứa các khoảng, như Chương 3 sẽ chứng minh. Các khoảng $A_n = [0, 1 - 2^{-n})$ tăng dần tới $[0, 1)$, và độ dài của chúng $\frac12, \frac34, \frac78, \dots$ tăng dần tới $1$, độ dài của hợp.

::: figure fig:salg-continuity {fig=n6-salg-continuity width=0.95}
Trái: các khoảng tăng dần $A_n = [0, 1 - 2^{-n})$ với $n = 1, \dots, 5$, có độ dài tăng tới $1$, độ dài của hợp $[0, 1)$ của chúng. Phải: các tập giảm dần $A_n = \{n, n + 1, \dots\}$ của $\mathbb{N}$ với $n = 1, \dots, 4$. Mỗi tập có độ đo đếm bằng $\infty$, và giao của chúng là rỗng.
:::

::: theorem thm:salg-continuity (Tính liên tục của độ đo)
Cho $(X, \mathcal{A}, \mu)$ là một không gian độ đo.

1. Nếu $A_1 \subseteq A_2 \subseteq \dots$ thuộc $\mathcal{A}$ thì $\mu\left(\bigcup_n A_n\right) = \lim_n \mu(A_n)$.
2. Nếu $A_1 \supseteq A_2 \supseteq \dots$ thuộc $\mathcal{A}$ và $\mu(A_1) < \infty$ thì $\mu\left(\bigcap_n A_n\right) = \lim_n \mu(A_n)$.
:::

::: proof
1. Cắt hợp thành các vành $F_1 = A_1$ và $F_n = A_n \setminus A_{n-1}$ với $n \ge 2$. Chúng rời nhau, và $A_n = F_1 \cup \dots \cup F_n$. Vậy
$$ \mu\left(\bigcup_n A_n\right) = \sum_{n=1}^\infty \mu(F_n) = \lim_{N \to \infty} \sum_{n=1}^N \mu(F_n) = \lim_{N \to \infty} \mu(A_N) . $$
2. Các tập $A_1 \setminus A_n$ tăng dần, với hợp là $A_1 \setminus \bigcap_n A_n$. Theo phần 1 và phần 1 của @prop:salg-subadditive, với mọi giá trị đều hữu hạn,
$$ \mu(A_1) - \mu\left(\bigcap_n A_n\right) = \lim_n \left(\mu(A_1) - \mu(A_n)\right) = \mu(A_1) - \lim_n \mu(A_n) . $$
Giản ước $\mu(A_1)$, vốn hữu hạn.
:::

Phần 2 cần một tập có độ đo hữu hạn. Cho $\mu$ là độ đo đếm trên $\mathbb{N}$ và $A_n = \{n, n + 1, \dots\}$, như ở hình bên phải của @fig:salg-continuity. Mỗi $A_n$ là vô hạn, nên $\mu(A_n) = \infty$ với mọi $n$. Không có số nào thuộc mọi $A_n$, nên $\bigcap_n A_n = \emptyset$ có độ đo $0$, và $0 \ne \lim \infty$. Chỉ cần có một $A_m$ có độ đo hữu hạn là đủ, vì ta có thể bắt đầu dãy từ $A_m$.

Định lý có một chiều đảo, hữu ích trong Chương 3: một $\mu$ cộng tính hữu hạn với $\mu(\emptyset) = 0$ và liên tục dọc theo các dãy tăng là một độ đo. Thật vậy, với các $E_n$ rời nhau, các hợp hữu hạn $A_N = E_1 \cup \dots \cup E_N$ tăng dần tới $\bigcup_n E_n$, và $\mu(A_N) = \sum_{n \le N} \mu(E_n)$.

::: check chk:salg-measures
1. Với các trọng số của @fig:salg-weights, hãy tính $\mu(\{a, b, c\})$, $\mu(\{c, d, e\})$ và $\mu(\{a, b, c\} \cup \{c, d, e\})$, rồi kiểm tra phần 2 của @prop:salg-subadditive.
2. Cho $\mu = 2 \delta_0 + 3 \delta_1$ trên $\mathcal{P}(\mathbb{R})$. Tìm $\mu([0, 1])$, $\mu((0, 1))$ và $\mu(\{1, 2, 3\})$.
3. Cho $\mu$ là độ đo đếm trên $\mathbb{N}$ và $A_n = \{1, \dots, n\}$. Phần 1 của @thm:salg-continuity nói gì?
:::
