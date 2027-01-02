---
title: "Không gian xạ ảnh"
source: content/G11-characteristic-classes/02-stiefel-whitney/05-swhc-projective.md
source_hash: "1e9d7e65"
translator: agent
reviewed_by: ""
---

Sai khác một phân thớ đường tầm thường, phân thớ tiếp xúc của $\mathbb{R}P^n$ là một tổng các bản sao của phân thớ đường tự nhiên. Vậy các lớp của nó là các hệ số nhị thức modulo $2$. Mục này dùng chúng để trả lời ba câu hỏi: khi nào $\mathbb{R}P^n$ khả song, khi nào $\mathbb{R}^n$ có một phép nhân cho phép chia được, và $\mathbb{R}P^n$ dìm được vào những $\mathbb{R}^N$ nào. Trong mục này, $\gamma = \gamma^1_n$ là phân thớ tự nhiên trên $\mathbb{R}P^n$, và $a = w_1(\gamma)$ là phần tử sinh của $H^1(\mathbb{R}P^n)$, nên theo @thm:cup-projective ta có $H^*(\mathbb{R}P^n) = \mathbb{Z}/2[a] / (a^{n+1})$.

## Phân thớ tiếp xúc

Cho $q \colon S^n \to \mathbb{R}P^n$ là ánh xạ thương. Nó là một vi phôi địa phương. @prop:tgt-double-cover chứng tỏ điều này với $n = 2$, và lập luận đó đúng với mọi $n$. Trên nửa mặt cầu mở $\{ x_i > 0 \}$, ánh xạ $q$ theo sau bởi bản đồ afin của @thm:smf-projective biến $x$ thành các thương $x_j / x_i$ với $j \neq i$. Đây là một vi phôi lên $\mathbb{R}^n$, với nghịch đảo $y \mapsto \hat y / |\hat y|$, trong đó $\hat y$ có tọa độ $1$ ở vị trí $i$ và các tọa độ của $y$ ở các vị trí còn lại. Ngoài ra $q(-x) = q(x)$, nên $dq_{-x}(-v) = dq_x(v)$ với mỗi vectơ tiếp xúc $v$ tại $x$, vì vi phân của $x \mapsto -x$ là $v \mapsto -v$. Không gian tiếp xúc $T_x S^n$ là siêu phẳng $x^\perp$.

Gọi $\gamma^\perp$ là phân thớ bù của $\gamma$ trong phân thớ tầm thường $\mathbb{R}P^n \times \mathbb{R}^{n+1}$ (@prop:clsp-metric). Thớ của nó tại $L$ là $L^\perp$.

::: proposition prop:swhc-projective (Phân thớ tiếp xúc của một không gian xạ ảnh) {lean="none: Mathlib không có phân thớ tiếp xúc của không gian xạ ảnh thực và không có các lớp Stiefel-Whitney"}
Cho $n \geq 1$.

1. $T\mathbb{R}P^n \cong \operatorname{Hom}(\gamma, \gamma^\perp)$.
2. $T\mathbb{R}P^n \oplus \varepsilon^1 \cong (n + 1) \gamma$, tổng của $n + 1$ bản sao của $\gamma$.
3. $w(T\mathbb{R}P^n) = (1 + a)^{n+1} = \sum_{i=0}^n \binom{n+1}{i} a^i$.
:::

::: proof
*Phần 1.* Với một đường thẳng $L$ và một ánh xạ tuyến tính $\varphi \colon L \to L^\perp$, lấy một vectơ đơn vị $x \in L$ và đặt $\Theta(\varphi) = dq_x(\varphi(x))$. Vectơ $-x$ cho $dq_{-x}(\varphi(-x)) = dq_{-x}(-\varphi(x)) = dq_x(\varphi(x))$, nên $\Theta(\varphi)$ chỉ phụ thuộc vào $\varphi$. Ánh xạ $\varphi \mapsto \varphi(x)$ là một đẳng cấu $\operatorname{Hom}(L, L^\perp) \to x^\perp = T_x S^n$, và $dq_x$ là một đẳng cấu. Vậy $\Theta$ là một đẳng cấu trên mỗi thớ. Gần một điểm, trên ảnh của một nửa mặt cầu, ta chọn được vectơ đơn vị $x$ là một hàm liên tục của $L$. Ở đó $\Theta$ liên tục. Vậy $\Theta$ là một đẳng cấu phân thớ, như trong chứng minh của @lem:clsp-injections.

