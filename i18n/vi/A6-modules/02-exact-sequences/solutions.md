---
title: Lời giải
source: content/A6-modules/02-exact-sequences/solutions.md
source_hash: "f13af8b3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:exsq-diagrams
1. Có. $f(1) = 2 \neq 0$, nên $f$ là đơn ánh, và $\operatorname{im} f = \{0, 2\} = \ker g$, vì $2x = 0$ trong $\mathbb{Z}/4$ khi và chỉ khi $x \in \{0, 2\}$.
2. Hạt nhân là tập các $x$ với $9 \mid 6x$, tức là $3 \mid x$, nên nó bằng $\{0, 3, 6\} \cong \mathbb{Z}/3$. Ảnh là $6\mathbb{Z}/9\mathbb{Z} = \{0, 3, 6\}$, nên đối hạt nhân là $\mathbb{Z}/3$.
3. Hình vuông giao hoán khi $b(2x) = 2 \cdot 3x$ với mọi $x$. Vậy $b(1) = 3$, và $b$ là phép nhân với $3$.
:::

::: answer chk:exsq-five
1. Giả thiết $a$ và $c$ là toàn ánh. Chứng minh $b$ là đơn ánh thì dùng giả thiết $a$ và $c$ là đơn ánh.
2. Đúng vậy. $c$ là toàn ánh, vì $cg = g'b$ là toàn ánh. Nếu $c(z) = 0$, ta viết $z = g(y)$. Khi đó $g'(b(y)) = 0$, nên $b(y) = f'(a(x)) = b(f(x))$ với một $x$ nào đó, do đó $y = f(x)$ và $z = g(f(x)) = 0$.
3. $a = 1$ có hạt nhân và đối hạt nhân bằng $0$. $b = 2$ trên $\mathbb{Z}$ có hạt nhân $0$ và đối hạt nhân $\mathbb{Z}/2$. $c: 0 \to \mathbb{Z}/2$ có hạt nhân $0$ và đối hạt nhân $\mathbb{Z}/2$.
:::

::: answer chk:exsq-snake
1. Vì $f'$ là đơn ánh.
2. Môđun ở giữa $\mathbb{Z}/2 \oplus \mathbb{Z}/2$ bị $2$ triệt tiêu, nên $b = 0$. Ở bước 3, $b(y) = 0$, nên $x = 0$ và $\delta(z) = 0$ với mọi $z$.
3. $d = \gcd(6, 4) = 2$, và dãy là $0 \to 0 \to 0 \to \mathbb{Z}/2 \xrightarrow{\delta} \mathbb{Z}/4 \xrightarrow{6} \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$.
:::

::: answer chk:exsq-split
1. Có. Đặt $s(x) = 4x$. Ánh xạ này xác định tốt, vì $3 \cdot 4 = 12 = 0$ trong $\mathbb{Z}/6$, và $g(s(1)) = 4 \bmod 3 = 1$.
2. Không. Một phép chẻ $s: \mathbb{Z}/2 \to \mathbb{Z}$ thỏa $2s(1) = s(0) = 0$, nên $s(1) = 0$, và khi đó $g(s(1)) = 0 \neq 1$.
3. $\mathbb{H} \cdot (0, 1)$. Mọi $(a, b)$ đều bằng $a(1, i) + (b - ai)(0, 1)$, và $a(1, i) = (0, c)$ buộc $a = 0$.
:::

::: answer chk:exsq-extensions
1. Với $e = 1$, ta có $5e = 5$, và $f(c) = 10c = 5$ trong $\mathbb{Z}/25$ nghĩa là $2c \equiv 1 \pmod 5$. Vậy $c = 3$.
2. Chỉ có một dãy như vậy, vì $f(1) = 2$ và $g(x) = x \bmod 2$ là bắt buộc, và bất biến của nó là $c = 1$. Vậy có $2$ lớp: lớp này và lớp chẻ ra.
3. $s(1) = (1, 0)$ thỏa $g(s(1)) = 1$ và $2s(1) = 0$, nên $s$ là một phép chẻ.
:::

