---
title: "Một phần tử sinh cho vành các số nguyên"
source: content/T5-local-fields/07-ramification-groups/02-lrmg-monogenic.md
source_hash: "d0f331b5"
translator: agent
reviewed_by: ""
---

Trong phần mở đầu, ta chỉ cần xét một phần tử, vì $\mathcal{O}_L = \mathbb{Z}_2[\Pi]$. Bây giờ ta chứng tỏ rằng trong trường hợp tổng quát, một phần tử cũng là đủ.

::: theorem thm:lrmg-monogenic (Một phần tử sinh) {lean="none: chứng minh cần trường con không phân nhánh lớn nhất và các phần tử sinh Eisenstein, mà Mathlib không có"}
Cho $K$ là một trường đầy đủ với một định giá rời rạc, và $L/K$ là một mở rộng hữu hạn có mở rộng thặng dư $\ell/k$ tách được. Khi đó có một phần tử $x \in \mathcal{O}_L$ với $\mathcal{O}_L = \mathcal{O}_K[x]$.
:::

::: proof
Đặt $e = e(L/K)$ và $f = f(L/K)$. Mở rộng $\ell/k$ là hữu hạn và tách được, nên $\ell = k(\alpha)$ với một $\alpha$ nào đó. Lấy $h \in \mathcal{O}_K[X]$ là một đa thức bậc $f$ có hệ số cao nhất 1 mà rút gọn $\bar h(X)$ của nó là đa thức tối tiểu của $\alpha$. Chọn $a \in \mathcal{O}_L$ trong lớp $\alpha$. Khi đó $\overline{h(a)} = \bar h(\alpha) = 0$, nên $v_L(h(a)) \geq 1$.

*Có một $x$ trong lớp $\alpha$ với $v_L(h(x)) = 1$.* Nếu $v_L(h(a)) = 1$, ta lấy $x = a$. Nếu không, lấy $\Pi$ là một phần tử đơn trị hóa của $L$ và $x = a + \Pi$. Theo công thức Taylor,
$$ h(a + \Pi) \equiv h(a) + h'(a)\Pi \equiv h'(a)\Pi \pmod{\Pi^2} . $$
Lớp của $h'(a)$ là $\bar h'(\alpha)$, và lớp này khác $0$ vì $\alpha$ tách được trên $k$. Do đó $h'(a)$ là phần tử khả nghịch, và $v_L(h(x)) = 1$.

