---
title: "Mở rộng không phân nhánh"
source: content/T5-local-fields/06-unramified-ramified/02-lunr-unramified.md
source_hash: "178ce5ab"
translator: agent
reviewed_by: ""
---

::: definition def:lunr-unramified (Mở rộng không phân nhánh)
Một mở rộng hữu hạn $L/K$ là một **mở rộng không phân nhánh** nếu $e(L/K) = 1$ và mở rộng thặng dư $\ell/k$ tách được. Một mở rộng đại số của $K$ là không phân nhánh nếu mọi mở rộng hữu hạn của $K$ nằm trong nó đều không phân nhánh.
:::

::: lean def:lunr-unramified
:::

Nếu $k$ là trường hoàn chỉnh, chẳng hạn là trường hữu hạn, thì điều kiện thứ hai luôn đúng. Theo @thm:lext-ef, một mở rộng hữu hạn bậc $n$ có mở rộng thặng dư tách được là không phân nhánh khi và chỉ khi $f = n$.

Dễ dựng một mở rộng như vậy. Ta lấy một đa thức bất khả quy tách được trên $k$ rồi nâng các hệ số của nó lên $\mathcal{O}_K$ theo một cách bất kỳ. Điều bất ngờ là cách chọn đa thức nâng không ảnh hưởng đến trường thu được.

::: theorem thm:lunr-unramified (Mở rộng không phân nhánh và trường thặng dư) {lean="none: Mathlib có đại số không phân nhánh, nhưng không có phép nâng một mở rộng thặng dư thành một mở rộng không phân nhánh"}
Cho $K$ là một trường đầy đủ với một định giá rời rạc và trường thặng dư $k$.

