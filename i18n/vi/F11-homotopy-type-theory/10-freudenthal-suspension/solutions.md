---
title: "Lời giải"
source: content/F11-homotopy-type-theory/10-freudenthal-suspension/solutions.md
source_hash: "716d19c6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:freu-opening

1. Nhóm $\mathbb{Z}$ tại mỗi ô, tức là $\pi_n(S^n) \cong \mathbb{Z}$ với $1 \le n \le 6$.
2. Từ $n = 2$ trở đi: dải này chứa $0$, rồi $\mathbb{Z}/2$ tại mỗi ô về sau. Quy luật chỉ bảo đảm điều đó từ $n = s + 2 = 4$ trở đi.
3. Không. Ở đây $k = 7$ và $2n - 2 = 6$. Nhóm này là $\mathbb{Z} \times \mathbb{Z}/12$, và nhóm tiếp theo khi đi xuống dọc theo dải, $\pi_8(S^5) \cong \mathbb{Z}/24$, thì khác.
:::

::: answer chk:freu-statement

1. Ta có $\sigma(0_{\mathbf{2}}) \equiv m_{0_{\mathbf{2}}} \bullet m_{0_{\mathbf{2}}}^{-1}$, và $\sigma_0 \equiv \iota_{m_{0_{\mathbf{2}}}}$ là luật nghịch đảo tại kinh tuyến này.
2. Luật nghịch đảo $\iota_p$ có được từ quy nạp đường trên $p$. Kinh tuyến $m_{x_0}$ là một hàm tạo đường chứ không phải là $\mathrm{refl}$, nên cả $m_{x_0}^{-1}$ lẫn phép nối đều không tính được tiếp.
3. Ở đây $n = 1$, nên $\pi_k(\sigma)$ là một song ánh với $0 \le k \le 2$, theo @cor:freu-suspension-groups. Tại $k = 3$, nó là toàn ánh.
:::

::: answer chk:freu-wedge

1. Tính $m$-liên thông của $B$ được dùng trong Bước 2, nơi nó làm cho $\mathrm{ev}_a$ là một ánh xạ $(n - 1)$-chặt cụt. Tính $n$-liên thông của $A$ được dùng trong Bước 3, để mở rộng từ $a_0$ ra toàn bộ $A$.
2. $Q(a_0) \equiv \sum_{k : \prod_{b} P(a_0, b)} \big(k(b_0) = f(a_0)\big)$, và ta mở rộng phần tử $(g, p^{-1})$.
3. Theo phần 2 của @cor:trnc-spheres, $S^2$ là $1$-liên thông và $S^3$ là $2$-liên thông. Vậy các giá trị của $P$ có thể là các $3$-kiểu.
:::

::: answer chk:freu-codes

1. Trong Bước 1, đích $\mathrm{Code}_{\mathrm{S}}(u \bullet m_{x_1})$ là một $2n$-kiểu. Trong Bước 2, khẳng định là một đường trong một $2n$-kiểu, và các đường như vậy tạo thành các $2n$-kiểu theo @prop:ntyp-cumulative.
2. Bước 3. Nó cần $X$ là $0$-liên thông, để $\hat x_0$ là $(-1)$-liên thông.
3. Kiểu $R(y) \equiv (\mathrm{N} = y) \to \mathcal{U}_i$ của các giá trị phụ thuộc vào $y$. Một họ có các giá trị trong một kiểu thay đổi cần đến quy nạp.
:::

::: answer chk:freu-proof

1. Cả hai đầu mút của $q : \mathrm{N} = \mathrm{S}$ đều là các điểm cố định, nên không áp dụng được quy nạp đường có gốc. Đường $q$ cũng không nhất thiết là một kinh tuyến.
2. Với $q$ cố định, khẳng định $d = c(q)$ là một đường trong $2n$-kiểu $\mathrm{Code}_{\mathrm{S}}(q)$. Vậy nó là một họ các $2n$-kiểu trên $\mathrm{Code}_{\mathrm{S}}(q)$, và áp dụng được quy nạp trên phép chặt cụt.
3. Chỉ dùng cạnh $f$, thông qua đường $H_1(x_1) : e(x_1, x_0) = \lvert (x_1, \beta_{x_1}) \rvert$.
:::

::: answer chk:freu-suspension