::: answer chk:exsq-index
1. Phép nhân với $4$ trên $\mathbb{Z}/6$ có hạt nhân $\{0, 3\}$ và ảnh $\{0, 2, 4\}$, nên chỉ số của nó là $1$. Ánh xạ $\mathbb{Z}/3 \to \mathbb{Z}/6$ là đơn ánh với ảnh $\{0, 2, 4\}$, nên chỉ số của nó là $2 = 6/3$, đúng như @prop:exsq-index-endomorphism khẳng định.
2. Hạt nhân chứa $(2, -1)$ và mọi bội của nó, nên nó vô hạn, và chỉ số không xác định. Đối hạt nhân là $\mathbb{Z}/2$.
3. $\ker f = 0$. Đối hạt nhân là $\mathbb{Z}^2 / \langle (3, 1), (0, 2) \rangle$, có cấp $|\det| = 6$, và $(1, 0)$ có cấp $6$ trong nhóm này. Vậy $\operatorname{coker} f \cong \mathbb{Z}/6$ và $i(f) = 6$.
:::

::: answer chk:exsq-homology
1. $H_1 = \ker 2 = 0$ và $H_0 = \mathbb{Z}/2$.
2. $r_1 = 0$ và $r_2 = 1$, với hệ số Smith là $2$. Vậy $H_0 = \mathbb{Z}^2$, $H_1 = \mathbb{Z} \oplus \mathbb{Z}/2$, và $H_2 = \mathbb{Z}$, sinh bởi $e_2$.
3. Tính khớp nghĩa là $\ker d_k = \operatorname{im} d_{k+1}$ tại mỗi vị trí, nên mọi $H_k$ đều bằng $0$.
:::

## Bài tập

::: solution exr:exsq-z3-exact
Tại $\mathbb{Z}$ thứ nhất: $3n = 0$ buộc $n = 0$. Tại $\mathbb{Z}/3$: $g$ là toàn ánh. Ở giữa, $\operatorname{im} f = 3\mathbb{Z} = \ker g$. Dãy không chẻ ra: một phép chẻ $s: \mathbb{Z}/3 \to \mathbb{Z}$ thỏa $3s(1) = s(0) = 0$, nên $s(1) = 0$.
:::

::: solution exr:exsq-ker-coker
1. $\det A = 16 - 24 = -8 \neq 0$, nên $A$ là đơn ánh trên $\mathbb{Q}$ và $\ker A = 0$.
2. Ước chung lớn nhất của các phần tử là $2$, và tích của hai nhân tử bất biến là $|\det A| = 8$ (@prop:snf-minors). Vậy dạng chuẩn Smith là $\operatorname{diag}(2, 4)$, và đối hạt nhân là $\mathbb{Z}/2 \oplus \mathbb{Z}/4$.
3. Đối hạt nhân có $8 = |\det A|$ phần tử.
:::

::: solution exr:exsq-alternating
Gọi $K_j$ là ảnh của $V_{j-1} \to V_j$, với $K_1 = K_{n+1} = 0$. Các dãy $0 \to K_j \to V_j \to K_{j+1} \to 0$ là khớp, nên $\dim V_j = \dim K_j + \dim K_{j+1}$. Trong $\sum_j (-1)^j \dim V_j$, mỗi $\dim K_j$ với $2 \le j \le n$ xuất hiện hai lần với dấu ngược nhau, nên tổng bằng $0$.
:::

::: solution exr:exsq-commute
Hình vuông bên trái đòi hỏi $\beta \cdot 2x = 2 \cdot \alpha x$, nên $\beta = \alpha$. Hình vuông bên phải đòi hỏi $c(x \bmod 2) = \beta x \bmod 2$, nên $c$ là phép nhân với $\beta$ modulo $2$: ánh xạ đồng nhất khi $\beta$ lẻ và ánh xạ $0$ khi $\beta$ chẵn. Vậy biểu đồ giao hoán khi và chỉ khi $\alpha = \beta$ và $c = \beta \bmod 2$.
:::

