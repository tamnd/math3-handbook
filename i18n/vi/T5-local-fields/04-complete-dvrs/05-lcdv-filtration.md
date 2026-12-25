---
title: "Lọc của nhóm các phần tử khả nghịch"
source: content/T5-local-fields/04-complete-dvrs/05-lcdv-filtration.md
source_hash: "9b822030"
translator: agent
reviewed_by: ""
---

Theo @prop:lcmp-units, ta biết $K^\times$ nếu ta biết $U_K$. Chương 2 đã định nghĩa các nhóm con $U_K^{(n)} = 1 + \pi^n\mathcal{O}_K$. Với $n \geq 1$, ta gọi $U_K^{(n)}$ là **nhóm khả nghịch bậc cao** thứ $n$ của $K$. Các phần tử của $U_K^{(1)}$ được gọi là các *phần tử khả nghịch chính*. Mức của $u \in U_K$ với $u \neq 1$ là $v_K(u - 1)$, số $n$ lớn nhất với $u \in U_K^{(n)}$.

::: proposition prop:lcdv-filtration (Các thương của lọc) {lean="none: thư viện này mới chỉ phát biểu phần 1, về thương thứ nhất"}
1. Phép rút gọn cho một đẳng cấu $U_K/U_K^{(1)} \cong k^\times$.
2. Với $n \geq 1$, ánh xạ $1 + \pi^nx \mapsto \bar x$ cho một đẳng cấu từ $U_K^{(n)}/U_K^{(n + 1)}$ lên nhóm cộng $k$.
3. Nếu $k$ có $q$ phần tử thì $U_K^{(n)}$ có chỉ số $(q - 1)q^{n - 1}$ trong $U_K$ với $n \geq 1$.
4. Nếu $u_j \in U_K^{(n_j)}$ với $n_j \to \infty$ thì tích $\prod_j u_j$ hội tụ trong $U_K$.
5. Nếu $k$ là trường hoàn chỉnh có đặc số $p$ thì $U_K$ là tích của nhóm gồm mọi $[a]$ với $a \in k^\times$ và nhóm $U_K^{(1)}$.
:::

::: proof
1. Phép rút gọn $\mathcal{O}_K \to k$ ánh xạ các phần tử khả nghịch lên $k^\times$, và hạt nhân là $U_K^{(1)}$.

