---
title: Các trường con
source: content/A5-galois-theory/05-finite-fields/04-ffld-subfields.md
source_hash: "a891c372"
translator: agent
reviewed_by: ""
---

Các trường $\mathbb{F}_4$ và $\mathbb{F}_8$ đều chứa $\mathbb{F}_2$. $\mathbb{F}_{16}$ có chứa $\mathbb{F}_4$ không? Nó có chứa $\mathbb{F}_8$ không? Các bậc quyết định, và câu trả lời đơn giản hết mức có thể.

## Các trường con của một trường hữu hạn

::: theorem thm:ffld-subfields (Các trường con của một trường hữu hạn)
Cho $p$ là một số nguyên tố và $n \geq 1$.

1. Nếu $E$ là một trường con của $\mathbb{F}_{p^n}$ thì $E$ có $p^m$ phần tử với một $m$ nào đó chia hết $n$.
2. Với mỗi $m$ chia hết $n$, trường $\mathbb{F}_{p^n}$ có đúng một trường con có $p^m$ phần tử, cụ thể là
$$ \{a \in \mathbb{F}_{p^n} : a^{p^m} = a\} . $$
:::

::: proof
1. $E$ chứa trường nguyên tố $\mathbb{F}_p$, và $E$ hữu hạn, nên $E$ có $p^m$ phần tử với $m = [E : \mathbb{F}_p]$. Theo công thức tháp, $n = [\mathbb{F}_{p^n} : E] \cdot m$, nên $m$ chia hết $n$ (@cor:fext-degree-divides).
2. Cho $m$ chia hết $n$, chẳng hạn $n = mk$. Khi đó $p^m - 1$ chia hết $p^n - 1 = (p^m)^k - 1$, với thương $s = 1 + p^m + \dots + p^{m(k-1)}$. Theo đẳng thức $y^s - 1 = (y - 1)(1 + y + \dots + y^{s-1})$ với $y = x^{p^m - 1}$, đa thức $x^{p^m - 1} - 1$ chia hết $x^{(p^m - 1)s} - 1 = x^{p^n - 1} - 1$. Vậy $x^{p^m} - x$ chia hết $x^{p^n} - x$.

Theo @prop:ffld-roots-xq, $x^{p^n} - x$ phân rã trên $\mathbb{F}_{p^n}$ với các nghiệm phân biệt. Vậy nhân tử $x^{p^m} - x$ của nó có $p^m$ nghiệm phân biệt trong $\mathbb{F}_{p^n}$. Như trong chứng minh của @thm:ffld-existence, các nghiệm này tạo thành một trường con $E$ có $p^m$ phần tử.

Về tính duy nhất, cho $E'$ là một trường con bất kỳ có $p^m$ phần tử. Theo @prop:ffld-roots-xq áp dụng cho $E'$, mọi phần tử của $E'$ là một nghiệm của $x^{p^m} - x$, nên $E' \subseteq E$. Cả hai đều có $p^m$ phần tử, nên $E' = E$.
:::

::: lean thm:ffld-subfields
:::

Vậy $\mathbb{F}_{16}$ chứa $\mathbb{F}_2$ và $\mathbb{F}_4$, và không chứa $\mathbb{F}_8$, vì 3 không chia hết 4. Trong @ex:ffld-f16, trường con $\mathbb{F}_4$ là tập các nghiệm của $a^4 = a$: đó là $0$ và các phần tử có cấp chia hết 3, cụ thể là $1$, $\alpha^5 = \alpha^2 + \alpha$ và $\alpha^{10} = \alpha^2 + \alpha + 1$. Bạn có thể kiểm tra rằng $\alpha^5$ là một nghiệm của $x^2 + x + 1$, như mọi phần tử của $\mathbb{F}_4 \setminus \mathbb{F}_2$ phải là.

Trong nhóm cyclic $\mathbb{F}_{p^n}^\times$ cấp $p^n - 1$, trường con $\mathbb{F}_{p^m}$ cho nhóm con duy nhất cấp $p^m - 1$. Nếu $\alpha$ sinh ra $\mathbb{F}_{p^n}^\times$ thì $\alpha^{(p^n - 1)/(p^m - 1)}$ sinh ra $\mathbb{F}_{p^m}^\times$. Với $\mathbb{F}_4 \subset \mathbb{F}_{16}$, số mũ là $15/3 = 5$.

