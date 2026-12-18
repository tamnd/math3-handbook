---
title: Phép thử của Carathéodory
source: content/N6-measure/03-lebesgue-measure/02-omeas-caratheodory.md
source_hash: "8af80633"
translator: agent
reviewed_by: ""
---

Ta chỉ giữ độ đo ngoài trên các tập cắt mọi tập khác một cách gọn gàng. @fig:omeas-split cho thấy phép thử. Một tập $A$ cắt một tập thử $E$ thành mảnh nằm trong $A$ và mảnh nằm ngoài $A$. Nó qua được phép thử nếu với mọi $E$, độ đo ngoài của hai mảnh cộng lại bằng độ đo ngoài của $E$.

::: figure fig:omeas-split {fig=n6-omeas-split width=0.95}
Phép thử của Carathéodory. Bên trái: một hình elip $E$ có diện tích $1.44\pi$ bị một hình tròn $A$ (nét đứt) cắt thành mảnh đậm $E \cap A$ và mảnh nhạt $E \setminus A$, và hai diện tích cộng lại bằng diện tích của $E$. Bên phải: trên đường thẳng, $E = [0.3, 1.6]$ bị nửa đường thẳng $A = [1, \infty)$ cắt thành các mảnh dài $0.7$ và $0.6$, cộng lại bằng $1.3$.
:::

Hình bên phải là một phép tính ta đã làm được với @thm:omeas-interval: $1.3 = 0.7 + 0.6$. Qua được phép thử với mọi $E$ là đòi hỏi lớn hơn nhiều, và @sec:omeas-lebesgue chứng minh rằng các nửa đường thẳng qua được.

## Các tập đo được

