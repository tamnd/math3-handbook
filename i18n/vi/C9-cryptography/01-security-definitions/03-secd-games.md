---
title: "Trò chơi an toàn và lợi thế"
source: content/C9-cryptography/01-security-definitions/03-secd-games.md
source_hash: "9fd4ce77"
translator: agent
reviewed_by: ""
---

## Trò chơi an toàn và lợi thế {#sec:secd-games}

Hãy để kẻ tấn công chọn hai thông điệp, ATTACKATDAWN và RETREATSOUTH. Ta mã hóa một trong hai, chọn bằng một đồng xu cân đối, với một hệ mã thay thế và một khóa phân phối đều. Kẻ tấn công thấy bản mã và nói đó là thông điệp nào. Thông điệp thứ nhất có chữ A bốn lần, còn trong thông điệp thứ hai không chữ cái nào xuất hiện quá ba lần. Phép thay thế giữ nguyên các con số này. Vậy kẻ tấn công tìm một chữ cái xuất hiện bốn lần, và lần nào nó cũng đúng. Đoán mò thì đúng một nửa số lần.

Cuộc đấu này ấn định kẻ tấn công được làm gì, thấy gì và khi nào nó thắng.

::: definition def:secd-game (Trò chơi an toàn)
Một **trò chơi an toàn** là một phép thử ngẫu nhiên có hai người chơi trao đổi các tin với nhau. Người thách đấu $\mathcal{C}$ theo các luật cố định và công khai, và giữ kín các lựa chọn ngẫu nhiên của mình. Kẻ tấn công $\mathcal{A}$ là một thuật toán xác suất bất kỳ, hoặc một thuật toán bất kỳ trong một lớp đã nêu. Nó biết luật chơi, và nó thấy các tin của $\mathcal{C}$ và không thấy gì khác. Cuối cùng, luật chơi dựa vào các lựa chọn của $\mathcal{C}$ và đầu ra của $\mathcal{A}$ để quyết định $\mathcal{A}$ có thắng hay không.

Trong một trò chơi đoán, $\mathcal{C}$ chọn một bit ẩn $b \leftarrow \{0, 1\}$ lúc bắt đầu, và đầu ra của $\mathcal{A}$ là một bit $b'$. Kẻ tấn công thắng nếu $b' = b$.
:::

