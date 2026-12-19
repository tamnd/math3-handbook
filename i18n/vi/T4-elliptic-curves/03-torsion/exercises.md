---
title: Bài tập
source: content/T4-elliptic-curves/03-torsion/exercises.md
source_hash: "61ebf1e8"
translator: agent
reviewed_by: ""
---

::: exercise exr:tors-order-two-x3-4x {level=1}
Hãy tìm các điểm cấp 2 trên $y^2 = x^3 - 4x$ trên $\mathbb{Q}$. $E(\mathbb{Q})[2]$ có phải là toàn bộ $E[2]$ không?
:::

::: exercise exr:tors-two-three-finite {level=1}
$(2, 3)$ có phải là một điểm có cấp hữu hạn trên $y^2 = x^3 + 1$ không? Hãy tính $2P$ và $3P$ với $P = (2, 3)$ và cho biết cấp của nó.
:::

::: exercise exr:tors-delta-x3-8 {level=1}
Hãy tính $\Delta$ cho $y^2 = x^3 + 8$. Tại những số nguyên tố nào phương trình này có rút gọn xấu? Nó có tối tiểu tại 2 và tại 3 không, và đường cong có rút gọn xấu tại đó không?
:::

::: exercise exr:tors-lean-bound {level=1 lean=true}
Với $y^2 = x^3 + 1$, chặn của @thm:tors-nagell-lutz là $y^2 \mid 4 \cdot 0^3 + 27 \cdot 1^2$. Trong Lean, hãy chứng minh $3^2 \mid 4 \cdot 0^3 + 27 \cdot 1^2$ trên $\mathbb{N}$ và trên $\mathbb{Z}$ bằng `decide`. Sau đó hãy chứng minh, cũng bằng `decide`, rằng các $y$ với $0 < y \leq 27$ và $y^2 \mid 27$ đúng là 1 và 3.
:::

::: exercise exr:tors-x3-minus-2 {level=2}
Hãy chứng tỏ bằng @thm:tors-nagell-lutz rằng $y^2 = x^3 - 2$ có nhóm con xoắn tầm thường. Hãy suy ra rằng $(3, 5)$ có cấp vô hạn. Hãy kiểm tra kết quả bằng @thm:tors-reduction-injective tại $p = 5$ và $p = 7$.
:::

::: exercise exr:tors-x3-plus-4 {level=2}
Hãy tìm nhóm con xoắn của $y^2 = x^3 + 4$ bằng cách đếm điểm trên $\mathbb{F}_5$ và $\mathbb{F}_7$. Vì sao không được dùng $p = 3$? $\#\tilde{E}(\mathbb{F}_3)$ sẽ gợi ý sai điều gì?
:::

::: exercise exr:tors-psi3-general {level=2}
Cho $K$ là một trường trong đó $2 \neq 0$ và $3 \neq 0$, và $E : y^2 = f(x) = x^3 + ax + b$ là một đường cong eliptic trên $K$. (a) Hãy chứng tỏ rằng $\psi_3' = 12f$. (b) Hãy suy ra rằng $\psi_3$ có bốn nghiệm phân biệt trong $\overline{K}$. (c) Hãy suy ra rằng $E$ có đúng tám điểm cấp 3 trên $\overline{K}$.
:::

::: exercise exr:tors-37a {level=2}
Hãy tìm nhóm con xoắn của 37a, $y^2 + y = x^3 - x$. (a) Hãy dùng dạng rút gọn $Y^2 = X^3 - 16X + 16$ của nó và @thm:tors-reduction-injective tại $p = 3, 5, 7$. (b) Vì sao (a) không thể dùng $p = 2$, dù 37a có rút gọn tốt tại 2? (c) Hãy làm lại chặn với dạng của định lý cho các phương trình dạng đầy đủ đã được trích dẫn, tại $p = 2$ và $p = 3$.
:::

::: exercise exr:tors-x3-plus-4x {level=2}
Hãy tìm mọi điểm xoắn của $y^2 = x^3 + 4x$ bằng @alg:tors-nagell-lutz, và chứng tỏ rằng nhóm xoắn là nhóm cyclic cấp 4.
:::

::: exercise exr:tors-order-five {level=2}
Dạng chuẩn Tate $E(1, 1)$ là $y^2 - y = x^3 - x^2$. Hãy tính biệt thức của nó và các bội của $P = (0, 0)$, và kiểm tra rằng $P$ có cấp 5, như @prop:tors-tate-normal-form dự đoán.
:::

::: exercise exr:tors-mordell-table {level=2 compute=true}
Hãy tính $E(\mathbb{Q})_{\mathrm{tors}}$ cho $y^2 = x^3 + k$ với $1 \leq |k| \leq 100$ bằng @alg:tors-nagell-lutz. Với những $k$ nào thì có một điểm cấp 3? Hãy giải thích câu trả lời bằng @prop:tors-order-three-flex.
:::

