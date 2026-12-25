---
title: Bài tập
source: content/A5-galois-theory/11-algebraic-closure/exercises.md
source_hash: "17d38c81"
translator: agent
reviewed_by: ""
---

::: exercise exr:aclo-real-algebraic {level=1}
Cho $A = \overline{\mathbb{Q}} \cap \mathbb{R}$ là trường các số đại số thực. Chỉ ra rằng $A$ không đóng đại số, và $A(i) = \overline{\mathbb{Q}}$. (Với $\alpha \in \overline{\mathbb{Q}}$, hãy xét phần thực và phần ảo $(\alpha + \bar\alpha)/2$ và $(\alpha - \bar\alpha)/2i$.)
:::

::: exercise exr:aclo-qpi {level=1}
$\mathbb{Q}(\pi)/\mathbb{Q}$ có đại số không? Tìm $\operatorname{trdeg}_{\mathbb{Q}} \mathbb{Q}(\pi)$ và bậc $[\mathbb{Q}(\pi) : \mathbb{Q}(\pi^2)]$. $\mathbb{Q}(\pi)$ có đẳng cấu với $\mathbb{Q}(\pi^2)$ không?
:::

::: exercise exr:aclo-basis-examples {level=1}
Tìm một cơ sở siêu việt và bậc siêu việt trên $\mathbb{Q}$ của mỗi trường sau, trong đó $x$, $y$, $z$ là các biến độc lập:

1. $\mathbb{Q}(x, y, z, \sqrt{xy}, (x + y)/z)$;
2. $\mathbb{Q}(x, \sqrt x, \sqrt[3]{x})$;
3. $\mathbb{Q}(x + y, x - y, xy)$.
:::

::: exercise exr:aclo-sin-one {level=1}
Dùng @prop:aclo-hermite-lindemann để chỉ ra rằng $\sin 1$, $\cos 1$ và $\ln 3$ siêu việt. (Nếu $\sin 1$ là số đại số thì $e^i$ sẽ là gì?)
:::

::: exercise exr:aclo-fp-count {level=1}
Dùng @prop:aclo-fpbar để đếm các phần tử của $\overline{\mathbb{F}}_2$ có bậc đúng bằng 4 trên $\mathbb{F}_2$, và các phần tử có bậc đúng bằng 12. Có bao nhiêu đa thức monic bất khả quy bậc 12 trên $\mathbb{F}_2$?
:::

::: exercise exr:aclo-two-factorial {level=2}
Chỉ ra rằng $\sum_{k=1}^{\infty} 2^{-k!}$ là một số Liouville. Tổng quát hơn, chỉ ra rằng $\sum_{k=1}^\infty b^{-k!}$ là một số Liouville với mọi số nguyên $b \geq 2$.
:::

::: exercise exr:aclo-symmetric-independent {level=2}
Chỉ ra rằng $x + y$ và $xy$ độc lập đại số trên $\mathbb{Q}$ trong $\mathbb{Q}(x, y)$. (Trường $\mathbb{Q}(x, y)$ đại số trên $\mathbb{Q}(x + y, xy)$, vì $x$ và $y$ là các nghiệm của $T^2 - (x + y)T + xy$. Hãy so sánh các bậc siêu việt.) Làm tương tự với $e_1, e_2, e_3$ theo ba biến.
:::

::: exercise exr:aclo-cone {level=2}
Đa thức $x^2 + y^2 - z^2$ bất khả quy trong $\mathbb{Q}[x, y, z]$. Cho $F$ là trường các thương của $\mathbb{Q}[x, y, z]/(x^2 + y^2 - z^2)$. Chỉ ra rằng $\operatorname{trdeg}_{\mathbb{Q}} F = 2$. Sau đó chỉ ra rằng $F = \mathbb{Q}(z, t)$ với $t = y/(z + x)$, nên $F$ siêu việt thuần túy. (Áp dụng @prop:aclo-circle cho $x/z$ và $y/z$.)
:::

::: exercise exr:aclo-t-squared {level=2}
Chỉ ra rằng $[\mathbb{Q}(t) : \mathbb{Q}(t^2)] = 2$ và $[\mathbb{Q}(t) : \mathbb{Q}(t^3/(t + 1))] = 3$, và đưa ra đa thức tối tiểu của $t$ trong mỗi trường hợp. Với những $u$ nào có dạng $(at + b)/(ct + d)$ thì $\mathbb{Q}(u) = \mathbb{Q}(t)$?
:::

::: exercise exr:aclo-countable-closure {level=2}
Chỉ ra rằng một mở rộng đại số của một trường đếm được thì đếm được. Suy ra $\overline{\mathbb{F}}_p$, $\overline{\mathbb{Q}}$ và một bao đóng đại số của $\mathbb{Q}(t)$ đều đếm được, và không trường nào trong số đó đẳng cấu với $\mathbb{C}$.
:::

::: exercise exr:aclo-compute {level=2 compute=true}
Dùng gói `examples/A5/transcend`.

1. In ra `Digits(30)`, và `LiouvillePartial(n)` với $n = 1, \dots, 4$.
2. Lập một bảng `LogScaledError(n, d)` với $n = 1, \dots, 4$ và $d = 2, 3, 4$. Với những cặp nào thì $q_n^d\,|L - p_n/q_n|$ nhỏ hơn $10^{-20}$?
3. So sánh `SqrtTwoMin(1000)` với cận $1/(2\sqrt 2 + 1)$ của @ex:aclo-sqrt2.
4. Dùng `TrDeg` để tìm bậc siêu việt của $\mathbb{Q}(x + y + z, xy + yz + zx, xyz, x^2 + y^2 + z^2)$, và của trường sinh bởi một phần tử duy nhất $x^2 + y^2 + z^2$.
:::

