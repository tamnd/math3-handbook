---
title: Nhóm Galois
source: content/A5-galois-theory/07-cyclotomic/04-cycl-galois.md
source_hash: "3574069a"
translator: agent
reviewed_by: ""
---

Một tự đẳng cấu của $\mathbb{Q}(\zeta_n)$ được xác định bởi giá trị của nó tại $\zeta_n$, và giá trị đó phải là một căn nguyên thủy bậc $n$. Tính bất khả quy nói rằng mọi căn nguyên thủy đều xuất hiện. Vậy ta có thể đọc nhóm từ các số mũ. @ex:ftgt-zeta7 đã làm việc này với $n = 7$, và mục này làm cho mọi $n$.

## Nhóm các phần tử khả nghịch

::: theorem thm:cycl-galois-group (Nhóm Galois của một trường chia đường tròn)
Cho $n \geq 1$ và $\zeta = \zeta_n$. Với mỗi $a$ thỏa $\gcd(a, n) = 1$, có đúng một $\sigma_a \in \operatorname{Gal}(\mathbb{Q}(\zeta)/\mathbb{Q})$ với $\sigma_a(\zeta) = \zeta^a$. Ánh xạ $a \bmod n \mapsto \sigma_a$ là một đẳng cấu
$$ (\mathbb{Z}/n\mathbb{Z})^\times \to \operatorname{Gal}(\mathbb{Q}(\zeta_n)/\mathbb{Q}) . $$
Đặc biệt, nhóm này abel và có cấp $\varphi(n)$.
:::

::: proof
Cho $G = \operatorname{Gal}(\mathbb{Q}(\zeta)/\mathbb{Q})$. Mở rộng là Galois, nên $\lvert G\rvert = [\mathbb{Q}(\zeta) : \mathbb{Q}] = \varphi(n)$ theo @thm:ftgt-galois-equiv và @thm:cycl-irreducible.

Cho $\sigma \in G$. Khi đó $\sigma(\zeta)$ là một nghiệm của $\Phi_n$, đa thức tối tiểu của $\zeta$, nên $\sigma(\zeta) = \zeta^a$ với $\gcd(a, n) = 1$. Vì $\zeta$ có cấp $n$, lớp $a \bmod n$ được xác định bởi $\sigma$. Gọi lớp đó là $\omega(\sigma)$. Ta được một ánh xạ $\omega : G \to (\mathbb{Z}/n\mathbb{Z})^\times$.

Đó là một đồng cấu. Nếu $\sigma(\zeta) = \zeta^a$ và $\tau(\zeta) = \zeta^b$, thì $\sigma\tau(\zeta) = \sigma(\zeta^b) = \sigma(\zeta)^b = \zeta^{ab}$. Nó đơn ánh, vì $\sigma$ được xác định bởi $\sigma(\zeta)$. Cả hai nhóm có $\varphi(n)$ phần tử, nên $\omega$ là một đẳng cấu. Nghịch đảo của nó đưa $a$ tới $\sigma_a$.
:::

::: lean thm:cycl-galois-group
:::

Nhóm $(\mathbb{Z}/n\mathbb{Z})^\times$ là nhóm $U(n)$ của A3. Cấu trúc của nó đã biết từ A3 (@prop:fab-units-structure, @cor:fab-units-cyclic). Nó cyclic khi $n$ là $1, 2, 4, p^k$ hoặc $2p^k$ với $p$ là một số nguyên tố lẻ, và với các $n$ khác nó là một tích các nhóm cyclic. Phép liên hợp phức là tự đẳng cấu $\sigma_{-1}$, vì $\bar\zeta = \zeta^{-1}$.

Mỗi nhóm con của một nhóm abel đều chuẩn tắc. Vậy theo @thm:ftgt-fundamental, mọi trường con của $\mathbb{Q}(\zeta_n)$ đều Galois trên $\mathbb{Q}$, với một nhóm abel là một thương của $(\mathbb{Z}/n\mathbb{Z})^\times$.

## Các căn bậc bảy của đơn vị

Cho $\zeta = \zeta_7$. Nhóm $(\mathbb{Z}/7\mathbb{Z})^\times$ là cyclic cấp 6, sinh bởi 3. Nó có một nhóm con ứng với mỗi ước của 6: nhóm tầm thường, $\{1, 6\}$ cấp 2, $\{1, 2, 4\}$ cấp 3, và cả nhóm.

Nhóm con $\{1, 6\}$ là $\{1, \sigma_{-1}\}$, phép liên hợp phức. Trường cố định của nó chứa $\zeta + \zeta^{-1} = 2\cos(2\pi/7)$, có bậc 3 theo @prop:rcc-heptagon. Chỉ số của $\{1, 6\}$ cũng là 3, nên trường cố định là $\mathbb{Q}(\cos(2\pi/7))$.

Nhóm con $\{1, 2, 4\}$ giữ cố định $\eta = \zeta + \zeta^2 + \zeta^4$, và đưa $\eta' = \zeta^3 + \zeta^5 + \zeta^6$ vào chính nó. Như trong @ex:ftgt-period, $\eta + \eta' = -1$ và $\eta\eta' = 2$. Vậy $\eta$ là một nghiệm của $x^2 + x + 2$, có các nghiệm $(-1 \pm \sqrt{-7})/2$. Trường cố định là $\mathbb{Q}(\sqrt{-7})$. @fig:cycl-zeta7-lattices vẽ cả hai dàn.