*Phần 2.* Lát cắt $L \mapsto \mathrm{id}_L$ của $\operatorname{Hom}(\gamma, \gamma)$ không có không điểm, nên theo @thm:vbd-frame-trivial phân thớ đường này là tầm thường. Theo @prop:clsp-functors, các đẳng cấu tự nhiên của các không gian vectơ $\operatorname{Hom}(V, W) \oplus \operatorname{Hom}(V, W') \cong \operatorname{Hom}(V, W \oplus W')$ cho các đẳng cấu phân thớ. Cùng với phần 1 và $\gamma^\perp \oplus \gamma = \varepsilon^{n+1}$, điều này cho
$$ T\mathbb{R}P^n \oplus \varepsilon^1 \cong \operatorname{Hom}(\gamma, \gamma^\perp \oplus \gamma) \cong \operatorname{Hom}(\gamma, \varepsilon^{n+1}) \cong (n+1) \gamma^* . $$
Mêtric cho đẳng cấu $\gamma \to \gamma^*$, $v \mapsto \langle v, \cdot \rangle$.

*Phần 3.* Theo @thm:swhc-axioms, $w(T\mathbb{R}P^n) = w(T\mathbb{R}P^n \oplus \varepsilon^1) = w(\gamma)^{n+1} = (1 + a)^{n+1}$, và $a^{n+1} = 0$.
:::

::: example ex:swhc-small-rp (Các không gian xạ ảnh nhỏ) {lean="none: Mathlib không có các lớp Stiefel-Whitney"}
Với $n = 2$, ta có $w(T\mathbb{R}P^2) = (1 + a)^3 = 1 + a + a^2$. Vậy $w_2(T\mathbb{R}P^2) \neq 0$, và theo @cor:swhc-sections mỗi trường vectơ trên $\mathbb{R}P^2$ có một không điểm. Modulo $2$ ta có $(1 + a)^2 = 1 + a^2$, nên bằng quy nạp theo $r$ ta được $(1 + a)^{2^r} = 1 + a^{2^r}$. Với $n = 3$ và $n = 7$, điều này cho $(1 + a)^4 = 1 + a^4 = 1$ và $(1 + a)^8 = 1 + a^8 = 1$, nên $w(T\mathbb{R}P^3) = w(T\mathbb{R}P^7) = 1$. Với $n = 5$, ta có $(1 + a)^6 = (1 + a^2)^3 = 1 + a^2 + a^4 + a^6$, và $a^6 = 0$, nên $w(T\mathbb{R}P^5) = 1 + a^2 + a^4$.
:::

## Các không gian xạ ảnh khả song

::: proposition prop:swhc-parallelizable (Các không gian xạ ảnh khả song) {lean="none: Mathlib không có phân thớ tiếp xúc của không gian xạ ảnh thực và không có các lớp Stiefel-Whitney"}
Nếu $\mathbb{R}P^n$ khả song, với $n \geq 1$, thì $n + 1$ là một lũy thừa của $2$. Chính xác hơn, $w(T\mathbb{R}P^n) = 1$ khi và chỉ khi $n + 1$ là một lũy thừa của $2$.
:::

::: proof
Nếu $T\mathbb{R}P^n$ tầm thường, thì $w(T\mathbb{R}P^n) = 1$. Viết $n + 1 = 2^r m$ với $m$ lẻ. Khi đó
$$ (1 + a)^{n+1} = (1 + a^{2^r})^m = 1 + m \, a^{2^r} + \text{các số hạng bậc cao hơn} . $$
Nếu $m = 1$, biểu thức này là $1 + a^{n+1} = 1$. Nếu $m \geq 3$, thì $2^r < n + 1$, nên $a^{2^r} \neq 0$ và hệ số $m$ của nó là lẻ. Khi đó $w_{2^r}(T\mathbb{R}P^n) \neq 0$.
:::

