---
title: "Các nhóm thương"
source: content/T5-local-fields/07-ramification-groups/04-lrmg-quotients.md
source_hash: "0dcdf1cb"
translator: agent
reviewed_by: ""
---

Dãy các nhóm phân nhánh là một bản sao của một phần của lọc của nhóm các phần tử khả nghịch của $L$. Ánh xạ tương ứng là $\sigma \mapsto \frac{\sigma(\Pi)}\Pi$. Trong @prop:lunr-tame-group, ta đã dùng ánh xạ này cho các mở rộng phân nhánh hiền, và ở đó chỉ cần xét lớp modulo $\Pi$. Bây giờ ta đi qua mọi mức. Nhắc lại rằng $U_L^{(0)} = U_L$, $U_L/U_L^{(1)} \cong \ell^\times$, và $U_L^{(i)}/U_L^{(i + 1)} \cong \ell$ với $i \geq 1$ (@prop:lcdv-filtration).

::: theorem thm:lrmg-quotients (Các nhóm thương của dãy) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Với mỗi $i \geq 0$, ánh xạ
$$ \theta_i \colon G_i/G_{i + 1} \to U_L^{(i)}/U_L^{(i + 1)} , \qquad \sigma \mapsto \frac{\sigma(\Pi)}\Pi , $$ {#eq:lrmg-theta}
là một đồng cấu đơn ánh. Nó không phụ thuộc vào cách chọn phần tử đơn trị hóa $\Pi$. Do đó $G_0/G_1$ đẳng cấu với một nhóm con của $\ell^\times$, và với $i \geq 1$, nhóm $G_i/G_{i + 1}$ đẳng cấu với một nhóm con của nhóm cộng $\ell$.
:::

::: proof
Cho $\sigma \in G_i$ với $i \geq 0$. Theo phần 6 của @prop:lrmg-lower, thương $\frac{\sigma(\Pi)}\Pi$ thuộc $U_L^{(i)}$, và nó thuộc $U_L^{(i + 1)}$ khi và chỉ khi $\sigma \in G_{i + 1}$.

*Một phần tử đơn trị hóa khác.* Nó có dạng $u\Pi$ với $u$ là một phần tử khả nghịch của $L$. Ta có
$$ \frac{\sigma(u\Pi)}{u\Pi} = \frac{\sigma(u)}u \cdot \frac{\sigma(\Pi)}\Pi . $$
Ở đây $\sigma(u) - u$ chia hết cho $\Pi^{i + 1}$, vì $\sigma \in G_i$. Do đó $\frac{\sigma(u)}u \in U_L^{(i + 1)}$, và lớp không thay đổi.

*Tính chất đồng cấu.* Cho $\sigma, \tau \in G_i$. Khi đó
$$ \frac{\sigma\tau(\Pi)}\Pi = \frac{\sigma(\tau(\Pi))}{\tau(\Pi)} \cdot \frac{\tau(\Pi)}\Pi . $$
Phần tử $\tau(\Pi)$ là một phần tử đơn trị hóa. Do đó thừa số thứ nhất có cùng lớp với $\frac{\sigma(\Pi)}\Pi$. Hạt nhân của $G_i \to U_L^{(i)}/U_L^{(i + 1)}$ là $G_{i + 1}$, theo nhận xét đầu tiên.
:::

Với $i \geq 1$, đẳng cấu $U_L^{(i)}/U_L^{(i + 1)} \cong \ell$ biến lớp của $1 + a\Pi^i$ thành lớp của $a$. Đẳng cấu này phụ thuộc vào $\Pi$. Khi viết $\theta_i(\sigma) \in \ell$, ta đã chọn một phần tử đơn trị hóa.

::: corollary cor:lrmg-structure (Cấp của các nhóm) {lean="none: chứng minh cần các đơn ánh từ các thương của dãy vào các nhóm đơn vị, mà thư viện này chưa phát biểu"}
Gọi $p$ là đặc số của $k$.

1. Nếu $p = 0$ thì $G_1 = 1$, và $G_0$ là nhóm cyclic.
2. Nếu $p > 0$ thì $G_0/G_1$ là nhóm cyclic có cấp nguyên tố cùng nhau với $p$. Với $i \geq 1$, nhóm $G_i/G_{i + 1}$ là tích của các nhóm cyclic cấp $p$. Nhóm $G_1$ là một $p$-nhóm, và là $p$-nhóm con Sylow duy nhất của $G_0$.
3. Nếu $k$ hữu hạn với $q$ phần tử thì $\lvert G_0/G_1 \rvert$ là ước của $q^f - 1$. Nếu $G$ là nhóm abel thì số này là ước của $q - 1$.
:::

::: proof
Một nhóm con hữu hạn của nhóm nhân của một trường là nhóm cyclic (@prop:fab-field-cyclic). Khi đặc số là $p > 0$, không phần tử nào của $\ell^\times$ có cấp $p$, vì $x^p - 1 = (x - 1)^p$. Do đó $G_0/G_1$ là nhóm cyclic có cấp nguyên tố cùng nhau với $p$ trong phần 2, và là nhóm cyclic trong phần 1.

Nếu $p = 0$ thì nhóm cộng $\ell$ không có nhóm con hữu hạn nào ngoài $0$. Do đó $G_1 = G_2 = \dots = 1$. Nếu $p > 0$ thì $px = 0$ với mọi $x \in \ell$. Do đó mỗi $G_i/G_{i + 1}$ với $i \geq 1$ là một không gian vectơ hữu hạn trên $\mathbb{F}_p$. Cấp của $G_1$ là tích các cấp của những nhóm thương này, nên là một lũy thừa của $p$. Chỉ số của $G_1$ trong $G_0$ nguyên tố cùng nhau với $p$, nên $G_1$ là một nhóm con Sylow. Nó là nhóm con chuẩn tắc, nên nó là nhóm con Sylow duy nhất.

Đối với phần 3, nhóm $\ell^\times$ có $q^f - 1$ phần tử. Giả sử $G$ là nhóm abel, lấy $\sigma \in G_0$, và lấy $\varphi \in G$ tác động trên $\ell$ theo $\alpha \mapsto \alpha^q$. Khi đó $\varphi\sigma\varphi^{-1} = \sigma$. Như trong chứng minh của @eq:lunr-tame-relation, từ đó ta được $\theta_0(\sigma)^q = \theta_0(\sigma)$. Vậy $\theta_0(\sigma) \in \mathbb{F}_q^\times$.
:::

Do đó cấp của $G_0/G_1$ là phần của $e$ nguyên tố cùng nhau với $p$, và cấp của $G_1$ là lũy thừa của $p$ trong $e$.

::: corollary cor:lrmg-solvable (Các nhóm Galois trên một trường địa phương đều giải được) {lean="none: chứng minh cần cấu trúc của các nhóm phân nhánh, mà thư viện này chưa phát biểu"}
Cho $K$ là một trường địa phương. Khi đó nhóm Galois của mỗi mở rộng Galois hữu hạn của $K$ là một [[solvable-group|nhóm giải được]].
:::

::: proof
Xét dãy $G \supseteq G_0 \supseteq G_1 \supseteq \dots \supseteq G_n = 1$ gồm các nhóm con chuẩn tắc. Nhóm thương $G/G_0 \cong \operatorname{Gal}(\ell/k)$ là nhóm cyclic, vì $k$ hữu hạn. Theo @thm:lrmg-quotients, mọi nhóm thương khác đều là nhóm abel. Dùng $n + 1$ lần phần 3 của @thm:solv-closure, ta suy ra $G$ giải được.
:::

Hệ quả này cho một kết luận về các phương trình. Trường phân rã của một đa thức $g(x)$ trên $\mathbb{Q}_p$ có nhóm Galois giải được. Do đó trên $\mathbb{Q}_p$, mọi phương trình đều giải được bằng căn thức (@thm:kumm-criterion). Nói riêng, không đa thức nào trên $\mathbb{Q}_p$ có nhóm $S_5$, trong khi trên $\mathbb{Q}$ có những đa thức bậc năm có nhóm này.

::: example ex:lrmg-reduction-five (Một nhóm phân rã không bao giờ là $S_5$)
Đa thức $g(x) = x^5 - 4x + 2$ có nhóm $S_5$ trên $\mathbb{Q}$ (@thm:quin-example). Gọi $L$ là trường phân rã của nó trên $\mathbb{Q}$, và $w$ là một chỗ của $L$ nằm trên $p$. Theo @thm:lext-decomposition, nhóm Galois của $L_w/\mathbb{Q}_p$ là nhóm con $D_w$ của $S_5$. Nhóm này giải được. Các nhóm con giải được của $S_5$ có nhiều nhất $24$ phần tử, nên $L$ có ít nhất $5$ chỗ nằm trên mỗi số nguyên tố $p$.

Lấy $p = 2$. Khi đó $g(x)$ là một đa thức Eisenstein. Một nghiệm của nó sinh ra một mở rộng phân nhánh hoàn toàn và phân nhánh hiền bậc $5$ của $\mathbb{Q}_2$, tức là $\mathbb{Q}_2(\sqrt[5]{\pi'})$ với $\pi'$ là một phần tử đơn trị hóa của $\mathbb{Q}_2$ (@thm:lunr-tame). Trường phân rã còn chứa $\zeta_5$, và cấp của $2$ modulo $5$ là $4$. Do đó $L_w/\mathbb{Q}_2$ có $e = 5$ và $f = 4$, nhóm $D_w$ có $20$ phần tử, và $L$ có $6$ chỗ nằm trên $2$.
:::

Những nhóm nào có thể xuất hiện? Cấu trúc này rất chặt chẽ: một $p$-nhóm chuẩn tắc $G_1$, một nhóm cyclic $G_0/G_1$ có cấp nguyên tố cùng nhau với $p$, và một nhóm cyclic ở trên cùng.

::: example ex:lrmg-a4 (Nhóm $A_4$)
Giả sử $G = A_4$ đối với một trường địa phương $K$. Các nhóm con chuẩn tắc của $A_4$ là $1$, nhóm $V$ có cấp $4$, và $A_4$. Nhóm $A_4$ không có nhóm thương cyclic nào có cấp lớn hơn $3$, và $V$ không phải là nhóm cyclic. Nếu $G_1 = 1$ thì $G_0$ là một nhóm con chuẩn tắc cyclic, nên $G_0 = 1$ và $G$ là nhóm cyclic. Điều này sai. Vậy $G_1 = V$ hoặc $G_1 = A_4$. Nhóm thứ hai không phải là một $p$-nhóm. Do đó $G_1 = V$ và $p = 2$. Với $p$ lẻ, trường $\mathbb{Q}_p$ không có mở rộng nào với nhóm $A_4$. Với $p = 2$, hoặc $G_0 = V$ với $f = 3$, hoặc $G_0 = A_4$ với $e = 12$. Trong trường hợp thứ hai, $3$ là ước của $q^f - 1$ với $f = 1$. Do đó $q \equiv 1 \pmod 3$, và không thể có $K = \mathbb{Q}_2$.
:::

::: pitfall pit:lrmg-wild (Hoang dã không có nghĩa là abel)
Các nhóm thương $G_i/G_{i + 1}$ là nhóm abel, nhưng $G_1$ có thể là một $p$-nhóm không abel. @exr:lrmg-quaternion nghiên cứu trường hợp nhóm quaternion cấp $8$. Nhóm $G_0$ cũng không nhất thiết là nhóm abel, như ví dụ về nhóm $S_3$ trên $\mathbb{Q}_3$ cho thấy. Trong @prop:lunr-tame-group, nhóm quán tính là nhóm cyclic, vì ở đó $G_1 = 1$.
:::

::: check chk:lrmg-quotients
1. Tính $\theta_2(\sigma_4)$ đối với $\mathbb{Q}_3(\zeta_9)$ và $\Pi = \zeta - 1$, như một phần tử của $\mathbb{F}_3$.
2. Cho $L/\mathbb{Q}_5$ là một mở rộng Galois phân nhánh hoàn toàn bậc $20$. Cấp của $G_0$ và của $G_1$ là bao nhiêu?
3. Chứng tỏ rằng một mở rộng Galois của $\mathbb{Q}_2$ có nhóm Galois cấp lẻ là phân nhánh hiền.
:::
