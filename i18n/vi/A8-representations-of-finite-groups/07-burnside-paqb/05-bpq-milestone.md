---
title: "Định lý Burnside"
source: content/A8-representations-of-finite-groups/07-burnside-paqb/05-bpq-milestone.md
source_hash: "97db5b65"
translator: agent
reviewed_by: ""
---

A3 đã phát biểu định lý Burnside là @thm:solv-burnside và để phần chứng minh lại cho tập này. Mục này đưa ra chứng minh đó. Thêm một bước nữa biến bổ đề lớp thành một phép thử tính đơn: một lớp có cỡ là một lũy thừa của một số nguyên tố và lớn hơn $1$ thì nhóm không thể đơn. Sau đó phép quy nạp và hai sự kiện về Sylow từ A3 hoàn tất chứng minh.

## Các lớp có cỡ là lũy thừa nguyên tố

::: theorem thm:bpq-prime-power-class (Các lớp có cỡ lũy thừa nguyên tố) {lean="none: Mathlib chưa có định lý Burnside về các nhóm cấp p^a q^b, và chứng minh của nó dựa vào bổ đề lớp của Burnside, phần này được để lại cho một lượt sau"}
Cho $p$ là một số nguyên tố và $k \ge 1$. Nếu một nhóm hữu hạn $G$ có một lớp gồm $p^k$ phần tử, thì $G$ không đơn.
:::

::: proof
Giả sử $G$ đơn, và lấy $g$ thuộc lớp $C$ với $|C| = p^k$. Vì $|C| > 1$, nên $g \notin Z(G)$ và $g \ne 1$. Vậy $G$ không abel, và nhóm con chuẩn tắc $Z(G)$ khác $G$. Vì $G$ đơn, $Z(G) = 1$.

Lấy $\chi \in \operatorname{Irr}(G)$ với $\chi \ne 1$, và gọi $\rho$ là một biểu diễn có đặc trưng $\chi$. Hạt nhân của nó là một nhóm con chuẩn tắc (@prop:ctab-kernel). Hạt nhân này khác $G$, vì $\chi$ bất khả quy và không tầm thường. Vậy $\ker\chi = 1$, và $\rho$ là đơn ánh.

Bây giờ giả sử thêm $p \nmid \chi(1)$. Khi đó $\gcd(|C|, \chi(1)) = 1$, nên $\chi(g) = 0$ hoặc $|\chi(g)| = \chi(1)$ theo @thm:bpq-class-lemma. Trong trường hợp thứ hai, $\rho(g) = cI$ theo @prop:chor-basic, phần 4. Khi đó $\rho(g)$ giao hoán với mọi $\rho(h)$, và vì $\rho$ là đơn ánh, $g$ giao hoán với mọi $h$. Điều này cho $g \in Z(G) = 1$, vô lý. Vậy $\chi(g) = 0$ với mọi $\chi \ne 1$ mà $p \nmid \chi(1)$.

Các cột của $1$ và $g$ trực giao với nhau theo @thm:ctab-column-orthogonality, và đặc trưng tầm thường cho số hạng $1$. Vậy
$$ 0 = \sum_{\chi \in \operatorname{Irr}(G)} \chi(1)\chi(g) = 1 + \sum_{\chi \ne 1,\ p \mid \chi(1)} \chi(1)\chi(g) . $$
Chia cho $p$. Khi đó $-1/p$ là tổng của các tích $(\chi(1)/p)\,\chi(g)$, trong đó $\chi(1)/p$ là một số nguyên. Tổng này là một số nguyên đại số theo @prop:bpq-character-values và @thm:bpq-ring. Nhưng $-1/p$ là số hữu tỉ và không phải số nguyên, trái với @prop:bpq-rational.
:::

Nhóm $A_5$ là nhóm đơn, và các cỡ lớp $15, 20, 12, 12$ của nó không phải lũy thừa nguyên tố, đúng như định lý đòi hỏi. Nhóm $A_4$ có các cỡ lớp $1, 3, 4, 4$, và lớp có cỡ $3$ cùng với $1$ tạo thành nhóm con chuẩn tắc $V_4$.

Chứng minh cũng cho thấy nhóm con chuẩn tắc đến từ đâu. Lấy $G = S_4$ và $g = (1\ 2)(3\ 4)$, lớp của nó có $3$ phần tử, nên $p = 3$. Các đặc trưng $\chi \ne 1$ với $3 \nmid \chi(1)$ là $\operatorname{sgn}$ và $\chi_2$. Cả hai đều nhận giá trị $\chi(1)$ tại $g$, nên $g$ tác động như phép đồng nhất trong cả hai biểu diễn. Vậy $g$ nằm trong các hạt nhân: $\ker \operatorname{sgn} = A_4$ và $\ker \chi_2 = V_4$. Đây là các nhóm con chuẩn tắc thực sự và khác $1$. Hệ thức theo cột của chứng minh có dạng
$$ 1 \cdot 1 + 1 \cdot 1 + 2 \cdot 2 + 3 \cdot (-1) + 3 \cdot (-1) = 0 . $$
Ở đây hai đặc trưng bậc $3$ cho $-6$, một bội của $3$, và ba đặc trưng còn lại cho $6$. Trong một nhóm đơn, các đặc trưng với $3 \nmid \chi(1)$ chỉ cho số hạng $1$ của đặc trưng tầm thường, và $1$ không phải bội của $3$.

