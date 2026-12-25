---
title: "Hai bước"
source: content/F9-forcing/09-martins-axiom/05-itma-two-step.md
source_hash: "346ce789"
translator: agent
reviewed_by: ""
---

Bây giờ ta muốn có một mô hình của tiên đề Martin. Kế hoạch là thêm lần lượt từng bộ lọc. Ở mỗi bước, poset nằm trong mở rộng mà ta đã đạt đến, và mô hình đầu tiên có thể không chứa poset đó. Ta chỉ ra rằng hai bước như vậy là một bước với một poset của mô hình đầu tiên.

Trong suốt mục này, $M$ là một mô hình bắc cầu đếm được của ZFC, và $\mathbb{P} \in M$ là một poset forcing.

## Một poset thứ hai không thuộc M

Một tích $\mathbb{P} \times \mathbb{Q}$ cần cả hai poset thuộc $M$ (@thm:pcar-product). Dưới đây là một poset thứ hai không tồn tại trong $M$.

::: example ex:itma-second-poset (Bước đầu chọn poset thứ hai)
Với mỗi $n \in \omega$, cho $C_n$ là một poset nhỏ có $n + 3$ phần tử: một phần tử $a_n$, và ở dưới nó là $n + 2$ phần tử đôi một không tương thích. Đặt mọi $C_n$ cạnh nhau, và đặt một phần tử lớn nhất $\mathbb{1}$ ở trên tất cả.

Cho $\mathbb{P} = \operatorname{Fn}(\omega, 2)$, cho $G$ generic trên $\mathbb{P}$ đối với $M$, và cho $c = \bigcup G$ là số thực mới. Trong $M[G]$, cho $\mathbb{Q}$ gồm $\mathbb{1}$ và các thành phần $C_n$ với $c(n) = 1$.

Không có poset nào trong $M$ đẳng cấu với $\mathbb{Q}$. Thật vậy, giả sử $S \in M$ đẳng cấu với $\mathbb{Q}$. Khi đó $c(n) = 1$ khi và chỉ khi có một phần tử của $S$ có đúng $n + 2$ phần tử nằm hẳn dưới nó. (Phần tử $\mathbb{1}$ có vô hạn phần tử như vậy.) Vậy $M$ có thể tính $c$ từ $S$. Nhưng $c \notin M$ (@lem:cnch-rows).

