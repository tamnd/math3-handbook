---
title: "Kẻ tấn công hiệu quả"
source: content/C9-cryptography/01-security-definitions/05-secd-efficient.md
source_hash: "23514e25"
translator: agent
reviewed_by: ""
---

## Kẻ tấn công hiệu quả {#sec:secd-efficient}

Định lý Shannon phá mọi hệ mã có khóa ngắn, nhưng cuộc tấn công đó thử mọi khóa. Với khóa 128 bit, một máy thử $10^{18}$ khóa mỗi giây cần khoảng $1.08 \cdot 10^{13}$ năm. Không có kẻ tấn công nào làm được việc này. Vậy ta giới hạn thời gian của kẻ tấn công, và hỏi thời gian tăng thế nào theo độ dài của khóa.

Từ đây mỗi thuật toán của một sơ đồ nhận một tham số an toàn $\lambda$, một số nguyên dương chẳng hạn như 128. Nó nhận tham số này dưới dạng xâu $1^\lambda$ gồm $\lambda$ số 1, để đầu vào của nó có độ dài ít nhất là $\lambda$. Khi đó một hệ mã là một họ, với một phân phối khóa $\mathrm{Gen}(1^\lambda)$ và một tập thông điệp $\{0, 1\}^{\ell(\lambda)}$ cho mỗi $\lambda$. Độ dài $\ell(\lambda)$ không quá một đa thức theo $\lambda$. Nó tính được trong thời gian đa thức, và ba thuật toán chạy trong thời gian đa thức.

::: definition def:secd-efficient (Kẻ tấn công hiệu quả)
Một **kẻ tấn công hiệu quả** là một thuật toán xác suất $\mathcal{A}$ cùng một đa thức $p$ sao cho, với đầu vào $1^\lambda$, nó dừng sau không quá $p(\lambda)$ bước. Điều này đúng với mọi $\lambda$, mọi lựa chọn ngẫu nhiên của nó và mọi tin mà nó nhận. Nó là một thuật toán cho mọi $\lambda$, và một bit ngẫu nhiên tốn một bước.
:::

Ta dùng từ hiệu quả cho các thuật toán khác theo cùng nghĩa đó. Một số sách cho kẻ tấn công một bảng lời khuyên với mỗi $\lambda$, và gọi nó là không đều [@goldreich2001, Chapter 1]. Các chứng minh của chương này cũng đúng cho những kẻ tấn công như vậy.

Định nghĩa đo sự tăng trưởng. Lấy một hệ mã có khóa dài $10 \log_2 \lambda$ bit, làm tròn lên. Nó có không quá $2\lambda^{10}$ khóa, và một kẻ tấn công hiệu quả thử hết chúng. Với khóa $\lambda$ bit, cũng cuộc tấn công đó mất $2^\lambda$ bước, và không đa thức nào chặn được số này.

Một kẻ tấn công hiệu quả vẫn có thể đoán khóa, và khi đó nó đúng với xác suất $2^{-\lambda}$. Vậy ta không thể đòi lợi thế 0. Ta đòi một lợi thế mà không số lần thử đa thức nào làm cho nó lộ ra.