Mệnh đề này không nói gì về chiều ngược lại. Với $n = 1$, không gian $\mathbb{R}P^1$ là một đường tròn, và nó khả song.

::: proposition prop:swhc-division (Định lý Stiefel về đại số chia) {lean="none: Mathlib không có phân thớ tiếp xúc của không gian xạ ảnh thực và không có các lớp Stiefel-Whitney"}
Cho $n \geq 1$, và cho $\mu \colon \mathbb{R}^n \times \mathbb{R}^n \to \mathbb{R}^n$ là song tuyến tính, với $\mu(x, y) \neq 0$ khi $x \neq 0$ và $y \neq 0$. Khi đó $n$ là một lũy thừa của $2$.
:::

Phép nhân này không cần có tính kết hợp hay tính giao hoán, và nó không cần có phần tử đơn vị. Các số thực, các số phức, các quaternion và các octonion cho những phép nhân như thế với $n = 1, 2, 4, 8$.

::: proof
Với $n = 1$ không có gì để chứng minh, nên cho $n \geq 2$. Cho $e_1, \dots, e_n$ là cơ sở chính tắc. Ánh xạ tuyến tính $R(z) = \mu(z, e_1)$ là đơn ánh, nên nó khả nghịch. Đặt $v_i(x) = \mu(R^{-1}(x), e_i)$. Khi đó $v_1(x) = x$, mỗi $v_i$ là tuyến tính, và với $x \neq 0$ các vectơ $v_1(x), \dots, v_n(x)$ độc lập: một hệ thức $\sum_i c_i v_i(x) = \mu(R^{-1}(x), \sum_i c_i e_i) = 0$ buộc $\sum_i c_i e_i = 0$.

Với $x \in S^{n-1}$ và $i \geq 2$, đặt $u_i(x) = v_i(x) - \langle v_i(x), x \rangle x$, một vectơ của $T_x S^{n-1} = x^\perp$. Các vectơ $x, u_2(x), \dots, u_n(x)$ độc lập, vì chúng nhận được từ $v_1(x), \dots, v_n(x)$ khi cộng thêm các bội của $x = v_1(x)$. Vậy $u_2(x), \dots, u_n(x)$ độc lập. Chúng liên tục theo $x$, và $u_i(-x) = -u_i(x)$. Như trong phần 1 của @prop:swhc-projective, $s_i(q(x)) = dq_x(u_i(x))$ là một trường vectơ liên tục được xác định tốt trên $\mathbb{R}P^{n-1}$. Các trường $s_i$, gồm $n - 1$ trường, độc lập tại mỗi điểm, vì $dq_x$ là một đẳng cấu. Theo @cor:swhc-sections, $w(T\mathbb{R}P^{n-1}) = 1$. Vậy theo @prop:swhc-parallelizable, $n$ là một lũy thừa của $2$.
:::

## Phép dìm

Cho $M$ là một đa tạp trơn $n$ chiều, có thể không compact. Các lớp của $M$ nằm trong vành $\prod_i H^i(M)$ của các tổng hình thức của các lớp ở mọi bậc. Trong vành này, mỗi phần tử $w = 1 + u$, với $u$ nằm ở các bậc ít nhất là $1$, có nghịch đảo $\bar w = \sum_{j \geq 0} u^j$. Tổng này có nghĩa, vì $u^j$ không có phần nào ở bậc nhỏ hơn $j$. Các *lớp đối ngẫu* của $M$ là các phần $\bar w_i(M)$ của $\bar w(M) = w(TM)^{-1}$.

::: proposition prop:swhc-dual-classes (Các lớp đối ngẫu và phép dìm) {lean="none: Mathlib không có các lớp Stiefel-Whitney"}
Cho $M$ là một đa tạp trơn $n$ chiều, có thể không compact, và cho $f \colon M \to \mathbb{R}^{n+k}$ là một phép dìm, với $k \geq 0$. Gọi $\nu$ là phần bù trực giao của $df(TM)$ trong $M \times \mathbb{R}^{n+k}$. Khi đó $\nu$ là một phân thớ hạng $k$ với $TM \oplus \nu \cong \varepsilon^{n+k}$, và $w(\nu) = \bar w(M)$. Vậy $\bar w_i(M) = 0$ với $i > k$.
:::