Tuy vậy, $M$ có một *tên* của $\mathbb{Q}$, đó là
$$ \dot{\mathbb{Q}} = \{(\check{\mathbb{1}}, \emptyset)\} \cup \{(\check{x}, p) : p \in \mathbb{P} \text{ và có một } n \in \operatorname{dom}(p) \text{ với } p(n) = 1 \text{ và } x \in C_n\} . $$ {#eq:itma-second-name}
Cho $p = \{(0, 1), (2, 0)\}$. Khi đó $p$ biết rằng $a_0$ thuộc poset thứ hai và $a_2$ không thuộc poset đó. Điều kiện này không quyết định câu hỏi đối với $a_1$. Điều kiện mạnh hơn $p \cup \{(1, 1)\}$ biết rằng $a_1$ thuộc poset thứ hai.
:::

Vậy một điều kiện cho cả hai bước là một cặp $(p, \dot{q})$, trong đó $p$ *biết* rằng $\dot{q}$ là tên của một phần tử của poset thứ hai.

## Poset hai bước

Cho $\dot{\mathbb{Q}}$, $\dot{\le}$ và $\dot{\mathbb{1}}$ là những tên trong $M^{\mathbb{P}}$ sao cho $\mathbb{1}$ cưỡng bức rằng $(\dot{\mathbb{Q}}, \dot{\le}, \dot{\mathbb{1}})$ là một poset forcing. Nói ngắn gọn, $\dot{\mathbb{Q}}$ là một *tên của một poset*. Ta giả sử rằng $\dot{\mathbb{1}} \in \operatorname{dom}(\dot{\mathbb{Q}})$. Giả sử này không làm mất tính tổng quát: ta có thể thêm cặp $(\dot{\mathbb{1}}, \mathbb{1})$ vào tên $\dot{\mathbb{Q}}$ mà không làm thay đổi các giá trị của tên này.

::: definition def:itma-two-step (Phép lặp hai bước)
**Phép lặp hai bước** $\mathbb{P} * \dot{\mathbb{Q}}$ là tập mọi cặp $(p, \dot{q})$ với
$$ p \in \mathbb{P}, \qquad \dot{q} \in \operatorname{dom}(\dot{\mathbb{Q}}), \qquad p \Vdash \dot{q} \in \dot{\mathbb{Q}} . $$ {#eq:itma-pairs}
Thứ tự là: $(p', \dot{q}') \le (p, \dot{q})$ nếu $p' \le p$ và $p' \Vdash \dot{q}' \mathrel{\dot{\le}} \dot{q}$. Phần tử lớn nhất là $(\mathbb{1}, \dot{\mathbb{1}})$.
:::

Các tên $\dot{q}$ được lấy từ tập $\operatorname{dom}(\dot{\mathbb{Q}})$. Nếu lấy mọi tên của các phần tử của $\dot{\mathbb{Q}}$, ta sẽ được một lớp thực sự. Quan hệ $\Vdash$ định nghĩa được trong $M$ (@thm:fnam-definability), nên poset mới là một phần tử của $M$. Quan hệ $\le$ bắc cầu: nếu $p'' \le p' \le p$, thì $p''$ cưỡng bức mọi điều mà $p'$ cưỡng bức.

Trong @fig:itma-two-step, một điều kiện là một điểm trong cột ở phía trên $p$.

::: figure fig:itma-two-step {fig=f9-itma-two-step width=0.95}
Ba điều kiện của poset thứ nhất và, ở phía trên mỗi điều kiện này, các phần tử $a_0, a_1, a_2$ của poset thứ hai. Các điểm tô đặc là những điều kiện $(p, \check{a}_n)$. Một vòng tròn rỗng là một câu hỏi còn mở, và một dấu chéo là một phần tử sẽ không bao giờ có mặt.
:::

Tập các tên này đủ lớn theo nghĩa sau đây.

::: lemma lem:itma-names (Có đủ tên)
Nếu $p \Vdash \rho \in \dot{\mathbb{Q}}$ với một tên $\rho \in M^{\mathbb{P}}$, thì có một $p' \le p$ và một $\dot{q} \in \operatorname{dom}(\dot{\mathbb{Q}})$ với $p' \Vdash \rho = \dot{q}$.
:::

::: proof
Cho $G$ generic với $p \in G$. Khi đó $\rho_G \in \dot{\mathbb{Q}}_G$, nên $\rho_G = \dot{q}_G$ với một $\dot{q}$ nào đó thuộc miền xác định của tên $\dot{\mathbb{Q}}$. Theo @thm:fnam-truth, có một điều kiện trong $G$ cưỡng bức $\rho = \dot{q}$. Một mở rộng chung $p' \in G$ của điều kiện này và $p$ là điều kiện cần tìm.
:::

## Hai bộ lọc là một bộ lọc

Cho $G$ generic trên $\mathbb{P}$ đối với $M$, và cho $H$ generic trên $\dot{\mathbb{Q}}_G$ đối với $M[G]$. Ta viết
$$ G * H = \{(p, \dot{q}) \in \mathbb{P} * \dot{\mathbb{Q}} : p \in G \text{ và } \dot{q}_G \in H\} . $$ {#eq:itma-star}

::: theorem thm:itma-two-step (Hai bước trong một bước)
1. Nếu $G$ generic trên $\mathbb{P}$ đối với $M$ và $H$ generic trên $\dot{\mathbb{Q}}_G$ đối với $M[G]$, thì $G * H$ generic trên $\mathbb{P} * \dot{\mathbb{Q}}$ đối với $M$.
2. Mỗi bộ lọc generic $K$ trên $\mathbb{P} * \dot{\mathbb{Q}}$ đối với $M$ có dạng này. Ở đây $G = \{p : (p, \dot{\mathbb{1}}) \in K\}$, và $H$ là tập mọi $\dot{q}_G$ sao cho $(p, \dot{q}) \in K$ với một $p$ nào đó.
3. Trong cả hai trường hợp, $M[K] = M[G][H]$ với $K = G * H$.
:::

::: proof
*Phần 1.* Tập $K = G * H$ chứa điều kiện lớn nhất. Tập này chứa mỗi điều kiện $(p_0, \dot{q}_0)$ nằm trên một phần tử $(p, \dot{q})$ của $K$: ta có $p_0 \in G$, và $p \in G$ cưỡng bức $\dot{q} \mathrel{\dot{\le}} \dot{q}_0$, nên giá trị của $\dot{q}_0$ nằm trên giá trị của $\dot{q}$ và thuộc $H$. Bây giờ cho $(p, \dot{q})$ và $(p', \dot{q}')$ thuộc $K$. Có một $h \in H$ nằm dưới cả hai giá trị, và $h = \rho_G$ với một $\rho \in \operatorname{dom}(\dot{\mathbb{Q}})$ nào đó. Theo @thm:fnam-truth, có một $r \in G$ nằm dưới $p$ và $p'$ cưỡng bức $\rho \in \dot{\mathbb{Q}}$, $\rho \mathrel{\dot{\le}} \dot{q}$ và $\rho \mathrel{\dot{\le}} \dot{q}'$. Vậy $(r, \rho) \in K$ là một mở rộng chung. Do đó $K$ là một bộ lọc.

Cho $D \in M$ trù mật trong $\mathbb{P} * \dot{\mathbb{Q}}$. Trong $M[G]$, đặt
$$ D' = \{\dot{q}_G : (p, \dot{q}) \in D \text{ với một } p \in G\} . $$
Ta khẳng định rằng $D'$ trù mật trong $\dot{\mathbb{Q}}_G$. Cho $h$ là một phần tử của $\dot{\mathbb{Q}}_G$. Viết $h = \rho_G$ với $\rho \in \operatorname{dom}(\dot{\mathbb{Q}})$, và lấy $p_0 \in G$ với $p_0 \Vdash \rho \in \dot{\mathbb{Q}}$. Cho $E$ là tập mọi $p$ sao cho có một $(p, \dot{q}) \in D$ mở rộng $(p_0, \rho)$. Với mỗi $p_1 \le p_0$, cặp $(p_1, \rho)$ là một điều kiện, và nó có một mở rộng thuộc $D$. Vậy $E$ trù mật dưới $p_0$, và $E \in M$. Theo @prop:fpos-dense-below, có một $p \in G \cap E$. Từ đó ta có một $\dot{q}$ với $(p, \dot{q}) \in D$ và $\dot{q}_G \le h$. Vậy $D'$ trù mật, và $H$ gặp $D'$. Nghĩa là $\dot{q}_G \in H$ với một $(p, \dot{q}) \in D$ nào đó mà $p \in G$. Vậy $K$ gặp $D$.

*Phần 2, bộ lọc $G$.* Ánh xạ $i(p) = (p, \dot{\mathbb{1}})$ là một phép nhúng đầy đủ (@def:fpos-embedding). Ánh xạ này giữ thứ tự. Nếu $(r, \dot{q})$ là một mở rộng chung của $i(p)$ và $i(p')$, thì $r$ là một mở rộng chung của $p$ và $p'$. Và $p$ là một thu gọn của $(p, \dot{q})$: với $r \le p$, điều kiện $(r, \dot{q})$ mở rộng $i(r)$ và $(p, \dot{q})$. Vậy $G = i^{-1}[K]$ generic trên $\mathbb{P}$ đối với $M$ theo phần 1 của @lem:fpos-dense-embedding. Nếu $(p, \dot{q}) \in K$, thì $p \in G$, vì $(p, \dot{\mathbb{1}})$ nằm trên $(p, \dot{q})$. Vậy $\dot{q}_G \in \dot{\mathbb{Q}}_G$.

*Bộ lọc $H$.* Trước hết ta chứng minh:

> (∗) Nếu $(p, \dot{q}) \in K$, $(p', \dot{q}') \in \mathbb{P} * \dot{\mathbb{Q}}$, $p' \in G$ và $\dot{q}_G \le \dot{q}'_G$, thì $(p', \dot{q}') \in K$.

Có một $r \in G$ với $r \le p'$ cưỡng bức $\dot{q} \mathrel{\dot{\le}} \dot{q}'$. Bộ lọc $K$ chứa $(r, \dot{\mathbb{1}})$, nên nó chứa một mở rộng chung $(s, \sigma)$ của $(p, \dot{q})$ và $(r, \dot{\mathbb{1}})$. Khi đó $s$ cưỡng bức $\sigma \mathrel{\dot{\le}} \dot{q} \mathrel{\dot{\le}} \dot{q}'$. Vậy $(s, \sigma) \le (p', \dot{q}')$, và $(p', \dot{q}') \in K$.

Theo (∗), nếu tập $H$ chứa một phần tử thì nó chứa mọi phần tử lớn hơn của $\dot{\mathbb{Q}}_G$. Hai phần tử của $K$ có một mở rộng chung $(s, \sigma) \in K$, và $s \in G$. Vậy $\sigma_G \in H$ nằm dưới cả hai giá trị. Do đó $H$ là một bộ lọc. Bây giờ cho $D \in M[G]$ trù mật trong $\dot{\mathbb{Q}}_G$. Cho $\delta$ là một tên của $D$, và cho $p_0 \in G$ cưỡng bức rằng $\delta$ là một tập con trù mật của $\dot{\mathbb{Q}}$. Cho $E \in M$ là tập mọi điều kiện $(p, \dot{q})$ với $p \Vdash \dot{q} \in \delta$. Tập này trù mật dưới $(p_0, \dot{\mathbb{1}})$. Thật vậy, cho $(p, \dot{q}) \le (p_0, \dot{\mathbb{1}})$. Khi đó $p$ cưỡng bức rằng $\delta$ có một phần tử nằm dưới $\dot{q}$. Theo @lem:fnam-maximum, phần tử này có một tên, và theo @lem:itma-names, có một $p' \le p$ cưỡng bức tên đó bằng một $\dot{q}' \in \operatorname{dom}(\dot{\mathbb{Q}})$ nào đó. Vậy $(p', \dot{q}') \in E$ mở rộng $(p, \dot{q})$. Vì $(p_0, \dot{\mathbb{1}}) \in K$, có một $(p, \dot{q}) \in K \cap E$. Vì $p \in G$, ta có $\dot{q}_G \in D \cap H$.

*Dạng của $K$.* Theo định nghĩa của $G$ và $H$, ta có $K \subseteq G * H$. Ngược lại, cho $(p', \dot{q}') \in G * H$. Khi đó $\dot{q}'_G = \dot{q}_G$ với một $(p, \dot{q}) \in K$ nào đó, và (∗) cho $(p', \dot{q}') \in K$.

*Phần 3.* Có thể tính tập $K = G * H$ từ $G$, $H$ và các tập của $M$. Vậy $K \in M[G][H]$, và $M[K] \subseteq M[G][H]$ theo phần 4 của @thm:fnam-extension. Có thể tính các bộ lọc $G$ và $H$ từ $K$ như trong phần 2. Vậy $M[G] \subseteq M[K]$ và $H \in M[K]$. Cũng định lý đó, với $M[G]$ thay cho $M$, cho $M[G][H] \subseteq M[K]$.
:::

Nếu $\mathbb{Q} \in M$, thì $\mathbb{P} * \check{\mathbb{Q}}$ cho cùng các mở rộng như tích $\mathbb{P} \times \mathbb{Q}$ (@exr:itma-check-product).

## Điều kiện xích

Tích của hai poset có ccc không nhất thiết có ccc. Với hai bước, ta đòi hỏi poset thứ hai có ccc trong $M[G]$ chứ không phải trong $M$, và điều đó giúp ta.

::: theorem thm:itma-ccc-two-step (Tính chất ccc cho hai bước)
Cho $\mathbb{P}$ có ccc trong $M$, và cho $\mathbb{1}$ cưỡng bức rằng $\dot{\mathbb{Q}}$ có ccc. Khi đó $\mathbb{P} * \dot{\mathbb{Q}}$ có ccc trong $M$.
:::

::: proof
Giả sử các $(p_\alpha, \dot{q}_\alpha)$ với $\alpha < \omega_1^M$ là một họ trong $M$ gồm những điều kiện đôi một không tương thích. Ta áp dụng @lem:itma-often trong $M$ và được một $\beta$ sao cho mỗi $q \le p_\beta$ tương thích với $p_\alpha$ với không đếm được $\alpha$. Vậy với mỗi $\gamma < \omega_1^M$, tập các điều kiện mở rộng một $p_\alpha$ nào đó với $\alpha \ge \gamma$ là trù mật dưới $p_\beta$.

Cho $G$ generic trên $\mathbb{P}$ đối với $M$ với $p_\beta \in G$, và đặt $K = \{\alpha < \omega_1^M : p_\alpha \in G\}$. Khi đó $K \in M[G]$ không bị chặn trong $\omega_1^M$. Vì $\mathbb{P}$ có ccc, số thứ tự này vẫn là bản số không đếm được đầu tiên trong $M[G]$ (@thm:cnch-ccc-cardinals). Vậy $K$ không đếm được trong $M[G]$. Poset $\dot{\mathbb{Q}}_G$ có ccc trong $M[G]$. Vậy có $\alpha \ne \alpha'$ trong $K$ sao cho các giá trị của $\dot{q}_\alpha$ và $\dot{q}_{\alpha'}$ bằng nhau hoặc tương thích. Trong cả hai trường hợp, có một giá trị $\sigma_G$ với $\sigma \in \operatorname{dom}(\dot{\mathbb{Q}})$ nằm dưới cả hai. Có một $r \in G$ nằm dưới $p_\alpha$ và $p_{\alpha'}$ cưỡng bức điều đó. Khi đó $(r, \sigma)$ là một mở rộng chung của $(p_\alpha, \dot{q}_\alpha)$ và $(p_{\alpha'}, \dot{q}_{\alpha'})$. Đây là một mâu thuẫn.
:::

::: pitfall
Trong định lý này, giả thiết rằng $\mathbb{Q} \in M$ có ccc trong $M$ là không đủ. Nếu $T$ là một cây Suslin chuẩn tắc của $M$, thì $\mathbb{P}_T$ có ccc trong $M$, còn $\mathbb{P}_T * \check{\mathbb{P}}_T$ thì không (@prop:pcar-suslin-square). Bước đầu thêm một nhánh không đếm được, và khi đó $\mathbb{P}_T$ có một phản xích không đếm được trong mở rộng.
:::

::: check chk:itma-two-step
1. Trong @ex:itma-second-poset, cho $p = \{(0, 1), (2, 0)\}$. Trong các cặp $(p, \check{a}_0)$, $(p, \check{a}_1)$ và $(p, \check{a}_2)$, những cặp nào là điều kiện?
2. Các điều kiện $(\{(0, 1)\}, \check{a}_0)$ và $(\{(1, 1)\}, \check{a}_1)$ của ví dụ đó có tương thích không?
3. Chứng minh của @thm:itma-ccc-two-step dùng việc $\mathbb{P}$ có ccc ở đâu? Có hai chỗ.
4. Vì sao trong định nghĩa, $\dot{q}$ phải thuộc miền xác định của $\dot{\mathbb{Q}}$?
:::
