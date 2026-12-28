---
title: "Đế quyết định"
source: content/A15-finite-group-theory/10-onan-scott/02-onan-socle.md
source_hash: "c548a81c"
translator: agent
reviewed_by: ""
---

Cho $G$ là một nhóm nguyên thủy với một nhóm con chuẩn tắc $N \ne 1$. Nhóm con ổn định $G_x$ của một điểm là một nhóm con tối đại của $G$. Nhóm con $N_x = N \cap G_x$ không nhất thiết tối đại trong $N$. Nhưng nó tối đại theo một nghĩa yếu hơn, và nghĩa yếu hơn này đúng là điều ta cần. Mục này làm cho nghĩa đó chính xác.

## Một nhóm con mà nhóm con ổn định giữ nguyên

Hãy xét lại $G = S_5 \wr S_2$ trên 25 ô, với $N = A_5 \times A_5$ và $x = (0, 0)$. Ở đây $N_x = A_4 \times A_4$, và nhóm này không tối đại trong $N$, vì $A_4 \times A_5$ nằm ở giữa. Nhưng phép phản xạ $s$ giữ cố định $x$, và phép liên hợp bởi $s$ biến $A_4 \times A_5$ thành $A_5 \times A_4$. Một phần tử của $G_x$ phá hỏng nhóm trung gian đó.

Một nhóm con $J$ của $N$ được gọi là *$G_x$-bất biến* nếu $gJg^{-1} = J$ với mọi $g \in G_x$. Nhóm $N_x$ là $G_x$-bất biến, vì $N$ chuẩn tắc trong $G$. Bổ đề tiếp theo so sánh các nhóm nằm giữa $N_x$ và $N$ với các nhóm nằm giữa $G_x$ và $G$, xem @fig:onan-socle.

::: lemma lem:onan-maximal-invariant (Tính nguyên thủy từ một nhóm con chuẩn tắc) {lean="none: không có trong Mathlib"}
Cho $G$ tác động bắc cầu lên $X$ với $|X| \ge 2$. Cho $N$ là một nhóm con chuẩn tắc của $G$ bắc cầu trên $X$, và cho $x \in X$.

1. Ánh xạ $J \mapsto JG_x$ là một song ánh từ tập các nhóm con $G_x$-bất biến $J$ với $N_x \le J \le N$ tới tập các nhóm con $H$ với $G_x \le H \le G$. Ánh xạ ngược của nó là $H \mapsto H \cap N$.
2. $G$ nguyên thủy trên $X$ khi và chỉ khi $N_x$ tối đại trong số các nhóm con $G_x$-bất biến của $N$ khác $N$.
3. Cho $N$ chính quy trên $X$. Khi đó $G$ nguyên thủy khi và chỉ khi $1$ và $N$ là các nhóm con $G_x$-bất biến duy nhất của $N$.
4. Giả sử $N$ là tích trực tiếp của các nhóm con chuẩn tắc đơn không abel $T_1, \dots, T_k$. Khi đó $G$ hoán vị các nhóm này bằng phép liên hợp, và $G_x$ cho cùng những hoán vị của chúng như $G$.
:::

::: proof
Vì $N$ bắc cầu, $G = NG_x$ theo @lem:prim-transitive.

1. Nếu $J$ là $G_x$-bất biến, thì $JG_x = G_xJ$ là một nhóm con, và nó chứa $G_x$. Một phần tử của $JG_x \cap N$ là một tích $jg$ với $j \in J$ và $g \in G_x$. Ở đây $g = j^{-1}(jg)$ nằm trong $N$, nên $g \in N_x \le J$. Do đó $JG_x \cap N = J$. Ngược lại, cho $G_x \le H \le G$ và $J = H \cap N$. Vì $N$ chuẩn tắc trong $G$ và $G_x \le H$, nhóm $J$ là $G_x$-bất biến, và nó chứa $N_x$. Một phần tử $h \in H$ là một tích $h = ng$ với $n \in N$ và $g \in G_x \le H$. Vậy $n = hg^{-1} \in H \cap N = J$, và $H = JG_x$.
2. Theo @cor:prim-maximal, $G$ nguyên thủy khi và chỉ khi $G_x$ và $G$ là các nhóm con duy nhất chứa $G_x$, trong đó $G_x \ne G$ vì $|X| \ge 2$. Theo phần 1, điều này nói rằng $N_x$ và $N$ là các nhóm con $G_x$-bất biến duy nhất nằm giữa $N_x$ và $N$, và $N_x \ne N$.
3. Đây là phần 2 với $N_x = 1$, vì mỗi nhóm con của $N$ chứa $1$.
4. Theo phần 2 của @thm:prim-minimal-normal, các nhóm $T_i$ là các nhóm con chuẩn tắc tối tiểu duy nhất của $N$. (Chứng minh ở đó chỉ dùng việc chúng là đơn và không abel, chứ không dùng việc chúng đẳng cấu với nhau.) Vậy phép liên hợp bởi $g \in G$ hoán vị chúng. Một phần tử của $N$ biến mỗi $T_i$ thành chính nó. Vì $G = NG_x$, mỗi hoán vị của các nhân tử đến từ $G$ thì đã đến từ $G_x$.
:::

::: figure fig:onan-socle {fig=a15-onan-socle width=0.85}
Các nhóm con của một nhóm nguyên thủy $G$ với một nhóm con chuẩn tắc bắc cầu $N$. Các đường đi lên từ một nhóm con tới một nhóm con lớn hơn. Một nhóm bất biến $J$ nằm giữa $N_x$ và $N$ ở bên trái sẽ cho nhóm $JG_x$ nằm giữa $G_x$ và $G$ ở bên phải. Với một nhóm nguyên thủy, không có nhóm $J$ nào như thế ngoài $N_x$ và $N$.
:::