1. Vì $\Omega^2(\Omega Y) \equiv \Omega^3(Y)$ theo @def:pths-loops, và các tích trùng nhau theo phán đoán $\lambda_2(Y) :\equiv \lambda_1(\Omega Y)$.
2. Ở đây $n = 2$, nên $\pi_k(\sigma)$ là một đẳng cấu với $1 \le k \le 4$.
3. Hệ quả nói rằng $\pi_0(\sigma) : \lVert X \rVert_0 \to \pi_1(\Sigma X)$ là một song ánh. Cả hai bên đều tầm thường, vì $X$ là $3$-liên thông và $\Sigma X$ là $4$-liên thông.
:::

::: answer chk:freu-spheres

1. Phần 1 với $k := n$ cần $n \le 2n - 2$, tức là $n \ge 2$. Với $n = 1$, nó chỉ cho một toàn ánh $\pi_1(S^1) \to \pi_2(S^2)$.
2. Với $1 \le k \le 6$. Tại $k = 7$, nó là toàn ánh.
3. Đích cần chứng minh là kiểu rỗng, vốn là một mệnh đề. Vậy ta có thể dùng một đường $w : e(s_m) = s_n$ tồn tại thuần túy, và cặp $(e, w)$ bảo toàn điểm gốc.
:::

::: answer chk:freu-known

1. Từ $n = 7$ trở đi, vì $n \ge s + 2$.
2. Ở đây nó là $2$-liên thông: cách đánh số cổ điển cao hơn một.
3. Đường chéo $\pi_n(S^n) \cong \mathbb{Z}$, các nhóm tầm thường ở phía dưới đường chéo, hàng $n = 1$, và $\pi_3(S^2) \cong \mathbb{Z}$.
:::

## Bài tập

::: solution exr:freu-base-loop
Đặt $P(y, r) := \big(r \bullet r^{-1} = \mathrm{refl}\big)$ với $y : \Sigma X$ và $r : \mathrm{N} = y$. Nhờ quy nạp đường có gốc, chỉ cần cho $P(\mathrm{N}, \mathrm{refl})$. Ở đây $\mathrm{refl}^{-1} \equiv \mathrm{refl}$ và $\mathrm{refl} \bullet \mathrm{refl} \equiv \mathrm{refl}$, vì phép nối được định nghĩa bằng quy nạp trên đường thứ hai. Vậy $\mathrm{refl}$ là một phần tử của $P(\mathrm{N}, \mathrm{refl})$. Áp dụng kết quả cho $y := \mathrm{S}$ và $r := m_{x_0}$, ta được $\sigma(x_0) = \mathrm{refl}$.

Với $X := \mathbf{1}$, điểm gốc là $\star$. Nhờ quy nạp trên $x : \mathbf{1}$, chỉ cần cho một đường $\sigma(\star) = \mathrm{refl}$, và phần đầu cho đường đó. Vậy $\sigma$ đồng luân với ánh xạ hằng.
:::

::: solution exr:freu-s5
Theo phần 2 của @cor:trnc-spheres, $S^5$ là $4$-liên thông. Phần 1 của @thm:freu-spheres với $n = 5$ cho các đẳng cấu với $1 \le k \le 2 \cdot 5 - 2 = 8$ và một toàn ánh với $k = 9$. Đằng sau kết quả này là @thm:freu-freudenthal, vốn làm cho $\sigma$ là một ánh xạ $8$-liên thông, và @prop:hfib-connected-map, thông qua @cor:freu-suspension-groups.
:::

::: solution exr:freu-below
Theo phần 2 của @cor:trnc-spheres, $S^n$ là $(n - 1)$-liên thông. Vì $1 \le k \le n - 1$, phần 2 của @prop:scir-vanishing nói rằng $\pi_k(S^n)$ tầm thường.
:::

::: solution exr:freu-not-truncated
Với $n = 0$, một $(-1)$-kiểu là một mệnh đề. Nếu $\mathbf{2}$ là một mệnh đề, ta sẽ có $0_{\mathbf{2}} = 1_{\mathbf{2}}$, và điều đó sai.

Với $n = 1$, một $0$-kiểu là một tập hợp. Nếu $S^1$ là một tập hợp thì $\mathrm{base} = \mathrm{base}$ sẽ là một mệnh đề. Theo @thm:scir-loops, nó tương đương với $\mathbb{Z}$, và $0 \ne 1$ trong $\mathbb{Z}$.

