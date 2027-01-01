---
title: "Bài tập"
source: content/G11-characteristic-classes/02-stiefel-whitney/exercises.md
source_hash: "d1940b88"
translator: agent
reviewed_by: ""
---

::: exercise exr:swhc-rp-complement {level=1}
Cho $\gamma = \gamma^1_n$ trên $\mathbb{R}P^n$, và gọi $\gamma^\perp$ là phân thớ bù của nó trong $\varepsilon^{n+1}$. Hãy chứng tỏ rằng $w(\gamma^\perp) = 1 + a + a^2 + \cdots + a^n$. Suy ra rằng mỗi lát cắt của $\gamma^\perp$ có một không điểm.
:::

::: exercise exr:swhc-sphere {level=1}
(a) Hãy chứng tỏ rằng $TS^n \oplus \varepsilon^1$ tầm thường, và rằng $w(TS^n) = 1$.

(b) Hãy chứng tỏ rằng $w(S^m \times S^n) = 1$.

(c) Hãy chứng tỏ rằng $S^1 \times S^2$ khả song, mặc dù $S^2$ không khả song.
:::

::: exercise exr:swhc-line-sum {level=1}
(a) Cho $L$ và $L'$ là các phân thớ đường trên một đáy tốt $X$ sao cho $L \oplus L'$ tầm thường. Hãy chứng tỏ rằng $L \cong L'$.

(b) Hãy chỉ ra bằng một ví dụ rằng $L \oplus L$ không nhất thiết tầm thường.
:::

::: exercise exr:swhc-klein {level=1}
(a) G9 chứng tỏ rằng chai Klein $K$ là một biên (@ex:cobd-klein). Các số Stiefel-Whitney của nó là gì?

(b) Hãy tính các số $w_1^2[\mathbb{R}P^2]$ và $w_2[\mathbb{R}P^2]$. Suy ra rằng $\mathbb{R}P^2$ và $K$ không cobordant.

(c) Hãy tìm các số của $\mathbb{R}P^2 \sqcup \mathbb{R}P^2$, và tìm một đa tạp nhận nó làm biên.
:::

::: exercise exr:swhc-exterior {level=1}
Cho $E$ là một phân thớ hạng $k$ trên một đáy tốt, và cho $1 \leq j \leq k$. Hãy chứng tỏ rằng $w_1(\Lambda^j E) = \binom{k-1}{j-1} w_1(E)$. Suy ra rằng $\Lambda^2 E$ định hướng được với mỗi phân thớ $E$ hạng $3$.
:::

::: exercise exr:swhc-rp10 {level=2 compute=true}
Hãy tính bằng tay $w(T\mathbb{R}P^{10})$ và $\bar w(\mathbb{R}P^{10})$. Số $N$ lớn nhất mà với nó @prop:swhc-dual-classes loại trừ một phép dìm $\mathbb{R}P^{10}$ vào $\mathbb{R}^N$ là số nào? Hãy kiểm tra câu trả lời bằng gói `examples/G11/swclasses`.
:::

::: exercise exr:swhc-tensor-rank2 {level=2}
Cho $E$ là một phân thớ hạng $2$ và $L$ là một phân thớ đường trên một không gian Hausdorff paracompact, và đặt $u = w_1(L)$.

(a) Hãy chứng tỏ rằng $w_1(E \otimes L) = w_1(E)$ và $w_2(E \otimes L) = w_2(E) + w_1(E) \, u + u^2$.

(b) Hãy kiểm tra công thức với $E = \varepsilon^2$ và $L = \gamma^1_2$ trên $\mathbb{R}P^2$.

(c) Hãy kiểm tra rằng công thức cho $w(E \otimes L \otimes L) = w(E)$, và giải thích vì sao điều này phải đúng.
:::

::: exercise exr:swhc-rp-orientable {level=2}
(a) Cho $n \geq 1$. Hãy chứng tỏ rằng $\mathbb{R}P^n$ định hướng được khi và chỉ khi $n$ lẻ.