::: solution exr:exsq-homology-small
$\det d_1 = -2 \neq 0$, nên $H_1 = \ker d_1 = 0$. Ước chung lớn nhất của các phần tử là $1$, nên dạng Smith là $\operatorname{diag}(1, 2)$ và $H_0 = \mathbb{Z}^2 / \operatorname{im} d_1 \cong \mathbb{Z}/2$.
:::

::: solution exr:exsq-not-split
$f$ và $g$ là $k[x]$-tuyến tính: $f(x \cdot a) = 0 = a x^2 = x f(a)$, và $g(xp) = 0 = x \cdot g(p)$. $f$ là đơn ánh, $g$ là toàn ánh, và $\operatorname{im} f = kx = \ker g$. Một phép chẻ $s$ sẽ phải thỏa $x s(1) = s(x \cdot 1) = s(0) = 0$. Các phần tử của $k[x]/(x^2)$ bị $x$ triệt tiêu là các phần tử của $kx$, nên $s(1) \in kx$ và $g(s(1)) = 0 \neq 1$. Xem như các $k$-môđun thì dãy chẻ ra, theo @prop:exsq-division-ring-splits, với $s(1) = 1$.
:::

::: solution exr:exsq-extension-pq
Cho $0 \to \mathbb{Z}/p \xrightarrow{f} E \xrightarrow{g} \mathbb{Z}/q \to 0$ là khớp, và cho $g(e) = 1$. Khi đó $g(qe) = 0$, nên $qe = f(c)$. Vì $q$ khả nghịch modulo $p$, có $a$ với $qa = -c$ trong $\mathbb{Z}/p$. Khi đó $e' = e + f(a)$ thỏa $g(e') = 1$ và $qe' = f(c + qa) = 0$. Vậy $s(j) = je'$ là một đồng cấu xác định tốt $\mathbb{Z}/q \to E$ với $gs = \mathrm{id}$. Chỉ có một lớp, là lớp chẻ ra, trong khi với $q = p$ thì có $p$ lớp.
:::

::: solution exr:exsq-snake-three
Ở đây $m = 6$, $n = 3$ và $d = 3$. Phép nhân với $3$ trên $\mathbb{Z}$ có hạt nhân $0$ và đối hạt nhân $\mathbb{Z}/3$. Trên $\mathbb{Z}/6$, hạt nhân của nó là $\{0, 2, 4\}$ và ảnh của nó là $\{0, 3\}$, nên đối hạt nhân của nó là $\mathbb{Z}/3$. Dãy là $0 \to 0 \to 0 \to \{0, 2, 4\} \xrightarrow{\delta} \mathbb{Z}/3 \xrightarrow{6} \mathbb{Z}/3 \to \mathbb{Z}/3 \to 0$, trong đó ánh xạ $6$ bằng $0$, nên $\delta$ là một đẳng cấu. Để tính $\delta(2)$: nâng $2$ lên $y = 2 \in \mathbb{Z}$; khi đó $b(y) = 6 = f'(1)$, nên $x = 1$ và $\delta(2) = 1 + 3\mathbb{Z}$.
:::

::: solution exr:exsq-index-matrix
$\det A = 6 \neq 0$, nên $\ker A = 0$. Các phần tử có ước chung lớn nhất là $1$, nên dạng Smith là $\operatorname{diag}(1, 6)$ và đối hạt nhân là $\mathbb{Z}/6$. Chỉ số bằng $6$.
:::

