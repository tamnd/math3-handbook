---
title: Nhìn lại định lý Cayley
source: content/F6-category-theory/04-yoneda/01-yon-cayley.md
source_hash: "971f31ff"
translator: agent
reviewed_by: ""
---

Hai kết quả cũ đặt một cấu trúc vào bên trong một cấu trúc làm từ các tập. Định lý Cayley đặt một nhóm vào bên trong một nhóm các hoán vị. Một tập sắp thứ tự bộ phận nằm bên trong các tập con của chính nó, sắp thứ tự theo quan hệ bao hàm. Mục này đọc cả hai kết quả bằng ngôn ngữ của phạm trù, và hỏi liệu điều tương tự có đúng với mọi phạm trù hay không.

## Nhóm

Cho $G$ là một nhóm. Với $g \in G$, phép nhân trái $\lambda_g \colon G \to G$ là $h \mapsto g h$. Định lý Cayley (A3, @thm:act-cayley) nói rằng $g \mapsto \lambda_g$ là một đồng cấu đơn ánh từ $G$ đến nhóm $S_G$ các song ánh của $G$. Nó là một đồng cấu vì $\lambda_g \lambda_k (h) = g k h = \lambda_{gk}(h)$, và nó đơn ánh vì $\lambda_g(1) = g$. @fig:yon-cayley vẽ $\lambda_s$ và $\lambda_t$ cho hai phần tử $s$ và $t$ của $S_3$.

Ảnh của $g \mapsto \lambda_g$ có một mô tả chính xác. Với $k \in G$, cho $\rho_k \colon G \to G$ là phép nhân phải $h \mapsto h k$.

::: theorem thm:yon-cayley (Định lý Cayley, dạng chính xác)
Cho $G$ là một nhóm. Một song ánh $\sigma \colon G \to G$ giao hoán với mọi phép nhân phải, $\sigma \circ \rho_k = \rho_k \circ \sigma$ với mọi $k \in G$, đúng khi $\sigma = \lambda_g$ với một $g \in G$ nào đó. Khi đó $g = \sigma(1)$. Vậy $G$ đẳng cấu với nhóm các song ánh của $G$ giao hoán với mọi phép nhân phải.
:::

::: proof
Trước hết, $\lambda_g(h k) = g h k = \lambda_g(h) k$, nên $\lambda_g \circ \rho_k = \rho_k \circ \lambda_g$. Ngược lại, cho $\sigma$ giao hoán với mọi $\rho_k$, và đặt $g = \sigma(1)$. Với mỗi $k \in G$,
$$ \sigma(k) = \sigma(\rho_k(1)) = \rho_k(\sigma(1)) = g k = \lambda_g(k) . $$
Vậy $\sigma = \lambda_g$, và $g$ được xác định bởi $\sigma$ dưới dạng $\sigma(1)$. Kết hợp với định lý Cayley, $g \mapsto \lambda_g$ là một đẳng cấu từ $G$ lên nhóm các song ánh này.
:::

::: lean thm:yon-cayley
:::

Chứng minh tìm ra $\sigma$ từ một giá trị, $\sigma(1)$, vì các phép nhân phải đưa $1$ đến mọi phần tử. Bước này là cốt lõi của bổ đề Yoneda.

## Tập sắp thứ tự bộ phận

Cho $(P, \le)$ là một tập sắp thứ tự bộ phận. Một tập con $D \subseteq P$ là một *tập dưới* khi $y \le x$ và $x \in D$ kéo theo $y \in D$. Với $x \in P$, tập $\mathord{\downarrow} x = \{ y \in P : y \le x \}$ là một tập dưới, gọi là tập dưới của $x$.

::: proposition prop:yon-down-sets (Phép nhúng tập dưới)
Cho $P$ là một tập sắp thứ tự bộ phận. Với mọi $x, x' \in P$, $x \le x'$ đúng khi $\mathord{\downarrow} x \subseteq \mathord{\downarrow} x'$. Vậy $x \mapsto \mathord{\downarrow} x$ là một đẳng cấu giữa các tập sắp thứ tự bộ phận, từ $P$ lên ảnh của nó trong các tập dưới của $P$, sắp thứ tự theo quan hệ bao hàm.
:::