(b) Cho $m, n \geq 1$. Hãy chứng tỏ rằng $\mathbb{R}P^m \times \mathbb{R}P^n$ định hướng được khi và chỉ khi $m$ và $n$ đều lẻ.

(c) Cho $n \geq 2$. Hãy chứng tỏ rằng $w_1(\mathbb{R}P^n) = w_2(\mathbb{R}P^n) = 0$ khi và chỉ khi $n \equiv 3$ modulo $4$.
:::

::: exercise exr:swhc-product-bounds {level=2}
Cho $M$ và $N$ là các đa tạp đóng.

(a) Cho $M = \partial W$ với một đa tạp compact $W$. Hãy chứng tỏ rằng $W \times N$ là một đa tạp compact có biên $M \times N$.

(b) Suy ra rằng $[M] [N] = [M \times N]$ là một phép nhân được định nghĩa tốt $\mathfrak{N}_m \times \mathfrak{N}_n \to \mathfrak{N}_{m+n}$.

(c) Hãy chứng tỏ rằng $\mathbb{R}P^3 \times \mathbb{R}P^2$ là một biên. Hãy kiểm tra bằng @eq:swhc-product-classes rằng mọi số của nó đều bằng $0$.
:::

::: exercise exr:swhc-three-lines {level=2}
Trên $(\mathbb{R}P^\infty)^3$, đặt $E = \mathrm{pr}_1^* \gamma \oplus \mathrm{pr}_2^* \gamma \oplus \mathrm{pr}_3^* \gamma$.

(a) Hãy tính $w(E)$.

(b) Hãy chứng tỏ rằng $w_2(E)$ không là một tích $u v$ của hai lớp $u, v$ bậc $1$.

(c) Suy ra rằng $E$ không đẳng cấu với $L \oplus L' \oplus \varepsilon^1$ với bất kỳ phân thớ đường $L$ và $L'$ nào.
:::

::: exercise exr:swhc-lean {level=2 lean=true}
Các phép tính của Mục 2.5 dùng quy tắc $(1 + a)^{2^r} = 1 + a^{2^r}$ trong một vành giao hoán có $2 = 0$. Hãy chứng minh quy tắc này trong Lean.

```lean
import Mathlib.Algebra.CharP.Lemmas

theorem one_add_pow_two_pow {R : Type*} [CommRing R] [CharP R 2] (a : R) (r : ℕ) :
    (1 + a) ^ 2 ^ r = 1 + a ^ 2 ^ r := by
  sorry
```
:::

::: exercise exr:swhc-gr-tangent {level=2 compute=true}
Cho $N \geq 3$, và cho $\gamma$ là phân thớ tự nhiên trên $\operatorname{Gr}_2(\mathbb{R}^N)$, với các lớp $w_1, w_2$.

(a) Hãy dùng @exr:clsp-tangent-gr để chứng tỏ rằng $T\operatorname{Gr}_2(\mathbb{R}^N) \oplus \operatorname{Hom}(\gamma, \gamma) \cong N \gamma$.

(b) Hãy chứng tỏ rằng $w(\operatorname{Hom}(\gamma, \gamma)) = 1 + w_1^2$. Suy ra rằng $w(T\operatorname{Gr}_2(\mathbb{R}^N)) = (1 + w_1 + w_2)^N (1 + w_1^2)^{-1}$, và tìm $w_1$ và $w_2$ của phân thớ tiếp xúc.

(c) Cho $N = 4$. Hãy dùng các hệ thức $v_3 = v_4 = 0$ của Mục 2.9 để chứng tỏ rằng $w(T\operatorname{Gr}_2(\mathbb{R}^4)) = 1 + w_1^2$. Hãy kiểm tra điều này bằng một chương trình tính toán trong vành của @eq:swhc-gr2-map.
:::

::: exercise exr:swhc-immersion {level=3}
Cho $n \geq 1$, và gọi $2^s$ là lũy thừa nhỏ nhất của $2$ với $2^s > n$.