*Phần tử $x$ này là một phần tử sinh.* Phần tử $h(x)$ là một phần tử đơn trị hóa của $L$, và các lớp $1, \alpha, \dots, \alpha^{f - 1}$ của các lũy thừa của $x$ là một cơ sở của $\ell$ trên $k$. Theo phần 2 của @thm:lext-ef, các phần tử
$$ x^ih(x)^j , \qquad 0 \leq i < f , \quad 0 \leq j < e , $$ {#eq:lrmg-basis}
là một cơ sở của $\mathcal{O}_L$ trên $\mathcal{O}_K$. Tất cả chúng đều thuộc $\mathcal{O}_K[x]$.
:::

Chứng minh này không cần $L/K$ tách được hay Galois. Trong hai trường hợp thuần túy, ta đã biết phần tử sinh: đó là một phần tử khả nghịch có lớp sinh ra $\ell$ trong trường hợp không phân nhánh (@thm:lunr-unramified), và là một phần tử đơn trị hóa tùy ý trong trường hợp phân nhánh hoàn toàn (@thm:lunr-eisenstein). Định lý kết hợp hai trường hợp này trong một phần tử.

::: example ex:lrmg-monogenic (Một phần tử sinh cho một mở rộng hỗn hợp)
Lấy $K = \mathbb{Q}_3$ và $L = \mathbb{Q}_3(i, \sqrt3)$ với $i^2 = -1$. Ở đây $e = 2$, $f = 2$, và $\ell = \mathbb{F}_9 = \mathbb{F}_3(\alpha)$ với $\alpha$ là lớp của $i$. Ta lấy $h(X) = X^2 + 1$. Với $a = i$, ta có $h(a) = 0$, nên $a$ không phải là một phần tử sinh: $\mathbb{Z}_3[i]$ chỉ là vành các số nguyên của phần không phân nhánh. Ta lấy $x = i + \sqrt3$. Khi đó
$$ h(x) = (i + \sqrt3)^2 + 1 = 3 + 2i\sqrt3 , \qquad v_L(h(x)) = 1 . $$
Vậy $\mathcal{O}_L = \mathbb{Z}_3[i + \sqrt3]$. Ta suy ra đa thức tối tiểu của $x$ từ $x^2 - 2 = 2i\sqrt3$. Đa thức đó là
$$ (x^2 - 2)^2 + 12 = x^4 - 4x^2 + 16 . $$
Modulo $3$, đa thức này là $(x^2 + 1)^2$, tức là $\bar h(x)^e$. Điều này luôn đúng, vì mọi phần tử liên hợp của $x$ đều có lớp là một phần tử liên hợp của $\alpha$.
:::

::: pitfall pit:lrmg-monogenic (Khi một phần tử không đủ)
Hai giả thiết là cần thiết.

*Trường phải đầy đủ.* Vành các số nguyên của một trường số có thể không có cơ sở gồm các lũy thừa của một phần tử. Trong trường bậc ba của Dedekind, mọi chỉ số đều chẵn, vì $2$ phân rã hoàn toàn (@prop:ramk-no-power-basis). Trong các bổ sung đầy đủ tại ba chỗ nằm trên $2$ thì không có vấn đề gì: mỗi bổ sung đầy đủ đó là $\mathbb{Q}_2$.

*Mở rộng thặng dư phải tách được.* Lấy $k = \mathbb{F}_p(s, t)$ với hai biến $s, t$, $\ell = k(\sqrt[p]s, \sqrt[p]t)$, $K = k((u))$ và $L = \ell((u))$. Khi đó $f(L/K) = p^2$. Lũy thừa bậc $p$ của mỗi phần tử của $\ell$ thuộc $k$, nên không phần tử nào của $\ell$ có bậc lớn hơn $p$ trên $k$. Nếu $\mathcal{O}_L = \mathcal{O}_K[x]$ thì lớp của $x$ sinh ra $\ell$ trên $k$. Vậy không có $x$ như thế.
:::

Với một trường địa phương, trường thặng dư là hữu hạn, và mọi mở rộng hữu hạn của nó đều tách được. Vậy @thm:lrmg-monogenic đúng với mọi mở rộng hữu hạn của một trường địa phương, kể cả khi đặc số là $p$.

Từ đây trở đi, ta dùng một phần tử sinh để đo các tự đẳng cấu.

::: lemma lem:lrmg-one-element (Chỉ cần đo trên một phần tử) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $L/K$ là một mở rộng Galois hữu hạn với nhóm $G$, và giả sử $\mathcal{O}_L = \mathcal{O}_K[x]$. Khi đó với $\sigma \in G$ và $y \in \mathcal{O}_L$, ta có
$$ v_L(\sigma(y) - y) \geq v_L(\sigma(x) - x) . $$ {#eq:lrmg-one-element}
:::

::: proof
Ta viết $y = r(x)$ với $r \in \mathcal{O}_K[X]$. Khi đó $\sigma(y) - y = r(\sigma(x)) - r(x)$. Với mỗi lũy thừa, $\sigma(x) - x$ chia hết $\sigma(x)^j - x^j$ trong $\mathcal{O}_L$. Do đó $\sigma(x) - x$ chia hết $\sigma(y) - y$.
:::

::: check chk:lrmg-monogenic
1. Với trường $L$ của @ex:lrmg-monogenic, có đúng là $\mathcal{O}_L = \mathbb{Z}_3[i\sqrt3]$ không? Có đúng là $\mathcal{O}_L = \mathbb{Z}_3[i + 3]$ không?
2. Tìm một phần tử sinh của vành các số nguyên của $\mathbb{Q}_2(\zeta_3, \sqrt2)$ trên $\mathbb{Z}_2$.
3. Giả sử $\ell/k$ tách được và $e(L/K) = 1$. Bước nào trong chứng minh của @thm:lrmg-monogenic là không cần thiết?
:::
