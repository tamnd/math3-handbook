---
title: Lời giải
source: content/F6-category-theory/02-functors/solutions.md
source_hash: "757b7f68"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fnt-functors
1. Nhóm $\{\pm 1\}$ là nhóm abel, nên nó là abel hóa của chính nó. Nhóm con hoán tử của $S_3$ là $A_3$, nên hàm tử cho ánh xạ $S_3/A_3 \to \{\pm 1\}$ gửi lớp kề của các chuyển vị đến $-1$. Ánh xạ này là một đẳng cấu.
2. Ánh xạ $n \mapsto 3n$ là một đồng cấu của $(\mathbb{Z}, +)$, nên nó gửi phần tử đơn vị $0$ đến $0$ và gửi một cái hợp thành $m + n$ đến $3m + 3n$. Nó là một hàm tử. Ánh xạ $n \mapsto n + 1$ gửi phần tử đơn vị $0$ đến $1$, không phải là phần tử đơn vị, nên nó không phải là một hàm tử.
3. Đường tròn và hình số tám liên thông đường, nên $\pi_0$ gửi mỗi không gian đó đến một tập có $1$ phần tử. Hai đường tròn rời nhau có $2$ thành phần liên thông đường. Các tập có $1$ và $2$ phần tử không đẳng cấu, nên theo @prop:fnt-preserves-iso các không gian này không đồng phôi.
:::

::: answer chk:fnt-contravariant
1. Ma trận của $T$ là ma trận có các hàng $(0, -1)$ và $(1, 0)$. Ma trận của $T'$ trong cơ sở đối ngẫu là ma trận chuyển vị của nó, có các hàng $(0, 1)$ và $(-1, 0)$. Vậy $T'$ là phép quay một góc vuông theo chiều ngược lại.
2. $f^{-1}(3\mathbb{Z}) = \{n : 2n \in 3\mathbb{Z}\} = 3\mathbb{Z}$, vì $3$ chia hết $2n$ khi và chỉ khi $3$ chia hết $n$. Ảnh thuận là $f(3\mathbb{Z}) = 6\mathbb{Z}$.
3. Một ánh xạ $h \colon \{0, 1\} \to Y$ chính là cặp $(h(0), h(1))$, nên $\operatorname{Hom}(\{0, 1\}, Y)$ song ánh với $Y \times Y$. Ánh xạ $h \mapsto g \circ h$ trở thành $(y_0, y_1) \mapsto (g(y_0), g(y_1))$.
:::

::: answer chk:fnt-full-faithful
1. Nó trung thành: hai đồng cấu vành có cùng ánh xạ cộng tính nền thì bằng nhau. Nó không đầy: $n \mapsto 2n$ là một đồng cấu $\mathbb{Z} \to \mathbb{Z}$ của các nhóm abel, nhưng nó không phải là một đồng cấu vành, vì nó gửi $1$ đến $2$.
2. Trong phạm trù của một tiền thứ tự, giữa hai vật có nhiều nhất một cấu xạ. Một ánh xạ đi từ một tập có nhiều nhất một phần tử luôn là đơn ánh.
3. Không. Abel hóa của $S_3$ là $S_3/A_3$. Ánh xạ đồng nhất của $S_3$ và phép liên hợp bởi $(1\,2)$ là hai đồng cấu $S_3 \to S_3$ khác nhau, và cả hai đều cảm sinh ánh xạ đồng nhất của $S_3/A_3$, vì một liên hợp của $g$ đồng dư với $g$ theo modulo nhóm con hoán tử.
:::

::: answer chk:fnt-actions
1. Cả hai hàm tử gửi vật duy nhất đến tập $G$. Với phép nhân trái, phần tử $g$ đi đến ánh xạ $x \mapsto gx$. Với phép liên hợp, nó đi đến ánh xạ $x \mapsto g x g^{-1}$.
2. Một tập $X$ cùng một ánh xạ $s \colon X \to X$ sao cho $s \circ s = 1_X$, tức là một tập cùng một phép đối hợp.
3. Phép nhúng $\{0, 1, 2\} \to \{0, 1, 2, 3, 4, 5\}$.
:::

