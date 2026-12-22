---
title: "Chứng minh bằng quy dẫn"
source: content/C9-cryptography/01-security-definitions/06-secd-reductions.md
source_hash: "fff08bad"
translator: agent
reviewed_by: ""
---

## Chứng minh bằng quy dẫn {#sec:secd-reductions}

Với một hệ mã có khóa ngắn, chưa ai biết một chứng minh an toàn mà không cần giả thiết nào. Một chứng minh như vậy sẽ cho thấy $\mathrm{P} \ne \mathrm{NP}$, như mục cuối của chương này giải thích. Điều ta chứng minh được là một câu có chữ nếu: nếu ai phá được sơ đồ thì người đó cũng giải được một bài toán khác. Chứng minh là một chương trình biến kẻ phá sơ đồ thành người giải bài toán kia.

::: definition def:secd-reduction (Phép quy dẫn chứng minh an toàn)
Cho $\mathsf{G}$ và $\mathsf{G}'$ là các trò chơi an toàn. Một **phép quy dẫn chứng minh an toàn** từ $\mathsf{G}'$ tới $\mathsf{G}$ là một thuật toán $\mathcal{B}$ đóng vai kẻ tấn công trong $\mathsf{G}'$. Nó có thể chạy một kẻ tấn công $\mathcal{A}$ bất kỳ của $\mathsf{G}$ như một chương trình con, và với kẻ tấn công đó, nó đóng vai người thách đấu của $\mathsf{G}$. Nó có chi phí $s$ và độ hao hụt $L \ge 1$ nếu điều sau đúng với mọi $t$ và $\varepsilon$. Khi $\mathcal{A}$ chạy trong thời gian $t$ với lợi thế $\varepsilon$ trong $\mathsf{G}$, thì $\mathcal{B}$ và $\mathcal{A}$ cùng nhau chạy trong thời gian không quá $t + s$, và lợi thế của $\mathcal{B}$ trong $\mathsf{G}'$ ít nhất là $\varepsilon / L$.
:::

Trong phép quy dẫn, $\mathcal{B}$ thấy những gì $\mathsf{G}'$ cho nó thấy và các tin của $\mathcal{A}$. Kẻ tấn công $\mathcal{A}$ chỉ thấy các tin của $\mathcal{B}$. Điều đầu tiên phải chứng minh là các tin này có đúng phân phối mà $\mathcal{A}$ chờ đợi từ $\mathsf{G}$. Nếu không thì ta chẳng biết gì về lợi thế của nó.

Hãy đọc định nghĩa từ cuối lên. Giả sử mọi kẻ tấn công có thời gian $t + s$ có lợi thế không quá $\varepsilon'$ trong $\mathsf{G}'$. Khi đó mọi kẻ tấn công có thời gian $t$ có lợi thế không quá $L\varepsilon'$ trong $\mathsf{G}$. Khi có tham số $\lambda$, cho $s$ và $L$ không quá các đa thức. Nếu mọi kẻ tấn công hiệu quả có lợi thế không đáng kể trong $\mathsf{G}'$, thì trong $\mathsf{G}$ cũng vậy, theo quy tắc 2 của @prop:secd-negligible-rules.

Trong @cor:secd-many-samples, $\mathcal{B}$ biến một bộ phân biệt cho $k$ bản sao thành một bộ phân biệt cho một bản sao. Độ hao hụt của nó là $k$, và chi phí của nó là $k - 1$ mẫu. Độ hao hụt có giá tính bằng bit: với $k = 2^{20}$ bản sao, chặn $2^{-88}$ cho một bản sao trở thành $2^{-68}$ cho tất cả.

Giờ ta dùng phương pháp này cho một câu hỏi mà @sec:secd-games để ngỏ. Kẻ tấn công của trò chơi một thông điệp phân biệt hai thông điệp do nó chọn. Một kẻ tấn công thật có thể muốn biết chữ cái đầu của một thông điệp, và nó có thể biết trước loại thông điệp nào hay gặp. Trò chơi có bao quát trường hợp này không? Trước hết hãy xem một hệ mã thất bại. Cho $\mathrm{Enc}'(k, m)$ là bit đầu của $m$ để nguyên, theo sau là đệm dùng một lần cho các bit còn lại. Có khi chính bit đó mới là điều quan trọng.

