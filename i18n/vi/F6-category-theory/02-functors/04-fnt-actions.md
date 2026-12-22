---
title: Tác động nhóm như các hàm tử
source: content/F6-category-theory/02-functors/04-fnt-actions.md
source_hash: "6ba79b4c"
translator: agent
reviewed_by: ""
---

Một hàm tử đi ra từ một phạm trù nhỏ là một bức tranh của phạm trù đó được vẽ trong một phạm trù khác. Khi phạm trù nhỏ là một nhóm, bức tranh là một tác động nhóm. Khi nó là một tập sắp thứ tự bộ phận, bức tranh là một họ các tập cùng các ánh xạ giữa chúng. Mục này đọc cả hai như các hàm tử.

## Tác động

Cho $G$ là một nhóm và $\mathsf{B}G$ là phạm trù của nó, với một vật $\ast$ (@ex:cat-monoid-category). Một hàm tử $F \colon \mathsf{B}G \to \mathsf{Set}$ cho một tập $X = F(\ast)$ và, với mỗi $g \in G$, một ánh xạ $F(g) \colon X \to X$.

::: proposition prop:fnt-actions (Tác động là hàm tử)
Cho $G$ là một nhóm. Một hàm tử $F \colon \mathsf{B}G \to \mathsf{Set}$ chính là một tác động của $G$ lên tập $X = F(\ast)$ (A3, @def:act-action): tác động là $g \cdot x = F(g)(x)$, và hàm tử là $F(g) = (x \mapsto g \cdot x)$.
:::

::: proof
Các luật của một hàm tử là $F(1) = 1_X$ và $F(gh) = F(g) \circ F(h)$. Áp dụng vào $x$, chúng trở thành $1 \cdot x = x$ và $(gh) \cdot x = g \cdot (h \cdot x)$, hai tiên đề của một tác động. Mỗi $F(g)$ là một song ánh, với nghịch đảo $F(g^{-1})$, theo @prop:fnt-preserves-iso.
:::

::: lean prop:fnt-actions
:::

@fig:fnt-action vẽ tác động của $S_3$ lên $\{1, 2, 3\}$ theo cách này. Hàm tử gửi vật duy nhất đến tập ba điểm, và gửi mỗi phần tử đến chính nó, xem như một hoán vị.

::: figure fig:fnt-action {fig=f6-fnt-action width=0.85}
Tác động của $S_3$ lên ba điểm như một hàm tử $\mathsf{B}S_3 \to \mathsf{Set}$. Bên trái: vật duy nhất $\ast$ và hai trong sáu cấu xạ của nó, $s = (1\,2)$ và $t = (1\,2\,3)$. Bên phải: ảnh của $\ast$, tập $\{1, 2, 3\}$, với $s$ vẽ màu đen và $t$ vẽ màu nhấn, như các ánh xạ trên các điểm. Chương trình kiểm tra $F(gh) = F(g) \circ F(h)$ cho cả $36$ cặp.
:::

Cách đọc này cũng dùng được với các đích khác.

::: example ex:fnt-actions (Hàm tử đi ra từ một nhóm)
1. Một hàm tử $\mathsf{B}G \to \mathsf{Vect}_K$ cho một không gian $V$ và một đẳng cấu tuyến tính $\rho(g)$ của $V$ với mỗi $g$, sao cho $\rho(gh) = \rho(g)\rho(h)$. Đây là một biểu diễn tuyến tính của $G$, tức là một đồng cấu $G \to \mathrm{GL}(V)$. Với $V = K^n$, nó là một đồng cấu $G \to \mathrm{GL}_n(K)$.
2. Một hàm tử $\mathsf{B}G \to \mathsf{Top}$ là một tác động của $G$ lên một không gian bằng các phép đồng phôi, như khi $\mathbb{Z}$ tác động lên $\mathbb{R}$ bằng các phép tịnh tiến.
3. Một hàm tử $\mathsf{B}\mathbb{Z} \to \mathsf{Set}$ được xác định bởi song ánh $F(1)$, vì $F(n) = F(1)^n$. Vậy nó là một tập cùng một song ánh từ tập đó vào chính nó. Một hàm tử $\mathsf{B}(\mathbb{N}, +) \to \mathsf{Set}$ là một tập cùng một ánh xạ từ tập đó vào chính nó, và ánh xạ này không nhất thiết là song ánh.
4. Một hàm tử $\mathsf{B}G \to \mathsf{B}H$ là một đồng cấu $G \to H$, theo ý 4 của @ex:fnt-functors. Một hàm tử $\mathsf{B}G \to \mathsf{Grp}$ là một tác động của $G$ lên một nhóm $N$ bằng các tự đẳng cấu, tức là dữ liệu của một tích nửa trực tiếp $N \rtimes G$.
:::