::: exercise exr:tors-levels {level=3}
Cho $p$ là một số nguyên tố, và cho $P \in E(p)$ có mức $k \geq 1$, với một đường cong như trong @thm:tors-filtration. (a) Hãy dùng phần 2 của định lý để chứng tỏ rằng, với mọi $n \geq 1$, $nP \neq O$ và $nP$ có mức $k + v_p(n)$. (b) Hãy suy ra lại phần 3 của định lý. (c) Hãy đối chiếu (a) với @fig:tors-filtration.
:::

::: exercise exr:tors-filtration-proof {level=3}
Hãy điền hai bước của chứng minh @thm:tors-filtration. (a) Hãy rút ra hệ số góc tiếp tuyến tại $(t_1, s_1)$ từ @eq:tors-ts-curve và kiểm tra rằng nó bằng $V/U$ khi $t_1 = t_2$ và $s_1 = s_2$. (b) Cho $\mathbb{Z}_{(p)}$ là vành các số hữu tỉ $r$ với $v_p(r) \geq 0$. Hãy chứng tỏ rằng $P \mapsto t(P)$ cảm sinh một đồng cấu đơn ánh $E(p^k)/E(p^{5k}) \to p^k\mathbb{Z}_{(p)}/p^{5k}\mathbb{Z}_{(p)}$. (c) Hãy suy ra rằng $E(p^k)/E(p^{k+1})$ đẳng cấu với một nhóm con của $\mathbb{Z}/p\mathbb{Z}$.
:::

::: exercise exr:tors-reduction-proof {level=3}
Cho $E : y^2 = x^3 + ax + b$ với $a, b \in \mathbb{Z}$ và $p \nmid 2(4a^3 + 27b^2)$. (a) Hãy chứng tỏ rằng $\tilde{P}$ không phụ thuộc vào cách chọn bộ ba $(X, Y, Z)$, và nó nằm trên $\tilde{E}$. (b) Hãy chứng tỏ rằng ba điểm cấp 2 của $E$ trên $\overline{\mathbb{Q}}$, khi chúng hữu tỉ, có các rút gọn phân biệt và có cấp 2, không dùng @thm:tors-filtration.
:::

::: exercise exr:tors-order-nonzero-y {level=3}
(a) Trên một dạng rút gọn $y^2 = x^3 + ax + b$, hãy chứng tỏ rằng một điểm cấp $n \geq 3$ có $y \neq 0$. (b) Trên $y^2 - xy - 4y = x^3 - 4x^2$, hãy chứng tỏ rằng $(4, 0)$ có cấp 7, nên (a) sai với dạng đầy đủ. Điều kiện tọa độ nào thay cho $y \neq 0$ ở đó? (c) Cho $a, b \in \mathbb{Z}$ với $4a^3 + 27b^2$ không có ước chính phương. Hãy chứng tỏ rằng mọi điểm xoắn khác $O$ có $y \in \{0, 1, -1\}$, và tìm nhóm con xoắn của $y^2 = x^3 + x + 1$.
:::

::: exercise exr:tors-psi-degree {level=3}
Hãy chứng minh phần 1 của @prop:tors-division-recursion. Viết $\psi_n = q_n$ với $n$ lẻ và $\psi_n = y\,q_n$ với $n$ chẵn, và dùng quy nạp theo $n$ với hệ thức truy hồi của @alg:tors-division. Hãy kiểm tra rằng ở mỗi bước hai tích có cùng bậc, và các hệ số cao nhất của chúng hơn kém nhau $n$ với $n$ lẻ và 4 với $n$ chẵn.
:::

::: exercise exr:tors-lutz {level=4 source=lutz1937}
Lutz chứng minh định lý trên trường $\mathbb{Q}_p$ các số $p$-adic, nơi $v_p$ mở rộng thành một định giá với cùng các quy tắc. (a) Hãy đi qua @lem:tors-denominators và @thm:tors-filtration, và kiểm tra rằng mỗi bước đúng với $a, b \in \mathbb{Z}_p$ và các điểm của $E(\mathbb{Q}_p)$. (b) Hãy suy ra rằng một điểm có cấp hữu hạn trong $E(\mathbb{Q}_p)$ có $v_p(x) \geq 0$ và $v_p(y) \geq 0$. (c) Vì sao điều này cho tính nguyên trong @thm:tors-nagell-lutz theo từng số nguyên tố một?
:::

::: exercise exr:tors-mazur-list {level=4 source=mazur1977}
Giả sử @thm:tors-mazur. (a) Hãy chứng tỏ rằng một đường cong có các điểm hữu tỉ cấp 4 và cấp 3 có nhóm con xoắn $\mathbb{Z}/12\mathbb{Z}$. (b) Hãy chứng tỏ rằng một đường cong có toàn bộ $E[2]$ hữu tỉ và một điểm cấp 3 có nhóm con xoắn $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/6\mathbb{Z}$. (c) Hãy chứng tỏ rằng nhóm con xoắn có nhiều nhất 16 điểm, và cấp của nó xác định nhóm, trừ các cấp 4, 8 và 12.
:::