Ta muốn nói rằng một bản mã không cho gì mà người ta không tính được khi thiếu nó. Một nguồn là một cặp $(M, f)$. Ở đây $M$ là một thuật toán hiệu quả nhận $1^\lambda$ và trả về một thông điệp $m \in \{0, 1\}^{\ell(\lambda)}$, và $f$ là một hàm tính được trong thời gian đa thức. Kẻ tấn công muốn biết xâu $f(m)$.

::: definition def:secd-semantic (Độ an toàn ngữ nghĩa)
Một hệ mã có **độ an toàn ngữ nghĩa** nếu với mỗi thuật toán hiệu quả $\mathcal{A}$ có một thuật toán hiệu quả $\mathcal{A}'$ sao cho với mỗi nguồn $(M, f)$, hàm
$$ \Bigl\lvert \Pr[\mathcal{A}(1^\lambda, \mathrm{Enc}(k, m)) = f(m)] - \Pr[\mathcal{A}'(1^\lambda) = f(m)] \Bigr\rvert $$ {#eq:secd-semantic}
là không đáng kể. Ở đây $m \leftarrow M(1^\lambda)$ và $k \leftarrow \mathrm{Gen}(1^\lambda)$ độc lập.
:::

Kẻ tấn công $\mathcal{A}$ thấy một bản mã, và nó thắng khi trả về $f(m)$. Thuật toán $\mathcal{A}'$ không thấy bản mã nào. Nó được gọi là một bộ mô phỏng, và nó phải làm tốt như $\mathcal{A}$, chỉ kém một sai số không đáng kể. Định nghĩa không đòi $\mathcal{A}$ phải thất bại: nếu mọi thông điệp bắt đầu bằng cùng một bit, thì ai cũng nói được bit đó. Hệ mã $\mathrm{Enc}'$ không có độ an toàn ngữ nghĩa. Lấy các thông điệp phân phối đều và cho $f(m)$ là bit đầu. Khi đó $\mathcal{A}$ luôn đúng, còn $\mathcal{A}'$ đúng một nửa số lần.

Định nghĩa này bắt nguồn từ Goldwasser và Micali [@goldwassermicali1984]. Nó nói điều mà người dùng muốn, nhưng nó nói về mọi nguồn và mọi hàm. Định lý tiếp theo thay nó bằng trò chơi nhỏ.

::: theorem thm:secd-semantic (Các bản mã không phân biệt được cho độ an toàn ngữ nghĩa)
Một hệ mã an toàn cho một thông điệp thì có độ an toàn ngữ nghĩa.

Ở dạng chính xác: cho $\mathcal{A}$ là một thuật toán có thời gian $t_{\mathcal{A}}$. Cho $\mathcal{A}'(1^\lambda)$ chọn $k' \leftarrow \mathrm{Gen}(1^\lambda)$ và trả về $\mathcal{A}(1^\lambda, \mathrm{Enc}(k', 0^{\ell(\lambda)}))$. Với mỗi nguồn $(M, f)$, tính được trong các thời gian $t_M$ và $t_f$, có một kẻ tấn công $\mathcal{B}$ trong trò chơi một thông điệp với thời gian $t_{\mathcal{A}} + t_M + t_f + O(\ell(\lambda) + t_f)$ sao cho @eq:secd-semantic bằng $2\,\mathrm{Adv}(\mathcal{B})$.
:::

Kế hoạch của chứng minh có ba bước.

1. Bộ mô phỏng đưa cho $\mathcal{A}$ một bản mã của các số 0.
2. $\mathcal{B}$ xin người thách đấu một bản mã của các số 0 hoặc của một thông điệp $m$ từ nguồn, và thử xem $\mathcal{A}$ có tìm được $f(m)$ không.
3. Trong một thế giới, $\mathcal{B}$ chạy phép thử thật, và trong thế giới kia, nó chạy phép thử của bộ mô phỏng. Dạng hai thế giới cho đẳng thức.

::: proof
Bước 1. $\mathcal{A}'$ hiệu quả nếu $\mathcal{A}$ hiệu quả, vì $\mathrm{Gen}$ và $\mathrm{Enc}$ hiệu quả. Nó không phụ thuộc vào nguồn, như định nghĩa đòi hỏi.

Bước 2. $\mathcal{B}$ chọn $m \leftarrow M(1^\lambda)$ và gửi $m_0 = 0^{\ell(\lambda)}$ và $m_1 = m$. Nó nhận $c = \mathrm{Enc}(k, m_b)$, chạy $y = \mathcal{A}(1^\lambda, c)$, tính $f(m)$, và trả lời $b' = 1$ nếu $y = f(m)$ và $b' = 0$ nếu không. Ngoài các lần chạy $M$, $f$ và $\mathcal{A}$, nó viết hai thông điệp và so sánh $y$ với $f(m)$, việc này mất $O(\ell(\lambda) + t_f)$ bước.

Bước 3. Trong thế giới $b = 1$, $\mathcal{A}$ nhận một bản mã của $m$ dưới một khóa mới. Vậy $p_1 = \Pr[\mathcal{A}(1^\lambda, \mathrm{Enc}(k, m)) = f(m)]$, số hạng thứ nhất của @eq:secd-semantic. Trong thế giới $b = 0$, $\mathcal{A}$ nhận một bản mã của các số 0 dưới một khóa mới, và khóa này độc lập với $m$. Vậy $y$ có phân phối của $\mathcal{A}'(1^\lambda)$ và độc lập với $m$, như trong số hạng thứ hai. Do đó $p_0 = \Pr[\mathcal{A}'(1^\lambda) = f(m)]$. Theo @prop:secd-two-forms, $\lvert p_1 - p_0 \rvert = 2\,\mathrm{Adv}(\mathcal{B})$.

Nếu hệ mã an toàn cho một thông điệp và $\mathcal{A}$ hiệu quả, thì $\mathcal{B}$ hiệu quả. Vậy $\mathrm{Adv}(\mathcal{B})$ không đáng kể, và @eq:secd-semantic cũng vậy.
:::

Độ hao hụt là 2 và chi phí là một mẫu của nguồn cùng một giá trị của $f$. Trong một dạng mạnh hơn, nguồn còn cho $\mathcal{A}$ và $\mathcal{A}'$ một gợi ý về $m$. Định lý đúng cho dạng đó với cùng chứng minh, và ở đó chiều ngược lại cũng đúng (@exr:secd-semantic-sampler).

Một chứng minh như vậy nói gì về một hệ thống thật? Nó nói rằng một cuộc tấn công nằm trong mô hình cho một cuộc tấn công vào giả thiết, với độ hao hụt đã nêu. Nó để ngỏ bốn điều.

- Giả thiết. Chưa ai chứng minh được rằng phân tích ra thừa số là khó, hay rằng có một hệ mã khóa ngắn nào an toàn.
- Mô hình. Kẻ tấn công của trò chơi một thông điệp thấy một bản mã và không sửa gì. Các Chương 3 và 4 cho thấy những kẻ tấn công thật làm nhiều hơn thế.
- Độ hao hụt. Độ hao hụt $2^{40}$ với các khóa chọn cho 128 bit chỉ còn lại một chặn đã chứng minh cho 88 bit.
- Các kênh kề. Thời gian của một phép tính, công suất mà một con chip tiêu thụ và một nguồn bit ngẫu nhiên tồi không có trong trò chơi. Một chứng minh không nói gì về chúng.

::: check chk:secd-reductions
1. Một phép quy dẫn có chi phí $s$ và độ hao hụt $L = 100$. Mọi kẻ tấn công có thời gian $t + s$ có lợi thế không quá $2^{-60}$ trong $\mathsf{G}'$. Suy ra được gì cho $\mathsf{G}$?
2. Trong chứng minh của @thm:secd-semantic, vì sao $\mathcal{B}$ được tính $f(m)$ trong khi $\mathcal{A}$ không được thấy $m$?
3. Một sinh viên chứng minh: nếu phân tích ra thừa số là dễ, thì sơ đồ bị phá. Đây có phải là một chứng minh an toàn không?
:::