## Hai dàn có cùng hình dạng

Định lý ghép các trường con của $\mathbb{F}_{p^n}$ với các ước của $n$. Phép ghép này tôn trọng quan hệ bao hàm: $\mathbb{F}_{p^m} \subseteq \mathbb{F}_{p^{m'}}$ bên trong $\mathbb{F}_{p^n}$ đúng khi $m$ chia hết $m'$. Vậy dàn các trường con có hình dạng của dàn các ước của $n$ (@fig:ffld-lattices).

::: figure fig:ffld-lattices {fig=a5-ffld-lattices width=0.95}
Trái: sáu trường con của $\mathbb{F}_{2^{12}}$, từ $\mathbb{F}_2$ ở dưới cùng đến $\mathbb{F}_{4096}$ ở trên cùng, với một đường nối khi một trường chứa trường kia mà không có trường nào ở giữa. Phải: các ước 1, 2, 3, 4, 6, 12 của 12, với một đường nối cho mỗi quan hệ chia hết mà không có ước nào ở giữa. Hai sơ đồ có cùng hình dạng.
:::

Trong dàn, giao của $\mathbb{F}_{p^a}$ và $\mathbb{F}_{p^b}$ bên trong $\mathbb{F}_{p^n}$ là $\mathbb{F}_{p^{\gcd(a, b)}}$, và trường con nhỏ nhất chứa cả hai là $\mathbb{F}_{p^{\operatorname{lcm}(a, b)}}$. Như vậy $\mathbb{F}_{16} \cap \mathbb{F}_{64} = \mathbb{F}_4$ bên trong $\mathbb{F}_{2^{12}}$, và trường hợp thành của $\mathbb{F}_8$ và $\mathbb{F}_{16}$ là toàn bộ $\mathbb{F}_{2^{12}}$.

Chương 6 sẽ vẽ một hình thứ hai bên cạnh các trường con: các nhóm con của nhóm tự đẳng cấu. Với $\mathbb{F}_{p^n}$, nhóm đó là nhóm cyclic cấp $n$ (@sec:ffld-frobenius), và các nhóm con của một nhóm cyclic cấp $n$ cũng ứng với các ước của $n$, nhưng lộn ngược.

## Điểm bất động của một lũy thừa của một ánh xạ

Trường con $\mathbb{F}_{p^m}$ là tập các điểm bất động của ánh xạ $a \mapsto a^{p^m}$. Tập các điểm bất động có nghĩa với mọi $m$, không chỉ với các ước của $n$.

::: example ex:ffld-fixed-points (Các điểm bất động của a ↦ a^(2^m) trong trường có 4096 phần tử)
Trong $\mathbb{F}_{2^{12}}$, các nghiệm của $a^{2^5} = a$ là các nghiệm của $x^{32} - x$ nằm trong trường. Chúng là các điểm bất động của đồng cấu $\operatorname{Fr}^5$, nên chúng tạo thành một trường con $E$. Cả $\operatorname{Fr}^5$ và $\operatorname{Fr}^{12}$ đều là ánh xạ đồng nhất trên $E$, và $1 = 5 \cdot 5 - 2 \cdot 12$. Vậy $\operatorname{Fr} = (\operatorname{Fr}^5)^5 \circ (\operatorname{Fr}^{12})^{-2}$ cũng là ánh xạ đồng nhất trên $E$. Do đó $E = \mathbb{F}_2$, và chỉ có $0$ và $1$ thỏa $a^{32} = a$. Tổng quát, các nghiệm của $a^{2^m} = a$ trong $\mathbb{F}_{2^{12}}$ tạo thành $\mathbb{F}_{2^{\gcd(m, 12)}}$. Gói `gf` đếm chúng với $m = 1, 2, 3, 4, 5, 6, 8$ và $12$.
:::

::: check chk:ffld-subfields
1. Liệt kê các trường con của $\mathbb{F}_{3^{6}}$ và vẽ dàn của chúng.
2. Bên trong $\mathbb{F}_{2^{12}}$, $\mathbb{F}_8 \cap \mathbb{F}_{64}$ và trường hợp thành của $\mathbb{F}_4$ và $\mathbb{F}_8$ là gì?
3. Trong $\mathbb{F}_{16}$ của @ex:ffld-f16, chứng tỏ rằng $\alpha^{10}$ là nghiệm còn lại của $x^2 + x + 1$.
:::