::: solution exr:exsq-four-lemma
1. Bốn bước của chứng minh phần 1 dùng tính khớp của hàng trên tại $A_2$ và $A_3$ và của hàng dưới tại $B_2$. Chúng cũng dùng việc $\delta$ và $\beta$ là đơn ánh và $\alpha$ là toàn ánh. Chúng không hề dùng $A_5$, $B_5$ hay $\varepsilon$.
2. Nếu các hàng $A_2 \to A_3 \to A_4 \to A_5$ và $B_2 \to B_3 \to B_4 \to B_5$ là khớp, $\beta$ và $\delta$ là toàn ánh và $\varepsilon$ là đơn ánh, thì $\gamma$ là toàn ánh.
3. Các hàng là khớp: hàng trên có $A_1 = A_4 = 0$, và ở hàng dưới $\ker 0 = \mathbb{Z} = \operatorname{im} 1$ và $\ker 1 = 0 = \operatorname{im} 0$. Hình vuông từ $A_2$ đến $B_3$ cho $\gamma \circ 1 = 0 \circ \beta = 0$, nên $\gamma = 0$, và ánh xạ này không phải là đơn ánh. Ở đây $\beta$ và $\delta: 0 \to \mathbb{Z}$ là đơn ánh, nhưng $\alpha: 0 \to \mathbb{Z}$ không phải là toàn ánh.
:::

::: solution exr:exsq-compute-homology
Cả hai tích đều bằng $0$; với mặt phẳng, $(-1, 1, 0)$ và $(1, -1, 0)$ trực giao với cả hai cột $(1, 1, -1)$ và $(1, 1, 1)$.

Mặt xuyến: $r_1 = 0$, và $d_2$ có hạng $1$ với dạng Smith $\operatorname{diag}(1, 0)$. Vậy $H_0 = \mathbb{Z}$, $H_1 = \mathbb{Z}^{3 - 0 - 1} = \mathbb{Z}^2$ và $H_2 = \mathbb{Z}^{2 - 1} = \mathbb{Z}$.

Mặt phẳng: $d_1$ có hạng $1$ và hệ số Smith là $1$. Các định thức con cấp $2 \times 2$ của $d_2$ là $0$, $2$ và $2$, nên dạng Smith của nó là $\operatorname{diag}(1, 2)$ và $r_2 = 2$. Vậy $H_0 = \mathbb{Z}^{2 - 1} = \mathbb{Z}$, $H_1 = \mathbb{Z}^{3 - 1 - 2} \oplus \mathbb{Z}/2 = \mathbb{Z}/2$, và $H_2 = \mathbb{Z}^{2 - 2} = 0$. Đây là các giá trị mà `TestHomology` kiểm tra.
:::

::: solution exr:exsq-lean-exact
Mở định nghĩa `Function.Exact` bằng `intro y`. Khi đó mục tiêu là `(y : ZMod 3) = 0 ↔ y ∈ Set.range (fun n => 3 * n)`. Viết lại cả hai vế, để mục tiêu nói rằng $3 \mid y$ khi và chỉ khi $y = 3c$ với một $c$ nào đó, rồi chứng minh mỗi chiều từ phần tử chứng $c$.

```lean
example : Function.Exact (fun n : ℤ => 3 * n) (fun n : ℤ => (n : ZMod 3)) := by
  intro y
  rw [ZMod.intCast_zmod_eq_zero_iff_dvd, Set.mem_range]
  constructor
  · rintro ⟨c, rfl⟩
    exact ⟨c, by norm_num⟩
  · rintro ⟨c, rfl⟩
    exact ⟨c, by norm_num⟩
```
:::

::: solution exr:exsq-five-onto
Cho $u \in B_3$. Vì $\delta$ là toàn ánh, $g_3(u) = \delta(v)$ với một $v \in A_4$ nào đó. Khi đó $\varepsilon(f_4(v)) = g_4(\delta(v)) = g_4(g_3(u)) = 0$, và $\varepsilon$ là đơn ánh, nên $f_4(v) = 0$ và $v = f_3(w)$ với một $w \in A_3$ nào đó. Bây giờ $g_3(u - \gamma(w)) = \delta(v) - \delta(f_3(w)) = 0$, nên $u - \gamma(w) = g_2(t)$ với một $t \in B_2$ nào đó, và $t = \beta(s)$ vì $\beta$ là toàn ánh. Khi đó $\gamma(f_2(s)) = g_2(\beta(s)) = u - \gamma(w)$, nên $u = \gamma(w + f_2(s))$.
:::

