---
title: "Các thứ tự và chỉ số"
source: content/T2-algebraic-number-theory/02-norm-trace-discriminant/05-nrmd-index.md
source_hash: "2ea93ea7"
translator: agent
reviewed_by: ""
---

Một vành như $\mathbb{Z}[\sqrt[3]{10}]$ là một xấp xỉ tốt của $\mathcal{O}_K$: nó có một cơ sở hữu hạn và nó sinh ra trường. Mục này đặt tên cho các vành như vậy, và chứng minh hệ thức giữa biệt thức của chúng và $d_K$.

## Các thứ tự

::: definition def:nrmd-order (Thứ tự)
Cho $K$ là một trường số bậc $n$. Một **thứ tự trong trường số** $K$ là một vành con $R$ của $K$ hữu hạn sinh như một nhóm Abel và chứa một cơ sở của $K$ trên $\mathbb{Q}$.
:::

::: lean def:nrmd-order
:::

Mọi phần tử $b$ của một thứ tự $R$ là một số nguyên của $K$, vì $\mathbb{Z}[b] \subseteq R$ và $R$ là một nhóm hữu hạn sinh (A7, @thm:intx-integral-criteria). Vậy $R \subseteq \mathcal{O}_K$. Bản thân vành $\mathcal{O}_K$ là một thứ tự, và nó chứa mọi thứ tự khác. Vì lý do đó nó còn được gọi là **thứ tự tối đại** của $K$. Nếu $a$ là một số nguyên của $K$ với $K = \mathbb{Q}(a)$, thì $\mathbb{Z}[a]$ là một thứ tự, với cơ sở $1, a, \dots, a^{n-1}$.

Một thứ tự $R$ là một nhóm con của $\mathcal{O}_K \cong \mathbb{Z}^n$ chứa $n$ phần tử độc lập tuyến tính. Vậy nó tự do có hạng $n$, và chỉ số $[\mathcal{O}_K : R]$ của các nhóm là hữu hạn (A4, @cor:snf-quotient-of-stacked).

::: definition def:nrmd-index (Chỉ số của một số nguyên)
Cho $a$ là một số nguyên của $K$ với $K = \mathbb{Q}(a)$. *Chỉ số của $a$* là chỉ số $[\mathcal{O}_K : \mathbb{Z}[a]]$ của nhóm $\mathbb{Z}[a]$ trong $\mathcal{O}_K$. Nói bằng lời, số này là **chỉ số của một số nguyên của K**.
:::

::: lean def:nrmd-index
:::

Chỉ số bằng $1$ khi và chỉ khi $1, a, \dots, a^{n-1}$ là một cơ sở nguyên.

::: example ex:nrmd-quadratic-orders (Các thứ tự trong các trường bậc hai)
Cho $K$ là trường bậc hai với $\mathcal{O}_K = \mathbb{Z} + \mathbb{Z}\omega$. Với mọi $m \ge 1$, nhóm $R_m = \mathbb{Z} + \mathbb{Z}m\omega$ là một thứ tự có chỉ số $m$. Không có thứ tự nào khác. Cho $R$ là một thứ tự có chỉ số $m$. Nó chứa $1$, nên $R/\mathbb{Z}$ là một nhóm con có chỉ số $m$ trong $\mathcal{O}_K/\mathbb{Z}$. Nhóm cuối cùng này là nhóm cyclic vô hạn với phần tử sinh $\omega$, nên $R/\mathbb{Z}$ được sinh bởi $m\omega$.

Theo A7, @prop:intx-discriminant, biệt thức của $R_m$ là $m^2 d_K$. Trong $\mathbb{Q}(i)$ thứ tự có chỉ số 3 là $\mathbb{Z}[3i]$, với biệt thức $9 \cdot (-4) = -36$. Trong @fig:nrmd-index ba lớp kề của $\mathbb{Z}[3i]$ lấp đầy dàn $\mathbb{Z}[i]$.
:::

::: figure fig:nrmd-index {fig=t2-nrmd-index width=0.6}
Thứ tự $\mathbb{Z}[3i]$ có chỉ số 3 trong $\mathbb{Z}[i]$ (các điểm đặc) và hai lớp kề khác của nó, là lớp của $i$ (các điểm rỗng) và của $2i$ (các ô vuông). Hộp của $1, 3i$ có diện tích gấp ba lần diện tích hộp của $1, i$.
:::

## Định lý chỉ số

Với các trường bậc hai, thừa số là bình phương của chỉ số. Định lý tiếp theo nói điều này cho mọi trường và cho mọi dàn có hạng đầy đủ, dù là vành hay không.

