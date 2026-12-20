---
title: Phát biểu và kế hoạch chứng minh
source: content/T4-elliptic-curves/04-mordell/01-mord-statement.md
source_hash: "f98191b0"
translator: agent
reviewed_by: ""
---

Cho $E$ là một đường cong eliptic trên $\mathbb{Q}$, cho bởi một phương trình Weierstrass với hệ số hữu tỉ và $\Delta \neq 0$. Chương 2 đã biến $E(\mathbb{Q})$ thành một nhóm abel với phần tử không là $O$ (@thm:glaw-group-law). Poincaré hỏi nhóm này có thể lớn đến đâu, và Mordell đã trả lời.

::: theorem thm:mord-mordell (Định lý Mordell)
Cho $E$ là một đường cong eliptic trên $\mathbb{Q}$. Khi đó nhóm $E(\mathbb{Q})$ hữu hạn sinh.
:::

Đây là **định lý Mordell**. Chứng minh của nó chiếm phần còn lại của chương: @sec:mord-weak hoàn tất nó cho các đường cong có một điểm hữu tỉ cấp 2, và @sec:mord-general cho mọi đường cong, với một bước được trích dẫn.

## Hạng và phần xoắn

Một nhóm abel hữu hạn sinh có một dạng chuẩn (@thm:fab-structure). Viết $E(\mathbb{Q})_{\mathrm{tors}}$ cho nhóm con xoắn của $E(\mathbb{Q})$, tức các điểm có cấp hữu hạn (@def:fab-torsion). Khi đó định lý Mordell cho
$$ E(\mathbb{Q}) \cong \mathbb{Z}^r \times E(\mathbb{Q})_{\mathrm{tors}} , $$ {#eq:mord-structure}
với $E(\mathbb{Q})_{\mathrm{tors}}$ hữu hạn và $r \geq 0$ là một số nguyên chỉ phụ thuộc vào $E$. Theo định lý Mazur (@thm:tors-mazur), phần xoắn là một trong mười lăm nhóm, trong khi chưa biết chặn nào cho $r$.

::: definition def:mord-rank (Hạng của một đường cong eliptic)
Cho $E$ là một đường cong eliptic trên $\mathbb{Q}$. **Hạng của đường cong eliptic** $E$ là số nguyên $r$ trong @eq:mord-structure, tức hạng (@def:fab-rank) của nhóm abel tự do $E(\mathbb{Q})/E(\mathbb{Q})_{\mathrm{tors}}$.
:::

Vậy có các điểm $P_1, \dots, P_r$ có cấp vô hạn, một cơ sở của phần tự do, và hữu hạn điểm xoắn $T_j$. Mọi điểm hữu tỉ có dạng $n_1P_1 + \dots + n_rP_r + T_j$, với một cách chọn duy nhất các số nguyên $n_i$ và điểm $T_j$ (@fig:mord-structure).

::: figure fig:mord-structure {fig=t4-mord-structure width=0.85}
Một nhóm $\Gamma \cong \mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$, sinh bởi một điểm $P$ có cấp vô hạn và một điểm $T$ cấp 2, được vẽ như lưới các điểm $nP + kT$. Bốn sắc độ đánh dấu bốn lớp kề của $2\Gamma$: $n$ chẵn hoặc lẻ, và $k = 0$ hoặc $1$.
:::

Hai đường cong từ Chương 2 cho thấy hai phần này.

- Trên $y^2 = x^3 + 1$, sáu điểm của @prop:glaw-e1-z6 là toàn bộ $E(\mathbb{Q})$, như Euler đã chứng minh. Vậy $r = 0$ và $E(\mathbb{Q}) \cong \mathbb{Z}/6\mathbb{Z}$.
- Trên $y^2 + y = x^3 - x$, điểm $P = (0, 0)$ có cấp vô hạn. Phép đổi biến chấp nhận được $X = 4x$, $Y = 8y + 4$ cho $Y^2 = X^3 - 16X + 16$, với hệ số nguyên. Nó đưa $7P$ tới một điểm có $X = -\tfrac{20}{9}$. Theo định lý Nagell-Lutz (@thm:tors-nagell-lutz), các điểm có cấp hữu hạn trên mô hình này có tọa độ nguyên. Vậy $7P$, và cùng với nó là $P$, có cấp vô hạn, và $r \geq 1$.

Chưa biết thuật toán nào tính được hạng của mọi đường cong. Chương 5 tính nó trong nhiều trường hợp.

## Kế hoạch chứng minh

Chứng minh kết hợp hai thành phần. Thành phần thứ nhất là một *độ cao*, một hàm $h : E(\mathbb{Q}) \to \mathbb{R}$ đo kích thước của các số trong một điểm. Nó có ba tính chất:

1. với mỗi $M$, chỉ có hữu hạn điểm có độ cao không quá $M$;
2. với mỗi $Q$ cố định có một hằng số $\kappa_Q$ sao cho $h(P + Q) \leq 2h(P) + \kappa_Q$ với mọi $P$;
3. có một hằng số $\kappa$ sao cho $h(2P) \geq 4h(P) - \kappa$ với mọi $P$.

Thành phần thứ hai là tính hữu hạn của nhóm thương $E(\mathbb{Q})/2E(\mathbb{Q})$. @sec:mord-descent chứng minh rằng bốn sự kiện này cùng nhau buộc $E(\mathbb{Q})$ phải hữu hạn sinh (@fig:mord-plan).

::: figure fig:mord-plan {fig=t4-mord-plan width=0.9}
Kế hoạch chứng minh. Ba tính chất của độ cao và tính hữu hạn của $E(\mathbb{Q})/2E(\mathbb{Q})$ dẫn vào định lý xuống thang, định lý này cho định lý Mordell. Mỗi ô ghi tên mục của nó.
:::

Tính chất thứ nhất là một phép đếm, và mục sau chứng minh nó. Hai tính chất còn lại là các ước lượng trên các công thức cộng, được chứng minh trong @sec:mord-height-lemmas. Tính hữu hạn của $E(\mathbb{Q})/2E(\mathbb{Q})$ là định lý Mordell yếu, và nó mang phần số học.

::: check chk:mord-statement
1. Trên $y^2 + y = x^3 - x$, vì sao chỉ một điểm $P = (0, 0)$ có cấp vô hạn đã cho $r \geq 1$?
2. Nếu $E(\mathbb{Q}) \cong \mathbb{Z}^2 \times \mathbb{Z}/2\mathbb{Z}$, thì $E(\mathbb{Q})/2E(\mathbb{Q})$ có bao nhiêu phần tử?
3. Với nhóm $(\mathbb{Q}, +)$, tính chất nào trong ba tính chất của độ cao không đúng khi $h(p/q) = \log \max(|p|, q)$?
:::
