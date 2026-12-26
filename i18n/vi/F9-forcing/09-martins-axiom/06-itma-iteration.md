---
title: "Nhiều bước"
source: content/F9-forcing/09-martins-axiom/06-itma-iteration.md
source_hash: "aa4e0c8e"
translator: agent
reviewed_by: ""
---

Hai bước là một bước. Vậy ba bước là một bước, và mỗi số hữu hạn bước cũng vậy. Để có một mô hình của tiên đề Martin, ta cần $\kappa$ bước với $\kappa \ge \aleph_2$, và câu hỏi là phải làm gì ở một chỗ giới hạn. Ta làm việc trong một mô hình bắc cầu đếm được $M$ của ZFC.

## Phép lặp với giá hữu hạn

Các điều kiện của một phép lặp dài là những hàm. Giá trị $p(\beta)$ là điều mà $p$ nói về bước $\beta$. Giá trị này là một tên, và phần của $p$ đứng trước $\beta$ biết rằng tên đó là tên của một phần tử của poset ở bước này.

::: definition def:itma-iteration (Forcing lặp với giá hữu hạn)
Cho $\delta$ là một số thứ tự của $M$. **Forcing lặp** có độ dài $\delta$ với *giá hữu hạn* gồm hai dãy $(\mathbb{P}_\alpha)_{\alpha \le \delta}$ và $(\dot{\mathbb{Q}}_\beta)_{\beta < \delta}$ trong $M$. Với $\alpha \le \delta$, $\mathbb{P}_\alpha$ là một poset forcing, và các phần tử của poset này là những hàm có miền xác định $\alpha$. Với $\beta < \delta$, $\dot{\mathbb{Q}}_\beta$ là một $\mathbb{P}_\beta$-tên của một poset, với tên $\dot{\le}_\beta$ của thứ tự và tên $\dot{\mathbb{1}}_\beta \in \operatorname{dom}(\dot{\mathbb{Q}}_\beta)$ của phần tử lớn nhất. Các quy tắc sau đây được thỏa mãn.