::: answer chk:fnt-natural
1. Đường đi phía trên là $\mathcal{P}(f)(\eta_{\{1, 2\}}(1)) = f(\{1\}) = \{a\}$. Đường đi phía dưới là $\eta_{\{a\}}(f(1)) = \{a\}$. Hai đường đi cho cùng kết quả.
2. Có, với cả hai. Các ánh xạ đồng nhất cho $f \circ 1_X = 1_Y \circ f$. Với các ánh xạ $t_X \colon X \to \{\ast\}$, hàm tử hằng gửi $f$ đến ánh xạ đồng nhất của $\{\ast\}$, và $t_Y \circ f = t_X$, vì cả hai đều là ánh xạ đến một tập có một phần tử.
3. Định thức của ma trận là $2 - 1 = 1$, và $f(1) = 1$. Nếu rút gọn các phần tử trước, ta được cùng ma trận đó trên $\mathbb{Z}/5$, có định thức $2 \cdot 1 - 1 \cdot 1 = 1$. Cả hai đường đi đều cho $1 \in (\mathbb{Z}/5)^{\times}$.
:::

::: answer chk:fnt-functor-categories
1. Một vật là một tập $X$ cùng một phép đối hợp $s$, như trong @chk:fnt-actions. Một cấu xạ từ $(X, s)$ đến $(Y, t)$ là một ánh xạ $a \colon X \to Y$ với $a \circ s = t \circ a$.
2. Khi và chỉ khi $a_0$ và $a_1$ đều là song ánh, theo @thm:fnt-componentwise-iso.
3. $(H\alpha)_X = H(\alpha_X) \colon HF(X) \to HG(X)$. Với $f \colon X \to Y$, áp dụng $H$ vào hình vuông của $\alpha$: $HG(f) \circ H(\alpha_X) = H(G(f) \circ \alpha_X) = H(\alpha_Y \circ F(f)) = H(\alpha_Y) \circ HF(f)$.
:::

::: answer chk:fnt-cat
1. Một hàm tử $\mathsf{2} \to \mathsf{2}$ là một ánh xạ đơn điệu của $\{0 \le 1\}$, theo @exr:fnt-monotone. Có $3$ ánh xạ như vậy: hai ánh xạ hằng và ánh xạ đồng nhất. Ánh xạ đổi chỗ $0$ và $1$ không đơn điệu. Chỉ có ánh xạ đồng nhất là một đẳng cấu của $\mathsf{Cat}$.
2. $\operatorname{Hom}(f, g)(h) = 1_{\mathbb{N}} \circ h \circ f$, là ánh xạ $\{0\} \to \mathbb{N}$ với $0 \mapsto h(1) = 6$.
3. Có. Một cặp ánh xạ $f \colon X \to X'$ và $g \colon Y \to Y'$ đi đến $f \times g \colon X \times Y \to X' \times Y'$, $(x, y) \mapsto (f(x), g(y))$. Các luật đúng vì ánh xạ này tác động trên từng tọa độ.
:::

## Bài tập

::: solution exr:fnt-forget-faithful
Hai đồng cấu có cùng ánh xạ nền thì bằng nhau, nên $U$ là trung thành. Nó không đầy: ánh xạ của $\mathbb{Z}/2$ đổi chỗ $0$ và $1$ không phải là một đồng cấu, vì nó không giữ cố định $0$. Hai nhóm khác nhau có thể có cùng một tập nền: cả $\mathbb{Z}/4$ và $\mathbb{Z}/2 \times \mathbb{Z}/2$ đều có thể đặt trên tập $\{0, 1, 2, 3\}$. Vậy $U$ không đơn ánh trên các vật.
:::

::: solution exr:fnt-monotone
Một hàm tử $F \colon P \to Q$ là một ánh xạ trên các phần tử, và với $x \le y$ nó cho một cấu xạ $F(x) \to F(y)$, tức là $F(x) \le F(y)$. Vậy $F$ đơn điệu. Ngược lại, một ánh xạ đơn điệu gửi mỗi cấu xạ $x \le y$ đến cấu xạ duy nhất $F(x) \le F(y)$. Các luật đúng, vì $Q$ có nhiều nhất một cấu xạ giữa hai vật. Hàm tử là đầy khi và chỉ khi $F(x) \le F(y)$ kéo theo $x \le y$.
:::

