---
title: "Một phỏng đoán cho mỗi tập con"
source: content/F9-forcing/03-choice-gch-in-l/06-gchl-diamond.md
source_hash: "745e3eb4"
translator: agent
reviewed_by: ""
---

Có người nghĩ ra một tập con $A$ của $\omega_1$ và cho ta xem dần từ dưới lên. Đến thời điểm $\alpha$, ta đã thấy $A \cap \alpha$. Với mỗi $\alpha$ đếm được, ta phải viết trước một phỏng đoán về $A \cap \alpha$, khi chưa biết tập $A$ nào sẽ đến. Có $2^{\aleph_1}$ tập $A$ mà chỉ có $\aleph_1$ phỏng đoán. Có thể có một danh sách phỏng đoán đúng với mỗi $A$ tại nhiều chỗ không?

Đòi hỏi này có vẻ quá đáng. Với một tập con của $\omega$ và các thời điểm hữu hạn, điều này là không thể, như @sec:gchl-computing chỉ ra. Nhưng trên $\omega_1$, các chỗ có thể là các số thứ tự giới hạn, và tại những chỗ ấy $\mathbf{L}$ có một danh sách phỏng đoán không bao giờ thất bại. R. B. Jensen tìm ra danh sách này khi nghiên cứu bài toán Suslin [@jensen1972].

## Nguyên lý của Jensen

Nhắc lại rằng một [[club-set|tập club]] trong $\omega_1$ là một tập con đóng và không bị chặn. Một [[stationary-set|tập dừng]] là một tập con của $\omega_1$ có giao khác rỗng với mỗi tập club (@def:club-stationary).