::: figure fig:cycl-zeta7-lattices {fig=a5-cycl-zeta7-lattices width=0.95}
Định lý cơ bản cho $\mathbb{Q}(\zeta_7)$. Trái: các nhóm con của $(\mathbb{Z}/7\mathbb{Z})^\times$, một nhóm cyclic cấp 6, với các chỉ số trên các cạnh. Phải: các trường con, với các bậc trên các cạnh. Mỗi nhóm con nằm ở cùng chỗ với trường cố định của nó, và thứ tự bị lộn ngược.
:::

## Các căn bậc tám của đơn vị

Với $n = 8$, nhóm $(\mathbb{Z}/8\mathbb{Z})^\times = \{1, 3, 5, 7\}$ không cyclic: mỗi phần tử khác 1 có cấp 2. Đó là nhóm bốn Klein $V_4$. Với $\zeta = \zeta_8 = (1 + i)/\sqrt 2$, mỗi nhóm con cấp 2 giữ cố định một tổng:

- $\sigma_7$ giữ cố định $\zeta + \zeta^7 = \sqrt 2$;
- $\sigma_5$ giữ cố định $\zeta^2 = i$, vì $\zeta^{10} = \zeta^2$;
- $\sigma_3$ giữ cố định $\zeta + \zeta^3 = i\sqrt 2 = \sqrt{-2}$.

Vậy $\mathbb{Q}(\zeta_8)$ có ba trường con bậc hai $\mathbb{Q}(\sqrt 2)$, $\mathbb{Q}(i)$ và $\mathbb{Q}(\sqrt{-2})$ (@fig:cycl-zeta8-lattices). Hình vẽ giống hình của $\mathbb{Q}(\sqrt 2, \sqrt 3)$ trong @prop:ftgt-v4, với các căn bậc hai khác.

::: figure fig:cycl-zeta8-lattices {fig=a5-cycl-zeta8-lattices width=0.95}
Định lý cơ bản cho $\mathbb{Q}(\zeta_8) = \mathbb{Q}(i, \sqrt 2)$. Trái: các nhóm con của $(\mathbb{Z}/8\mathbb{Z})^\times = \{1, 3, 5, 7\}$, một nhóm bốn Klein. Phải: các trường cố định. Mỗi cạnh có chỉ số 2 ở bên trái và bậc 2 ở bên phải.
:::

## Trường hợp thành và giao

Các trường chia đường tròn với các cấp khác nhau khớp với nhau theo ước chung lớn nhất và bội chung nhỏ nhất.

::: proposition prop:cycl-compositum (Trường hợp thành và giao của các trường chia đường tròn) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $m, n \geq 1$, $d = \gcd(m, n)$ và $l = \operatorname{lcm}(m, n)$. Khi đó $\mathbb{Q}(\zeta_m)\mathbb{Q}(\zeta_n) = \mathbb{Q}(\zeta_l)$ và $\mathbb{Q}(\zeta_m) \cap \mathbb{Q}(\zeta_n) = \mathbb{Q}(\zeta_d)$.
:::

::: proof
Vì $\zeta_m = \zeta_l^{l/m}$ và $\zeta_n = \zeta_l^{l/n}$, trường hợp thành nằm trong $\mathbb{Q}(\zeta_l)$. Các số $l/m$ và $l/n$ nguyên tố cùng nhau, nên $u(l/m) + v(l/n) = 1$ với các số nguyên $u, v$ nào đó. Khi đó $\zeta_l = \zeta_m^u\zeta_n^v$ nằm trong trường hợp thành.

Với phần giao, viết $L = \mathbb{Q}(\zeta_m)$ và $F = \mathbb{Q}(\zeta_n)$. Theo @prop:ftgt-compositum, $[LF : F] = [L : L \cap F]$. Vậy
$$ [L \cap F : \mathbb{Q}] = \frac{[L : \mathbb{Q}][F : \mathbb{Q}]}{[LF : \mathbb{Q}]} = \frac{\varphi(m)\varphi(n)}{\varphi(l)} = \varphi(d) . $$
Bước cuối dùng $\varphi(k) = k\prod_{p \mid k}(1 - 1/p)$ và $mn = ld$. Một số nguyên tố chia hết $m$ hoặc $n$ đúng khi nó chia hết $l$, và chia hết cả hai đúng khi nó chia hết $d$. Mà $\mathbb{Q}(\zeta_d)$ nằm trong $L \cap F$ và có bậc $\varphi(d)$, nên nó chính là phần giao.
:::

Với $m = 3$ và $n = 5$, mệnh đề cho $\mathbb{Q}(\zeta_3) \cap \mathbb{Q}(\zeta_5) = \mathbb{Q}$, như trong @ex:cycl-phi15. Với $m$ và $n$ nguyên tố cùng nhau, phần 2 của @prop:ftgt-compositum khi đó cho $(\mathbb{Z}/mn\mathbb{Z})^\times \cong (\mathbb{Z}/m\mathbb{Z})^\times \times (\mathbb{Z}/n\mathbb{Z})^\times$, đẳng cấu của A3 (@cor:sdp-units-crt).

::: check chk:cycl-galois
1. Phần tử nào của $(\mathbb{Z}/12\mathbb{Z})^\times$ là phép liên hợp phức trên $\mathbb{Q}(\zeta_{12})$? Nhóm này có cyclic không?
2. Tìm trường cố định của $\{1, 11\}$ trong $\mathbb{Q}(\zeta_{12})$.
3. $\mathbb{Q}(\zeta_{12}) \cap \mathbb{Q}(\zeta_{18})$ là gì?
:::