1. Ta có $\mathbb{P}_0 = \{\emptyset\}$.
2. Một hàm $p$ trên $\beta + 1$ thuộc $\mathbb{P}_{\beta + 1}$ khi và chỉ khi $p \restriction \beta \in \mathbb{P}_\beta$, $p(\beta) \in \operatorname{dom}(\dot{\mathbb{Q}}_\beta)$ và $p \restriction \beta \Vdash p(\beta) \in \dot{\mathbb{Q}}_\beta$.
3. Nếu $\alpha$ là một số thứ tự giới hạn, thì một hàm $p$ trên $\alpha$ thuộc $\mathbb{P}_\alpha$ khi và chỉ khi $p \restriction \beta \in \mathbb{P}_\beta$ với mỗi $\beta < \alpha$, và $p(\beta) = \dot{\mathbb{1}}_\beta$ với mọi $\beta < \alpha$, trừ một số hữu hạn $\beta$.
4. Với $p, p' \in \mathbb{P}_\alpha$, ta có $p' \le p$ khi và chỉ khi
$$ p' \restriction \beta \Vdash p'(\beta) \mathrel{\dot{\le}_\beta} p(\beta) \quad \text{với mỗi } \beta < \alpha . $$ {#eq:itma-iteration-order}

*Giá* của $p$ là tập $\operatorname{supp}(p) = \{\beta : p(\beta) \ne \dot{\mathbb{1}}_\beta\}$. Ta cũng gọi $\mathbb{P}_\delta$ là một **phép lặp giá hữu hạn** của các $\dot{\mathbb{Q}}_\beta$.
:::

Bằng quy nạp, mọi giá đều hữu hạn. Một danh sách các tên $\dot{\mathbb{Q}}_\beta$ xác định phép lặp bằng đệ quy, và $\dot{\mathbb{Q}}_\beta$ có thể phụ thuộc vào $\mathbb{P}_\beta$. Theo quy tắc 2, ánh xạ $p \mapsto (p \restriction \beta, p(\beta))$ là một đẳng cấu từ $\mathbb{P}_{\beta + 1}$ lên $\mathbb{P}_\beta * \dot{\mathbb{Q}}_\beta$.

::: example ex:itma-cohen-iteration (Một poset cũ dưới dạng mới)
Cho mỗi $\dot{\mathbb{Q}}_\beta$ là tên chính tắc của $\operatorname{Fn}(\omega, 2)$, và cho $\delta = \kappa$ là một bản số. Một điều kiện $p$ của $\mathbb{P}_\kappa$ là một hàm với $p(\beta) = \check{s}_\beta$ và $s_\beta \in \operatorname{Fn}(\omega, 2)$, trong đó chỉ có hữu hạn $s_\beta$ khác rỗng. Nếu đặt $s(\beta, n) = s_\beta(n)$, thì $s$ là một hàm bộ phận hữu hạn từ $\kappa \times \omega$ vào $2$. Vậy $\mathbb{P}_\kappa$ đẳng cấu với $\operatorname{Fn}(\kappa \times \omega, 2)$, là poset của Chương 6.
:::

## Hạn chế

Mọi điều ta cần về các phép lặp nằm trong một bổ đề. Với $\beta \le \alpha$ và $p \in \mathbb{P}_\beta$, cho $i_{\beta\alpha}(p)$ là hàm trên $\alpha$ mở rộng $p$ bằng các giá trị $\dot{\mathbb{1}}_\gamma$ với $\beta \le \gamma < \alpha$.

::: lemma lem:itma-restriction (Hạn chế và mở rộng)
Cho $\beta \le \alpha \le \delta$.

1. Cho $p \in \mathbb{P}_\alpha$ và $r \in \mathbb{P}_\beta$ với $r \le p \restriction \beta$. Khi đó hàm bằng $r$ trên $\beta$ và bằng $p$ trên phần còn lại của $\alpha$ là một điều kiện trong $\mathbb{P}_\alpha$ mở rộng $p$.
2. Cho $p, p' \in \mathbb{P}_\alpha$. Nếu $p \restriction \beta$ và $p' \restriction \beta$ tương thích trong $\mathbb{P}_\beta$, và $\operatorname{supp}(p) \cap \operatorname{supp}(p') \subseteq \beta$, thì $p$ và $p'$ tương thích.
3. Ánh xạ $i_{\beta\alpha}: \mathbb{P}_\beta \to \mathbb{P}_\alpha$ là một phép nhúng đầy đủ.
4. Cho $G$ generic trên $\mathbb{P}_\alpha$ đối với $M$. Khi đó $G_\beta = \{p \restriction \beta : p \in G\}$ generic trên $\mathbb{P}_\beta$ đối với $M$. Với $p \in \mathbb{P}_\beta$, ta có $p \in G_\beta$ khi và chỉ khi $i_{\beta\alpha}(p) \in G$. Và $M[G_\beta] \subseteq M[G]$.
:::

::: proof
*Phần 2.* Cho $r$ là một mở rộng chung của $p \restriction \beta$ và $p' \restriction \beta$. Cho $q$ bằng $r$ trên $\beta$. Với $\beta \le \gamma < \alpha$, đặt $q(\gamma) = p(\gamma)$ nếu $\gamma \in \operatorname{supp}(p)$, và $q(\gamma) = p'(\gamma)$ trong trường hợp khác. Bằng quy nạp theo $\gamma$, ta chỉ ra rằng $q \restriction \gamma$ là một điều kiện nằm dưới $p \restriction \gamma$ và $p' \restriction \gamma$, với $\beta \le \gamma \le \alpha$. Với $\gamma = \beta$, khẳng định suy ra từ cách chọn $r$. Ở một chỗ giới hạn, khẳng định suy ra từ các bước trước đó, vì giá của $q$ hữu hạn. Giả sử khẳng định đúng với $\gamma$. Khi đó $q \restriction \gamma$ cưỡng bức $p(\gamma)$ và $p'(\gamma)$ thuộc $\dot{\mathbb{Q}}_\gamma$. Ít nhất một trong hai tên này là $\dot{\mathbb{1}}_\gamma$, và $q(\gamma)$ là tên kia. Vậy $q \restriction \gamma$ cưỡng bức rằng $q(\gamma)$ nằm dưới cả hai, và khẳng định đúng với $\gamma + 1$.

*Phần 1.* Đây là cách xây dựng của phần 2 với $p' = i_{\beta\alpha}(r)$.

*Phần 3.* Theo @eq:itma-iteration-order, ánh xạ này giữ thứ tự. Nếu $q$ là một mở rộng chung của $i_{\beta\alpha}(p)$ và $i_{\beta\alpha}(p')$, thì $q \restriction \beta$ mở rộng $p$ và $p'$. Cho $q \in \mathbb{P}_\alpha$. Khi đó $q \restriction \beta$ là một thu gọn của $q$: nếu $r \le q \restriction \beta$, thì điều kiện của phần 1 mở rộng $q$ và $i_{\beta\alpha}(r)$.

*Phần 4.* Theo phần 1 của @lem:fpos-dense-embedding, tập $G' = \{p \in \mathbb{P}_\beta : i_{\beta\alpha}(p) \in G\}$ generic trên $\mathbb{P}_\beta$ đối với $M$. Nếu $p \in G'$, thì $p$ là hạn chế của $i_{\beta\alpha}(p) \in G$. Nếu $q \in G$, thì $q \le i_{\beta\alpha}(q \restriction \beta)$, nên $q \restriction \beta \in G'$. Do đó $G' = G_\beta$. Tập này thuộc $M[G]$, và @thm:fnam-extension cho $M[G_\beta] \subseteq M[G]$.
:::

Vậy một bộ lọc generic $G$ trên $\mathbb{P}_\delta$ cho một tháp các mô hình
$$ M = M[G_0] \subseteq M[G_1] \subseteq \dots \subseteq M[G_\beta] \subseteq M[G_{\beta + 1}] \subseteq \dots \subseteq M[G_\delta] . $$ {#eq:itma-tower}
Theo @thm:itma-two-step, ta có $M[G_{\beta + 1}] = M[G_\beta][H_\beta]$, trong đó $H_\beta$ generic trên giá trị của $\dot{\mathbb{Q}}_\beta$ đối với $M[G_\beta]$. Bộ lọc này gồm các giá trị $p(\beta)_{G_\beta}$ với $p \in G$. @fig:itma-iteration cho thấy tháp này.

::: figure fig:itma-iteration {fig=f9-itma-iteration width=0.95}
Tháp các mô hình của một phép lặp có độ dài chính quy $\kappa$. Bước từ $M[G_\beta]$ đến $M[G_{\beta + 1}]$ thêm một bộ lọc $H_\beta$. Một số thực của mô hình cuối cùng đã nằm trong một mô hình trước đó.
:::

## Điều kiện xích

::: theorem thm:itma-ccc-iteration (Tính chất ccc cho phép lặp giá hữu hạn)
Cho $\mathbb{P}_\delta$ là một phép lặp giá hữu hạn trong $M$ của các tên $\dot{\mathbb{Q}}_\beta$. Giả sử với mỗi $\beta < \delta$, phần tử lớn nhất của $\mathbb{P}_\beta$ cưỡng bức rằng $\dot{\mathbb{Q}}_\beta$ có ccc. Khi đó $\mathbb{P}_\alpha$ có ccc trong $M$ với mỗi $\alpha \le \delta$.
:::

::: proof
Ta dùng quy nạp theo $\alpha$ trong $M$. Poset $\mathbb{P}_0$ có một phần tử. Vì $\mathbb{P}_{\beta + 1}$ đẳng cấu với $\mathbb{P}_\beta * \dot{\mathbb{Q}}_\beta$, bước kế tiếp là @thm:itma-ccc-two-step.

Cho $\alpha$ là một số thứ tự giới hạn, và cho $(p_\xi)_{\xi < \omega_1}$ là một họ các điều kiện trong $\mathbb{P}_\alpha$. Ta chỉ ra rằng có hai điều kiện trong số đó tương thích. Các giá là những tập hữu hạn. Theo @lem:cnch-delta-system, có một tập không đếm được $J \subseteq \omega_1$ và một tập hữu hạn $R$ với
$$ \operatorname{supp}(p_\xi) \cap \operatorname{supp}(p_\eta) = R \quad \text{với mọi } \xi \ne \eta \text{ trong } J . $$
Vì $R$ hữu hạn và $\alpha$ là số thứ tự giới hạn, có một $\beta < \alpha$ với $R \subseteq \beta$. Theo giả thiết quy nạp, $\mathbb{P}_\beta$ có ccc. Vậy có $\xi \ne \eta$ trong $J$ sao cho $p_\xi \restriction \beta$ và $p_\eta \restriction \beta$ bằng nhau hoặc tương thích. Theo phần 2 của @lem:itma-restriction, các điều kiện $p_\xi$ và $p_\eta$ tương thích.
:::

@fig:itma-support cho thấy bước giới hạn. Chứng minh là như nhau với mọi số thứ tự giới hạn, dù độ đồng cuối của nó bằng bao nhiêu.

::: figure fig:itma-support {fig=f9-itma-support width=0.95}
Bốn điều kiện của một phép lặp, mỗi hàng một điều kiện, với các giá hữu hạn của chúng. Các giá tạo thành một hệ Δ. Gốc nằm dưới $\beta$, và từ $\beta$ trở đi không có hai giá nào gặp nhau. Vậy hai điều kiện tương thích ngay khi các phần của chúng ở dưới $\beta$ tương thích.
:::

## Mỗi số thực xuất hiện sớm

Ở một bước giới hạn, có thể xuất hiện các tập mới. Nói chung, mô hình $M[G_\omega]$ lớn hơn hợp của các mô hình $M[G_n]$. Thực ra $\omega$ bước không tầm thường với giá hữu hạn luôn thêm một số thực Cohen mới (@exr:itma-limit-cohen). Nếu độ dài có độ đồng cuối lớn, điều đó không gây hại cho bước cuối cùng.

::: lemma lem:itma-reals-last-stage (Các tập nhỏ xuất hiện sớm)
Cho $\kappa$ là một bản số chính quy không đếm được trong $M$. Cho $\mathbb{P}_\kappa$ là một phép lặp giá hữu hạn có độ dài $\kappa$ và có ccc trong $M$, và cho $G$ generic trên $\mathbb{P}_\kappa$ đối với $M$. Cho $\mu < \kappa$ là một số thứ tự, và cho $X \in M[G]$ là một tập con của $\mu$. Khi đó $X \in M[G_\alpha]$ với một $\alpha < \kappa$ nào đó.
:::

::: proof
Theo @prop:fnam-nice-names, tập $X$ là giá trị của một tên đẹp. Tên này được cho bởi một dãy $(C_\xi)_{\xi < \mu}$ trong $M$ gồm các phản xích, và
$$ X = \{\xi < \mu : G \cap C_\xi \ne \emptyset\} . $$ {#eq:itma-nice-value}
Ta làm việc trong $M$. Mỗi $C_\xi$ đếm được, và mỗi điều kiện trong đó có giá hữu hạn. Vậy hợp $S$ của tất cả các giá này có không quá $\max(|\mu|, \aleph_0) < \kappa$ phần tử (@thm:crd-union-bound). Vì $\kappa$ chính quy, tập $S \subseteq \kappa$ bị chặn bởi một $\alpha < \kappa$ nào đó (@lem:cof-bounded).

Cho $p \in C_\xi$. Giá của $p$ nằm trong $\alpha$, nên $p = i_{\alpha\kappa}(p \restriction \alpha)$. Theo phần 4 của @lem:itma-restriction, ta có $p \in G$ khi và chỉ khi $p \restriction \alpha \in G_\alpha$. Vậy $X$ là tập mọi $\xi < \mu$ sao cho $p \restriction \alpha \in G_\alpha$ với một $p \in C_\xi$ nào đó. Tập này thuộc $M[G_\alpha]$.
:::

Với $\mu = \omega$, bổ đề nói rằng mỗi số thực của mô hình cuối cùng thuộc một mô hình trước đó. Mục sau dùng bổ đề này cho các mã của những poset có lực lượng nhỏ hơn $\kappa$. Nói chung, bổ đề sai với các tập lớn, chẳng hạn với chính $G$.

::: check chk:itma-iteration
1. Trong @ex:itma-cohen-iteration, cho $p$ là điều kiện ứng với hàm bộ phận $\{((0, 3), 1), ((5, 0), 0), ((5, 2), 1)\}$. Tìm $\operatorname{supp}(p)$ và $p \restriction 5$.
2. Chứng minh của @thm:itma-ccc-iteration dùng việc $\alpha$ là số thứ tự giới hạn ở đâu?
3. Vì sao bổ đề về các tập nhỏ sai với độ dài $\omega$? Hãy xem chỗ trong chứng minh có dùng việc $\kappa$ chính quy và không đếm được.
4. Cho $p \in \mathbb{P}_\alpha$ với $\operatorname{supp}(p) \subseteq \beta$. Vì sao $p = i_{\beta\alpha}(p \restriction \beta)$?
:::