2. Ánh xạ này là toàn ánh lên $k$, và $1 + \pi^nx \mapsto 0$ khi và chỉ khi phần tử này thuộc $U_K^{(n + 1)}$. Nó là một đồng cấu, vì
$$ (1 + \pi^nx)(1 + \pi^ny) = 1 + \pi^n(x + y + \pi^nxy) . $$ {#eq:lcdv-product-level}

3. Ta nhân cấp của các nhóm thương với nhau.

4. Gọi $P_j$ là các tích riêng. Chúng là các phần tử khả nghịch, nên $\lvert P_{j + 1} - P_j \rvert = \lvert u_{j + 1} - 1 \rvert \to 0$. Do tính đầy đủ, chúng hội tụ, và giới hạn là một phần tử khả nghịch vì $U_K$ đóng.

5. Theo phần 1, mỗi phần tử khả nghịch $u$ trong lớp $a$ bằng $[a] \cdot u'$ với $u' \in U_K^{(1)}$, và đây là cách viết duy nhất, vì $[a] \in U_K^{(1)}$ chỉ khi $a = 1$.
:::

Đẳng cấu trong phần 2 phụ thuộc vào $\pi$. Với một phần tử đơn trị hóa khác $\varepsilon\pi$, giá trị được nhân với $\bar\varepsilon^{-n}$. @fig:lcdv-filtration cho thấy dây chuyền các nhóm này.

::: figure fig:lcdv-filtration {fig=t5-lcdv-filtration width=0.95}
Dây chuyền $U_K \supset U_K^{(1)} \supset U_K^{(2)} \supset \cdots$ cùng với các thương của nó. Thương đầu tiên là nhóm nhân $k^\times$, và mọi thương khác là nhóm cộng $k$. Với $q = 5$, các chỉ số trong $U_K$ là $4$, $20$, $100$ và $500$.
:::

## Lũy thừa bậc $p$

Cho $k$ có đặc số $p$. Mọi thương của $U_K^{(1)}$ theo các nhóm khả nghịch bậc cao đều được ghép từ các bản sao của $k$, trong đó $p$ bằng $0$. Vậy ánh xạ $u \mapsto u^p$ phải nâng mức của mỗi phần tử khả nghịch chính. Mức tăng thêm bao nhiêu?

::: lemma lem:lcdv-p-power (Lũy thừa bậc $p$ trên các mức) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $k$ có đặc số $p > 0$, đặt $e = e_K$, và cho $n \geq 1$ là một số nguyên.

1. Nếu $u \in U_K$ có mức $n$ thì $v_K(u^p - 1) \geq \min(pn, n + e)$, và dấu bằng xảy ra nếu $pn \neq n + e$.
2. Cho $K$ có đặc số $0$ và cho $n > \frac e{p - 1}$. Khi đó $u \mapsto u^p$ là một đẳng cấu $U_K^{(n)} \to U_K^{(n + e)}$.
3. Cho $K$ có đặc số $0$ và giả sử $n = \frac e{p - 1}$ là một số nguyên. Gọi $c \in k^\times$ là lớp của $p/\pi^e$. Khi đó $u \mapsto u^p$ ánh xạ $U_K^{(n)}$ vào $U_K^{(n + e)}$. Theo phần 2 của @prop:lcdv-filtration, trên các thương của $U_K^{(n)}$ và $U_K^{(n + e)}$ theo các nhóm tiếp theo, nó cho ánh xạ
$$ k \to k , \qquad a \mapsto a^p + ca . $$ {#eq:lcdv-critical-level}
:::

::: proof
1. Viết $u = 1 + x$ với $v_K(x) = n$. Khi đó
$$ u^p - 1 = px + \sum_{i = 2}^{p - 1} \binom pi x^i + x^p . $$ {#eq:lcdv-p-power}
Số hạng đầu tiên có định giá $n + e$ và số hạng cuối có định giá $pn$. Nếu $e$ hữu hạn, mỗi số hạng ở giữa có định giá ít nhất là $e + 2n > n + e$. Nếu $e = \infty$, các số hạng này bằng $0$. Vậy định giá của tổng ít nhất là giá trị nhỏ nhất nói trên. Nếu $pn \neq n + e$ thì có đúng một số hạng có định giá nhỏ nhất.

2. Điều kiện nói rằng $n + e < pn$, và nó cũng đúng với mọi $n$ lớn hơn. Theo phần 1, mỗi $u \in U_K^{(n)}$ có mức $m$ có ảnh ở mức $m + e$. Vậy ánh xạ là đơn ánh. Trên các thương, ánh xạ này là
$$ U_K^{(m)}/U_K^{(m + 1)} \to U_K^{(m + e)}/U_K^{(m + e + 1)} , \qquad a \mapsto ca , $$
theo số hạng đầu tiên của @eq:lcdv-p-power, và đây là một song ánh $k \to k$ với mỗi $m \geq n$. Lấy $w \in U_K^{(n + e)}$. Có $u_0 \in U_K^{(n)}$ với $wu_0^{-p} \in U_K^{(n + e + 1)}$. Sau đó có $u_1 \in U_K^{(n + 1)}$ với $w(u_0u_1)^{-p} \in U_K^{(n + e + 2)}$, và cứ tiếp tục như vậy. Tích $u = u_0u_1u_2 \cdots$ hội tụ, và $u^p = w$.

3. Bây giờ $pn = n + e$. Với $x = \pi^ny$, số hạng đầu tiên và số hạng cuối của @eq:lcdv-p-power là $\pi^{n + e}(p/\pi^e)y$ và $\pi^{pn}y^p$. Các số hạng khác chia hết cho $\pi^{n + e + 1}$.
:::

@fig:lcdv-p-power vẽ quy tắc này. Dưới mức tới hạn $e/(p - 1)$, mức được nhân với $p$, giống như trong đặc số $p$. Trên mức đó, mức được cộng thêm $e$.

::: figure fig:lcdv-p-power {fig=t5-lcdv-p-power width=0.95}
Mức của $u^p$ theo mức $n$ của $u$ khi $p = 3$ và $e_K = 4$. Các chấm là $\min(3n, n + 4)$. Hai đường thẳng gặp nhau tại mức tới hạn $n = e_K/(p - 1) = 2$. Tại đó mức của $u^3$ có thể lớn hơn $6$, và mũi tên đánh dấu điều này.
:::

::: corollary cor:lcdv-p-roots (Các căn của đơn vị có cấp $p$) {lean="none: chứng minh cần quy tắc cho lũy thừa bậc p trên các mức, mà thư viện này chưa phát biểu"}
Cho $K$ có đặc số hỗn hợp với $k$ có đặc số $p$, và đặt $e = e_K$.

1. Một phần tử $\zeta \in K$ có cấp $p$ trong $K^\times$ thì có mức $\frac e{p - 1}$. Với $n > \frac e{p - 1}$, nhóm $U_K^{(n)}$ không có phần tử nào có cấp hữu hạn ngoài $1$.
2. $K$ chứa một phần tử có cấp $p$ khi và chỉ khi $p - 1$ là ước của $e$ và $-c$ là một lũy thừa bậc $(p - 1)$ trong $k$, trong đó $c$ là lớp của $p/\pi^e$.
:::

::: proof
1. Lớp của $\zeta$ trong $k$ là một nghiệm của $x^p - 1 = (x - 1)^p$, nên $\zeta \in U_K^{(1)}$. Gọi $n$ là mức của nó. Vì $\zeta^p - 1 = 0$, phần 1 của bổ đề chỉ cho phép $pn = n + e$. Bây giờ cho $u \in U_K^{(n)}$ có cấp hữu hạn $m > 1$, với $n > \frac{e}{p - 1}$. Nếu $p$ là ước của $m$ thì $u^{m/p}$ là một phần tử có cấp $p$ trong $U_K^{(n)}$, và phần 2 của bổ đề loại trừ điều này. Vậy $p$ không là ước của $m$, và $m$ khả nghịch trong $\mathcal{O}_K$. Với $u = 1 + x$, số $u^m - 1 = mx + \cdots$ có định giá $v_K(x) < \infty$. Đây là một mâu thuẫn.

2. Nếu $\zeta$ tồn tại thì $n = \frac e{p - 1}$ là một số nguyên, và lớp $a \neq 0$ của $(\zeta - 1)/\pi^n$ thỏa mãn $a^p + ca = 0$, nên $a^{p - 1} = -c$. Ngược lại, giả sử $n(p - 1) = e$ và $a^{p - 1} = -c$. Lấy $u \in U_K^{(n)}$ trong lớp $a$. Khi đó $u^p \in U_K^{(n + e + 1)}$ theo phần 3 của bổ đề. Theo phần 2, có $w \in U_K^{(n + 1)}$ với $w^p = u^p$. Phần tử $u/w$ có mức $n$, và lũy thừa bậc $p$ của nó là $1$.
:::

::: example ex:lcdv-roots-of-order-p (Những trường nào chứa các căn bậc $p$ của đơn vị?)
Với $p$ lẻ, số $p - 1$ không là ước của $e = 1$. Vậy $\mathbb{Q}_p$ không có căn của đơn vị có cấp $p$. Với $p = 2$, điều kiện đúng với $\pi = 2$, $c = 1$, và ta tìm được $-1$. Cho $K$ chứa $\mathbb{Q}_3$ với $e_K = 2$, và viết $\pi^2 = 3\varepsilon$. Khi đó $c = \bar\varepsilon^{-1}$, và $K$ có một phần tử có cấp $3$ khi và chỉ khi $-\bar\varepsilon$ là một bình phương trong $k$. Với $\mathbb{Q}_3(\sqrt{-3})$, ta có thể lấy $\varepsilon = -1$, và các phần tử như vậy tồn tại. Với $\mathbb{Q}_3(\sqrt3)$, ta có $\varepsilon = 1$, và $-1$ không phải là một bình phương trong $\mathbb{F}_3$. Vậy trường này không chứa phần tử nào có cấp $3$.
:::

::: check chk:lcdv-filtration
1. Chỉ số của $U_K^{(3)}$ trong $U_K$ là bao nhiêu khi $K = \mathbb{Q}_2$ và khi $K = \mathbb{Q}_2(i)$?
2. $(1 + \pi)^3$ nằm ở mức nào khi $K = \mathbb{Q}_3(\sqrt3)$ và $\pi = \sqrt3$?
3. Chứng tỏ rằng với $p$ lẻ, mỗi phần tử của $1 + p^2\mathbb{Z}_p$ là một lũy thừa bậc $p$ trong $\mathbb{Q}_p$. Khẳng định tương ứng cho $p = 2$ là gì?
:::