Phần 2 cho một công cụ mà ta dùng nhiều lần. Cho $G$ nguyên thủy, và cho $J \le N$ là một nhóm con $G_x$-bất biến bất kỳ. Nếu $J$ chứa $N_x$, thì $J = N_x$ hoặc $J = N$. Nếu $J$ không chứa $N_x$, ta vẫn có thể dùng nhóm $JN_x$. Nó là $G_x$-bất biến, nên $J \le N_x$ hoặc $JN_x = N$.

::: pitfall pit:onan-not-maximal (Tối đại trong số các nhóm con bất biến)
Nói chung, $N_x$ không phải là một nhóm con tối đại của $N$. Với $N$ chính quy, ta có $N_x = 1$, và $1$ chỉ tối đại trong $N$ nếu $N$ có cấp nguyên tố. Mặt phẳng trên $\mathbb{F}_5$ là một ví dụ: $V$ có sáu nhóm con cấp 5, và $\mathrm{GL}_2(5)$ không để nhóm nào trong số đó đứng yên.
:::

Giả thiết rằng $N$ bắc cầu là cần thiết. Nó đúng với mỗi nhóm con chuẩn tắc $N \ne 1$ của một nhóm nguyên thủy (@thm:prim-normal-transitive). Khi muốn chứng minh rằng một nhóm là nguyên thủy, ta phải kiểm tra nó trước.

## Nhóm nằm trong nhóm tự đẳng cấu của đế

Cho $G$ là nguyên thủy và cho $N = \operatorname{Soc}(G)$ không abel. Theo @thm:prim-two-minimal, có hai trường hợp. Hoặc $N$ là nhóm con chuẩn tắc tối tiểu duy nhất, hoặc $N = M \times C$ với hai nhóm con chuẩn tắc tối tiểu đẳng cấu với nhau. Trong cả hai trường hợp, $N = T_1 \times \dots \times T_k$, trong đó mọi $T_i$ đẳng cấu với cùng một nhóm đơn không abel $T$. Trong phần còn lại của chương, $T$ và $k$ có ý nghĩa này.

::: proposition prop:onan-embedding (Đế kiểm soát nhóm) {lean="none: không có trong Mathlib"}
Cho $G$ là nguyên thủy với đế không abel $N \cong T^k$. Khi đó $C_G(N) = 1$. Phép liên hợp nhúng $G$ vào $\operatorname{Aut}(N) \cong \operatorname{Aut}(T) \wr S_k$. Vậy $|G| \le |\operatorname{Aut}(T)|^k \, k!$.
:::

::: proof
Nếu $N$ là nhóm con chuẩn tắc tối tiểu duy nhất, thì $C_G(N) = 1$ theo @thm:prim-two-minimal, vì $N$ không abel. Nếu có hai nhóm như thế, $M$ và $C$, thì $C_G(M) = C$ và $C_G(C) = M$. Vậy $C_G(N) = C \cap M = 1$. Hạt nhân của $G \to \operatorname{Aut}(N)$ là $C_G(N)$. Cấu trúc của $\operatorname{Aut}(N)$ là @thm:gfit-power.
:::

Vậy với một đế cho trước, chỉ có hữu hạn nhóm, dù tập $X$ là gì. Trong ví dụ về 25 ô, $\operatorname{Aut}(T) = S_5$ và $k = 2$, và $G = S_5 \wr S_2$ là nhóm lớn nhất có thể có.

## Ba hình dạng của nhóm con ổn định

Cho $p_i \colon N \to T_i$ là phép chiếu lên nhân tử $T_i$, và cho $R_i = p_i(N_x)$. Giả sử $N$ là nhóm con chuẩn tắc tối tiểu duy nhất. Khi đó $G$, và do đó $G_x$, hoán vị bắc cầu $T_1, \dots, T_k$. Nhóm $N_x$ là $G_x$-bất biến, nên $G_x$ hoán vị các nhóm $R_1, \dots, R_k$ theo cùng cách đó. Do đó một trong ba điều sau xảy ra với mọi $i$ cùng một lúc:

- $R_i = 1$. Khi đó $N_x = 1$, và $N$ chính quy.
- $1 \ne R_i \ne T_i$. Khi đó $R_1 \times \dots \times R_k$ là một nhóm con $G_x$-bất biến của $N$, khác $N$, và nó chứa $N_x$. Theo @lem:onan-maximal-invariant, nó bằng $N_x$. Vậy $N_x$ là một tích của các nhóm con của các nhân tử.
- $R_i = T_i$. Khi đó phép chiếu của $N_x$ lên mỗi nhân tử là toàn ánh, nhưng $N_x$ không phải là $N$.

Hình dạng thứ hai là $A_4 \times A_4$ trong ví dụ của ta. Trong hình dạng thứ ba, $N_x$ nằm chéo qua các nhân tử, như nhóm con chéo của $A_5 \times A_5$ trong @ex:prim-two-minimal. Mục tiếp theo mô tả mọi nhóm con như thế.

::: check chk:onan-socle
1. Cho $G = S_4$ tác động lên 4 điểm, và cho $N = V_4$. Những nhóm con nào của $N$ là $G_x$-bất biến?
2. Cho $G = A_n$ trên $n \ge 5$ điểm, và $N = G$. Phần 2 của @lem:onan-maximal-invariant nói gì trong trường hợp này?
3. Một nhóm nguyên thủy có đế $A_5 \times A_5$. Hãy cho một cận trên của cấp của nó từ @prop:onan-embedding.
:::