Với $n \ge 2$, giả sử $S^n$ là một $(n - 1)$-kiểu. Khi đó $\pi_n(S^n)$ tầm thường theo phần 1 của @prop:scir-vanishing, vì $n > n - 1$. Nhưng phần 2 của @thm:freu-spheres cho $\pi_n(S^n) \cong \mathbb{Z}$, vốn có hai phần tử khác nhau.
:::

::: solution exr:freu-pi4-cyclic
Theo phần 1 của @cor:freu-dimension, $\pi_3(S^2) \cong \mathbb{Z}$, nên nó là nhóm cyclic với một phần tử sinh $a$. Phần 1 của @thm:freu-spheres với $n = 2$ và $k = 2n - 1 = 3$ nói rằng $\pi_3(\sigma) : \pi_3(S^2) \to \pi_4(S^3)$ là toàn ánh. Nó là một đồng cấu theo phần 5 của @prop:scir-groups. Mỗi phần tử của $\pi_4(S^3)$ là ảnh của một $a^z$ nào đó, nên nó bằng $\pi_3(\sigma)(a)^z$. Vậy $\pi_3(\sigma)(a)$ sinh ra $\pi_4(S^3)$.
:::

::: solution exr:freu-stem-one
Phần 1 của @thm:freu-spheres với $k := n + 1$ áp dụng được khi $n + 1 \le 2n - 2$, tức là khi $n \ge 3$. Vậy $\pi_{n+1}(S^n) \cong \pi_{n+2}(S^{n+1})$ với mỗi $n \ge 3$. Bằng quy nạp theo $n$, bắt đầu từ $n = 3$, $\pi_{n+1}(S^n) \cong \pi_4(S^3)$. Brunerie đã chứng minh $\pi_4(S^3) \cong \mathbb{Z}/2$ trong lý thuyết kiểu, nên nhóm này là $\mathbb{Z}/2$. Cuốn sách này trích dẫn kết quả đó mà không chứng minh.
:::

::: solution exr:freu-degree
Phần 2 của @thm:hits-suspension-loops cho một tương đương $(S^n \to_\bullet S^n) \simeq \Omega^n(S^n)$, với tính ngoại diên của hàm. Theo phần 3 của @lem:trnc-functor, phép chặt cụt của nó là một tương đương
$$ \lVert S^n \to_\bullet S^n \rVert_0 \simeq \lVert \Omega^n(S^n) \rVert_0 \equiv \pi_n(S^n) . $$
Phần 2 của @thm:freu-spheres cho một song ánh giữa $\pi_n(S^n)$ và $\mathbb{Z}$.
:::

::: solution exr:freu-truncations
Theo @thm:freu-freudenthal, ánh xạ $\sigma : X \to \Omega \Sigma X$ là $2n$-liên thông. Theo @cor:trnc-connected-truncation, ánh xạ $\lVert \sigma \rVert_{2n}$ là một tương đương.
:::

::: solution exr:freu-suspension-connected
Bước 1. Ta chỉ ra rằng $T_0 := \lVert \Sigma X \rVert_0$ co rút được, với tâm $\lvert \mathrm{N} \rvert_0$. Các đường trong tập hợp $T_0$ tạo thành các mệnh đề. Vậy nhờ quy nạp trên phép chặt cụt, chỉ cần cho $\lvert \mathrm{N} \rvert_0 = \lvert y \rvert_0$ với $y : \Sigma X$. Dùng quy nạp trên phép treo, lấy $\mathrm{refl}$ tại $\mathrm{N}$ và $\mathrm{ap}_{\lvert \cdot \rvert_0}(m_{x_0})$ tại $\mathrm{S}$. Các đường nằm trên các kinh tuyến tồn tại, vì họ này là một họ mệnh đề.

Bước 2. Theo @thm:freu-freudenthal và @lem:trnc-connected-lower, $\sigma$ là $n$-liên thông. Theo @cor:trnc-connected-truncation, $\lVert X \rVert_n \simeq \lVert \Omega \Sigma X \rVert_n$. Vế trái co rút được, nên $\Omega \Sigma X$ là $n$-liên thông.