(a) Hãy chứng tỏ rằng $\bar w(\mathbb{R}P^n) = (1 + a)^{2^s - n - 1}$, và rằng bậc cao nhất của nó là $2^s - n - 1$. Suy ra rằng cột cuối của bảng trong Mục 2.9 là $\mathbb{R}^{2^s - 2}$ với mọi $n$.

(b) Hãy chứng tỏ rằng nếu $\mathbb{R}P^n$ dìm được vào $\mathbb{R}^{n+1}$, thì $n + 1$ hoặc $n + 2$ là một lũy thừa của $2$.
:::

::: exercise exr:swhc-sphere-bundle {level=3}
Cho $M$ là một đa tạp đóng có số chiều $n$, và cho $E$ là một phân thớ trơn hạng $k \geq 1$ trên $M$ có một mêtric trơn. Gọi $D(E)$ và $S(E)$ là tập các vectơ có độ dài nhiều nhất là $1$ và tập các vectơ có độ dài bằng $1$, với ánh xạ $p \colon S(E) \to M$.

(a) Hãy chứng tỏ rằng $D(E)$ là một đa tạp compact có biên $S(E)$. Suy ra rằng mọi số Stiefel-Whitney của $S(E)$ đều bằng $0$.

(b) Hãy chứng tỏ rằng $TS(E) \oplus \varepsilon^1 \cong p^*(TM \oplus E)$, để có $w(S(E)) = p^*(w(M) \, w(E))$.

(c) Cho $M = S^2$ và $E = TS^2$, để theo @ex:cobd-rp3 ta có $S(E) \cong \mathbb{R}P^3$. Hãy so sánh (b) với @prop:swhc-projective.
:::

::: exercise exr:swhc-flags-rank2 {level=3}
Cho $E$ là một phân thớ hạng $2$ có một mêtric trên một đáy tốt $X$.

(a) Hãy chứng tỏ rằng $(L_1, L_2) \mapsto L_1$ là một đồng phôi $\operatorname{Fl}(E) \to P(E)$ trên $X$, qua đó $\ell_1$ ứng với $\ell_E$ và $\ell_2$ ứng với phân thớ bù của $\ell_E$ trong $\pi^* E$.

(b) Hãy chứng tỏ rằng $x_1 + x_2 = \pi^* w_1(E)$ và $x_1 x_2 = \pi^* w_2(E)$ trong $H^*(P(E))$.

(c) Từ (b), hãy suy ra hệ thức của @prop:swhc-relation cho $E$, không dùng tính duy nhất trong @thm:swhc-leray-hirsch.

(d) Cho $E = \gamma_{\mathbb{R}}$ trên $\mathbb{C}P^1$, để như trong @lem:swhc-test-bundle ta có $P(E) = \mathbb{R}P^3$. Hãy tính $x_1$ và $x_2$.
:::

::: exercise exr:swhc-projective-ring {level=3}
Cho $E$ là một phân thớ hạng $k \geq 1$ trên một đáy tốt $X$.

(a) Hãy chứng tỏ rằng $b \mapsto \pi^* b$ và $t \mapsto x_E$ cho một đẳng cấu vành
$$ H^*(X)[t] / \big( t^k + w_1(E) \, t^{k-1} + \cdots + w_k(E) \big) \to H^*(P(E)) . $$

(b) Cho $E = \gamma \oplus \varepsilon^1$ trên $\mathbb{R}P^n$. Hãy chứng tỏ rằng $H^*(P(E)) = \mathbb{Z}/2[a, x] / (a^{n+1}, x^2 + a x)$.

(c) Cho $n = 1$ trong (b). Hãy chứng tỏ rằng $x^2 \neq 0$. Suy ra rằng $P(E)$ không tương đương đồng luân với xuyến $S^1 \times S^1$.
:::

::: exercise exr:swhc-dold {level=3 source=dold1956}
Bài tập này tìm một đa tạp đóng $5$ chiều không là biên. Đặt $Y = S^1 \times \mathbb{C}P^2$, với $S^1 \subseteq \mathbb{C}$, và đặt $\tau(t, z) = (-t, \bar{z})$, trong đó $\bar{z}$ lấy liên hợp các tọa độ. *Đa tạp Dold* là $P(1, 2) = Y / \tau$. Gọi $H$ là phân thớ đường phức tự nhiên trên $\mathbb{C}P^2$, được xem như một phân thớ thực hạng $2$.

