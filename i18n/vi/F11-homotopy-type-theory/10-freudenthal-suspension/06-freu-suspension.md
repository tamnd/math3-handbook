---
title: "Các nhóm đồng luân của một phép treo"
source: content/F11-homotopy-type-theory/10-freudenthal-suspension/06-freu-suspension.md
source_hash: "6ab67398"
translator: agent
reviewed_by: ""
---

Một ánh xạ liên thông cho các song ánh trên các nhóm đồng luân cho tới bậc của nó, theo @prop:hfib-connected-map. Ta áp dụng điều này cho $\sigma$. Trước hết, ta kiểm tra rằng các nhóm của $\Omega \Sigma X$ là các nhóm của $\Sigma X$, với chỉ số dịch lên một.

Với một kiểu có điểm gốc $Y$ và $k \ge 0$, ta có $\Omega^k(\Omega Y) \equiv \Omega^{k+1}(Y)$ theo @def:pths-loops. Vậy $\pi_k(\Omega Y) \equiv \pi_{k+1}(Y)$ như các tập hợp có điểm gốc. Với $k \ge 1$, tích trên $\pi_{k+1}(Y)$ có được từ $\lambda_k(Y)$, còn tích trên $\pi_k(\Omega Y)$ có được từ $\lambda_{k-1}(\Omega Y)$, theo phần 2 của @prop:scir-groups. Các đường này là một theo phán đoán, vì $\lambda_k(Y) :\equiv \lambda_{k-1}(\Omega Y)$ trong @lem:scir-loop-shift. Vậy hai nhóm này là cùng một nhóm.

::: corollary cor:freu-suspension-groups (Các nhóm đồng luân của một phép treo) {lean="none: Lean has no higher inductive types and no homotopy groups of types, so this statement has no counterpart there"}
Cho $(X, x_0)$ là một kiểu có điểm gốc trong $\mathcal{U}_i$ và là $n$-liên thông, với $n \ge 0$. Với $k \ge 0$, cho
$$ \pi_k(\sigma) : \pi_k(X) \to \pi_k(\Omega \Sigma X) \equiv \pi_{k+1}(\Sigma X) $$
là ánh xạ cảm sinh bởi ánh xạ bảo toàn điểm gốc $(\sigma, \sigma_0)$.

1. Với $0 \le k \le 2n$, ánh xạ $\pi_k(\sigma)$ là một song ánh, và với $1 \le k \le 2n$, nó là một đẳng cấu nhóm.
2. Đồng cấu $\pi_{2n+1}(\sigma)$ là toàn ánh.

Chứng minh dùng các tiên đề đơn trị cho $\mathcal{U}_i$ và $\mathcal{U}_{i+1}$, và tính ngoại diên của hàm.
:::

::: proof
Theo @thm:freu-freudenthal, ánh xạ bảo toàn điểm gốc $(\sigma, \sigma_0)$ là $2n$-liên thông. Áp dụng @prop:hfib-connected-map với $2n \ge -1$ thay cho $n$ của mệnh đề đó. Nó cho phần 1, và cho tính toàn ánh của phần 2. Ánh xạ $\pi_{2n+1}(\sigma)$ là một đồng cấu theo phần 5 của @prop:scir-groups, và các nhóm là các nhóm của $\Sigma X$ theo nhận xét trước hệ quả. Các tiên đề là các tiên đề của @thm:freu-freudenthal và của @prop:hfib-connected-map.
:::

Hãy kiểm tra trường hợp $n = 0$. Khi đó phần 1 chỉ nói rằng $\pi_0(\sigma) : \lVert X \rVert_0 \to \pi_1(\Sigma X)$ là một song ánh. Cả hai bên đều co rút được: bên thứ nhất vì $X$ là $0$-liên thông, bên thứ hai vì $\Sigma X$ là $1$-liên thông theo phần 1 của @cor:trnc-spheres và phần 2 của @prop:scir-vanishing. Phần 2 nói rằng $\pi_1(X) \to \pi_2(\Sigma X)$ là toàn ánh, như trong @ex:freu-circle.

Với $n = 1$, hệ quả cho các đẳng cấu $\pi_1(X) \cong \pi_2(\Sigma X)$ và $\pi_2(X) \cong \pi_3(\Sigma X)$, và một toàn ánh $\pi_3(X) \to \pi_4(\Sigma X)$. Đẳng cấu thứ nhất là đẳng cấu giữa hai nhóm tầm thường. Với $X := S^2$, toàn ánh đó là $\pi_3(S^2) \to \pi_4(S^3)$, và @exr:freu-pi4-cyclic dùng nó.

::: check chk:freu-suspension

1. Vì sao $\pi_2(\Omega Y)$ là cùng một nhóm với $\pi_3(Y)$, chứ không chỉ là một nhóm đẳng cấu với nó?
2. Với một kiểu $2$-liên thông $X$, hãy liệt kê các $k$ mà $\pi_k(X) \to \pi_{k+1}(\Sigma X)$ là một đẳng cấu nhóm.
3. Hệ quả nói gì khi $k = 0$ và $n = 3$?
:::