::: theorem thm:nrmd-index (Biệt thức và chỉ số)
Cho $K$ là một trường số, và cho $w_1, \dots, w_n$ là một cơ sở của $K$ gồm các số nguyên của $K$. Cho $\Lambda$ là nhóm con $\mathbb{Z}w_1 + \dots + \mathbb{Z}w_n$ của $\mathcal{O}_K$. Khi đó chỉ số $[\mathcal{O}_K : \Lambda]$ là hữu hạn và
$$ \operatorname{disc}(w_1, \dots, w_n) = [\mathcal{O}_K : \Lambda]^2 \, d_K . $$ {#eq:nrmd-index}
Nói riêng, nếu $K = \mathbb{Q}(a)$ với $a \in \mathcal{O}_K$, thì $\operatorname{disc}\mathbb{Z}[a] = [\mathcal{O}_K : \mathbb{Z}[a]]^2\, d_K$.
:::

::: proof
Nhóm $\mathcal{O}_K$ tự do có hạng $n$ (@thm:nfld-integral-basis), và $\Lambda$ là một nhóm con. Theo sự tồn tại của các cơ sở xếp chồng (A4, @prop:snf-stacked), có một cơ sở $v_1, \dots, v_n$ của $\mathcal{O}_K$ và các số nguyên dương $e_1, \dots, e_r$ sao cho $e_1v_1, \dots, e_rv_r$ là một cơ sở của $\Lambda$. Các $w_i$ độc lập tuyến tính trên $\mathbb{Q}$, nên $\Lambda$ có hạng $n$ và $r = n$.

Thương $\mathcal{O}_K/\Lambda$ là tổng trực tiếp của các nhóm $\mathbb{Z}/e_i\mathbb{Z}$ (A4, @cor:snf-quotient-of-stacked). Vậy chỉ số là số hữu hạn $m = e_1 e_2 \cdots e_n$.

Bây giờ ta so sánh các biệt thức. Các cơ sở $w_1, \dots, w_n$ và $e_1v_1, \dots, e_nv_n$ sinh ra cùng một nhóm $\Lambda$, nên chúng có cùng biệt thức (@prop:nrmd-change). Phép đổi từ $v_i$ sang $e_iv_i$ là một ma trận đường chéo có định thức $m$. Do đó
$$ \operatorname{disc}(w_1, \dots, w_n) = \operatorname{disc}(e_1v_1, \dots, e_nv_n) = m^2 \operatorname{disc}(v_1, \dots, v_n) = m^2 d_K , $$
vì $v_1, \dots, v_n$ là một cơ sở nguyên. Với phát biểu cuối cùng, hãy lấy $w_i = a^{i-1}$.
:::

::: lean thm:nrmd-index
:::

::: corollary cor:nrmd-squarefree (Biệt thức không có ước chính phương)
Cho $w_1, \dots, w_n$ là một cơ sở của $K$ gồm các số nguyên của $K$. Nếu $\operatorname{disc}(w_1, \dots, w_n)$ không có ước chính phương, thì $w_1, \dots, w_n$ là một cơ sở nguyên. Tổng quát hơn, bình phương chỉ số của dàn của nó chia hết $\operatorname{disc}(w_1, \dots, w_n)$.
:::

::: proof
Phát biểu thứ hai là @eq:nrmd-index. Nếu biệt thức không có ước chính phương lớn hơn 1, thì ước chính phương duy nhất của nó là $1$, nên chỉ số bằng $1$.
:::

::: lean cor:nrmd-squarefree
:::

::: example ex:nrmd-squarefree (Hai vành đầy đủ)
Với một nghiệm $a$ của $x^3 - x - 1$, biệt thức $-23$ không có ước chính phương. Vậy $1, a, a^2$ là một cơ sở nguyên của $\mathbb{Q}(a)$, và $d_K = -23$. Với một nghiệm $a$ của $x^5 - x - 1$, biệt thức là $2869 = 19 \cdot 151$. Vậy $\mathcal{O}_K = \mathbb{Z}[a]$, và $d_K = 2869$. Không phải kiểm tra số nguyên nào.

Điều kiện này là đủ, nhưng không cần. Biệt thức $-4$ của $\mathbb{Z}[i]$ có ước chính phương lớn hơn 1, vậy mà $\mathbb{Z}[i]$ là vành các số nguyên của $\mathbb{Q}(i)$.
:::

Định lý giới hạn những gì có thể bị thiếu. Với $\mathbb{Z}[\sqrt[3]{10}]$ ta có $2700 = 2^2 \cdot 3^3 \cdot 5^2$, nên chỉ số chia hết $2 \cdot 3 \cdot 5 = 30$. Số nguyên $b$ cho thấy nó là một bội của $3$. Mục tiếp theo loại trừ các số nguyên tố $2$ và $5$.

::: pitfall pit:nrmd-index-field (Một ước chính phương không chứng minh gì)
Một số chính phương chia hết $\operatorname{disc}\mathbb{Z}[a]$ chỉ nói rằng một vành lớn hơn là có thể. Biệt thức của $\mathbb{Z}[\sqrt[3]{2}]$ là $-108 = -3 \cdot 6^2$, nhưng chỉ số bằng $1$. Nhân tử đó có thể thuộc về chính $d_K$.
:::

::: check chk:nrmd-index
1. Tìm chỉ số của $2\sqrt 2$ trong $\mathbb{Q}(\sqrt 2)$, và biệt thức của $\mathbb{Z}[2\sqrt 2]$.
2. Một trường $K$ có các số nguyên $w_1, \dots, w_4$ với $\operatorname{disc}(w_1, \dots, w_4) = 1125$, tạo thành một cơ sở của $K$. @cor:nrmd-squarefree để lại những giá trị nào cho $d_K$?
3. $\{a + bi : a, b \in \mathbb{Z},\ b \text{ chẵn}\}$ có phải là một thứ tự trong $\mathbb{Q}(i)$ không? Còn tập hợp với $a$ chẵn thì sao?
4. Cho $a$ là một số nguyên của một trường bậc ba $K$ với $K = \mathbb{Q}(a)$. Chỉ số của $2a$ phụ thuộc thế nào vào chỉ số của $a$?
:::
