---
title: "Cấu trúc của nhóm các phần tử khả nghịch"
source: content/T5-local-fields/04-complete-dvrs/07-lcdv-units.md
source_hash: "0c331fc7"
translator: agent
reviewed_by: ""
---

Cho $K$ là một trường địa phương mà trường thặng dư có $q = p^f$ phần tử. Theo @prop:lcmp-units và phần 5 của @prop:lcdv-filtration, ta có
$$ K^\times = \pi^{\mathbb{Z}} \times \mu_{q - 1} \times U_K^{(1)} , $$ {#eq:lcdv-three-parts}
trong đó $\pi^{\mathbb{Z}}$ là nhóm các lũy thừa của $\pi$ và $\mu_{q - 1}$ là nhóm các căn của đơn vị có cấp nguyên tố cùng nhau với $p$. Nhóm này là nhóm cyclic cấp $q - 1$. Còn lại nhóm $U_K^{(1)}$. Ta viết nó thành một môđun.

## Lũy thừa với số mũ p-adic

::: lemma lem:lcdv-zp-powers (Nhóm các phần tử khả nghịch chính là một $\mathbb{Z}_p$-môđun) {lean="none: Mathlib không có lũy thừa của các đơn vị gần 1 với số mũ p-adic"}
Cho $k$ có đặc số $p > 0$, cho $u \in U_K^{(1)}$ và $a \in \mathbb{Z}_p$. Nếu các số nguyên $a_j$ hội tụ tới $a$ trong $\mathbb{Z}_p$ thì $u^{a_j}$ hội tụ tới một phần tử $u^a \in U_K^{(1)}$ chỉ phụ thuộc vào $u$ và $a$. Với phép toán này, $U_K^{(1)}$ là một $\mathbb{Z}_p$-môđun, viết theo lối nhân, và mỗi $U_K^{(n)}$ là một môđun con. Nếu $K$ có đặc số $0$ thì $\log(u^a) = a\log u$.
:::

::: proof
Theo @lem:lcdv-congruence, từ $u \equiv 1 \pmod \pi$ suy ra $u^{p^s} \equiv 1 \pmod{\pi^{s + 1}}$. Nếu $a_i \equiv a_j \pmod{p^s}$ thì $u^{a_i} \equiv u^{a_j} \pmod{\pi^{s + 1}}$. Vậy dãy hội tụ, và hai dãy có cùng giới hạn $a$ cho cùng một $u^a$. Nhóm $U_K^{(1)}$ đóng, nên nó chứa giới hạn này. Các quy tắc
$$ u^{a + b} = u^au^b , \qquad (uw)^a = u^aw^a , \qquad (u^a)^b = u^{ab} $$ {#eq:lcdv-power-rules}
đúng với các số nguyên. Lấy giới hạn, ta được ngay hai quy tắc đầu cho trường hợp tổng quát. Đối với quy tắc thứ ba, cho $a_j \to a$ và $b_j \to b$ là các số nguyên. Theo các đồng dư thức trên, $u^{a_jb_j}$ gần $(u^a)^{b_j}$, vì $u^{a_j}$ gần $u^a$ và các lũy thừa với số mũ nguyên giữ nguyên một đồng dư thức. Mỗi $U_K^{(n)}$ đóng. Khẳng định cuối suy ra từ việc $\log$ là một đồng cấu liên tục.
:::

Với $p$ lẻ và $u = 1 + p$ trong $\mathbb{Q}_p$, ánh xạ $a \mapsto (1 + p)^a$ là một đẳng cấu $\mathbb{Z}_p \to U_K^{(1)}$. Thật vậy, $\log$ ánh xạ đẳng cấu $U_K^{(1)}$ lên $p\mathbb{Z}_p$, và $\log(1 + p)$ có định giá $1$, nên các bội của nó với hệ số trong $\mathbb{Z}_p$ lấp đầy $p\mathbb{Z}_p$.

## Đặc số 0

::: theorem thm:lcdv-units-zero (Các phần tử khả nghịch trong đặc số 0) {lean="none: chứng minh cần lôgarit p-adic, mà Mathlib không có"}
Cho $K$ là một trường địa phương có đặc số $0$, có bậc $d$ trên $\mathbb{Q}_p$. Các căn của đơn vị trong $K$ có cấp là một lũy thừa của $p$ lập thành một nhóm cyclic hữu hạn $\mu_{p^r}$, và
$$ U_K^{(1)} \cong \mu_{p^r} \times \mathbb{Z}_p^d , \qquad K^\times \cong \mathbb{Z} \times \mathbb{Z}/(q - 1) \times \mathbb{Z}/p^r \times \mathbb{Z}_p^d . $$ {#eq:lcdv-units-zero}
Đẳng cấu thứ nhất là một đẳng cấu của các $\mathbb{Z}_p$-môđun, và cả hai là đẳng cấu của các nhóm tôpô.
:::

::: proof
Lấy $n > \frac{e_K}{p - 1}$. Theo @thm:lcdv-log-exp, lôgarit là một đẳng cấu $U_K^{(n)} \to \mathfrak{m}_K^n$, và theo bổ đề nó tương thích với tác động của $\mathbb{Z}_p$. Phép nhân với $\pi^n$ là một đẳng cấu $\mathcal{O}_K \to \mathfrak{m}_K^n$ của các $\mathbb{Z}_p$-môđun, và $\mathcal{O}_K \cong \mathbb{Z}_p^d$ theo @prop:lcdv-over-qp. Vậy $U_K^{(n)} \cong \mathbb{Z}_p^d$.

Nhóm $U_K^{(1)}/U_K^{(n)}$ hữu hạn. Vậy $U_K^{(1)}$ là một $\mathbb{Z}_p$-môđun hữu hạn sinh, và theo @cor:snf-torsion-split ta có $U_K^{(1)} \cong T \times \mathbb{Z}_p^s$ với một môđun xoắn hữu hạn sinh $T$. Một môđun như vậy hữu hạn, vì nó là thương của một $(\mathbb{Z}/p^N)^l$ nào đó. Ta so sánh các hạng. Ánh xạ $U_K^{(n)} \to U_K^{(1)}/T$ là đơn ánh, vì $U_K^{(n)}$ không có phần tử xoắn khác $1$. Vậy $d \leq s$. Với $p^N = [U_K^{(1)} : U_K^{(n)}]$, ánh xạ $u \mapsto u^{p^N}$ nhúng thừa số $\mathbb{Z}_p^s$ vào $U_K^{(n)}$. Vậy $s \leq d$.

Các phần tử của $T$ là các $u \in U_K^{(1)}$ mà $u^{p^N} = 1$ với một $N$ nào đó. Theo phần 3 của @thm:lcdv-log-exp, đó là các căn của đơn vị trong $K$ có cấp là lũy thừa của $p$. Một nhóm con hữu hạn của $K^\times$ là nhóm cyclic (@prop:fab-field-cyclic). Một ánh xạ $\mathbb{Z}_p$-tuyến tính $\mathbb{Z}_p^d \times T \to U_K^{(1)}$ thì liên tục, và một song ánh liên tục từ một không gian compact đến một không gian Hausdorff có ánh xạ ngược liên tục. Kết hợp với @eq:lcdv-three-parts, ta được khẳng định về $K^\times$.
:::

::: corollary cor:lcdv-units-qp (Các phần tử khả nghịch của $\mathbb{Q}_p$) {lean="none: chứng minh cần lôgarit p-adic, mà Mathlib không có"}
Với $p$ lẻ, ta có $\mathbb{Q}_p^\times \cong \mathbb{Z} \times \mathbb{Z}/(p - 1) \times \mathbb{Z}_p$, và mỗi phần tử khả nghịch của $\mathbb{Z}_p$ là $\zeta(1 + p)^a$ với một $\zeta \in \mu_{p - 1}$ duy nhất và một $a \in \mathbb{Z}_p$ duy nhất. Với $p = 2$, ta có $\mathbb{Q}_2^\times \cong \mathbb{Z} \times \mathbb{Z}/2 \times \mathbb{Z}_2$, và mỗi phần tử khả nghịch của $\mathbb{Z}_2$ là $\pm 5^a$ với một dấu duy nhất và một $a \in \mathbb{Z}_2$ duy nhất.
:::

::: proof
Với $p$ lẻ, ta đã thấy ở trên rằng $1 + p$ sinh ra $U_K^{(1)}$. Với $p = 2$, lôgarit ánh xạ $1 + 4\mathbb{Z}_2$ lên $4\mathbb{Z}_2$, và $\log 5$ có định giá $2$. Vậy $1 + 4\mathbb{Z}_2$ là nhóm các $5^a$. Mỗi phần tử khả nghịch của $\mathbb{Z}_2$ là $1$ hoặc $-1$ modulo $4$, nên nó bằng $\pm 1$ nhân với một phần tử của $1 + 4\mathbb{Z}_2$, theo đúng một cách.
:::

@fig:lcdv-units vẽ ba phần khi $p = 5$: một số nguyên, một căn của đơn vị và một số nguyên $5$-adic.

::: figure fig:lcdv-units {fig=t5-lcdv-units width=0.95}
Ba phần của $\mathbb{Q}_5^\times$. Một phần tử $5^m\zeta(1 + 5)^a$ có một định giá $m \in \mathbb{Z}$, một căn của đơn vị $\zeta \in \{[1], [2], [3], [4]\}$, và một số mũ $a \in \mathbb{Z}_5$, được vẽ thành cây của các lớp thặng dư. Đường đi được đánh dấu ứng với $7 = [2] \cdot 6^a$ với $a \equiv 20 \pmod{25}$.
:::

::: example ex:lcdv-unit-seven (Các tọa độ của 7 trong $\mathbb{Q}_5^\times$)
Viết $7 = [2] \cdot 6^a$, như trong @fig:lcdv-units. Modulo $25$, ta có $[2] \equiv 7$, nên $6^a \equiv 1 \pmod{25}$ và $5$ là ước của $a$. Modulo $125$, ta có $[2] \equiv 57$ và $7 \cdot 57^{-1} \equiv 101$. Vì $6^5 \equiv 26$ và $6^{20} \equiv 26^4 \equiv 101 \pmod{125}$, ta được $a \equiv 20 \pmod{25}$. Lôgarit cho cùng kết quả mà không phải thử từng trường hợp: $a = \log(7/[2])/\log 6$, và số này bằng $\frac{\log(7^4)}{4\log 6}$.
:::

## Đặc số p

::: theorem thm:lcdv-units-p (Các phần tử khả nghịch trong đặc số $p$) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $K = \mathbb{F}_q((t))$ với $q = p^f$, và cho $w_1, \dots, w_f$ là một cơ sở của $\mathbb{F}_q$ trên $\mathbb{F}_p$. Gọi $I$ là tập các cặp $(n, i)$ với $n \geq 1$ nguyên tố cùng nhau với $p$ và $1 \leq i \leq f$. Ánh xạ
$$ \prod_{(n, i) \in I} \mathbb{Z}_p \to U_K^{(1)} , \qquad (a_{n, i}) \mapsto \prod_{(n, i) \in I} (1 + w_it^n)^{a_{n, i}} , $$ {#eq:lcdv-units-p}
là một đẳng cấu của các nhóm tôpô và của các $\mathbb{Z}_p$-môđun. Vậy $U_K^{(1)}$ là tích của một họ đếm được các bản sao của $\mathbb{Z}_p$.
:::

::: proof
**Ánh xạ.** Thừa số ứng với $(n, i)$ nằm trong $U_K^{(n)}$, và chỉ có hữu hạn cặp có $n$ nhỏ hơn một cận cho trước. Vậy tích hội tụ, theo thứ tự bất kỳ. Ánh xạ là một đồng cấu theo @eq:lcdv-power-rules. Nó liên tục: modulo $t^N$, chỉ hữu hạn số $a_{n, i}$ với $n < N$ có ảnh hưởng, và với mỗi số đó chỉ hữu hạn chữ số có ảnh hưởng.

**Các mức.** Viết $a_{n, i} = \sum_{s \geq 0} c_{n, i, s}p^s$ với các chữ số $c_{n, i, s} \in \{0, \dots, p - 1\}$. Trong đặc số $p$,
$$ (1 + w_it^n)^{p^s} = 1 + w_i^{p^s}t^{np^s} . $$
Mỗi số nguyên $m \geq 1$ có dạng $np^s$ với đúng một $s \geq 0$ và đúng một $n$ nguyên tố cùng nhau với $p$. Vậy ảnh của $(a_{n, i})$ là tích trên mọi $m = np^s \geq 1$ của các phần tử
$$ g_m = \prod_{i = 1}^f \bigl( 1 + w_i^{p^s}t^m \bigr)^{c_{n, i, s}} \in U_K^{(m)} . $$ {#eq:lcdv-level-factor}
Lớp của $g_m$ trong $U_K^{(m)}/U_K^{(m + 1)} \cong \mathbb{F}_q$ là $\sum_i c_{n, i, s}w_i^{p^s}$. Ánh xạ $w \mapsto w^{p^s}$ là một tự đẳng cấu của $\mathbb{F}_q$ trên $\mathbb{F}_p$, nên các $w_i^{p^s}$ cũng là một cơ sở. Vậy với mỗi $m$, khi $f$ chữ số nhận $p^f$ cách chọn, mỗi lớp xuất hiện đúng một lần.

**Song ánh.** Lấy $u \in U_K^{(1)}$. Có đúng một cách chọn các chữ số cho $m = 1$ với $ug_1^{-1} \in U_K^{(2)}$, sau đó có đúng một cách chọn cho $m = 2$ với $u(g_1g_2)^{-1} \in U_K^{(3)}$, và cứ tiếp tục như vậy. Tích của mọi $g_m$ là $u$. Nếu hai họ có cùng ảnh thì cũng lập luận đó cho thấy, lần lượt ở từng mức, rằng các chữ số của chúng bằng nhau. Một song ánh liên tục từ một không gian compact đến một không gian Hausdorff là một phép đồng phôi.
:::

::: example ex:lcdv-units-f2 (Các thừa số đầu tiên khi đặc số bằng 2)
Ở đây $f = 1$, và các phần tử sinh là $1 + t, 1 + t^3, 1 + t^5, \ldots$ Lấy $u = 1 + t + t^2$. Ta có $u/(1 + t) = 1 + t^2/(1 + t) = 1 + t^2 + t^3 + \cdots$ Thừa số ứng với $m = 2 = 1 \cdot 2$ là $(1 + t)^2 = 1 + t^2$. Ở bước tiếp theo ta tìm được thừa số $1 + t^3$. Thực ra $u(1 + t) = 1 + t^3$, nên $u = (1 + t)^{-1}(1 + t^3)$, và $-1 = 1 + 2 + 4 + \cdots$ trong $\mathbb{Z}_2$.
:::

Hai định lý mô tả những nhóm khác nhau. Trong đặc số $0$, $\mathbb{Z}_p$-môđun $U_K^{(1)}$ hữu hạn sinh và có thể có phần tử xoắn. Trong đặc số $p$, nó cần vô hạn phần tử sinh và không có phần tử xoắn khác $1$. Lôgarit @eq:lcdv-log không tồn tại trong đặc số $p$, vì các số hạng với $p \mid n$ có mẫu số $0$.

::: check chk:lcdv-units
1. Với những $a \in \mathbb{Z}_2$ nào thì $5^a \equiv 1 \pmod{64}$?
2. $K^\times$ là nhóm nào khi $K = \mathbb{Q}_3(\sqrt{-3})$, sai khác một đẳng cấu? Hãy dùng @ex:lcdv-roots-of-order-p, và dùng việc trường này không có phần tử nào có cấp $9$.
3. Viết $1 + t^2 + t^3 \in \mathbb{F}_2((t))$ thành tích của các phần tử sinh, modulo $t^4$.
:::