::: definition def:secd-advantage (Lợi thế)
**Lợi thế của kẻ tấn công** $\mathcal{A}$ trong một trò chơi đoán là
$$ \mathrm{Adv}(\mathcal{A}) = \lvert \Pr[b' = b] - \tfrac12 \rvert . $$ {#eq:secd-advantage}
Trong một trò chơi mà $\mathcal{A}$ phải tìm một xâu, chẳng hạn một khóa, lợi thế là $\Pr[\mathcal{A} \text{ thắng}]$. Các xác suất lấy theo mọi lựa chọn ngẫu nhiên của cả hai người chơi.
:::

Một kẻ tấn công sai với xác suất $0.9$ cũng nguy hiểm như một kẻ tấn công đúng với xác suất $0.9$, vì nó có thể đảo ngược câu trả lời của mình. Giá trị tuyệt đối tính cả hai như nhau.

::: definition def:secd-one-message (Trò chơi một thông điệp)
Cho một hệ mã có các thông điệp cùng một độ dài cố định. Trò chơi một thông điệp diễn ra như sau.

1. $\mathcal{A}$ gửi hai thông điệp $m_0, m_1 \in \mathcal{M}$ do nó chọn.
2. $\mathcal{C}$ chọn $b \leftarrow \{0, 1\}$ và $k \leftarrow \mathrm{Gen}$, rồi gửi $c = \mathrm{Enc}(k, m_b)$.
3. $\mathcal{A}$ gửi một bit $b'$, và thắng nếu $b' = b$.
:::

@fig:secd-game cho thấy hai thế giới của trò chơi. Kẻ tấn công thấy một bản mã. Nó không thể xin bản mã thứ hai, và Chương 3 cho nó quyền đó. Các thông điệp có cùng độ dài vì một hệ mã không giấu độ dài của thông điệp.

::: figure fig:secd-game {fig=c9-secd-game width=0.95}
Hai thế giới của trò chơi một thông điệp. Kẻ tấn công gửi cùng hai thông điệp trong cả hai thế giới, và nó thấy một bản mã. Trong thế giới $b = 0$, bản mã chứa $m_0$, và trong thế giới $b = 1$, nó chứa $m_1$. Kẻ tấn công phải nói nó đang ở thế giới nào.
:::

::: example ex:secd-substitution-game (Đếm chữ cái trong trò chơi một thông điệp)
Hãy chơi với hệ mã thay thế trên các từ gồm 12 chữ cái. Kẻ tấn công ở đoạn mở đầu gửi $m_0 = \texttt{ATTACKATDAWN}$ và $m_1 = \texttt{RETREATSOUTH}$. Số lần xuất hiện của các chữ cái, đã sắp thứ tự, là $4, 3, 1, 1, 1, 1, 1$ với $m_0$ và $3, 2, 2, 1, 1, 1, 1, 1$ với $m_1$. Nó trả lời $b' = 0$ nếu có chữ cái nào xuất hiện bốn lần trong $c$, và $b' = 1$ nếu không. Nó luôn thắng, nên lợi thế của nó là $1/2$, giá trị lớn nhất có thể.

Một kẻ tấn công khác gửi DAWN và MIST. Mỗi từ có bốn chữ cái khác nhau, nên dưới một khóa phân phối đều, cả hai bản mã đều phân phối đều trên các từ gồm bốn chữ cái khác nhau. Khi đó bit ẩn độc lập với $c$, và lợi thế là 0. Một hệ mã bị phá bởi kẻ tấn công giỏi nhất của nó. Một cặp thông điệp tồi là đủ.
:::

Nhiều chứng minh không chọn một bit. Chúng so sánh việc $\mathcal{A}$ làm trong thế giới $b = 0$ với việc nó làm trong thế giới $b = 1$. Hai dạng này khác nhau một thừa số 2.

::: proposition prop:secd-two-forms (Đoán và hai thế giới)
Trong một trò chơi đoán, đặt $p_0 = \Pr[b' = 1 \mid b = 0]$ và $p_1 = \Pr[b' = 1 \mid b = 1]$. Khi đó
$$ \Pr[b' = b] - \tfrac12 = \tfrac12 (p_1 - p_0), \qquad \mathrm{Adv}(\mathcal{A}) = \tfrac12 \lvert p_1 - p_0 \rvert . $$ {#eq:secd-two-forms}
:::

Chứng minh chỉ mất một dòng nhờ công thức xác suất toàn phần, và nó là @exr:secd-two-forms. Trong ví dụ, kẻ tấn công thứ nhất có $p_0 = 0$ và $p_1 = 1$. Hiệu là 1 và lợi thế là $1/2$. Các sách khác có thể dùng dạng kia.

Trò chơi cho một dạng mới của độ mật hoàn hảo, với một kẻ tấn công thay cho một phân phối của thông điệp.

::: proposition prop:secd-perfect-game (Độ mật hoàn hảo dưới dạng một trò chơi)
Một hệ mã có độ mật hoàn hảo khi và chỉ khi mọi kẻ tấn công, không giới hạn thời gian, có lợi thế 0 trong trò chơi một thông điệp.
:::

::: proof
Cho hệ mã có độ mật hoàn hảo. Cố định các lựa chọn ngẫu nhiên của $\mathcal{A}$. Khi đó $m_0$ và $m_1$ cố định, và $b'$ là một hàm của $c$. Theo dạng 3 của @prop:secd-perfect-forms, $c$ có cùng một phân phối trong cả hai thế giới, nên $p_1 = p_0$ với các lựa chọn này. Lấy trung bình theo các lựa chọn của $\mathcal{A}$ được $p_1 = p_0$, và lợi thế là 0.

Giờ cho hệ mã không có độ mật hoàn hảo. Theo dạng 3, có các thông điệp $m, m'$ và một bản mã $c_0$ sao cho $\Pr[\mathrm{Enc}(K, m) = c_0] \ne \Pr[\mathrm{Enc}(K, m') = c_0]$. Kẻ tấn công gửi $m_0 = m$ và $m_1 = m'$, rồi trả lời 1 nếu $c = c_0$ và 0 nếu không. Khi đó $p_0$ và $p_1$ là hai xác suất này, và $\mathrm{Adv}(\mathcal{A}) = \lvert p_1 - p_0 \rvert / 2 > 0$.
:::

Có thể làm yếu dạng này đi. @sec:secd-efficient giới hạn thời gian của $\mathcal{A}$ và cho phép một lợi thế nhỏ thay cho 0. Ta cũng có thể cho $\mathcal{A}$ thấy nhiều hơn, chẳng hạn các bản mã khác. Mỗi chương sau chọn trò chơi riêng của nó.

::: check chk:secd-games
1. Một kẻ tấn công bỏ qua $c$ và luôn trả lời $b' = 1$. Hãy tìm $p_0$, $p_1$, $\Pr[b' = b]$ và lợi thế.
2. Một kẻ tấn công có $p_0 = 0.7$ và $p_1 = 0.3$. Câu trả lời của nó đúng với xác suất bao nhiêu, lợi thế của nó là bao nhiêu, và làm thế nào để nó đúng với xác suất $0.7$?
3. Hãy đưa ra một kẻ tấn công có lợi thế $1/2$ trước hệ mã dịch chuyển trên các từ gồm hai chữ cái.
:::