(a) Hãy chứng tỏ rằng $P(1, 2)$ là một đa tạp trơn đóng $5$ chiều, và rằng $[t, z] \mapsto [t]$ là một phân thớ trên $S^1 / \pm 1 \cong S^1$ với thớ $\mathbb{C}P^2$.

(b) Gọi $\xi$ là thương của $Y \times \mathbb{R}$ theo $(y, r) \sim (\tau y, -r)$, và $\eta$ là thương của $S^1 \times H$ theo $(t, z, v) \sim (-t, \bar{z}, \bar{v})$. Hãy chứng tỏ rằng chúng là các phân thớ trên $P(1, 2)$. Đặt $c = w_1(\xi)$ và $d = w_2(\eta)$.

(c) Hãy chứng tỏ rằng $H^*(P(1, 2)) = \mathbb{Z}/2[c, d] / (c^2, d^3)$, với cơ sở $1, c, d, c d, d^2, c d^2$. Hãy nêu một lý do cho $d^3 = 0$.

(d) Hãy chứng tỏ rằng $w(\eta) = 1 + c + d$ và $TP(1, 2) \oplus \varepsilon^1 \oplus \xi \cong \varepsilon^1 \oplus 3 \eta$.

(e) Suy ra rằng $w(P(1, 2)) = (1 + c)(1 + c + d)^3 = 1 + d + c d + d^2$, và rằng $w_2 w_3 [P(1, 2)] = 1$. Vậy $\mathfrak{N}_5 \neq 0$.
:::

::: exercise exr:swhc-gr24 {level=3}
Hãy chứng tỏ rằng @eq:swhc-gr2-map là một đẳng cấu với $N = 4$:
$$ H^*(\operatorname{Gr}_2(\mathbb{R}^4)) = \mathbb{Z}/2[w_1, w_2] / (w_1^3, \ w_1^4 + w_1^2 w_2 + w_2^2) . $$
*Gợi ý:* kéo lùi $\gamma$ về $\mathbb{R}P^1 \times \mathbb{R}P^1$ và về $\mathbb{R}P^2$ để chứng tỏ rằng $w_1^2$ và $w_2$ độc lập. Sau đó dùng @thm:pdual-pairing trên đa tạp đóng $4$ chiều $\operatorname{Gr}_2(\mathbb{R}^4)$.
:::

## Cùng trao đổi

- Chương này định nghĩa các lớp bằng một hệ thức trong $H^*(P(E))$. Mục 2.7 đọc $w_1$ và $w_2$ từ các vòng và từ các khung trên các ô. Bạn sẽ giới thiệu định nghĩa nào trước cho một người bạn, và vì sao?
- Các lớp không thấy được rằng $TS^2$ không tầm thường, vì $w(TS^2) = 1$. Loại bất biến nào có thể thấy điều đó? Hãy nghĩ đến định hướng và đến hệ số nguyên.
- Bảng của Mục 2.9 cho cùng một cận với mọi $n$ từ $2^{s-1}$ đến $2^s - 1$. Vì sao cận này yếu ngay bên dưới một lũy thừa của $2$, và điều đó nói gì về phương pháp?

*Dự án.* Hãy vẽ bằng tay tam giác Pascal modulo $2$ đến hàng $17$, với một ô vuông màu sẫm cho mỗi phần tử lẻ. Hãy so sánh nó với @fig:swhc-pascal. Hãy đọc $w(T\mathbb{R}P^n)$ với $n \leq 16$ từ các hàng, và tìm các hàng chỉ có hai ô vuông màu sẫm. Sau đó hãy tính $\bar w(\mathbb{R}P^n)$ từ hàng $2^s - n - 1$, như trong @exr:swhc-immersion, và so sánh với bảng của Mục 2.9.