::: definition def:omeas-caratheodory (Tập đo được Carathéodory)
Cho $\mu^*$ là một độ đo ngoài trên $X$. Một tập $A \subseteq X$ là **tập đo được Carathéodory**, hay $\mu^*$-đo được, nếu
$$ \mu^*(E) = \mu^*(E \cap A) + \mu^*(E \setminus A) \quad \text{với mọi } E \subseteq X. $$ {#eq:omeas-caratheodory}
Ta viết $\mathcal{M}_{\mu^*}$ cho họ các tập $\mu^*$-đo được.
:::

Hai nhận xét làm phép thử dễ dùng hơn. Thứ nhất, $E = (E \cap A) \cup (E \setminus A)$, nên tính cộng tính dưới luôn cho $\mu^*(E) \le \mu^*(E \cap A) + \mu^*(E \setminus A)$. Chỉ bất đẳng thức $\ge$ cần chứng minh. Thứ hai, nếu $\mu^*(E) = \infty$ thì bất đẳng thức này đúng ngay. Vậy $A$ đo được khi và chỉ khi
$$ \mu^*(E \cap A) + \mu^*(E \setminus A) \le \mu^*(E) \quad \text{với mọi } E \text{ có } \mu^*(E) < \infty. $$ {#eq:omeas-caratheodory-half}

Chỉ một tập thử xấu là đủ để trượt phép thử. Đây lại là các độ đo ngoài của @ex:omeas-outer-examples.

::: example ex:omeas-caratheodory-examples
1. Với độ đo ngoài đếm, mọi tập đều qua phép thử: số điểm của $E$ bằng số điểm trong $E \cap A$ cộng số điểm trong $E \setminus A$.
2. Đặt $\mu^*(E) = 1$ với $E$ khác rỗng trên một tập $X$ có ít nhất hai điểm. Lấy $A$ với $\varnothing \ne A \ne X$ và tập thử $E = X$. Khi đó $\mu^*(X \cap A) + \mu^*(X \setminus A) = 1 + 1 > 1 = \mu^*(X)$, nên $A$ trượt. Chỉ $\varnothing$ và $X$ là đo được.
3. Đặt $\mu^*(E) = 0$ với $E \subseteq \mathbb{R}$ đếm được và bằng $1$ trong trường hợp còn lại. Một tập đếm được $A$ qua phép thử: $\mu^*(E \cap A) = 0$, và $E \setminus A$ đếm được đúng khi $E$ đếm được, nên $\mu^*(E \setminus A) = \mu^*(E)$. Tương tự, một tập có phần bù đếm được cũng qua. Một tập $A$ mà cả $A$ và $\mathbb{R} \setminus A$ đều không đếm được thì trượt với tập thử $E = \mathbb{R}$. Vậy các tập đo được là các tập đếm được và phần bù của chúng, một $\sigma$-đại số mà Chương 2 đã gặp.
:::

Các tập có độ đo ngoài $0$ luôn qua phép thử.

::: proposition prop:omeas-null-measurable
Nếu $\mu^*(N) = 0$ thì $N$ là $\mu^*$-đo được, và mọi tập con của $N$ cũng vậy.
:::

::: proof
Với một tập thử $E$, theo tính đơn điệu $\mu^*(E \cap N) \le \mu^*(N) = 0$ và $\mu^*(E \setminus N) \le \mu^*(E)$. Vậy @eq:omeas-caratheodory-half đúng. Một tập con của $N$ cũng có độ đo ngoài $0$.
:::

## Định lý Carathéodory

Trong mỗi ví dụ của @ex:omeas-caratheodory-examples, các tập đo được lập thành một $\sigma$-đại số, và $\mu^*$ cộng tính đếm được trên nó. Điều này luôn đúng.

::: theorem thm:omeas-caratheodory (Carathéodory)
Cho $\mu^*$ là một độ đo ngoài trên $X$. Khi đó $\mathcal{M}_{\mu^*}$ là một $\sigma$-đại số, và thu hẹp $\mu$ của $\mu^*$ lên $\mathcal{M}_{\mu^*}$ là một độ đo. Độ đo $\mu$ là đầy đủ: mọi tập con của một tập có độ đo $0$ đều thuộc $\mathcal{M}_{\mu^*}$.
:::

Trước khi chứng minh, một trường hợp nhỏ cho thấy bước chính. Trên đường thẳng lấy $A = [0, 1]$, $B = [0.5, 2]$ và tập thử $E = [-1, 3]$. Cắt $E$ trước bằng $A$, rồi cắt mảnh nằm ngoài $A$ bằng $B$. Ta được ba mảnh $[0, 1]$, $(1, 2]$ và $[-1, 0) \cup (2, 3]$, dài $1$, $1$ và $2$. Hai mảnh đầu gộp lại là $E \cap (A \cup B) = [0, 2]$, và mảnh cuối là $E \setminus (A \cup B)$. Nếu $A$ và $B$ mỗi tập đều cắt gọn thì $A \cup B$ cũng vậy. Chứng minh làm việc này với độ đo ngoài thay cho độ dài.

::: proof
Ta đi qua bốn bước.

*Bước 1: phần bù.* @eq:omeas-caratheodory không đổi nếu thay $A$ bằng $X \setminus A$, vì $E \cap (X \setminus A) = E \setminus A$ và $E \setminus (X \setminus A) = E \cap A$. Ngoài ra $\varnothing$ qua phép thử. Vậy $\mathcal{M}_{\mu^*}$ chứa $\varnothing$ và đóng với phép lấy phần bù.

*Bước 2: hợp hữu hạn.* Cho $A, B \in \mathcal{M}_{\mu^*}$ và $E \subseteq X$. Dùng phép thử cho $A$ với tập thử $E$, rồi phép thử cho $B$ với tập thử $E \setminus A$:
$$ \mu^*(E) = \mu^*(E \cap A) + \mu^*(E \setminus A) = \mu^*(E \cap A) + \mu^*((E \setminus A) \cap B) + \mu^*(E \setminus (A \cup B)). $$
Các tập $E \cap A$ và $(E \setminus A) \cap B$ gộp lại thành $E \cap (A \cup B)$, nên theo tính cộng tính dưới, độ đo ngoài của chúng cộng lại ít nhất bằng $\mu^*(E \cap (A \cup B))$. Do đó $\mu^*(E) \ge \mu^*(E \cap (A \cup B)) + \mu^*(E \setminus (A \cup B))$, và $A \cup B$ qua phép thử. Cùng với Bước 1, $A \cap B = X \setminus ((X \setminus A) \cup (X \setminus B))$ và $A \setminus B = A \cap (X \setminus B)$ cũng qua. Vậy $\mathcal{M}_{\mu^*}$ là một đại số.

*Bước 3: hợp đếm được rời nhau.* Cho $A_1, A_2, \dots \in \mathcal{M}_{\mu^*}$ rời nhau từng đôi, $B_n = A_1 \cup \dots \cup A_n$ và $B = \bigcup_j A_j$. Ta khẳng định rằng với mọi $E$ và mọi $n$,
$$ \mu^*(E \cap B_n) = \sum_{j=1}^{n} \mu^*(E \cap A_j). $$ {#eq:omeas-finite-additive}
Với $n = 1$ điều này hiển nhiên. Nếu nó đúng với $n - 1$, hãy thử $A_n$ với tập thử $E \cap B_n$. Vì các $A_j$ rời nhau nên $(E \cap B_n) \cap A_n = E \cap A_n$ và $(E \cap B_n) \setminus A_n = E \cap B_{n-1}$, do đó $\mu^*(E \cap B_n) = \mu^*(E \cap A_n) + \mu^*(E \cap B_{n-1})$, và khẳng định suy ra bằng quy nạp.

Theo Bước 2, $B_n \in \mathcal{M}_{\mu^*}$. Vì $E \setminus B_n \supseteq E \setminus B$, tính đơn điệu và @eq:omeas-finite-additive cho
$$ \mu^*(E) = \mu^*(E \cap B_n) + \mu^*(E \setminus B_n) \ge \sum_{j=1}^{n} \mu^*(E \cap A_j) + \mu^*(E \setminus B). $$
Điều này đúng với mọi $n$, nên ta có thể cho $n \to \infty$:
$$ \mu^*(E) \ge \sum_{j=1}^{\infty} \mu^*(E \cap A_j) + \mu^*(E \setminus B) \ge \mu^*(E \cap B) + \mu^*(E \setminus B), $$ {#eq:omeas-countable-step}
trong đó bước cuối là tính cộng tính dưới, vì $E \cap B = \bigcup_j (E \cap A_j)$. Vậy $B \in \mathcal{M}_{\mu^*}$.

Một hợp đếm được các tập $C_1, C_2, \dots$ của một đại số là hợp rời của các tập $A_j = C_j \setminus (C_1 \cup \dots \cup C_{j-1})$, và các tập này thuộc đại số theo Bước 2. Vậy $\mathcal{M}_{\mu^*}$ đóng với hợp đếm được và là một $\sigma$-đại số.

*Bước 4: độ đo.* Trong @eq:omeas-countable-step lấy $E = B$. Hai đầu bằng nhau, nên mọi bất đẳng thức trong đó là đẳng thức:
$$ \mu^*(B) = \sum_{j=1}^{\infty} \mu^*(A_j). $$
Vậy $\mu$ cộng tính đếm được trên $\mathcal{M}_{\mu^*}$, và $\mu(\varnothing) = 0$. Nó là một độ đo. Tính đầy đủ là @prop:omeas-null-measurable.
:::

Chứng minh chỉ dùng ba tính chất của một độ đo ngoài. Vì thế cùng một định lý cho độ đo Lebesgue (@sec:omeas-lebesgue), sự mở rộng các tiền độ đo (@sec:omeas-extension) và các độ đo Hausdorff của Chương 13.

## Ý nghĩa của phép thử

Định nghĩa của chính Lebesgue gần với hình vẽ hơn. Ông gọi một tập $A \subseteq [a, b]$ là đo được nếu độ đo ngoài của nó bằng độ đo trong $(b - a) - m^*([a, b] \setminus A)$, tức là nếu
$$ m^*(A) + m^*([a, b] \setminus A) = b - a. $$ {#eq:omeas-lebesgue-original}
Đây là phép thử của Carathéodory với một tập thử duy nhất $E = [a, b]$, và với các tập bị chặn hai định nghĩa trùng nhau (@exr:omeas-lebesgue-original). Phép thử với mọi $E$ không cần khoảng nào và không cần độ đo trong, nên nó có nghĩa với mọi độ đo ngoài trên mọi tập.

::: remark rem:omeas-vitali-fails
Một tập Vitali $V$ không đo được Lebesgue. Nếu nó đo được thì các tịnh tiến $V + q$ của nó trong @sec:omeas-outer cũng đo được theo @sec:omeas-lebesgue, và @thm:omeas-caratheodory sẽ làm $m^*$ cộng tính đếm được trên chúng, điều không thể xảy ra.
:::

::: check chk:omeas-caratheodory
1. Cho $\mu^*$ là độ đo ngoài đếm trên $X$ nhân với $\infty$: $\mu^*(\varnothing) = 0$ và $\mu^*(E) = \infty$ trong trường hợp còn lại. Những tập nào đo được?
2. Chứng minh từ định nghĩa rằng nếu $A$ là $\mu^*$-đo được và $\mu^*(A \triangle B) = 0$ thì $B$ là $\mu^*$-đo được.
3. Trong Bước 3, chứng minh dùng việc các $A_j$ rời nhau ở đâu?
:::