::: solution exr:exsq-snake-ends
Tại $\ker b$: ánh xạ hợp $\ker a \to \ker b \to \ker c$ là $gf = 0$. Nếu $y \in \ker b$ và $g(y) = 0$, thì $y = f(x)$, và $f'(a(x)) = b(f(x)) = 0$, nên $a(x) = 0$ vì $f'$ là đơn ánh. Tại $\operatorname{coker} b$: $\bar g' \bar f' = 0$ vì $g'f' = 0$. Nếu $\bar g'$ gửi lớp của $y'$ về $0$, thì $g'(y') = c(z)$ với một $z = g(y)$ nào đó, vì $g$ là toàn ánh. Do đó $g'(y' - b(y)) = 0$, $y' - b(y) = f'(x')$, và lớp của $y'$ là ảnh qua $\bar f'$ của lớp của $x'$. Ánh xạ $\ker a \to \ker b$ là một thu hẹp của $f$, nên nó là đơn ánh khi $f$ là đơn ánh. Nếu $g'$ là toàn ánh, mọi lớp trong $\operatorname{coker} c$ đều là lớp của một $g'(y')$ nào đó, nên $\bar g'$ là toàn ánh.
:::

::: solution exr:exsq-extensions-z4
Cho $g(e) = 1$. Khi đó $4e \in \ker g$, nên $4e = f(c)$ với $c \in \mathbb{Z}/2$, và $c$ không đổi khi thay $e$ bằng $e + f(a)$, vì $4f(a) = f(4a) = 0$. Chứng minh của @prop:exsq-zp-extensions, với $4$ thay cho $p$ ở bước thứ hai và bước thứ ba, cho thấy hai mở rộng là tương đương khi và chỉ khi chúng có cùng $c$. Với $c = 0$, ánh xạ $s(j) = je$ làm dãy chẻ ra, và $E \cong \mathbb{Z}/2 \oplus \mathbb{Z}/4$. Với $c = 1$, phần tử $4e = f(1)$ có cấp $2$, nên $e$ có cấp $8 = |E|$, và $E \cong \mathbb{Z}/8$ với $f(1) = 4$ và $g(x) = x \bmod 4$. Vậy có $2$ lớp.
:::

::: solution exr:exsq-index-det
1. Theo @thm:snf-smith, có $P$, $Q$ với nghịch đảo nguyên và $PAQ = D = \operatorname{diag}(d_1, \dots, d_n)$. Khi đó $\det P, \det Q = \pm 1$, nên $\prod d_i = \pm \det A \neq 0$. $D$ là đơn ánh, nên $A = P^{-1} D Q^{-1}$ cũng vậy. Các ánh xạ $P$ và $Q$ là các đẳng cấu của $\mathbb{Z}^n$, nên $\mathbb{Z}^n / A\mathbb{Z}^n \cong \mathbb{Z}^n / D\mathbb{Z}^n = \bigoplus \mathbb{Z}/d_i$, có cấp $|\prod d_i| = |\det A|$.
2. $i(A) = |\det A| / 1$.
3. $AB$ cũng có $\det \neq 0$, nên $|\det AB| = i(AB) = i(A) \, i(B) = |\det A| \, |\det B|$.
:::

::: solution exr:exsq-three-by-three
1. Gọi $v_j: B_j \to C_j$ là các ánh xạ cột. Chúng là toàn ánh, với hạt nhân là ảnh của $A_j$. Bổ đề con rắn cho ánh xạ từ hàng $B$ đến hàng $C$ cho dãy khớp $0 \to \ker v_1 \to \ker v_2 \to \ker v_3 \to \operatorname{coker} v_1 = 0$. Các ánh xạ $\ker v_j \to \ker v_{j+1}$ là thu hẹp của $B_j \to B_{j+1}$, và các hình vuông giữa hàng $A$ và hàng $B$ giao hoán, nên qua $A_j \cong \ker v_j$ chúng chính là các ánh xạ của hàng $A$. Vậy hàng $A$ là khớp ngắn.
2. $C_2 \to C_3$ là toàn ánh, vì $B_2 \to B_3 \to C_3$ là toàn ánh và bằng $B_2 \to C_2 \to C_3$. Ánh xạ hợp thành $C_1 \to C_3$ bằng $0$, vì mọi phần tử của $C_1$ đều đến từ $B_1$ và $B_1 \to B_3$ bằng $0$. Tính đơn ánh: cho $z = v_1(b)$ có ảnh bằng $0$ trong $C_2$. Ảnh $b_2$ của $b$ trong $B_2$ thỏa $v_2(b_2) = 0$, nên nó đến từ một $a_2 \in A_2$. Ảnh của $a_2$ trong $A_3$ có ảnh bằng $0$ trong $B_3$, và $A_3 \to B_3$ là đơn ánh, nên $a_2$ đến từ một $a_1 \in A_1$. Khi đó $a_1$ và $b$ có cùng ảnh trong $B_2$, và $B_1 \to B_2$ là đơn ánh, nên $b$ đến từ $a_1$ và $z = 0$. Tính khớp tại $C_2$: cho $z_2 = v_2(b_2)$ có ảnh bằng $0$ trong $C_3$. Ảnh của $b_2$ trong $B_3$ đến từ một $a_3 \in A_3$, và $a_3$ đến từ một $a_2 \in A_2$. Khi đó $b_2$ trừ đi ảnh của $a_2$ có ảnh bằng $0$ trong $B_3$, nên nó đến từ một $b_1 \in B_1$, và $z_2$ là ảnh của $v_1(b_1)$.
:::

::: solution exr:exsq-mod-two
1. Mỗi $C_k$ là tự do, nên $2: C_k \to C_k$ là đơn ánh, và đối hạt nhân của nó là $C_k / 2C_k$. Đây là một ánh xạ xích vì $d(2x) = 2d(x)$, và $d$ cảm sinh các ánh xạ biên của $C/2C$.
2. Trong dãy khớp dài $H_k(C) \xrightarrow{2} H_k(C) \to H_k(C/2C) \xrightarrow{\delta} H_{k-1}(C) \xrightarrow{2} H_{k-1}(C)$, các ánh xạ $2$ được cảm sinh bởi phép nhân với $2$. Ánh xạ $H_k(C) \to H_k(C/2C)$ có hạt nhân $2H_k(C)$, và $\delta$ có ảnh $H_{k-1}(C)[2]$, tức là hạt nhân của $2$. Từ đó ta được các dãy khớp ngắn.
3. Với $H_0 = \mathbb{Z}$, $H_1 = \mathbb{Z}/2$ và $H_2 = 0$: ở bậc $0$ ta có $\mathbb{Z}/2$ và $0$; ở bậc $1$ ta có $\mathbb{Z}/2$ và $\mathbb{Z}[2] = 0$; ở bậc $2$ ta có $0$ và $(\mathbb{Z}/2)[2] = \mathbb{Z}/2$. Vậy mỗi $H_k(C/2C)$ có số chiều $1$. Modulo $2$, cả $d_1 = \begin{pmatrix} 1 & 1 & 0 \\ 1 & 1 & 0 \end{pmatrix}$ và $d_2 = \begin{pmatrix} 1 & 1 \\ 1 & 1 \\ 1 & 1 \end{pmatrix}$ đều có hạng $1$, nên các số chiều là $2 - 1 = 1$, $3 - 1 - 1 = 1$ và $2 - 1 = 1$.
:::