::: proof
Cho $x \le x'$. Nếu $y \le x$ thì $y \le x'$ theo tính bắc cầu, nên $\mathord{\downarrow} x \subseteq \mathord{\downarrow} x'$. Ngược lại, $x \in \mathord{\downarrow} x$ vì $x \le x$, nên $\mathord{\downarrow} x \subseteq \mathord{\downarrow} x'$ cho $x \le x'$. Ánh xạ này là đơn ánh, vì $\mathord{\downarrow} x = \mathord{\downarrow} x'$ cho $x \le x'$ và $x' \le x$, và do đó $x = x'$.
:::

::: lean prop:yon-down-sets
:::

@fig:yon-down-sets cho thấy các ước của $12$, sắp thứ tự theo quan hệ chia hết (@ex:cat-divisors). Tập sắp thứ tự bộ phận này có $10$ tập dưới. Sáu trong số đó có dạng $\mathord{\downarrow} x$, còn bốn tập kia, chẳng hạn $\{1, 2, 3\}$, thì không.

::: figure fig:yon-down-sets {fig=f6-yon-down-sets width=0.85}
Bên trái: các ước của $12$, sắp thứ tự theo quan hệ chia hết. Bên phải: $10$ tập dưới của tập sắp thứ tự bộ phận này, sắp thứ tự theo quan hệ bao hàm, với một cạnh cho mỗi phép bao hàm thêm vào đúng một phần tử. Sáu tập dưới $\mathord{\downarrow} x$, tô bằng màu nhấn, tạo thành một bản sao của tập sắp thứ tự bộ phận bên trái. Chương trình liệt kê các tập dưới, kiểm tra rằng có $10$ tập, và kiểm tra rằng $x$ là ước của $x'$ đúng khi $\mathord{\downarrow} x \subseteq \mathord{\downarrow} x'$.
:::

## Câu hỏi

Cả hai kết quả nhìn một vật qua các cấu xạ đi vào nó. Trong phạm trù $\mathsf{B}G$ có một vật $\ast$, các cấu xạ là các phần tử của $G$, và $\lambda_g$ là phép hợp thành với $g$ ở bên trái. Trong phạm trù của tập sắp thứ tự bộ phận $P$, có một cấu xạ $y \to x$ đúng khi $y \le x$, nên $\mathord{\downarrow} x$ là tập các vật có một cấu xạ đến $x$.

Trong một phạm trù tổng quát $\mathcal{C}$, các cấu xạ đi vào một vật $X$ là các tập $\operatorname{Hom}(Y, X)$, mỗi tập ứng với một vật $Y$. Theo Chương 2, chúng tạo thành hàm tử Hom $\operatorname{Hom}(-, X) \colon \mathcal{C}^{\mathrm{op}} \to \mathsf{Set}$ (@def:fnt-hom-functors). Chương này đặt ra hai câu hỏi.

1. Liệu $X$ có đi vào một phạm trù các hàm tử $\mathcal{C}^{\mathrm{op}} \to \mathsf{Set}$, qua $X \mapsto \operatorname{Hom}(-, X)$, mà không mất mát gì, như $G$ đi vào $S_G$ và $P$ đi vào các tập dưới của nó hay không?
2. Trong chứng minh của @thm:yon-cayley, một ánh xạ giao hoán với các phép nhân phải được xác định bởi giá trị của nó tại $1$. Dạng tổng quát của bước này là gì?

Bổ đề Yoneda ở @sec:yon-lemma trả lời câu hỏi thứ hai, và phép nhúng Yoneda ở @sec:yon-embedding trả lời câu hỏi thứ nhất: có.

::: check chk:yon-cayley
1. Trong $\mathbb{Z}/4$, viết theo phép cộng, hãy viết hoán vị $\lambda_1$ của bốn phần tử dưới dạng một chu trình.
2. Tìm một song ánh của $S_3$ giao hoán với mọi phép nhân trái nhưng không phải là một phép nhân trái.
3. Trong các ước của $12$, hãy liệt kê $\mathord{\downarrow} 6$, và tìm một tập dưới không có dạng $\mathord{\downarrow} x$.
:::
