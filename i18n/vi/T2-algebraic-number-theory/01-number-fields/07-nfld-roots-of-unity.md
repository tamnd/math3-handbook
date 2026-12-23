---
title: "Các căn của đơn vị trong một trường"
source: content/T2-algebraic-number-theory/01-number-fields/07-nfld-roots-of-unity.md
source_hash: "69cca6b1"
translator: agent
reviewed_by: ""
---

Các số hữu tỉ chứa hai căn của đơn vị, $1$ và $-1$. Trường $\mathbb{Q}(i)$ chứa bốn. Định lý Kronecker mô tả các căn của đơn vị trong một trường số $K$ là các số nguyên có nhà bằng $1$. Khi đó định lý về tính hữu hạn nói rằng không có nhiều căn như vậy.

::: proposition prop:nfld-roots-of-unity (Các căn của đơn vị trong một trường số)
Cho $K$ là một trường số bậc $n$, và cho $\mu_K$ là tập mọi căn của đơn vị trong $K$.

1. $\mu_K$ là một nhóm cyclic hữu hạn đối với phép nhân. Cấp $w_K$ của nó là số chẵn.
2. Nếu $K$ chứa một căn nguyên thủy bậc $m$ của đơn vị, thì $m$ chia hết $w_K$ và $\varphi(m)$ chia hết $n$. Nói riêng, $\varphi(w_K)$ chia hết $n$.
3. Nếu $K$ có một phép nhúng thực, thì $\mu_K = \{1, -1\}$ và $w_K = 2$.
:::

::: proof
1. Tích và nghịch đảo của các căn của đơn vị là các căn của đơn vị, nên $\mu_K$ là một nhóm. Một căn của đơn vị là một số nguyên đại số, và các liên hợp của nó có giá trị tuyệt đối $1$. Theo @thm:nfld-bounded với $B = 1$, tập $\mu_K$ hữu hạn. Một nhóm con hữu hạn của nhóm nhân của một trường là cyclic (A3, @prop:fab-field-cyclic). Nó chứa $-1$, có cấp $2$, nên $w_K$ chẵn.
2. Một căn nguyên thủy bậc $m$ của đơn vị là một phần tử cấp $m$ của $\mu_K$, nên $m \mid w_K$. Nó sinh ra một trường con của $K$ có bậc $\varphi(m)$ trên $\mathbb{Q}$ (A5, @thm:cycl-irreducible). Bậc của một trường con chia hết $n$ theo công thức tháp. Một phần tử sinh của $\mu_K$ là một căn nguyên thủy bậc $w_K$ của đơn vị, và điều này cho khẳng định cuối.
3. Một phép nhúng thực là đơn ánh, và nó đưa $\mu_K$ đến các căn thực của đơn vị. Đó là $1$ và $-1$.
:::

::: lean prop:nfld-roots-of-unity
:::

Theo phần 3, một trường có bậc lẻ chỉ chứa $\pm 1$, và mọi trường hoàn toàn thực cũng vậy. Phần 2 chặn $w_K$, vì $\varphi(m)$ tiến đến vô cùng cùng với $m$ (@exr:nfld-roots-of-unity). Điều ngược lại của nó sai: $\varphi(4) = 2$ chia hết bậc của $\mathbb{Q}(\sqrt 2)$, nhưng trường này không có căn của đơn vị nào có cấp $4$. @exr:nfld-roots-of-unity chứng minh tính hữu hạn theo một cách khác, với cận $w_K \leq 2n^2$.

