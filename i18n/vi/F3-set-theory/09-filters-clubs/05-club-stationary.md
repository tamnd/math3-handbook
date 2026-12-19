---
title: Giao chéo và tập dừng
source: content/F3-set-theory/09-filters-clubs/05-club-stationary.md
source_hash: "0ff9493b"
translator: agent
reviewed_by: ""
---

Theo @thm:club-club-filter, ít hơn $\kappa$ tập club giao nhau thành một tập club. Với $\kappa$ tập club thì điều này không đúng: các đuôi $\{\xi : \xi > \alpha\}$ với $\alpha < \kappa$ là các tập club, và giao của chúng rỗng. Một dạng chéo của phép giao sửa được điều này. Trong suốt mục này, $\kappa$ là một bản số chính quy không đếm được.

::: definition def:club-diagonal-intersection (Giao chéo)
Cho $X_\alpha \subseteq \kappa$ với mỗi $\alpha < \kappa$. **Giao chéo** của dãy là
$$
\mathop{\Delta}_{\alpha < \kappa} X_\alpha = \{\xi < \kappa : \xi \in X_\alpha \text{ với mỗi } \alpha < \xi\}.
$$ {#eq:club-diagonal}
:::

::: lean def:club-diagonal-intersection
:::

Một điểm $\xi$ thuộc giao chéo nếu nó thuộc mỗi tập của dãy có chỉ số nhỏ hơn $\xi$. Nó không nhất thiết thuộc $X_\alpha$ với $\alpha \ge \xi$. Với các đuôi, $\xi > \alpha$ với mỗi $\alpha < \xi$, nên giao chéo của các đuôi là toàn bộ $\kappa$. @fig:club-diagonal trình bày định nghĩa dưới dạng một bảng.

::: figure fig:club-diagonal {fig=f3-club-diagonal width=0.75}
Một bảng có một hàng cho mỗi tập $X_\alpha$ và một cột cho mỗi $\xi$. Một chấm đánh dấu $\xi \in X_\alpha$. Chỉ các ô phía trên đường chéo $\alpha < \xi$ được tính, trong tam giác tô bóng. Một cột $\xi$ thuộc giao chéo, được tô màu, khi mỗi ô của nó trong tam giác đều có chấm.
:::

::: proposition prop:club-diagonal (Giao chéo của các tập club)
Nếu $C_\alpha$ là một tập club trong $\kappa$ với mỗi $\alpha < \kappa$ thì $\Delta_{\alpha < \kappa} C_\alpha$ là một tập club trong $\kappa$.
:::

::: proof
Đặt $D_\alpha = \bigcap_{\beta \le \alpha} C_\beta$. Nó là giao của ít hơn $\kappa$ tập club, nên nó là một tập club theo @thm:club-club-filter. Dãy $(D_\alpha)$ giảm, và $\xi \in D_\alpha$ với mỗi $\alpha < \xi$ khi và chỉ khi $\xi \in C_\beta$ với mỗi $\beta < \xi$. Vậy hai dãy có cùng giao chéo $C$, và ta có thể giả sử $(C_\alpha)$ giảm.

*Đóng.* Cho $\xi < \kappa$ là một số thứ tự giới hạn có $\sup (C \cap \xi) = \xi$, và cho $\alpha < \xi$. Mỗi $\nu \in C$ với $\alpha < \nu < \xi$ thuộc $C_\alpha$, theo định nghĩa của $C$. Vậy $\sup (C_\alpha \cap \xi) = \xi$, và $\xi \in C_\alpha$ vì $C_\alpha$ đóng. Điều này đúng với mỗi $\alpha < \xi$, nên $\xi \in C$.

*Không bị chặn.* Cho $\beta < \kappa$. Đặt $\beta_0 = \beta$, và gọi $\beta_{n+1}$ là phần tử nhỏ nhất của $C_{\beta_n}$ lớn hơn $\beta_n$. Đặt $\xi = \sup_n \beta_n$. Khi đó $\xi < \kappa$, vì $\operatorname{cf} \kappa > \omega$, và $\xi$ là một số thứ tự giới hạn. Cho $\alpha < \xi$, và lấy $n$ với $\alpha < \beta_n$. Với mỗi $m \ge n$, $\beta_{m+1} \in C_{\beta_m} \subseteq C_\alpha$, vì dãy giảm. Vậy $\sup (C_\alpha \cap \xi) = \xi$ và $\xi \in C_\alpha$. Do đó $\xi \in C$, và $\xi > \beta$.
:::

::: lean prop:club-diagonal
:::

Một tập club giao với mỗi tập club khác. Các tập có tính chất này là chủ đề của phần còn lại của chương.

::: definition def:club-stationary (Tập dừng)
Một tập $S \subseteq \kappa$ là **tập dừng** trong $\kappa$ nếu $S \cap C \ne \emptyset$ với mỗi tập club $C$ trong $\kappa$.
:::

::: lean def:club-stationary
:::

Mỗi tập club là tập dừng, vì hai tập club giao nhau thành một tập club. Tổng quát hơn, mỗi tập thuộc bộ lọc club là tập dừng. Một tập không phải là tập dừng đúng khi phần bù của nó chứa một tập club, nên các tập không dừng tạo thành iđêan đối ngẫu với bộ lọc club, gọi là *iđêan không dừng*. Nếu $S$ là tập dừng và $C$ là một tập club thì $S \cap C$ là tập dừng: với mỗi tập club $D$, $S \cap C \cap D = S \cap (C \cap D) \ne \emptyset$. Nếu một tập dừng là hợp của ít hơn $\kappa$ tập $S_i$ thì có một $S_i$ là tập dừng. Nếu không, với mỗi $i$ lấy một tập club $C_i$ rời với $S_i$. Tập club $\bigcap_i C_i$ rời với $S$, mâu thuẫn.

Một tập dừng không nhất thiết là tập club, cũng không nhất thiết chứa một tập club. Trên $\omega_2$, các số thứ tự có độ đồng cuối $\omega$ cho một ví dụ.

::: proposition prop:club-cof-omega-stationary (Một tập dừng không phải là tập club)
Tập $S = \{\alpha < \omega_2 : \operatorname{cf} \alpha = \omega\}$ là tập dừng trong $\omega_2$, và nó không phải là tập club.
:::

::: proof
*Tập dừng.* Cho $C$ là một tập club trong $\omega_2$. Vì $C$ không bị chặn, ta có thể chọn $c_0 < c_1 < \dots$ trong $C$, mỗi $c_{n+1}$ là phần tử nhỏ nhất của $C$ lớn hơn $c_n$. Đặt $\alpha = \sup_n c_n$. Khi đó $\alpha < \omega_2$, vì $\omega_2$ chính quy, và $\alpha \in C$, vì $C$ đóng. Tập $\{c_n : n \in \omega\}$ đồng cuối trong $\alpha$ và có kiểu thứ tự $\omega$, nên $\operatorname{cf} \alpha = \omega$ và $\alpha \in S$.

*Không đóng.* Với mỗi $\xi < \omega_1$, số thứ tự $\omega \cdot (\xi + 1) = \omega \cdot \xi + \omega$ có độ đồng cuối $\omega$, nên nó thuộc $S$. Các số thứ tự này đồng cuối trong $\omega_1$, nên $\sup (S \cap \omega_1) = \omega_1$. Nhưng $\operatorname{cf} \omega_1 = \omega_1$, nên $\omega_1 \notin S$, và $S$ không đóng.
:::

Cùng chứng minh đó, với một dãy tăng có độ dài $\omega_1$ thay cho $c_0 < c_1 < \dots$, chỉ ra rằng các số thứ tự có độ đồng cuối $\omega_1$ tạo thành một tập dừng trong $\omega_2$ (@exr:club-stationary-unbounded). Tập này rời với $S$. Vậy cả $S$ lẫn phần bù của nó đều không chứa tập club nào, và bộ lọc club trên $\omega_2$ không phải là một siêu lọc.

::: check chk:club-stationary
1. Hãy tìm $\Delta_{\alpha < \omega_1} X_\alpha$ với $X_\alpha = \{\xi : \xi > \alpha + 1\}$.
2. Tập các số thứ tự kế tiếp có phải là tập dừng trong $\omega_1$ không?
3. Cho $S \subseteq \omega_1$ là tập dừng. Hãy chỉ ra rằng $S \setminus A$ là tập dừng với mỗi tập đếm được $A$.
:::