## Định lý

::: theorem thm:bpq-burnside (Định lý $p^a q^b$ của Burnside) {lean="none: Mathlib chưa có định lý Burnside về các nhóm cấp p^a q^b, và chứng minh của nó dựa vào bổ đề lớp của Burnside, phần này được để lại cho một lượt sau"}
Cho $p$ và $q$ là các số nguyên tố và $a, b \ge 0$. Mọi nhóm cấp $p^aq^b$ đều giải được.
:::

Đây là **định lý $p^a q^b$ của Burnside**, cột mốc của chương.

::: proof
Ta dùng quy nạp theo $|G|$. Một nhóm cấp $1$ là giải được. Cho $|G| = p^aq^b > 1$, và giả sử định lý đúng với mọi cấp nhỏ hơn có dạng này. Nếu $G$ abel, thì nó giải được. Vậy giả sử $G$ không abel. Chỉ cần tìm một nhóm con chuẩn tắc $N$ với $1 \ne N \ne G$. Khi đó $N$ và $G/N$ có cấp $p^{a'}q^{b'}$ nhỏ hơn $|G|$, nên chúng giải được theo giả thiết quy nạp. Khi đó $G$ giải được theo A3, @thm:solv-closure, phần 3.

Nếu $a = 0$ hoặc $b = 0$, thì $G$ là một $p$-nhóm hoặc một $q$-nhóm. Tâm của nó khác $1$ theo A3, @prop:act-p-group-center. Tâm khác $G$, vì $G$ không abel. Vậy $N = Z(G)$ thỏa mãn.

Cho $a, b \ge 1$. Theo A3, @thm:syl-first, $G$ có một nhóm con $Q$ cấp $q^b$. Tâm của nó khác $1$, nên chọn $g \in Z(Q)$ với $g \ne 1$. Mọi phần tử của $Q$ giao hoán với $g$, nên $Q \le C_G(g)$. Gọi $C$ là lớp của $g$. Theo A3, @prop:act-class-size, $|C| = [G : C_G(g)]$, và số này chia hết $[G : Q] = p^a$.

Nếu $|C| = 1$, thì $g \in Z(G)$. Vậy $Z(G) \ne 1$, và $N = Z(G)$ thỏa mãn như trên. Nếu $|C| = p^k$ với $k \ge 1$, thì $G$ không đơn theo @thm:bpq-prime-power-class. Vì $G \ne 1$, điều này cho một nhóm con chuẩn tắc $N$ với $1 \ne N \ne G$.
:::

Ta chạy chứng minh trên hai nhóm. Với $A_4$ cấp $2^2 \cdot 3$, lấy $q = 3$ và $Q = \langle (1\ 2\ 3) \rangle$, và $g = (1\ 2\ 3)$. Khi đó $C_G(g) = Q$ và $|C| = 12/3 = 4 = 2^2$. Vậy $A_4$ không đơn, và quả thật $V_4$ là chuẩn tắc. Với $S_4$ cấp $2^3 \cdot 3$, lấy $q = 2$ và một $2$-nhóm con Sylow $Q \cong D_4$. Tâm của nó sinh bởi một tích của hai phép chuyển vị, và lớp của tích này trong $S_4$ có $3$ phần tử. Vậy bước này dùng $p = 3$, như trong ví dụ sau @thm:bpq-prime-power-class.

@fig:bpq-proof cho thấy các kết quả của chương dẫn vào chứng minh như thế nào. Định lý nói rằng các bậc chia hết cấp là một nhánh phụ: bổ đề lớp không dùng nó, nhưng có dùng các đặc trưng trung tâm từ cùng mục đó. Chỉ có phần lý thuyết nhóm ở bên phải là đến từ A3.

::: figure fig:bpq-proof {fig=a8-bpq-proof width=0.95}
Các kết quả của chương dẫn đến định lý Burnside. Một mũi tên đi từ một kết quả tới một kết quả dùng nó. Để hình vẽ được rõ ràng, phần lớn các lần dùng về sau của @thm:bpq-ring và @prop:bpq-rational không được vẽ. Các ô bên trái nói về số nguyên đại số, các ô ở giữa nói về đặc trưng, và các ô bên phải là các sự kiện từ A3 về tâm và nhóm con Sylow.
:::

Cùng với A3, @lem:solv-simple, định lý nói rằng một nhóm đơn không abel có cấp với ít nhất ba ước nguyên tố. Đây là phát biểu của @fig:bpq-orders. Cấp $60 = 2^2 \cdot 3 \cdot 5$ của $A_5$ có ba ước nguyên tố, và @thm:alt-a5-simple của A3 cho thấy ba là đủ.

::: check chk:bpq-milestone
1. Trong các cấp $72$, $100$, $120$, $200$ và $360$, @thm:bpq-burnside áp dụng được cho những cấp nào?
2. Nhóm $S_4$ có các cỡ lớp $1, 6, 3, 8, 6$. Những lớp nào có cỡ là lũy thừa nguyên tố lớn hơn $1$? Mỗi lớp đó sinh ra nhóm con chuẩn tắc nào?
3. Trong chứng minh của @thm:bpq-burnside, tại sao $g$ được lấy trong tâm của $Q$, mà không phải là một phần tử bất kỳ cấp $q$?
:::