::: definition def:secd-negligible (Hàm không đáng kể)
Một hàm $\nu$ từ các số nguyên dương đến $[0, \infty)$ là một **hàm không đáng kể** nếu với mỗi số nguyên dương $c$ có một $\lambda_0$ sao cho
$$ \nu(\lambda) \le \lambda^{-c} \quad \text{với mọi } \lambda \ge \lambda_0 . $$ {#eq:secd-negligible}
:::

Hàm $2^{-\lambda}$ là không đáng kể, và $2^{-\sqrt\lambda}$ cũng vậy. Hàm $\lambda^{-10}$ thì không: điều kiện sai với $c = 11$. Trong @fig:secd-negligible, $2^{-n}$ nằm hẳn dưới $n^{-10}$ từ $n = 59$, nhưng $2^{-\sqrt n}$ thì phải từ $n = 20520$. Không đáng kể là một phát biểu về $\lambda$ lớn, và nó không nói gì về $\lambda = 128$.

::: figure fig:secd-negligible {fig=c9-secd-negligible width=0.86}
Các hàm $2^{-n}$, $2^{-\sqrt n}$ và $n^{-10}$, với thang lôgarit trên cả hai trục. Hai hàm đầu là không đáng kể và đi xuống dưới $n^{-10}$ ở các điểm được đánh dấu. Hàm thứ ba không phải là hàm không đáng kể.
:::

::: proposition prop:secd-negligible-rules (Các quy tắc cho hàm không đáng kể)
Cho $\nu$ và $\nu'$ không đáng kể, và cho $p$ là một đa thức có $p(\lambda) \ge 0$ với mọi $\lambda \ge 1$.

1. $\nu + \nu'$ không đáng kể, và mỗi hàm $\mu$ có $0 \le \mu \le \nu$ cũng vậy.
2. $p\,\nu$ không đáng kể.
3. Cho $\mu_1, \mu_2, \ldots$ là các hàm có $0 \le \mu_i(\lambda) \le \nu(\lambda)$ với mọi $i$ và mọi $\lambda$, với cùng một $\nu$ cho mọi $i$. Khi đó $\sum_{i \le p(\lambda)} \mu_i(\lambda)$ không đáng kể theo $\lambda$.
:::

Các chứng minh là @exr:secd-negligible-rules. Các quy tắc này hợp với những kẻ tấn công hiệu quả. Một số đa thức lần thử, mỗi lần có cơ hội không đáng kể, thành công với xác suất không đáng kể theo cận hợp.

::: pitfall pit:secd-common-bound (Một chặn cho mọi số hạng)
Quy tắc 3 cần chặn chung $\nu$. Cho $\mu_i(\lambda) = 1$ nếu $\lambda = i$, và $0$ nếu không. Mỗi $\mu_i$ không đáng kể, vì nó bằng 0 từ $i + 1$ trở đi. Nhưng $\sum_{i \le \lambda} \mu_i(\lambda) = 1$ với mỗi $\lambda$. Do đó một lập luận lai có $p(\lambda)$ bước cần cùng một kẻ tấn công cho mọi bước. Chỉ số ngẫu nhiên trong @cor:secd-many-samples cho kẻ tấn công ấy.
:::

::: definition def:secd-one-secure (An toàn cho một thông điệp)
Một hệ mã an toàn cho một thông điệp nếu với mỗi kẻ tấn công hiệu quả $\mathcal{A}$, lợi thế $\mathrm{Adv}(\mathcal{A})$ trong trò chơi một thông điệp của @def:secd-one-message, như một hàm của $\lambda$, là không đáng kể. Trong trò chơi này mọi thuật toán nhận $1^\lambda$, và $\mathcal{A}$ chọn $m_0, m_1 \in \{0, 1\}^{\ell(\lambda)}$.
:::

Một hệ mã có độ mật hoàn hảo thì an toàn cho một thông điệp theo @prop:secd-perfect-game. Từ một giả thiết, các Chương 2 và 3 dựng những hệ mã an toàn cho một thông điệp với $\ell(\lambda)$ lớn hơn $\lambda$ rất nhiều. Cũng cách làm yếu đi này áp dụng cho hai phân phối.

::: definition def:secd-indistinguishable (Tính không phân biệt được về mặt tính toán)
Cho $X = (X_\lambda)$ và $Y = (Y_\lambda)$ là các họ biến ngẫu nhiên, trong đó $X_\lambda$ và $Y_\lambda$ là các xâu có độ dài không quá một đa thức theo $\lambda$. Hai họ có **tính không phân biệt được về mặt tính toán** nếu với mỗi bộ phân biệt hiệu quả $\mathcal{D}$, hàm
$$ \lvert \Pr[\mathcal{D}(1^\lambda, X_\lambda) = 1] - \Pr[\mathcal{D}(1^\lambda, Y_\lambda) = 1] \rvert $$ {#eq:secd-indistinguishable}
là không đáng kể. Bộ phân biệt thấy một xâu, từ một trong hai họ.
:::

::: proposition prop:secd-indist-equivalence (Các quy tắc cho những họ không phân biệt được)
1. Tính không phân biệt được về mặt tính toán là một quan hệ tương đương trên các họ xâu ngẫu nhiên có độ dài không quá đa thức.
2. Nếu $X$ và $Y$ không phân biệt được về mặt tính toán và $f$ là một thuật toán hiệu quả, thì $f(1^\lambda, X_\lambda)$ và $f(1^\lambda, Y_\lambda)$ cũng vậy.
3. Nếu $\Delta(X_\lambda, Y_\lambda)$ không đáng kể, thì $X$ và $Y$ không phân biệt được về mặt tính toán.
:::

Chứng minh là @exr:secd-indist-equivalence, và nó nêu rõ từng chặn. Quy tắc 1 cho phép một chuỗi có độ dài cố định. Với một chuỗi dài ra theo $\lambda$, hãy dùng @cor:secd-many-samples: nếu các thuật toán hiệu quả lấy mẫu được $X$ và $Y$, thì $p(\lambda)$ bản sao độc lập của $X$ và của $Y$ cũng không phân biệt được. Mệnh đề đảo của quy tắc 3 sai nếu có các bộ sinh giả ngẫu nhiên, như Chương 2 chỉ ra.

Thực tế có một độ dài khóa cố định, và ở đó một phát biểu về $\lambda$ lớn không giúp được gì. Một phát biểu cụ thể nêu các con số. Một sơ đồ có độ an toàn 128 bit nếu mỗi cuộc tấn công có chi phí $t$ có lợi thế không quá khoảng $t/2^{128}$, trong đó $t$ đếm các bước, chẳng hạn một lần thử một khóa. Khi đó một cuộc tấn công với $2^{40}$ bước có lợi thế không quá khoảng $2^{-88}$. Ta phát biểu mỗi chứng minh sao cho đọc được cả hai dạng từ nó: với thời gian và lợi thế chính xác, rồi với các từ hiệu quả và không đáng kể.

::: check chk:secd-efficient
1. Một thuật toán chạy trong thời gian $\lambda^{\log_2 \lambda}$. Nó có hiệu quả không? $1/\lambda^{\log_2 \lambda}$ có không đáng kể không?
2. Một kẻ tấn công có lợi thế $\lambda^{-5}$ khi $\lambda$ là một lũy thừa của 2, và $0$ nếu không. Lợi thế này có không đáng kể không?
3. Hãy giải thích vì sao tập thông điệp $\{0, 1\}^{\ell(\lambda)}$ phải có $\ell$ không quá một đa thức.
:::