Phân thớ $\nu$ đẳng cấu với thương của $M \times \mathbb{R}^{n+k}$ theo $df(TM)$. Với $k = 0$, nó là phân thớ không, và khi đó $\bar w(M) = 1$.

::: proof
Theo @def:sie-immersion, $df_x$ là đơn ánh với mỗi $x$. Vậy $df \colon TM \to M \times \mathbb{R}^{n+k}$ là đơn ánh trên các thớ, và như trong chứng minh của @cor:swhc-sections, ảnh của nó là một phân thớ con hạng $n$. Theo @prop:clsp-metric, phân thớ bù $\nu$ của nó là một phân thớ hạng $k$, và $TM \oplus \nu \cong \varepsilon^{n+k}$. Theo @prop:clsp-bases, đa tạp $M$ paracompact và Hausdorff. Công thức Whitney cho $w(TM) \, w(\nu) = 1$, nên $w(\nu) = w(TM)^{-1}$. Vì $\nu$ có hạng $k$, các lớp của nó bằng $0$ ở trên bậc $k$.
:::

::: proposition prop:swhc-immersion (Các không gian xạ ảnh không dìm được) {lean="none: Mathlib không có các lớp Stiefel-Whitney"}
Cho $n = 2^r$ với $r \geq 1$. Khi đó $\mathbb{R}P^n$ không dìm được vào $\mathbb{R}^{2n-2}$.
:::

::: proof
Trong $H^*(\mathbb{R}P^n)$ ta có $(1 + a)^{2n} = 1 + a^{2n} = 1$, vì $2n$ là một lũy thừa của $2$ và $a^{n+1} = 0$. Vậy
$$ \bar w(\mathbb{R}P^n) = (1 + a)^{-(n+1)} = (1 + a)^{n-1} . $$
Ngoài ra $(1 + a)(1 + a + \cdots + a^{n-1}) = 1 + a^n = (1 + a)^n$, và $1 + a$ khả nghịch, nên $(1 + a)^{n-1} = 1 + a + \cdots + a^{n-1}$. Do đó $\bar w_{n-1}(\mathbb{R}P^n) = a^{n-1} \neq 0$. Theo @prop:swhc-dual-classes, một phép dìm vào $\mathbb{R}^{n+k}$ cần $k \geq n - 1$. Số chiều $2n - 2$ bằng $n + (n - 2)$.
:::

Ta phát biểu mà không chứng minh một định lý của Whitney: mỗi đa tạp trơn compact $n$ chiều với $n \geq 2$ dìm được vào $\mathbb{R}^{2n-1}$ [@milnorstasheff1974, Mục 4, tr. 50]. Vậy với $n = 2^r$, cận của định lý là chặt. Chẳng hạn, $\mathbb{R}P^4$ không dìm được vào $\mathbb{R}^6$, nhưng dìm được vào $\mathbb{R}^7$.

::: example ex:swhc-rp9 (Không gian có số chiều chín) {lean="none: Mathlib không có các lớp Stiefel-Whitney"}
Cho $n = 9$. Trong $H^*(\mathbb{R}P^9)$ ta có $(1 + a)^{16} = 1 + a^{16} = 1$. Vậy $\bar w(\mathbb{R}P^9) = (1 + a)^{-10} = (1 + a)^6 = (1 + a^2)^3 = 1 + a^2 + a^4 + a^6$. Vì $\bar w_6 \neq 0$, không gian $\mathbb{R}P^9$ không dìm được vào $\mathbb{R}^{9 + 5} = \mathbb{R}^{14}$. Mục 2.9 liệt kê các cận này với $n \leq 16$.
:::

::: check chk:swhc-projective

1. Hãy tính $w(T\mathbb{R}P^4)$ và $\bar w(\mathbb{R}P^4)$.
2. Vì sao @prop:swhc-division không nói rằng có một phép nhân như thế với $n = 4$?
3. Mặt cầu $S^n$ nhúng được vào $\mathbb{R}^{n+1}$. @prop:swhc-dual-classes nói gì về $w(TS^n)$?
:::