::: solution exr:fnt-mod-two
Một đồng cấu $f \colon A \to B$ gửi $2a$ đến $2f(a)$, nên $f(2A) \subseteq 2B$, và $f$ cảm sinh $\bar f \colon A/2A \to B/2B$, $a + 2A \mapsto f(a) + 2B$. Ánh xạ đồng nhất cảm sinh ánh xạ đồng nhất, và $\overline{g \circ f} = \bar g \circ \bar f$, vì cả hai đều gửi $a + 2A$ đến $g(f(a)) + 2C$. Hàm tử gửi $\mathbb{Z}$ đến $\mathbb{Z}/2$. Trong $\mathbb{Z}/6$, $2A = \{0, 2, 4\}$, nên thương là $\mathbb{Z}/2$. Trong $\mathbb{Z}/2 \times \mathbb{Z}/4$, $2A = \{0\} \times \{0, 2\}$, nên thương là $\mathbb{Z}/2 \times \mathbb{Z}/2$.
:::

::: solution exr:fnt-identity-constant
Hàm tử đồng nhất gửi $1_X$ đến $1_X$ và $g \circ f$ đến $g \circ f$. Hàm tử hằng gửi mọi vật đến $D$ và mọi cấu xạ đến $1_D$. Khi đó $1_X \mapsto 1_D$, và $g \circ f \mapsto 1_D = 1_D \circ 1_D$. Nó trung thành khi và chỉ khi mỗi $\operatorname{Hom}(X, Y)$ của $\mathcal{C}$ có nhiều nhất một phần tử, vì toàn bộ $\operatorname{Hom}(X, Y)$ đi đến $1_D$. Vậy nó trung thành khi và chỉ khi $\mathcal{C}$ là một tiền thứ tự.
:::

::: solution exr:fnt-split-mono
Nếu $r \circ m = 1$ thì $F(r) \circ F(m) = F(1) = 1$, nên $F(m)$ là một đơn cấu chẻ. Bây giờ cho $F$ đầy đủ và trung thành, và cho $F(f) \colon F(X) \to F(Y)$ có nghịch đảo $h$. Vì $F$ đầy nên $h = F(g)$ với một $g \colon Y \to X$ nào đó. Khi đó $F(g \circ f) = h \circ F(f) = 1 = F(1_X)$, và vì $F$ trung thành nên $g \circ f = 1_X$. Tương tự, $f \circ g = 1_Y$. Vậy $f$ là một đẳng cấu.
:::