Bước 3. Đặt $T := \lVert \Sigma X \rVert_{n+1}$ và $t_0 := \lvert \mathrm{N} \rvert_{n+1}$. Theo @cor:trnc-loops với $k = 1$, $(t_0 = t_0) \simeq \lVert \Omega \Sigma X \rVert_n$, và kiểu này co rút được theo Bước 2. Cho $t : T$. Tính co rút được là một mệnh đề, nên để chỉ ra rằng $t_0 = t$ co rút được, ta có thể dùng một đường $t_0 = t$ chỉ tồn tại thuần túy. Một đường như vậy tồn tại thuần túy: theo @lem:trnc-twice, $\lVert T \rVert_0 \simeq T_0$ co rút được, và @thm:trnc-paths biến $\lvert t_0 \rvert_0 = \lvert t \rvert_0$ thành $\lVert t_0 = t \rVert_{-1}$. Quy nạp đường trên đường đó đưa khẳng định về trường hợp $t \equiv t_0$, mà ta đã có. Vậy $T$ co rút được với tâm $t_0$, và $\Sigma X$ là $(n + 1)$-liên thông.
:::

::: solution exr:freu-false-bound
Luật hình vuông. Dùng quy nạp đường có gốc trên $\gamma$ với $a'$ tự do và trên $\delta$ với $b'$ tự do. Tại $\gamma \equiv \mathrm{refl}$ và $\delta \equiv \mathrm{refl}$, cả hai vế là $\mathrm{refl} \bullet \mathrm{refl} \equiv \mathrm{refl}$.

Bây giờ giả sử có $h$, $H_1$, $H_2$ và một đường $H_1(\mathrm{base})^{-1} \bullet H_2(\mathrm{base}) = \mathrm{refl}$. Đặt $w := H_1(\mathrm{base})$. Khi đó $H_2(\mathrm{base}) = w$. Theo @prop:pths-naturality cho đồng luân $H_1$ từ $h(-, \mathrm{base})$ tới $f$, và quy tắc tính $\mathrm{ap}_f(\mathrm{loop}) = \ell_0$,
$$ \mathrm{ap}_{h(-, \mathrm{base})}(\mathrm{loop}) = w \bullet \ell_0 \bullet w^{-1} , \qquad \mathrm{ap}_{h(\mathrm{base}, -)}(\mathrm{loop}) = w \bullet \ell_1 \bullet w^{-1} . $$
Đường thứ hai có được từ $H_2$ theo cùng cách. Luật hình vuông với $\gamma := \delta := \mathrm{loop}$ cho $w \ell_0 w^{-1} \bullet w \ell_1 w^{-1} = w \ell_1 w^{-1} \bullet w \ell_0 w^{-1}$. Giản ước $w$ bằng các luật grupoit, ta được $\ell_0 \bullet \ell_1 = \ell_1 \bullet \ell_0$.

Kiểu $\mathbf{2}$ có đẳng thức quyết định được, nên áp dụng được @thm:scir-bouquet. Phần 1 đưa $\ell_0 \bullet \ell_1$ tới từ rút gọn $0\,1$ và $\ell_1 \bullet \ell_0$ tới từ rút gọn $1\,0$. Hai từ này khác nhau, nên hai vòng khác nhau. Đây là một mâu thuẫn.

Đường tròn là $0$-liên thông, và $W_{\mathbf{2}}$ là một $1$-kiểu theo phần 2 của @thm:scir-bouquet. Với $n = m = 0$, họ hằng $P := W_{\mathbf{2}}$ là một họ các $(n + m + 1)$-kiểu. Nếu định lý đúng với $n + m + 1$ thay cho $n + m$, nó sẽ cho $h$, $H_1$, $H_2$ và đường tại góc với $p :\equiv \mathrm{refl}$. Những thứ này không tồn tại.
:::

::: solution exr:freu-not-injective
Theo phần 1 của @cor:freu-dimension, $\pi_3(S^2) \cong \mathbb{Z}$. Một đồng cấu $\varphi : \mathbb{Z} \to \mathbb{Z}/2$ thỏa mãn $\varphi(2) = \varphi(1) + \varphi(1) = 0$, và $2 \ne 0$ trong $\mathbb{Z}$. Vậy không đồng cấu $\pi_3(S^2) \to \pi_4(S^3)$ nào là đơn ánh, và nói riêng $\pi_3(\sigma)$ không phải là đơn ánh.

Với $n = 2$, miền các đẳng cấu kết thúc tại $k = 2n - 2 = 2$. Chỗ tiếp theo là $k = 3 = 2n - 1$, và ở đó $\pi_3(\sigma)$ không phải là một đẳng cấu. Vậy miền này không thể dài hơn.
:::