## Biểu đồ các tập

Cho $P$ là một tập sắp thứ tự bộ phận, xem như một phạm trù. Một hàm tử $F \colon P \to \mathsf{Set}$ cho một tập $F(p)$ với mỗi $p \in P$, và một ánh xạ $F(p) \to F(q)$ mỗi khi $p \le q$. Các luật nói rằng ánh xạ ứng với $p \le p$ là ánh xạ đồng nhất, và ánh xạ ứng với $p \le r$ là hợp thành của các ánh xạ ứng với $p \le q$ và $q \le r$. Vậy mọi đường đi bằng các ánh xạ từ $F(p)$ đến $F(r)$ đều cho cùng một kết quả.

::: example ex:fnt-diagrams (Hàm tử đi ra từ một tập sắp thứ tự bộ phận)
1. Tập sắp thứ tự bộ phận $\mathbb{N}$ với thứ tự thông thường. Một hàm tử $\mathbb{N} \to \mathsf{Set}$ là một dãy các tập và các ánh xạ
$$ X_0 \xrightarrow{f_0} X_1 \xrightarrow{f_1} X_2 \xrightarrow{f_2} \cdots , $$
vì ánh xạ ứng với $m \le n$ phải là cấu xạ hợp thành $f_{n-1} \circ \dots \circ f_m$. Theo cách này, mọi dãy ánh xạ đều cho một hàm tử.
2. Phạm trù $\mathsf{2}$. Một hàm tử $\mathsf{2} \to \mathsf{Set}$ là một ánh xạ $X_0 \to X_1$.
3. Tập sắp thứ tự bộ phận các tập mở của một không gian $X$, sắp theo quan hệ bao hàm. Quy tắc gửi $U$ đến tập các hàm liên tục $U \to \mathbb{R}$, và gửi $V \subseteq U$ đến phép thu hẹp từ $U$ xuống $V$, đảo ngược thứ tự. Vậy nó là một hàm tử từ phạm trù đối của tập sắp thứ tự bộ phận này đến $\mathsf{Set}$. Chương 12 gọi một hàm tử như vậy là một tiền bó.
:::

Trong mỗi trường hợp, một hàm tử đi ra từ một phạm trù nhỏ $\mathcal{I}$ là một biểu đồ có hình dạng $\mathcal{I}$ trong phạm trù đích. Chương 5 lấy giới hạn của các biểu đồ như vậy.

::: check chk:fnt-actions
1. Hàm tử $\mathsf{B}G \to \mathsf{Set}$ nào cho tác động của $G$ lên chính nó bằng phép nhân trái? Lên chính nó bằng phép liên hợp?
2. Một hàm tử $\mathsf{B}(\mathbb{Z}/2) \to \mathsf{Set}$ là một tập cùng với cấu trúc bổ sung nào?
3. Cho $F \colon \mathbb{N} \to \mathsf{Set}$ có $F(n) = \{0, 1, \dots, n\}$ và các phép nhúng làm ánh xạ. Ánh xạ ứng với $2 \le 5$ là gì?
:::
