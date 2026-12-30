---
title: "Các mở rộng tâm"
source: content/A20-kac-moody-algebras/05-affine-loop-algebras/02-afla-extensions.md
source_hash: "cfd06ddd"
translator: agent
reviewed_by: ""
---

Một mở rộng tâm đặt một không gian tâm bên dưới một đại số Lie. Một lát cắt tuyến tính biến móc của mở rộng thành một 2-đối chu trình, và các lớp 2-đối chu trình đếm các mở rộng.

Trong mục này, $L$ là một đại số Lie phức và $Z$ là một không gian vectơ phức. Cả hai đều không cần hữu hạn chiều.

::: definition def:afla-central-extension (Mở rộng tâm, 2-đối chu trình) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
1. Một **mở rộng tâm của đại số Lie** $L$ bởi $Z$ là một đại số Lie $E$ cùng với một đồng cấu toàn ánh $\pi\colon E \to L$ và một ánh xạ tuyến tính đơn ánh $\iota\colon Z \to E$ sao cho $\iota(Z) = \ker \pi$ và $[\iota(Z), E] = 0$.
2. Hai mở rộng tâm $(E, \pi, \iota)$ và $(E', \pi', \iota')$ của $L$ bởi $Z$ là *tương đương* khi có một đồng cấu $\varphi\colon E \to E'$ sao cho $\pi' \varphi = \pi$ và $\varphi \iota = \iota'$.
3. Một **2-đối chu trình** của $L$ nhận giá trị trong $Z$ là một ánh xạ song tuyến tính $\omega\colon L \times L \to Z$ sao cho $\omega(x, x) = 0$ với mọi $x$ và
$$ \omega([x, y], z) + \omega([y, z], x) + \omega([z, x], y) = 0 \qquad (x, y, z \in L) . $$ {#eq:afla-cocycle}
4. Một *đối bờ* là một 2-đối chu trình có dạng $\omega(x, y) = \mu([x, y])$ với $\mu\colon L \to Z$ tuyến tính. Thương của không gian các 2-đối chu trình theo các đối bờ là $H^2(L, Z)$.
5. Với một 2-đối chu trình $\omega$, không gian $L \oplus_\omega Z$ là $L \oplus Z$ với móc $[(x, a), (y, b)] = ([x, y], \omega(x, y))$.
:::

Một đối bờ thỏa @eq:afla-cocycle nhờ đồng nhất thức Jacobi trong $L$. Một 2-đối chu trình thì thay phiên, nên $\omega(y, x) = -\omega(x, y)$.

::: proposition prop:afla-extensions (Mở rộng và đối chu trình) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet; Mathlib has LieAlgebra.Extension.ofTwoCocycle"}
1. Với mỗi 2-đối chu trình $\omega$, không gian $L \oplus_\omega Z$ là một đại số Lie, và cùng với $\pi(x, a) = x$ và $\iota(a) = (0, a)$, nó là một mở rộng tâm của $L$ bởi $Z$.
2. Mỗi mở rộng tâm của $L$ bởi $Z$ tương đương với $L \oplus_\omega Z$ với một 2-đối chu trình $\omega$ nào đó.
3. Mỗi phép tương đương $L \oplus_\omega Z \to L \oplus_{\omega'} Z$ có dạng $(x, a) \mapsto (x, a - \mu(x))$ với $\mu$ tuyến tính, và phép tương đương ấy tồn tại khi và chỉ khi $\omega' = \omega - \mu \circ [\cdot, \cdot]$.

Vậy mỗi phép tương đương là song ánh, và $\omega \mapsto L \oplus_\omega Z$ cho một song ánh từ $H^2(L, Z)$ lên tập các lớp mở rộng tâm của $L$ bởi $Z$.
:::

::: proof
*Phần 1.* Móc là song tuyến tính, và $[(x, a), (x, a)] = (0, \omega(x, x)) = 0$. Móc của $[(x, a), (y, b)]$ với $(z, c)$ là $([[x, y], z], \omega([x, y], z))$. Tổng theo các hoán vị vòng quanh của $x, y, z$ có thành phần thứ nhất bằng $0$ theo đồng nhất thức Jacobi trong $L$, và thành phần thứ hai bằng $0$ theo @eq:afla-cocycle. Ánh xạ $\pi$ là một đồng cấu toàn ánh có hạt nhân $\iota(Z)$, và $[(0, a), (y, b)] = (0, \omega(0, y)) = 0$.

*Phần 2.* Cho $(E, \pi, \iota)$ là một mở rộng tâm. Vì $\pi$ là toàn ánh, có một ánh xạ tuyến tính $s\colon L \to E$ với $\pi s = \mathrm{id}$: hãy chọn một phần bù của $\ker \pi$. Khi đó $E = s(L) \oplus \iota(Z)$. Phần tử $[sx, sy] - s[x, y]$ nằm trong $\ker \pi$, nên nó bằng $\iota(\omega(x, y))$ với đúng một $\omega(x, y) \in Z$, và $\omega$ song tuyến tính. Đặt $\Phi(x, a) = sx + \iota(a)$; đây là một song ánh tuyến tính từ $L \oplus Z$ lên $E$. Vì $\iota(Z)$ nằm trong tâm,
$$ [\Phi(x, a), \Phi(y, b)] = [sx, sy] = s[x, y] + \iota(\omega(x, y)) = \Phi([x, y], \omega(x, y)) . $$
Vậy $\Phi$ chuyển móc của phần 5 của định nghĩa thành móc của $E$. Do đó móc ấy thỏa đồng nhất thức Jacobi và thay phiên. Như trong phần 1, điều này có nghĩa là $\omega(x, x) = 0$ và @eq:afla-cocycle đúng, nên $\omega$ là một 2-đối chu trình. Ngoài ra $\pi \Phi(x, a) = x$ và $\Phi(0, a) = \iota(a)$, nên $\Phi$ là một phép tương đương.

*Phần 3.* Cho $\varphi$ là một phép tương đương. Khi đó $\varphi(0, a) = (0, a)$, và $\varphi(x, 0) = (x, -\mu(x))$ với một ánh xạ tuyến tính $\mu$, vì $\pi'\varphi(x, 0) = x$. Vậy $\varphi(x, a) = (x, a - \mu(x))$, và ánh xạ này là song ánh. Nó là một đồng cấu khi và chỉ khi
$$ ([x, y], \omega(x, y) - \mu([x, y])) = [(x, -\mu(x)), (y, -\mu(y))] = ([x, y], \omega'(x, y)) $$
với mọi $x, y$, tức là khi $\omega' = \omega - \mu \circ [\cdot, \cdot]$.

Với khẳng định cuối: một phép tương đương từ $E$ đến $E'$, sau khi ghép với các ánh xạ $\Phi$ của phần 2, trở thành một phép tương đương $L \oplus_\omega Z \to L \oplus_{\omega'} Z$, nên nó là song ánh. Theo phần 3, lớp của $L \oplus_\omega Z$ chỉ phụ thuộc vào lớp của $\omega$ trong $H^2(L, Z)$, và các lớp khác nhau cho các lớp mở rộng khác nhau. Theo phần 2, mọi mở rộng đều đạt được.
:::

Đối chu trình $\omega$ của phần 2 phụ thuộc vào lát cắt $s$. Một lát cắt khác là $s' = s + \iota\mu$ với $\mu\colon L \to Z$ tuyến tính, và nó làm $\omega$ thay đổi đúng bằng đối bờ $\mu \circ [\cdot, \cdot]$. @fig:afla-extension vẽ hai lát cắt với $L = Z = \mathbb{C}$.

::: figure fig:afla-extension {fig=a20-afla-extension width=0.6}
Mở rộng tâm $L \oplus Z$ của $L = \mathbb{C}$ bởi $Z = \mathbb{C}$, vẽ như một mặt phẳng; $\pi$ là phép chiếu lên trục ngang. Mỗi đường thẳng đứng là một thớ $\pi^{-1}(x)$, một bản sao của $Z$. Lát cắt $s$ là trục ngang, và lát cắt $s'$ khác nó bởi $\mu(x) = x/2$.
:::

::: example ex:afla-heisenberg (Đại số Heisenberg)
Cho $L = \mathbb{C}x \oplus \mathbb{C}y$ abel và $Z = \mathbb{C}$. Mọi móc trong $L$ đều bằng $0$, nên mọi ánh xạ song tuyến tính thay phiên đều là một 2-đối chu trình, và đối bờ duy nhất là $0$. Các ánh xạ thay phiên trên $\mathbb{C}^2$ là các bội của ánh xạ $\omega$ có $\omega(x, y) = 1$, nên $H^2(L, \mathbb{C}) \cong \mathbb{C}$. Với $\omega$ này, đại số $L \oplus_\omega \mathbb{C}$ có cơ sở $x, y, z = (0, 1)$ và móc $[x, y] = z$: đó là [[heisenberg-lie-algebra|đại số Heisenberg]] của @def:lalg-heisenberg. Lớp $0$ cho đại số abel $\mathbb{C}^3$. Các đối chu trình $\omega$ và $2\omega$ cho hai mở rộng không tương đương, nhưng ánh xạ $x \mapsto 2x$, $y \mapsto y$, $z \mapsto z$ từ $L \oplus_{2\omega} \mathbb{C}$ đến $L \oplus_\omega \mathbb{C}$ là một đẳng cấu đại số Lie. Vậy quan hệ tương đương mịn hơn quan hệ đẳng cấu.
:::

## Các mở rộng tâm phổ dụng

Một đại số Lie $E$ là *hoàn hảo* khi $[E, E] = E$. Chẳng hạn, một [[simple-lie-algebra|đại số Lie đơn]] là hoàn hảo, vì $[E, E]$ là một iđêan, và iđêan này khác $0$ vì $E$ không abel.

::: definition def:afla-universal (Mở rộng tâm phổ dụng) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
Một mở rộng tâm $(E, \pi, \iota)$ của $L$ là *phổ dụng* khi với mỗi mở rộng tâm $(E', \pi', \iota')$ của $L$, bởi một không gian vectơ phức bất kỳ, có đúng một đồng cấu $\varphi\colon E \to E'$ với $\pi' \varphi = \pi$.
:::

::: lemma lem:afla-perfect (Ánh xạ đi ra từ một đại số hoàn hảo) {lean="none: planned for Math3/A20/Ch05Loop.lean, which is not written yet"}
Cho $E$ là một đại số Lie hoàn hảo, cho $(E', \pi', \iota')$ là một mở rộng tâm của $L$, và cho $\varphi_1, \varphi_2\colon E \to E'$ là hai đồng cấu với $\pi' \varphi_1 = \pi' \varphi_2$. Khi đó $\varphi_1 = \varphi_2$.
:::

::: proof
Ánh xạ $\tau = \varphi_1 - \varphi_2$ nhận giá trị trong $\ker \pi'$, và $\ker \pi'$ nằm trong tâm của $E'$. Với $x, y \in E$,
$$ \varphi_1([x, y]) = [\varphi_2 x + \tau x, \varphi_2 y + \tau y] = [\varphi_2 x, \varphi_2 y] = \varphi_2([x, y]) . $$
$E$ là bao tuyến tính của các móc, nên $\varphi_1 = \varphi_2$.
:::

Vậy với $E$ hoàn hảo, chỉ còn câu hỏi về sự tồn tại của $\varphi$. Hai mở rộng tâm phổ dụng $E_1, E_2$ của $L$ thì đẳng cấu. Thật vậy, các ánh xạ $\varphi_{12}\colon E_1 \to E_2$ và $\varphi_{21}\colon E_2 \to E_1$ tồn tại, và $\varphi_{21} \varphi_{12}$ và $\mathrm{id}$ là hai ánh xạ $E_1 \to E_1$ tương thích với phép chiếu xuống $L$, nên chúng bằng nhau theo tính duy nhất. Tương tự, $\varphi_{12} \varphi_{21} = \mathrm{id}$.

::: check chk:afla-extensions

1. Chỉ ra rằng một đối bờ $\mu \circ [\cdot, \cdot]$ thỏa @eq:afla-cocycle.
2. Cho $L$ abel có số chiều $3$. Tìm số chiều của $H^2(L, \mathbb{C})$.
:::