1. Với mỗi mở rộng tách được hữu hạn $\ell/k$, có một mở rộng không phân nhánh $L/K$ có trường thặng dư đẳng cấu với $\ell$ trên $k$.
2. Cho $L/K$ là một mở rộng không phân nhánh hữu hạn với trường thặng dư $\ell = k(\alpha)$, và cho $a \in \mathcal{O}_L$ là một phần tử bất kỳ của lớp $\alpha$. Khi đó $L = K(a)$ và $\mathcal{O}_L = \mathcal{O}_K[a]$.
3. Cho $L/K$ là một mở rộng hữu hạn không phân nhánh, và cho $M \subseteq \bar K$ là một mở rộng đại số bất kỳ của $K$ với trường thặng dư $m$. Mỗi đồng cấu $L \to M$ trên $K$ cho một đồng cấu $\ell \to m$ trên $k$. Ánh xạ thu được
$$ \operatorname{Hom}_K(L, M) \to \operatorname{Hom}_k(\ell, m) $$ {#eq:lunr-reduction}
là một song ánh.
:::

::: proof
*Phần 1.* Theo định lý phần tử nguyên thủy (@thm:sepn-primitive-element), $\ell = k(\alpha)$. Gọi $h \in k[x]$ là đa thức tối tiểu của $\alpha$, có bậc $n$. Lấy $g \in \mathcal{O}_K[x]$ có hệ số cao nhất 1 và bậc $n$ sao cho $\bar g = h$. Lấy một nghiệm $a$ của $g(x)$ trong $\bar K$ và đặt $L = K(a)$. Khi đó $a$ nguyên trên $\mathcal{O}_K$, nên $a \in \mathcal{O}_L$, và lớp của $a$ là một nghiệm của $h(x)$. Do đó trường thặng dư của $L$ chứa một bản sao của $\ell$, và $f(L/K) \geq n$. Nhưng $f(L/K) \leq [L : K] \leq n$. Vậy $[L : K] = f(L/K) = n$, trường thặng dư chính là bản sao này, và $e(L/K) = 1$.

*Phần 2.* Đặt $n = [L : K] = [\ell : k]$. Các lớp của $1, a, \dots, a^{n - 1}$ là một cơ sở của $\ell$ trên $k$, và $\pi$ là một phần tử đơn trị hóa của $L$. Theo @thm:lext-ef, các phần tử này là một cơ sở của $\mathcal{O}_L$ trên $\mathcal{O}_K$, và của $L$ trên $K$.

*Phần 3.* Lấy $a$ như trong phần 2, và gọi $g(x)$ là đa thức tối tiểu của nó trên $K$. Đa thức này có bậc $n$ và có các hệ số trong $\mathcal{O}_K$. Vì $\bar g(\alpha) = 0$ và $\alpha$ có bậc $n$ trên $k$, rút gọn $\bar g(x)$ là đa thức tối tiểu của $\alpha$. Đa thức này tách được.

Một đồng cấu $\sigma \colon L \to M$ trên $K$ được cho bởi một nghiệm $b = \sigma(a)$ của $g(x)$ trong $M$. Đồng cấu này giữ nguyên giá trị tuyệt đối, nên nó ánh xạ $\mathcal{O}_L$ vào $\mathcal{O}_M$ và $\mathfrak{m}_L$ vào $\mathfrak{m}_M$. Đồng cấu $\bar\sigma$ giữa các trường thặng dư được cho bởi nghiệm $\bar\sigma(\alpha) = \bar b$ của $\bar g(x)$ trong $m$. Do đó ta phải chứng tỏ rằng mỗi nghiệm $\beta \in m$ của $\bar g(x)$ là lớp của đúng một nghiệm của $g(x)$ trong $M$. Lấy $b_0 \in \mathcal{O}_M$ thuộc lớp $\beta$. Trường $K(b_0)$ hữu hạn trên $K$, nên nó đầy đủ. Vì $\beta$ là một nghiệm đơn, ta có $\lvert g(b_0) \rvert < 1 = \lvert g'(b_0) \rvert$. Theo @prop:lhen-newton, trong $K(b_0)$ có một nghiệm của $g(x)$ thuộc lớp $\beta$. Hai nghiệm khác nhau trong cùng một lớp sẽ cho một nghiệm kép của $\bar g(x)$, vì $\bar g(x)$ là tích của các $x - \bar b$ lấy theo mọi nghiệm $b \in \bar K$. Điều này không thể xảy ra.
:::

Định lý nói rằng các mở rộng không phân nhánh của $K$ và các mở rộng tách được của $k$ là như nhau, cùng với mọi đồng cấu giữa chúng. Sau đây là những hệ quả mà ta dùng nhiều nhất.

::: corollary cor:lunr-galois (Tính duy nhất và các tự đẳng cấu) {lean="none: chứng minh cần tương ứng giữa các mở rộng không phân nhánh và các mở rộng thặng dư, mà Mathlib không có"}
Cho $L$ và $L'$ là các mở rộng không phân nhánh hữu hạn của $K$ với các trường thặng dư $\ell$ và $\ell'$.

1. Các trường $L$ và $L'$ đẳng cấu trên $K$ khi và chỉ khi $\ell$ và $\ell'$ đẳng cấu trên $k$.
2. Mở rộng $L/K$ tách được.
3. Mở rộng $L/K$ là mở rộng Galois khi và chỉ khi $\ell/k$ là mở rộng Galois. Trong trường hợp này, phép rút gọn là một đẳng cấu $\operatorname{Gal}(L/K) \to \operatorname{Gal}(\ell/k)$.
:::

::: proof
1. Các song ánh @eq:lunr-reduction tương thích với phép hợp thành, và chúng biến ánh xạ đồng nhất thành ánh xạ đồng nhất. Do đó chúng biến các đẳng cấu ngược nhau thành các đẳng cấu ngược nhau, theo cả hai chiều.
2. Trong phần 3 của định lý, $\bar g(x)$ tách được. Do đó $g(x)$ tách được, và $L = K(a)$.
3. Theo phần 3 của định lý với $M = L$, số tự đẳng cấu của $L$ trên $K$ bằng số tự đẳng cấu của $\ell$ trên $k$. Cả hai mở rộng có cùng bậc $n$ và đều tách được, và mỗi mở rộng là mở rộng Galois khi và chỉ khi số này bằng $n$. Phép rút gọn tương thích với phép hợp thành, nên nó là một đẳng cấu nhóm.
:::

::: example ex:lunr-two-roots (Hai tên của một trường)
Các số $3$ và $5$ không phải là bình phương modulo $7$. Do đó $\mathbb{Q}_7(\sqrt3)$ và $\mathbb{Q}_7(\sqrt5)$ không phân nhánh bậc $2$, và cả hai có trường thặng dư $\mathbb{F}_{49}$. Theo hệ quả, chúng đẳng cấu với nhau. Là các trường con của $\bar{\mathbb{Q}}_7$, chúng bằng nhau, vì chúng là mở rộng Galois. Ta có thể thấy trực tiếp điều này. Thương $\frac53 \equiv 4 \pmod 7$ là một bình phương modulo $7$, nên $\frac53 = c^2$ với $c \in \mathbb{Z}_7$, và $\sqrt5 = \pm c\sqrt3$.
:::

::: example ex:lunr-laurent (Chuỗi lũy thừa)
Đặt $K = k((t))$ với $k$ là một trường bất kỳ, và cho $\ell/k$ là một mở rộng tách được hữu hạn. Trường $\ell((t))$ có trường thặng dư $\ell$ và phần tử đơn trị hóa $t$. Bậc của nó trên $K$ là $[\ell : k]$: mỗi cơ sở của $\ell$ trên $k$ cũng là một cơ sở của $\ell((t))$ trên $k((t))$. Do đó đây là mở rộng không phân nhánh với trường thặng dư $\ell$. Khi $k = \mathbb{Q}$, mỗi trường số $\ell$ cho một mở rộng như vậy. Khi $k = \mathbb{C}$, không có mở rộng không phân nhánh nào ngoài $K$.
:::

::: pitfall pit:lunr-inseparable (Chỉ số $e = 1$ là chưa đủ)
Đặt $k = \mathbb{F}_2(s)$ và $K = k((t))$. Các trường $K(\sqrt s)$ và $K(\sqrt{s + t})$ có bậc $2$ trên $K$, có $e = 1$ và có cùng trường thặng dư $\ell = k(\sqrt s)$. Chúng không đẳng cấu với nhau: $K(\sqrt s) = \ell((t))$, và mọi số mũ của $t$ trong một bình phương của $\ell((t))$ đều chẵn, nên $s + t$ không phải là một bình phương trong trường này. Mở rộng thặng dư không tách được, và khi đó cách chọn phần tử nâng có ảnh hưởng. Vì thế định nghĩa đòi hỏi mở rộng $\ell/k$ tách được.
:::

::: check chk:lunr-unramified
1. Đặt $g(x) = x^3 + x + 1 + 2h(x)$ với $h \in \mathbb{Z}_2[x]$ có bậc không vượt quá $2$. Hãy chứng tỏ rằng mọi đa thức có dạng này cho cùng một mở rộng của $\mathbb{Q}_2$. Bậc và vành các số nguyên của mở rộng này là gì?
2. Bước nào trong chứng minh của phần 3 dùng giả thiết $\ell/k$ tách được?
3. Mở rộng $\mathbb{Q}_7(\sqrt[3]2)/\mathbb{Q}_7$ có phải là không phân nhánh không? Nó có phải là mở rộng Galois không?
:::