::: definition def:gchl-diamond (Nguyên lý kim cương)
Một **dãy kim cương** là một dãy $(A_\alpha : \alpha < \omega_1)$ trong đó $A_\alpha \subseteq \alpha$ với mỗi $\alpha$, sao cho với mỗi $A \subseteq \omega_1$, tập
$$ \{\alpha < \omega_1 : A \cap \alpha = A_\alpha\} $$ {#eq:gchl-guess}
là một tập dừng. **Nguyên lý kim cương** $\Diamond$ nói rằng có một dãy kim cương.
:::

Tập $A_\alpha$ là *phỏng đoán* tại $\alpha$. Ta nói rằng dãy này *bắt được* $A$ tại $\alpha$ nếu $A \cap \alpha = A_\alpha$. @fig:gchl-diamond cho thấy một tập $A$ và ba phỏng đoán.

::: figure fig:gchl-diamond {fig=f9-gchl-diamond width=0.95}
Một tập $A \subseteq \omega_1$ (đường trên) và các phỏng đoán $A_\alpha$ tại ba chỗ. Tại $\alpha_1$ và $\alpha_3$, phỏng đoán bằng $A \cap \alpha$, nên $A$ bị bắt tại hai chỗ đó. Tại $\alpha_2$ thì không. Nguyên lý $\Diamond$ nói rằng với mỗi $A$, tập các chỗ mà $A$ bị bắt có giao khác rỗng với mỗi tập club.
:::

Vì sao ta đòi hỏi một tập dừng các chỗ, mà không đòi hỏi một tập club? Một danh sách không thể bắt được hai tập trên hai tập club. Nếu $A \ne B$ và $\gamma$ thuộc một trong hai tập mà không thuộc tập kia thì $A \cap \alpha \ne B \cap \alpha$ với mọi $\alpha > \gamma$. Vậy các chỗ mà $A$ bị bắt và các chỗ mà $B$ bị bắt chỉ có thể có chung các số thứ tự $\alpha \le \gamma$. Hai tập club luôn có phần tử chung phía trên $\gamma$. Với các tập dừng thì có đủ chỗ cho tất cả.

::: example ex:gchl-even-guess (Các số thứ tự chẵn và lẻ)
Mỗi số thứ tự có dạng $\lambda + n$ với $\lambda = 0$ hoặc $\lambda$ giới hạn, và $n \in \omega$. Cho $E \subseteq \omega_1$ là tập các số thứ tự có $n$ chẵn, và $O$ là tập các số thứ tự có $n$ lẻ. Bộ lọc club trên $\omega_1$ không phải là một siêu lọc (@thm:club-ulam). Vậy có một tập dừng $S$ mà phần bù cũng là một tập dừng. Đặt
$$ A_\alpha = \begin{cases} E \cap \alpha & \text{nếu } \alpha \in S, \\ O \cap \alpha & \text{nếu } \alpha \notin S . \end{cases} $$
Dãy này bắt được $E$ tại mỗi $\alpha \in S$, và bắt được $O$ tại mỗi $\alpha \notin S$. Cả hai tập các chỗ này đều là tập dừng. Dãy không bắt được tập $\{0\} \cup O$ tại chỗ $\alpha \ge 2$ nào. Vậy đây không phải là một dãy kim cương.

Với $\aleph_1$ tập dừng đôi một rời nhau, ta có thể bắt được $\aleph_1$ tập cho trước. Lý thuyết ZFC cho các tập dừng như vậy (Mục 9.7 của F3). Nguyên lý $\Diamond$ hứa nhiều hơn: nó bắt được cả $2^{\aleph_1}$ tập con, và không tập nào trong số đó được cho trước.
:::

## Chứng minh trong L

Làm thế nào để có các phỏng đoán cho những tập mà ta không biết? Ý tưởng là phỏng đoán *phản ví dụ đầu tiên*. Tại mỗi số thứ tự giới hạn $\alpha$, ta hỏi có tập nào thoát khỏi mọi phỏng đoán đã đưa ra cho đến lúc đó không. Nếu có, ta lấy tập đầu tiên như vậy theo thứ tự $<_{\mathbf{L}}$ làm phỏng đoán tiếp theo. Nếu cuối cùng có một tập $A \subseteq \omega_1$ thoát được thì ta lấy tập $A$ đầu tiên như vậy, và xét nó trong một mô hình con đếm được. Trong mô hình con này, tập $A$ bị cắt tại một $\alpha$ nào đó. Thế giới nhỏ nói rằng $A \cap \alpha$ là tập đầu tiên thoát được ở phía dưới $\alpha$. Vậy nó là phỏng đoán của ta tại $\alpha$, và $A$ không thoát.

Chứng minh có nhiều chi tiết. Ở lần đọc đầu bạn có thể bỏ qua nó. Ý tưởng ở trên và phát biểu là đủ cho phần còn lại của chương.

::: theorem thm:gchl-diamond (Jensen)
Nếu $\mathbf{V} = \mathbf{L}$ thì $\Diamond$ đúng.
:::

::: proof
Với một số thứ tự giới hạn $\alpha \le \omega_1$, một tập $C \subseteq \alpha$ được gọi là một tập club trong $\alpha$ nếu nó không bị chặn trong $\alpha$ và chứa mỗi số thứ tự giới hạn $\gamma < \alpha$ với $\sup(C \cap \gamma) = \gamma$. Với một hàm $s$ trên $\alpha$ có các giá trị là các cặp, ta xét tính chất sau đây của một cặp $(A, C)$:
$$ P(\alpha, s, A, C) : \quad A \subseteq \alpha, \ C \text{ là một tập club trong } \alpha, \text{ và } A \cap \gamma \ne A_\gamma \text{ với mỗi } \gamma \in C , $$ {#eq:gchl-escape}
trong đó $A_\gamma$ là thành phần thứ nhất của $s(\gamma)$. Tính chất này nói rằng $A$ thoát khỏi các phỏng đoán của $s$ trên tập club $C$. Mọi lượng từ trong đó đều bị chặn, nên tính chất này là tuyệt đối với các tập bắc cầu.

*Định nghĩa của dãy.* Ta định nghĩa $s(\alpha) = (A_\alpha, C_\alpha)$ với $\alpha < \omega_1$ bằng đệ quy.

- Cho $\alpha$ là một số thứ tự giới hạn. Nếu có một cặp $(A, C)$ thỏa $P(\alpha, s \restriction \alpha, A, C)$ thì cho $(A_\alpha, C_\alpha)$ là cặp đầu tiên như vậy theo thứ tự $<_{\mathbf{L}}$. Nếu không có cặp nào, đặt $A_\alpha = C_\alpha = \emptyset$.
- Nếu $\alpha$ là $0$ hoặc là một số thứ tự kế tiếp, đặt $A_\alpha = C_\alpha = \emptyset$. Những chỗ này sẽ không có vai trò gì.

Ta khẳng định rằng $(A_\alpha : \alpha < \omega_1)$ là một dãy kim cương. Giả sử không phải. Khi đó có một $A \subseteq \omega_1$ sao cho tập các chỗ mà $A$ bị bắt không phải là tập dừng, nên tập này rời với một tập club $C$. Điều đó có nghĩa là $P(\omega_1, s, A, C)$ đúng. Cho $(A, C)$ là cặp đầu tiên có tính chất này theo thứ tự $<_{\mathbf{L}}$.

*Mọi đối tượng đều thuộc $L_{\omega_2}$.* Theo @lem:gchl-subsets, $A, C \in L_{\omega_2}$. Với $\alpha$ đếm được, mỗi cặp $(A', C')$ các tập con của $\alpha$ thuộc $H(\omega_1) = L_{\omega_1}$ (@exr:cstr-h-omega-one). Tập $L_{\omega_2}$ thỏa ZF, trừ tiên đề tập lũy thừa, và thỏa $\sigma$ (@prop:cstr-l-kappa). Vậy ta thực hiện được phép đệ quy cho $s$ bên trong $L_{\omega_2}$. Ở mỗi bước, $L_{\omega_2}$ thấy cùng các cặp như $\mathbf{V}$, đánh giá đúng tính chất $P$, và so sánh đúng các cặp theo @prop:gchl-order-absolute. Vậy phép đệ quy cho cùng một hàm, và $s \in L_{\omega_2}$.

*Tính định nghĩa được.* Số thứ tự $\omega_1$ định nghĩa được trong $L_{\omega_2}$ không có tham số (@ex:gchl-collapse-omega-two). Vậy hàm $s$ định nghĩa được trong $L_{\omega_2}$ bằng phép đệ quy của nó. Cặp $(A, C)$ là cặp đầu tiên thỏa $P(\omega_1, s, A, C)$, và $L_{\omega_2}$ là một đoạn đầu của $<_{\mathbf{L}}$. Vậy cặp này cũng định nghĩa được trong $L_{\omega_2}$.

*Một mô hình con đếm được.* Cho $X \preccurlyeq L_{\omega_2}$ đếm được (@thm:lsk-downward). Khi đó $\omega_1$, $s$, $A$ và $C$ thuộc $X$, vì chúng định nghĩa được. Theo @ex:gchl-collapse-omega-two, $\alpha = X \cap \omega_1$ là một số thứ tự giới hạn đếm được, phép co là $\pi : X \to L_\beta$, và
$$ \pi(\omega_1) = \alpha, \qquad \pi(A) = A \cap \alpha, \qquad \pi(C) = C \cap \alpha . $$

*Ảnh của $s$.* Các phần tử của $s$ là các cặp $(\gamma, s(\gamma))$ với $\gamma < \omega_1$. Một cặp như vậy thuộc $X$ khi và chỉ khi $\gamma \in X$, tức là $\gamma < \alpha$. Với $\gamma < \alpha$, tập $s(\gamma) = (A_\gamma, C_\gamma)$ thuộc $X$, và $A_\gamma$ và $C_\gamma$ là các tập con của $\gamma \subseteq X$. Vậy $\pi$ không dời $A_\gamma$ và $C_\gamma$, nên cũng không dời $s(\gamma)$ và $(\gamma, s(\gamma))$. Vậy $\pi(s) = \{(\gamma, s(\gamma)) : \gamma < \alpha\} = s \restriction \alpha$.

*Điều mà $L_\beta$ nói.* Tập $L_{\omega_2}$ thỏa câu “$(A, C)$ là cặp đầu tiên thỏa $P(\omega_1, s, A, C)$”. Ánh xạ $\pi$ là một đẳng cấu từ một mô hình con sơ cấp. Vậy $L_\beta$ thỏa
$$ (A \cap \alpha, C \cap \alpha) \text{ là cặp đầu tiên thỏa } P(\alpha, s \restriction \alpha, A \cap \alpha, C \cap \alpha) . $$
Câu này có đúng cả trong $\mathbf{V}$ không? Tính chất $P$ là tuyệt đối. Theo @thm:gchl-condensation, câu $\sigma$ đúng trong $L_\beta$, nên $L_\beta$ có đúng thứ tự $<_{\mathbf{L}}$, và $L_\beta$ là một đoạn đầu. Một cặp nhỏ hơn có tính chất $P$ sẽ thuộc $L_\beta$, và $L_\beta$ sẽ thấy cặp đó. Vậy câu này đúng trong $\mathbf{V}$.

*Kết thúc.* Số thứ tự $\alpha$ là một số thứ tự giới hạn. Vậy theo định nghĩa của dãy, $(A_\alpha, C_\alpha) = (A \cap \alpha, C \cap \alpha)$. Nói riêng, $A \cap \alpha = A_\alpha$. Nhưng $C \cap \alpha$ là một tập club trong $\alpha$, nên $C$ không bị chặn trong $\alpha$, và $\alpha \in C$ vì $C$ đóng. Theo cách chọn $C$, ta có $A \cap \alpha \ne A_\alpha$. Đây là một mâu thuẫn.
:::

Thứ tự này được dùng hai lần, ở hai cỡ khác nhau. Trong phép đệ quy, ta chọn cặp đầu tiên cho một $\alpha$ đếm được. Trong chứng minh phản chứng, ta chọn cặp đầu tiên cho $\omega_1$. Bổ đề cô đặc so sánh hai lựa chọn này. Với một hàm chọn tùy ý, cách này không dùng được.

## Từ các phỏng đoán đến giả thuyết continuum

::: proposition prop:gchl-diamond-ch (Nguyên lý kim cương kéo theo CH)
Nếu $\Diamond$ đúng thì $2^{\aleph_0} = \aleph_1$.
:::

::: proof
Cho $(A_\alpha : \alpha < \omega_1)$ là một dãy kim cương và $x \subseteq \omega$. Khi đó $x$ cũng là một tập con của $\omega_1$. Tập $\{\alpha < \omega_1 : \alpha \ge \omega\}$ là một tập club, nên có một $\alpha \ge \omega$ với $x \cap \alpha = A_\alpha$. Vì $x \subseteq \omega \subseteq \alpha$, điều này có nghĩa là $x = A_\alpha$. Vậy mỗi số thực có trong danh sách $(A_\alpha : \alpha < \omega_1)$, và có nhiều nhất là $\aleph_1$ số thực. Theo định lý Cantor, có ít nhất là $\aleph_1$ số thực.
:::

Chứng minh chỉ dùng nguyên lý này cho các tập $A$ bị chặn. Với một tập $A$ không bị chặn, các phỏng đoán nói nhiều hơn: chúng nói điều gì đó về mọi tập con của $\omega_1$ tại các chỗ đếm được. Đây là lý do vì sao $\Diamond$ rất hữu ích cho các phép dựng gồm $\omega_1$ bước. Một phép dựng như vậy phải xử lý $2^{\aleph_1}$ trở ngại có thể xảy ra, mà chỉ có $\aleph_1$ bước. Nhờ $\Diamond$, ở bước $\alpha$ phép dựng xử lý một trở ngại được phỏng đoán. Mục sau làm điều này cho bài toán Suslin.

::: example ex:gchl-implications (Một chuỗi các phép kéo theo)
Ta đã chứng minh trong ZFC:
$$ \mathbf{V} = \mathbf{L} \ \Longrightarrow \ \Diamond \ \Longrightarrow \ 2^{\aleph_0} = \aleph_1 \ \Longrightarrow \ 2^{\aleph_0} < 2^{\aleph_1} . $$
Mũi tên thứ nhất là @thm:gchl-diamond, mũi tên thứ hai là @prop:gchl-diamond-ch. Với mũi tên thứ ba, $2^{\aleph_0} = \aleph_1 < 2^{\aleph_1}$ theo định lý Cantor.

Không thể đảo ngược mũi tên nào trong ZFC, nếu ZFC phi mâu thuẫn. Với mũi tên thứ nhất và thứ ba, phương pháp forcing cho các mô hình: một mô hình có $\Diamond$ và một số thực mới, và một mô hình có $2^{\aleph_0} = \aleph_2$ và $2^{\aleph_1} = \aleph_3$ (Chương 6 đến Chương 8). Với mũi tên thứ hai, Jensen tìm được một mô hình của CH mà trong đó $\Diamond$ sai [@devlinjohnsbraten1974]. Ta không chứng minh điều này.
:::

@fig:gchl-implications vẽ chuỗi này cùng với hai hệ quả nữa.

::: figure fig:gchl-implications {fig=f9-gchl-implications width=0.95}
Những gì suy ra từ $\mathbf{V} = \mathbf{L}$ trong chương này. Mỗi mũi tên là một phép kéo theo mà ZFC chứng minh, kèm theo nơi có chứng minh. Các phát biểu yếu nhất ở bên phải. GCH và $\Diamond$ đều cho CH, và $\Diamond$ còn cho một cây Suslin.
:::

::: check chk:gchl-diamond
1. Cho $(A_\alpha)$ là một dãy kim cương. Thay đổi hữu hạn phỏng đoán. Dãy mới có còn là một dãy kim cương không? Nếu ta thay đổi các phỏng đoán tại mọi số thứ tự kế tiếp thì sao?
2. Vì sao phép đệ quy trong chứng minh của @thm:gchl-diamond mang theo cả các thành phần thứ hai $C_\alpha$?
3. Một dãy bắt được mỗi $A \subseteq \omega_1$ ít nhất là một lần tại một chỗ $\alpha \ge \omega$. Có suy ra CH không?
4. Chứng minh của @thm:gchl-diamond dùng ở đâu việc $\alpha$ là một số thứ tự giới hạn?
:::