::: solution exr:fnt-pi0
Viết $[x]$ cho thành phần liên thông đường của $x$. Nếu $[x] = [x']$ thì có một đường $p$ từ $x$ đến $x'$, và $f \circ p$ là một đường từ $f(x)$ đến $f(x')$. Vậy $\pi_0(f)([x]) = [f(x)]$ được xác định tốt. Khi đó $\pi_0(1_X)[x] = [x]$ và $\pi_0(g \circ f)[x] = [g(f(x))] = \pi_0(g)(\pi_0(f)[x])$.

Mặt phẳng liên thông đường, nên $\pi_0(\mathbb{R}^2)$ có $1$ phần tử. Cho $L = \{\ell = 0\}$ với $\ell(x, y) = ax + by + c$ và $(a, b) \neq (0, 0)$. Hai nửa mặt phẳng $\{\ell > 0\}$ và $\{\ell < 0\}$ lồi, nên liên thông đường. Một đường đi từ nửa mặt phẳng này sang nửa mặt phẳng kia sẽ cho một hàm liên tục $\ell \circ p$ đổi dấu mà không có không điểm, trái với định lý giá trị trung gian. Vậy $\pi_0(\mathbb{R}^2 \setminus L)$ có $2$ phần tử, và hai không gian không đồng phôi, theo @prop:fnt-preserves-iso.
:::

::: solution exr:fnt-discrete
Các cấu xạ duy nhất của $\mathcal{I}$ là các cấu xạ đồng nhất, và hình vuông ứng với $1_i$ là $\alpha_i \circ 1 = 1 \circ \alpha_i$. Vậy mọi họ đều tự nhiên. Trong ví dụ, có $3^2 = 9$ ánh xạ $\{0, 1\} \to \{0, 1, 2\}$ và $2^1 = 2$ ánh xạ $\{0\} \to \{0, 1\}$, nên có $9 \cdot 2 = 18$ phép biến đổi tự nhiên.
:::

::: solution exr:fnt-singleton
Với $f \colon X \to Y$ và $x \in X$, ta có $\mathcal{P}(f)(\eta_X(x)) = f(\{x\}) = \{f(x)\} = \eta_Y(f(x))$. Một phép biến đổi tự nhiên $\mathcal{P} \Rightarrow 1_{\mathsf{Set}}$ sẽ có một thành phần $\mathcal{P}(\varnothing) \to \varnothing$. Nhưng $\mathcal{P}(\varnothing) = \{\varnothing\}$ có một phần tử, và không có ánh xạ nào từ một tập có một phần tử đến tập rỗng. Vậy thậm chí không có một họ ánh xạ nào, dù tự nhiên hay không.
:::

::: solution exr:fnt-ab-full
Một đồng cấu giữa các nhóm abel là cùng một thứ trong $\mathsf{Ab}$ và trong $\mathsf{Grp}$, nên phép nhúng là một song ánh trên mỗi tập hom: nó đầy đủ và trung thành. Vì cùng lý do đó, $\mathsf{CRing} \to \mathsf{Ring}$ đầy đủ và trung thành. Hàm tử quên $\mathsf{Ring} \to \mathsf{Ab}$ trung thành nhưng không đầy, theo @chk:fnt-full-faithful.
:::

::: solution exr:fnt-count-nats
1. Ở đây $G(u)$ là ánh xạ đồng nhất, nên điều kiện là $a_0 = a_1 \circ u$. Mỗi ánh xạ trong $4$ ánh xạ $a_1 \colon \{0, 1\} \to \{0, 1\}$ cho đúng một $a_0$. Liệt kê các giá trị theo thứ tự: $a_1 = (0, 1)$ cho $a_0 = (0, 0, 1)$; $a_1 = (1, 0)$ cho $a_0 = (1, 1, 0)$; $a_1 = (0, 0)$ cho $a_0 = (0, 0, 0)$; $a_1 = (1, 1)$ cho $a_0 = (1, 1, 1)$. Vậy có $4$ phép biến đổi tự nhiên.
2. Điều kiện là $u(a_0(x)) = a_1(u(x))$ với $x = 0, 1, 2$. Vậy $a_0(x)$ phải nằm trong $u^{-1}(a_1(u(x)))$, và $u^{-1}(0) = \{0, 1\}$ có $2$ phần tử còn $u^{-1}(1) = \{2\}$ có $1$ phần tử. Với $a_1 = (0, 1)$: có $2 \cdot 2 \cdot 1 = 4$ cách chọn $a_0$. Với $a_1 = (0, 0)$: $2 \cdot 2 \cdot 2 = 8$. Với $a_1 = (1, 1)$: $1$. Với $a_1 = (1, 0)$: $1 \cdot 1 \cdot 2 = 2$. Tổng là $4 + 8 + 1 + 2 = 15$.
3. Phép thử `TestSetNats` của gói dựng cả hai hàm tử thành các giá trị kiểu `SetFunctor` và kiểm tra rằng `SetNats(F, F)` bằng $15$ và `SetNats(F, G)` bằng $4$.
:::

::: solution exr:fnt-lean-iso
Viết lại vế trái thành ảnh của một cấu xạ hợp thành, giản ước cấu xạ hợp thành đó, và dùng luật đơn vị của hàm tử:

```lean
import Mathlib.CategoryTheory.Iso
open CategoryTheory

example {C D : Type*} [Category C] [Category D] (F : C ⥤ D) {X Y : C} (f : X ⟶ Y) [IsIso f] :
    F.map f ≫ F.map (inv f) = 𝟙 (F.obj X) := by
  rw [← F.map_comp, IsIso.hom_inv_id, F.map_id]

example {C D : Type*} [Category C] [Category D] (F : C ⥤ D) {X Y : C} (f : X ⟶ Y) [IsIso f] :
    F.map (inv f) ≫ F.map f = 𝟙 (F.obj Y) := by
  rw [← F.map_comp, IsIso.inv_hom_id, F.map_id]
```

Theo ký hiệu của cuốn sách, phát biểu thứ nhất là $F(f^{-1}) \circ F(f) = 1_{F(X)}$. Hai phát biểu cùng nhau nói rằng $F(f^{-1})$ là một nghịch đảo của $F(f)$, và đó chính là @prop:fnt-preserves-iso.
:::

::: solution exr:fnt-no-dual-fields
Đa thức $x^2 - 1$ có nhiều nhất $2$ nghiệm $1$ và $-1$ trong $K$. Vậy có nhiều nhất $3$ phần tử của $K$ bằng $0$ hoặc có bình phương bằng $1$, và một trường có nhiều hơn $3$ phần tử có một phần tử $c$ với $c \neq 0$ và $c^2 \neq 1$. Lấy $V = W = K$ và $T(x) = cx$, một đẳng cấu. Khi đó $T'(\psi) = c\psi$, và tính tự nhiên cho $\theta_V(v) = T'(\theta_V(Tv)) = c^2 \theta_V(v)$. Vậy $(c^2 - 1)\theta_V(v) = 0$, và $\theta_V = 0$, mâu thuẫn. Kích thước của $K$ được dùng để tìm $c$. Trong $\mathbb{F}_2$ và $\mathbb{F}_3$, mọi $c$ khác không đều có $c^2 = 1$, và lập luận này không dùng được.
:::

::: solution exr:fnt-mono-components
Cho $\beta, \gamma \colon H \Rightarrow F$ với $\alpha \circ \beta = \alpha \circ \gamma$. Phép hợp thành dọc được tính theo từng thành phần, nên $\alpha_X \circ \beta_X = \alpha_X \circ \gamma_X$ với mỗi $X$. Vì $\alpha_X$ là một đơn cấu nên $\beta_X = \gamma_X$, do đó $\beta = \gamma$. Đối ngẫu lại, nếu mỗi $\alpha_X$ là một toàn cấu thì $\beta \circ \alpha = \gamma \circ \alpha$ cho $\beta_X \circ \alpha_X = \gamma_X \circ \alpha_X$, nên $\beta_X = \gamma_X$, và $\alpha$ là một toàn cấu của $[\mathcal{C}, \mathcal{D}]$.
:::

::: solution exr:fnt-whiskering
1. $(K\alpha \circ \beta F)_X = K(\alpha_X) \circ \beta_{F(X)} = (\beta \ast \alpha)_X$. Hình vuông tự nhiên của $\beta$ ứng với cấu xạ $\alpha_X \colon F(X) \to G(X)$ của $\mathcal{D}$ nói rằng $K(\alpha_X) \circ \beta_{F(X)} = \beta_{G(X)} \circ H(\alpha_X)$, và đây chính là $(\beta G \circ H\alpha)_X$.
2. $K\alpha$ là tự nhiên theo @chk:fnt-functor-categories. $\beta F$ là tự nhiên, vì hình vuông của nó ứng với $f$ là hình vuông của $\beta$ ứng với $F(f)$. Một cái hợp thành dọc của các phép biến đổi tự nhiên là tự nhiên, nên $\beta \ast \alpha$ là tự nhiên.
3. Dùng các ký hiệu của @thm:fnt-interchange. Theo phần 1, và vì $K(\beta_X \circ \alpha_X) = K(\beta_X) \circ K(\alpha_X)$, vế trái là $K\beta \circ K\alpha \circ \delta F \circ \gamma F$. Lại theo phần 1, vế phải là $(K\beta \circ \delta G) \circ (J\alpha \circ \gamma F)$. Phần 1 áp dụng cho $\delta$ và $\alpha$ cho $K\alpha \circ \delta F = \delta G \circ J\alpha$, vì cả hai đều bằng $\delta \ast \alpha$. Vậy hai vế bằng nhau.
:::

::: solution exr:fnt-transpose-inverse
1. Với $A$ có các hàng $(a, b)$ và $(c, d)$, ta có $\det A = ad - bc$. Một đồng cấu vành $f$ cho $f(ad - bc) = f(a) f(d) - f(b) f(c) = \det f(A)$.
2. Viết $\sigma_R(A) = (A^{\mathsf T})^{-1}$. Khi đó $\sigma_R(AB) = (B^{\mathsf T} A^{\mathsf T})^{-1} = (A^{\mathsf T})^{-1} (B^{\mathsf T})^{-1} = \sigma_R(A) \sigma_R(B)$, nên $\sigma_R$ là một đồng cấu, và $\sigma_R \circ \sigma_R$ là ánh xạ đồng nhất, nên nó là một đẳng cấu. Một đồng cấu vành $f$ áp dụng vào các phần tử của ma trận thì giao hoán với phép chuyển vị, và $f(A) f(A^{-1}) = f(A A^{-1}) = 1$, nên nó giao hoán với phép lấy nghịch đảo. Vậy $f(\sigma_R(A)) = \sigma_S(f(A))$, và đây chính là tính tự nhiên.
3. Cho $A$ có các hàng $(1, 1)$ và $(0, 1)$, và $B$ có các hàng $(1, 0)$ và $(1, 1)$, bổ sung bằng ma trận đơn vị khi $n > 2$. Khi đó $AB$ có các hàng $(2, 1)$ và $(1, 1)$, còn $BA$ có các hàng $(1, 1)$ và $(1, 2)$. Vì $1 \neq 0$ trong $R$ nên $AB \neq BA$, và do đó $A^{\mathsf T} B^{\mathsf T} = (BA)^{\mathsf T} \neq (AB)^{\mathsf T}$. Vậy $A \mapsto A^{\mathsf T}$ không tôn trọng phép nhân.
:::

::: solution exr:fnt-identity-nats
1. Mỗi ánh xạ $a \mapsto na$ là một đồng cấu nhóm abel, và $f(na) = n f(a)$ với mọi đồng cấu $f$.
2. Đặt $n = \alpha_{\mathbb{Z}}(1)$. Với $a \in A$, gọi $h_a \colon \mathbb{Z} \to A$ là đồng cấu có $h_a(1) = a$. Tính tự nhiên ứng với $h_a$ cho $\alpha_A(a) = \alpha_A(h_a(1)) = h_a(\alpha_{\mathbb{Z}}(1)) = h_a(n) = na$.
3. Cùng lập luận đó, với $h_g \colon \mathbb{Z} \to G$, $1 \mapsto g$, cho $\alpha_G(g) = g^n$. Với $n \ge 2$, $(ab)^n = ab\,ab \cdots ab$ và $a^n b^n$ là hai từ rút gọn khác nhau của nhóm tự do sinh bởi $a$ và $b$. Với $n \le -1$, từ rút gọn $(ab)^n = (b^{-1} a^{-1})^{-n}$ bắt đầu bằng $b^{-1}$ còn $a^n b^n$ bắt đầu bằng $a^{-1}$. Vậy chỉ có $n = 0$ và $n = 1$ cho một đồng cấu của mọi nhóm, và cả hai đều cho phép biến đổi tự nhiên. Trong $S_3$, mọi phần tử có cấp $1$, $2$ hoặc $3$, nên $g^n$ chỉ phụ thuộc vào $n$ theo modulo $6$. Ánh xạ là một đồng cấu của $S_3$ khi và chỉ khi $n \equiv 0$ hoặc $n \equiv 1$ theo modulo $6$. Chẳng hạn, với $n = 2$, hai chuyển vị $s$, $t$ có $st$ cấp $3$ cho $(st)^2 \neq 1 = s^2 t^2$.
:::

::: solution exr:fnt-character-dual
1. Một đồng cấu $\varphi \colon A \to B$ cho $\widehat{\varphi} \colon \widehat{B} \to \widehat{A}$, $\chi \mapsto \chi \circ \varphi$. Đây là một đồng cấu đối với phép cộng theo từng điểm, $\widehat{1_A}$ là ánh xạ đồng nhất, và $\widehat{\psi \circ \varphi} = \widehat{\varphi} \circ \widehat{\psi}$, như đối với không gian đối ngẫu. Nhóm $\widehat{A}$ hữu hạn: một đặc trưng được xác định bởi các giá trị của nó trên một tập sinh hữu hạn, và mỗi giá trị nằm trong nhóm hữu hạn $\frac{1}{|A|}\mathbb{Z}/\mathbb{Z}$.
2. Viết $\kappa_A(a)(\chi) = \chi(a)$. Mỗi $\kappa_A$ là một đồng cấu. Với $\varphi \colon A \to B$, phép lấy mũ hai lần gửi $\Phi$ đến $\Phi \circ \widehat{\varphi}$, và $\kappa_A(a) \circ \widehat{\varphi}$ gửi $\chi$ đến $\chi(\varphi(a)) = \kappa_B(\varphi(a))(\chi)$. Đây chính là tính tự nhiên. Với $A = \mathbb{Z}/n$, một đặc trưng được xác định bởi $\chi(1)$, và giá trị này có thể là một phần tử bất kỳ của $\frac{1}{n}\mathbb{Z}/\mathbb{Z}$, nên $\widehat{A} \cong \mathbb{Z}/n$. Theo A3, Chương 8, một nhóm abel hữu hạn là tích của các nhóm cyclic, và phép lấy mũ của một tích hữu hạn là tích của các phép lấy mũ. Vậy $|\widehat{A}| = |A|$, và $|\widehat{\widehat{A}}| = |A|$. Nếu $a \neq 0$, một đặc trưng của một thừa số cyclic mà tại đó $a$ có tọa độ khác không cho một $\chi$ với $\chi(a) \neq 0$. Vậy $\kappa_A$ là đơn ánh, và do đó là song ánh.
3. Giả sử các $\theta_A \colon A \to \widehat{A}$ là các đẳng cấu với $\widehat{\varphi} \circ \theta_B \circ \varphi = \theta_A$ với mọi đẳng cấu $\varphi$. Lấy $A = B = \mathbb{Z}/5$ và $\varphi(x) = 2x$. Khi đó $\widehat{\varphi}(\chi) = 2\chi$, và $\theta_A(x) = 2\,\theta_A(2x) = 4\,\theta_A(x)$. Vậy $3\,\theta_A(x) = 0$. Mọi phần tử của $\widehat{\mathbb{Z}/5}$ có cấp $1$ hoặc $5$, nên $\theta_A(x) = 0$, mâu thuẫn.
:::

::: solution exr:fnt-center-category
1. Phép biến đổi đồng nhất nằm trong tâm, và cái hợp thành dọc của hai phần tử của tâm cũng nằm trong tâm, nên tâm là một vị nhóm. Cho $\alpha$ và $\beta$ nằm trong tâm, và viết $1$ cho phép biến đổi đồng nhất của $1_{\mathcal{C}}$. Các thành phần trong @def:fnt-horizontal cho $\alpha \ast 1 = \alpha = 1 \ast \alpha$. Bây giờ lấy mọi hàm tử trong @thm:fnt-interchange bằng $1_{\mathcal{C}}$. Khi đó $\alpha \circ \beta = (\alpha \circ 1) \ast (1 \circ \beta) = (\alpha \ast 1) \circ (1 \ast \beta) = \alpha \ast \beta$, và tương tự $\beta \circ \alpha = (1 \circ \alpha) \ast (\beta \circ 1) = (1 \ast \beta) \circ (\alpha \ast 1) = \alpha \ast \beta$. Vậy $\alpha \circ \beta = \beta \circ \alpha$.
2. Một phép biến đổi tự nhiên từ hàm tử đồng nhất của $\mathsf{B}G$ đến chính nó là một phần tử $c$ với $g c = c g$ với mọi $g \in G$, theo @ex:fnt-horizontal. Đó là các phần tử của tâm của $G$, và phép hợp thành là phép nhân.
3. Với $r \in R$, phép nhân với $r$ là $R$-tuyến tính trên mỗi môđun, vì $R$ giao hoán, và nó giao hoán với mọi ánh xạ $R$-tuyến tính. Vậy nó nằm trong tâm. Ngược lại, cho $\alpha$ nằm trong tâm và $r = \alpha_R(1)$. Với $m \in M$, ánh xạ $h_m \colon R \to M$, $s \mapsto sm$, là $R$-tuyến tính, và tính tự nhiên cho $\alpha_M(m) = h_m(\alpha_R(1)) = rm$. Các $r$ khác nhau cho các ánh xạ khác nhau trên $R$. Vậy tâm song ánh với $R$.
:::