::: example ex:nfld-quadratic-units (Các trường bậc hai)
Cho $K$ là một trường bậc hai, và cho $m = w_K$. Khi đó $\varphi(m)$ chia hết $2$ và $m$ chẵn. Các số chẵn $m$ với $\varphi(m) \leq 2$ là $2$, $4$ và $6$. Nếu $m = 4$, thì $i \in K$ và $K = \mathbb{Q}(i)$. Nếu $m = 6$, thì $\zeta_6 = (1 + \sqrt{-3})/2$ thuộc $K$ và $K = \mathbb{Q}(\sqrt{-3})$. Vậy
$$ w_K = \begin{cases} 4 & \text{với } K = \mathbb{Q}(i), \\ 6 & \text{với } K = \mathbb{Q}(\sqrt{-3}), \\ 2 & \text{với mọi trường bậc hai khác.} \end{cases} $$ {#eq:nfld-w-quadratic}
:::

@fig:nfld-roots-of-unity cho thấy ba trường hợp.

::: figure fig:nfld-roots-of-unity {fig=t2-nfld-roots-of-unity width=0.95}
Các số nguyên của $\mathbb{Q}(i)$, $\mathbb{Q}(\sqrt{-3})$ và $\mathbb{Q}(\sqrt{-2})$ gần $0$, với đường tròn đơn vị. Bốn, sáu và hai số nguyên trên đường tròn là các căn của đơn vị của những trường này.
:::

Trong một trường bậc hai ảo, hai liên hợp của $\alpha$ có cùng giá trị tuyệt đối. Vậy các căn của đơn vị là các số nguyên trên đường tròn đơn vị, và nhìn vào dàn là tìm thấy chúng.

::: example ex:nfld-cyclotomic-w (Các trường chia đường tròn)
Cho $m \geq 1$ và $K = \mathbb{Q}(\zeta_m)$. Khi đó $w_K = m$ nếu $m$ chẵn, và $w_K = 2m$ nếu $m$ lẻ. Để thấy điều đó, gọi $M$ là số này. Nó chẵn, và $K$ chứa một căn nguyên thủy bậc $M$ của đơn vị: $\zeta_m$ với $m$ chẵn, và $-\zeta_m$ với $m$ lẻ. Vậy $M \mid w_K$. Viết $w_K = Mt$. Theo phần 2 của mệnh đề, $\varphi(Mt)$ chia hết $[K : \mathbb{Q}] = \varphi(m) = \varphi(M)$. Với $t \geq 2$ và $M$ chẵn ta có $\varphi(Mt) > \varphi(M)$: một số nguyên tố $p \mid t$ với $p \mid M$ cho một nhân tử $p$, và một số nguyên tố lẻ $p \nmid M$ cho một nhân tử $p - 1 \geq 2$. Vậy $t = 1$.
:::

Vậy $\mathbb{Q}(\zeta_5)$ chứa mười căn của đơn vị, là các lũy thừa của $-\zeta_5$. Điều này cũng cho thấy rằng $\mathbb{Q}(\zeta_m)$ và $\mathbb{Q}(\zeta_{m'})$ là các trường khác nhau với các số chẵn $m$ và $m'$ khác nhau.

Các căn của đơn vị là những phần tử khả nghịch đầu tiên của $\mathcal{O}_K$ mà ta có thể mô tả đầy đủ. Trong $\mathbb{Z}[\sqrt 2]$ còn có thêm: $1 + \sqrt 2$ có nghịch đảo $\sqrt 2 - 1$, và các lũy thừa của nó đều khác nhau. Chương 7 mô tả mọi phần tử khả nghịch, và ở đó $\mu_K$ là phần hữu hạn của câu trả lời.

Ta cũng có điều mà phần mở đầu đòi hỏi. Các số nguyên của $\mathbb{Q}(\sqrt{-26})$ là các số $a + b\sqrt{-26}$, và vành của chúng là một dàn với các phần tử khả nghịch $\pm 1$. Điều sai với $y^2 + 26 = x^3$ không phải là cách chọn các số nguyên mà là phân tích duy nhất. Việc sửa chữa cần các iđêan, và trước chúng là một cách tính $\mathcal{O}_K$. Đây là chủ đề của Chương 2.

::: check chk:nfld-roots-of-unity
1. Một căn của đơn vị trong một trường bậc $4$ có thể có những cấp nào?
2. Có bao nhiêu căn của đơn vị trong $\mathbb{Q}(\sqrt[4]{-2})$, một trường bậc $4$ chứa $\sqrt{-2}$? Hãy dùng việc nó không chứa $i$, không chứa $\sqrt{-3}$ và không chứa $\zeta_5$.
3. Tìm $w_K$ với $K = \mathbb{Q}(\zeta_9)$.
:::