::: solution exr:freu-unit-type
Lấy tâm $\mathrm{N}$. Ta cho $K : \prod_{y : \Sigma \mathbf{1}} (\mathrm{N} = y)$ bằng quy nạp trên phép treo, với $K(\mathrm{N}) := \mathrm{refl}$ và $K(\mathrm{S}) := m_\star$. Ở phía trên $m_x$, ta cần một đường $\mathrm{transport}^{y \mapsto \mathrm{N} = y}(m_x, \mathrm{refl}) = m_\star$. Nhờ quy nạp trên $x : \mathbf{1}$, ta có thể lấy $x \equiv \star$. Theo phần 2 của @thm:pths-transport-paths, kết quả vận chuyển là $\mathrm{refl} \bullet m_\star$ theo phán đoán, và $\mathrm{lu}_{m_\star}$ nối nó với $m_\star$.

Vậy $\Omega(\Sigma \mathbf{1}, \mathrm{N})$ co rút được, theo @prop:ntyp-cumulative. Cho $g : \Omega(\Sigma \mathbf{1}) \to \mathbf{1}$ là ánh xạ hằng. Khi đó $g \circ \sigma \sim \mathrm{id}$ nhờ quy nạp trên $\mathbf{1}$, và $\sigma \circ g \sim \mathrm{id}$ vì hai phần tử bất kỳ của một kiểu co rút được đều bằng nhau. Vậy $\sigma$ là một tương đương.

Kiểu $\mathbf{1}$ là $n$-liên thông với mọi $n$. Vậy định lý nói rằng $\sigma$ là $2n$-liên thông với mọi $n \ge 0$. Điều này phù hợp với chứng minh trực tiếp, vì một tương đương có các thớ co rút được.
:::

::: solution exr:freu-zero-sphere
Theo @thm:eqvt-ap-equivalence và @thm:scir-loops, ánh xạ $z \mapsto \mathrm{ap}_\varphi(\mathrm{loop}^z)$ là một tương đương $\mathbb{Z} \simeq \Omega(\Sigma \mathbf{2}, \mathrm{N})$, trong đó $\varphi$ lấy từ @thm:hits-circle-suspension. Ta có $\sigma(0_{\mathbf{2}}) = \mathrm{refl} = \mathrm{ap}_\varphi(\mathrm{loop}^0)$ theo $\sigma_0$. Ngoài ra,
$$ \sigma(1_{\mathbf{2}}) \equiv m_{1_{\mathbf{2}}} \bullet m_{0_{\mathbf{2}}}^{-1} = \big(m_{0_{\mathbf{2}}} \bullet m_{1_{\mathbf{2}}}^{-1}\big)^{-1} = \mathrm{ap}_\varphi(\mathrm{loop})^{-1} = \mathrm{ap}_\varphi(\mathrm{loop}^{-1}) . $$
Các bước này dùng các luật grupoit, đường $\mathrm{ap}_\varphi(\mathrm{loop}) = m_{0_{\mathbf{2}}} \bullet m_{1_{\mathbf{2}}}^{-1}$, và @prop:pths-ap-laws cho nghịch đảo, với $\mathrm{loop}^{-1} \equiv \mathrm{loop}^{\mathrm{neg}(0)}$ theo @eq:scir-powers. Vậy các số nguyên là $0$ và $-1$.

Giả sử $\sigma$ là toàn ánh. Khi đó thớ trên $\mathrm{ap}_\varphi(\mathrm{loop}^1)$ có phần tử theo nghĩa tồn tại thuần túy. Đích $\mathbf{0}$ cần chứng minh là một mệnh đề, nên ta có thể lấy $x : \mathbf{2}$ với $\sigma(x) = \mathrm{ap}_\varphi(\mathrm{loop}^1)$. Với $x \equiv 0_{\mathbf{2}}$, điều này cho $0 = 1$ trong $\mathbb{Z}$, và với $x \equiv 1_{\mathbf{2}}$, nó cho $-1 = 1$. Cả hai đều sai.

Giả thiết $n \ge 0$ không được thỏa mãn: $\lVert \mathbf{2} \rVert_0 \simeq \mathbf{2}$ không co rút được, nên $\mathbf{2}$ chỉ là $(-1)$-liên thông. Một toàn ánh là một ánh xạ $(-1)$-liên thông, và $2n \ge -1$ cần $n \ge 0$. Vậy định lý sẽ cần $X$ là $0$-liên thông.
:::