::: exercise exr:aclo-lean {level=2 lean=true}
Trong Mathlib, `liouvilleNumber m` là $\sum_{i \geq 0} m^{-i!}$, tổng này đếm vị trí 1 hai lần, vì $0! = 1! = 1$. Vậy `liouvilleNumber 10` là $L + 1/10 = 0.210001\dots$. Hãy chứng minh trong Lean rằng nó siêu việt trên $\mathbb{Z}$. Bổ đề `liouville_liouvilleNumber` nói rằng nó là một số Liouville với $m \geq 2$, và `Liouville.transcendental` là @cor:aclo-liouville-transcendental.

```lean
example : Transcendental ℤ (liouvilleNumber 10) := by
  sorry
```
:::

::: lean exr:aclo-lean
:::

::: exercise exr:aclo-countable-construction {level=3}
Cho $K$ là một trường đếm được. Liệt kê các đa thức monic bậc ít nhất 1 trên $K$ thành $f_1, f_2, \dots$. Đặt $E_0 = K$, và cho $E_n$ là một trường phân rã của $f_n$ trên $E_{n-1}$. Chỉ ra rằng hợp của các $E_n$ là một bao đóng đại số của $K$. Điều này chứng minh @thm:aclo-existence cho các trường đếm được mà không cần bổ đề Zorn. (Một đa thức trên hợp có các hệ số nằm trong một $E_n$ nào đó. Hãy chỉ ra rằng mỗi nghiệm của nó đại số trên $K$, và đa thức tối tiểu trên $K$ của một nghiệm như vậy là một $f_N$ nào đó.)
:::

::: exercise exr:aclo-cbrt2 {level=3}
Cho $\alpha = \sqrt[3]{2}$. Dùng $p^3 - 2q^3 = (p - \alpha q)(p^2 + \alpha pq + \alpha^2q^2)$ để chỉ ra rằng
$$ \Big|\alpha - \frac pq\Big| \geq \frac{1}{(3\alpha^2 + 3\alpha + 1)\,q^3} \approx \frac{0.105}{q^3} $$
với mọi số nguyên $p$ và $q \geq 1$. So sánh với hằng số mà chứng minh của @thm:aclo-liouville cho.
:::

::: exercise exr:aclo-tower-additive {level=3}
Cho $K \subseteq L \subseteq M$ là các trường. Cho $B$ là một cơ sở siêu việt của $L/K$ và $C$ là một cơ sở siêu việt của $M/L$. Chỉ ra rằng $B \cup C$ là một cơ sở siêu việt của $M/K$, và
$$ \operatorname{trdeg}_K M = \operatorname{trdeg}_K L + \operatorname{trdeg}_L M . $$
:::

::: exercise exr:aclo-c-subfield {level=3}
Chỉ ra rằng $\mathbb{C}$ đẳng cấu với một trường con thực sự của chính nó. (Bỏ một phần tử $b$ khỏi một cơ sở siêu việt $B$ của $\mathbb{C}/\mathbb{Q}$, và lấy các phần tử đại số trên $\mathbb{Q}(B \setminus \{b\})$.)
:::

::: exercise exr:aclo-galois-qbar {level=3}
Cho $p_1, p_2, \dots$ là các số nguyên tố, và đặt $F = \mathbb{Q}(\sqrt{p_1}, \sqrt{p_2}, \dots) \subseteq \overline{\mathbb{Q}}$. Giả sử $\sqrt{p_{n+1}} \notin \mathbb{Q}(\sqrt{p_1}, \dots, \sqrt{p_n})$ với mọi $n$. Chỉ ra rằng với mỗi dãy dấu $\varepsilon_1, \varepsilon_2, \dots$ có một tự đẳng cấu của $F$ với $\sqrt{p_k} \mapsto \varepsilon_k\sqrt{p_k}$. Sau đó dùng @thm:aclo-uniqueness để chỉ ra rằng $\overline{\mathbb{Q}}$ có không đếm được tự đẳng cấu.
:::

::: exercise exr:aclo-luroth-subfield {level=3}
Cho $M = \mathbb{Q}(t^2 + t^{-2}, t^3 + t^{-3}) \subseteq \mathbb{Q}(t)$. Tìm $u$ với $M = \mathbb{Q}(u)$ và tính $[\mathbb{Q}(t) : M]$. (Viết cả hai phần tử sinh theo $w = t + 1/t$.) Sau đó chỉ ra rằng mọi trường $M$ với $\mathbb{Q} \subsetneq M \subseteq \mathbb{Q}(t)$ đều đẳng cấu với $\mathbb{Q}(t)$.
:::

::: exercise exr:aclo-liouville-1844 {level=4 source=liouville1844}
Liouville dựng các số siêu việt từ các chuỗi hội tụ nhanh. Chỉ ra rằng với mọi dãy $(a_k)$ với $a_k \in \{1, 2\}$, số $\sum_k a_k 10^{-k!}$ là một số Liouville. Suy ra có không đếm được số Liouville, và tập các số Liouville trù mật trong $\mathbb{R}$.
:::

::: exercise exr:aclo-cantor-1874 {level=4 source=cantor1874}
Cantor gán cho đa thức bất khả quy $a_nx^n + \dots + a_0$ với hệ số nguyên, $\gcd(a_0, \dots, a_n) = 1$ và $a_n > 0$ độ cao $N = n - 1 + |a_0| + \dots + |a_n|$. Độ cao này khác độ cao của @alg:aclo-enumerate, vốn là $|a_i|$ lớn nhất. Chỉ ra rằng chỉ có hữu hạn đa thức có một độ cao cho trước, để các số đại số thực có thể được liệt kê theo độ cao. Liệt kê các số đại số thực có độ cao 1, 2 và 3, và đếm các số có độ cao 4.
:::