::: solution exr:freu-extension-level
Bước 2 của chứng minh của @thm:freu-wedge-connectivity, bây giờ với $k := n + m + r$, làm cho $\mathrm{ev}_a$ là một ánh xạ $(n + r - 1)$-chặt cụt. Vậy mỗi $Q(a)$ là một $(n + r - 1)$-kiểu, tức là một $((n - 1) + r)$-kiểu. Ánh xạ $\hat a_0 : \mathbf{1} \to A$ là $(n - 1)$-liên thông. Theo phần 1 của @lem:trnc-precompose với $k := (n - 1) + r$, ánh xạ $\mathrm{pre}_{\hat a_0} : \prod_{a} Q(a) \to (\mathbf{1} \to Q(a_0))$ là $(r - 2)$-chặt cụt. Kiểu các mở rộng tương đương với thớ của ánh xạ này trên ánh xạ hằng nhận giá trị $(g, p^{-1})$, theo tính ngoại diên của hàm trên $\mathbf{1} \to Q(a_0)$. Vậy kiểu đó là một $(r - 2)$-kiểu.

Với $r = 0$, nó là một $(-2)$-kiểu, nên co rút được. Với $r = 1$, nó là một $(-1)$-kiểu, tức là một mệnh đề.

Để có một trường hợp rỗng, lấy $A := B := S^1$ với $n = m = 0$, họ $P := W_{\mathbf{2}}$ các $1$-kiểu, nên $r = 1$, và $f$, $g$ và $p :\equiv \mathrm{refl}$ như trong @exr:freu-false-bound. Một mở rộng sẽ cho $h$, $H_1$, $H_2$ và đường tại góc, như trong Bước 4 và Bước 5 của chứng minh. Theo @exr:freu-false-bound, những thứ này không tồn tại.
:::

::: solution exr:freu-stable-table
Bài kiểm thử `TestRanges` in ra các điểm cuối $0, 2, 4, 6, 8, 10, 12$ với $n = 1, \dots, 7$. Lấy các chỗ $(n, k)$ với $1 \le k \le 2n - 2$, $k \le 7$ và $n \le 5$. Có $2$ chỗ với $n = 2$, $4$ chỗ với $n = 3$, $6$ chỗ với $n = 4$, và $7$ chỗ với $n = 5$, vì ở đó $k = 8$ bị loại ra. Không có chỗ nào với $n = 1$. Vậy có $19$ chỗ, và bài kiểm thử `TestStablePlaces` thấy rằng hai nhóm trùng nhau tại mỗi chỗ đó. Bài kiểm thử `TestChanges` liệt kê các chỗ mà một dải thay đổi, và mỗi chỗ đó đều có $k \ge 2n - 1$. Mọi bài kiểm thử đều đạt trên máy kiểm thử của chúng tôi.

```go file=examples/F11/stable/stable.go region=agree
// StablePlaces returns the places (n, k) with 1 <= k <= 2n - 2 for which both pi_k(S^n) and pi_{k+1}(S^{n+1}) are
// in the table, and reports whether the two groups have the same name at each of them.
func StablePlaces() (places []Place, agree bool) {
    agree = true
    for n := 1; n < MaxN; n++ {
        for k := 1; k <= RangeEnd(n) && k < MaxK; k++ {
            places = append(places, Place{n, k})
            a, _ := Group(n, k)
            b, _ := Group(n+1, k+1)
            if a != b {
                agree = false
            }
        }
    }
    return places, agree
}
```
:::

::: solution exr:freu-lean-ranges
Cả hai khẳng định là số học tuyến tính trên $\mathbb{N}$, với phép trừ cắt cụt, và `omega` chứng minh chúng.

```lean
import Mathlib.Data.Nat.Notation

theorem range_diag (n : ℕ) (h : 2 ≤ n) : n ≤ 2 * n - 2 := by
  omega

theorem range_stem (s n : ℕ) (h : s + 2 ≤ n) : n + s ≤ 2 * n - 2 := by
  omega
```

Lời giải này đã được kiểm tra bằng Lean 4.36.0 và Mathlib trên máy kiểm thử của chúng tôi.
:::
