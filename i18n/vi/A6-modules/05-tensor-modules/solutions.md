---
title: Lời giải
source: content/A6-modules/05-tensor-modules/solutions.md
source_hash: "b06f385c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tnsm-balanced
1. Không. Thay đổi $a$ một lượng $4$ làm $ab$ thay đổi một lượng $4b$, mà lượng này không nhất thiết là bội của $3$. Với $b = 1$, hai đại diện $a = 1$ và $a = 5$ của cùng một lớp cho $1$ và $5 \equiv 2$ theo môđun $3$.
2. Một ánh xạ cân bằng có $\beta(0, n) = 0$, nhưng $0 + 1 = 1 \neq 0$. Ánh xạ $5mn$ cộng tính theo từng biến, và trên $\mathbb{Z}$ điều này là đủ (trường hợp 3 của @ex:tnsm-balanced).
3. Tích $xy$ cộng tính theo $x$ và theo $y$, và $(xB)y = x(By)$ theo luật kết hợp của phép nhân ma trận.
4. Đặt $g = \beta(1, 1)$, để $\beta(a, b) = ab\, g$. Khi đó $2g = \beta(2, 1) = \beta(0, 1) = 0$ và $3g = \beta(1, 3) = \beta(1, 0) = 0$, nên $g = 3g - 2g = 0$.
:::

::: answer chk:tnsm-construction
1. Quan hệ loại thứ hai với $m = 1$ và $n = n' = 0$ là $[1, 0 + 0] - [1, 0] - [1, 0] = -[1, 0]$. Vậy $[1, 0] = -\bigl([1, 0 + 0] - [1, 0] - [1, 0]\bigr)$.
2. Các quan hệ cho $(-m) \otimes n' = -(m \otimes n')$ và $m \otimes (-n) = -(m \otimes n)$. Vậy $(-m) \otimes (-n) = -(m \otimes (-n)) = -(-(m \otimes n)) = m \otimes n$.
3. Mỗi tensor thuần có dạng $a \otimes b = ab\,(1 \otimes 1)$. Ở đây $3(1 \otimes 1) = 3 \otimes 1 = 0$ và $5(1 \otimes 1) = 1 \otimes 5 = 0$, nên $1 \otimes 1 = 2 \cdot 3(1 \otimes 1) - 5(1 \otimes 1) = 0$.
4. $4 \otimes 5 \mapsto 4 \cdot 5 = 20 \equiv 2$ trong $\mathbb{Z}/6$.
:::

::: answer chk:tnsm-over-z
1. $\mathbb{Z}/6 \otimes \mathbb{Z}/15 \cong \mathbb{Z}/3$, và $2 \otimes 5 \mapsto 10 \equiv 1$, phần tử này có cấp $3$.
2. $\mathbb{Q} \otimes \mathbb{Z} \cong \mathbb{Q}$ theo @prop:tnsm-unit. Cùng với @prop:tnsm-direct-sums và @prop:tnsm-q-torsion, $\mathbb{Q} \otimes (\mathbb{Z} \oplus \mathbb{Z}/5) \cong \mathbb{Q} \oplus 0 = \mathbb{Q}$.
3. Lấy $R = \mathbb{Z}[x]$, $I = (x)$ và $M = \mathbb{Z}[x]/(x - 2)$. Phép thế giá trị tại $2$ cho $M \cong \mathbb{Z}$, và $x$ tác động lên $M$ như phép nhân với $2$. Vậy $IM = xM$ đi đến $2\mathbb{Z}$, và $M/IM \cong \mathbb{Z}/2$. Tương tự, $R/(I + J) = \mathbb{Z}[x]/(x, x - 2) = \mathbb{Z}[x]/(x, 2) \cong \mathbb{Z}/2$.
4. $\gcd(2, 6) = 2$ và $\gcd(4, 6) = 2$, nên các nhân tử bất biến là $2, 2$.
:::

::: answer chk:tnsm-right-exact
1. Theo @prop:tnsm-unit và @prop:tnsm-cyclic-groups, dãy trở thành $\mathbb{Z}/3 \xrightarrow{3} \mathbb{Z}/3 \to \mathbb{Z}/3 \to 0$. Phép nhân với $3$ trên $\mathbb{Z}/3$ là ánh xạ không, và ánh xạ thứ hai là một đẳng cấu. Dãy này khớp, nhưng khi thêm $0 \to$ vào đầu thì nó không khớp tại số hạng đầu tiên, vì ánh xạ không không phải là đơn ánh.
2. Nó trở thành $\mathbb{Z}/2 \xrightarrow{3} \mathbb{Z}/2 \to \mathbb{Z}/3 \otimes \mathbb{Z}/2 = 0 \to 0$. Phép nhân với $3$ trên $\mathbb{Z}/2$ là ánh xạ đồng nhất, nên $0 \to \mathbb{Z}/2 \to \mathbb{Z}/2 \to 0 \to 0$ khớp.
3. $(1, 2) \otimes (3, 1) = 3\, e_1 \otimes f_1 + e_1 \otimes f_2 + 6\, e_2 \otimes f_1 + 2\, e_2 \otimes f_2$.
4. $\mathbb{Z} \otimes \mathbb{Z}/6 \oplus \mathbb{Z}/3 \otimes \mathbb{Z}/6 \cong \mathbb{Z}/6 \oplus \mathbb{Z}/3$.
:::

::: answer chk:tnsm-scalars
1. Trên $\mathbb{Q}$: $0 \oplus \mathbb{Q} = \mathbb{Q}$, theo @prop:tnsm-q-torsion. Trên $\mathbb{F}_3$: $\mathbb{Z}/\gcd(3, 6) \oplus \mathbb{F}_3 \cong \mathbb{F}_3^2$.
2. Định thức là $4 - 6 = -2$, nên phép đổi vành cơ sở khả nghịch khi và chỉ khi $p \neq 2$.
3. Với $a + bi \mapsto (a + 2b, a - 2b)$, ta có $2 + i \mapsto (4, 0)$ và $2 - i \mapsto (0, 4)$. Tích của chúng là $(0, 0)$, và quả thật $(2 + i)(2 - i) = 5 = 0$ trong $\mathbb{Z}[i]/(5)$.
:::

::: answer chk:tnsm-algebras
1. Các phép nhúng $\mathbb{Q} \to \mathbb{Q}[x]$ và $\mathbb{Z}[x] \to \mathbb{Q}[x]$ cho, theo phần 3 của @thm:tnsm-algebra, một đồng cấu vành $h$ với $h(q \otimes p) = qp$. Các phần tử $1 \otimes x^j$ là một cơ sở của $\mathbb{Q} \otimes \mathbb{Z}[x]$ trên $\mathbb{Q}$ (@thm:tnsm-free), và chúng đi đến cơ sở $x^j$ của $\mathbb{Q}[x]$. Vậy $h$ là một đẳng cấu, như trong nhận xét cuối của @ex:tnsm-polynomials.
2. Hàng là $(2 - 1) \cdot 2 + 1 = 3$ và cột là $(1 - 1) \cdot 2 + 2 = 2$, nên $\kappa(E_{21} \otimes E_{12}) = E_{32}$.
3. $\psi(i \otimes 1 - 1 \otimes i) = (i, i) - (i, -i) = (0, 2i)$ và $\psi(i \otimes 1 + 1 \otimes i) = (2i, 0)$. Tích là $(0 \cdot 2i, 2i \cdot 0) = (0, 0)$.
:::

::: answer chk:tnsm-fields
1. Ở đây $f = x^2 + 1$ không có nghiệm thực, nên nó bất khả quy trên $\mathbb{R}$, và $\mathbb{Q}(i) \otimes_{\mathbb{Q}} \mathbb{R} \cong \mathbb{R}[x]/(x^2 + 1) \cong \mathbb{C}$, một trường.
2. Nếu $(a + b\sqrt 3)^2 = 2$ với $a$ và $b$ hữu tỉ, thì $2ab = 0$ và $a^2 + 3b^2 = 2$, nhưng cả $a = 0$ lẫn $b = 0$ đều không thỏa mãn. Vậy $x^2 - 2$ bất khả quy trên $\mathbb{Q}(\sqrt 3)$, và tích tensor là một trường theo @thm:tnsm-fields. Trong một trường, $e^2 = e$ cho $e(e - 1) = 0$, nên $e = 0$ hoặc $e = 1$.
3. Với $s = -1$ các nghiệm là $\gamma_{ij} = \alpha_i - \alpha_j$, và $\gamma_{ii} = 0$ với mỗi giá trị trong $m \geq 2$ giá trị của $i$. Vậy $0$ là một nghiệm bội của $h$.
:::

## Bài tập

::: solution exr:tnsm-cyclic-pairs
1. Theo @prop:tnsm-cyclic-groups: $\mathbb{Z}/4$, $0$ và $\mathbb{Z}/5$.
2. $3 \otimes 5 \mapsto 15 \equiv 3$ trong $\mathbb{Z}/4$, có cấp $4$.
3. Tensor $a \otimes b$ bằng $0$ khi $4 \mid ab$. Nếu $a \in \{0, 4\}$, cả $12$ giá trị của $b$ đều thỏa mãn; nếu $a \in \{2, 6\}$, $6$ giá trị chẵn của $b$ thỏa mãn; nếu $a$ lẻ, $3$ bội của $4$ thỏa mãn. Vậy có $2 \cdot 12 + 2 \cdot 6 + 4 \cdot 3 = 48$ tensor bằng $0$.
:::

::: solution exr:tnsm-q-qz
1. Mỗi phần tử $c/n + \mathbb{Z}$ của $\mathbb{Q}/\mathbb{Z}$ có $n(c/n + \mathbb{Z}) = 0$, nên $\mathbb{Q}/\mathbb{Z}$ là một nhóm xoắn, và @prop:tnsm-q-torsion cho $\mathbb{Q} \otimes \mathbb{Q}/\mathbb{Z} = 0$.
2. $\mathbb{Q} \otimes (\mathbb{Z}^2 \oplus \mathbb{Z}/7) \cong \mathbb{Q}^2$. Mỗi phần tử của $\mathbb{Q}/\mathbb{Z}$ bằng $7$ lần một phần tử, nên chứng minh của @prop:tnsm-q-torsion cho $\mathbb{Q}/\mathbb{Z} \otimes \mathbb{Z}/7 = 0$.
:::

::: solution exr:tnsm-reals
1. Theo bổ đề Zorn, $\mathbb{R}$ có một cơ sở $(b_\lambda)$ trên $\mathbb{Q}$, và cơ sở này vô hạn, vì $\mathbb{Q}^n$ đếm được. Khi đó $\mathbb{R} = \bigoplus_\lambda \mathbb{Q} b_\lambda$, nên @prop:tnsm-direct-sums và @prop:tnsm-unit cho $\mathbb{R} \otimes_{\mathbb{Q}} \mathbb{R} \cong \bigoplus_\lambda \mathbb{R}$, có số chiều vô hạn.
2. Vì $\sqrt 2$ vô tỉ, ta có thể chọn $b_1 = 1$ và $b_2 = \sqrt 2$. Các tensor $b_\lambda \otimes b_\mu$ là một cơ sở trên $\mathbb{Q}$ (@thm:tnsm-free), và $\sqrt 2 \otimes 1 = b_2 \otimes b_1$ và $1 \otimes \sqrt 2 = b_1 \otimes b_2$ là hai phần tử cơ sở khác nhau. Vô hướng $2$ nằm trong $\mathbb{Q}$, nên $2 \otimes 1 = 1 \otimes 2$.
:::

::: solution exr:tnsm-pure-tensor
1. Ma trận hệ số là $\begin{pmatrix} 2 & 3 \\ 4 & 6 \end{pmatrix} = \begin{pmatrix} 1 \\ 2 \end{pmatrix} \begin{pmatrix} 2 & 3 \end{pmatrix}$, nên tensor này là $(1, 2) \otimes (2, 3)$.
2. Ma trận hệ số của $x \otimes y$ là $xy^{\mathsf T}$, có định thức $0$. Ma trận $\begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$ có định thức $-1$.
3. Ma trận $2I_2$ có định thức $4 \neq 0$, nên tensor này không thuần. Ảnh của nó trong $(\mathbb{Z}/2)^2 \otimes (\mathbb{Z}/2)^2$ là $0 = 0 \otimes 0$.
:::

::: solution exr:tnsm-base-change-group
Trên $\mathbb{Q}$ phần xoắn biến mất, nên số chiều là $2$. Trên $\mathbb{F}_p$, $\mathbb{Z}/a$ cho $\mathbb{Z}/\gcd(p, a)$ và $\mathbb{Z}$ cho $\mathbb{F}_p$. Vậy số chiều là $1 + 1 + 2 = 4$ với $p = 2$, $0 + 1 + 2 = 3$ với $p = 3$ và $2$ với $p = 5$.
:::

::: solution exr:tnsm-poly-mod-n
1. Theo @thm:tnsm-quotient với $R = \mathbb{Z}$ và $I = n\mathbb{Z}$, $\mathbb{Z}/n \otimes \mathbb{Z}[x] \cong \mathbb{Z}[x]/n\mathbb{Z}[x]$, và việc rút gọn các hệ số cho $\mathbb{Z}[x]/n\mathbb{Z}[x] \cong (\mathbb{Z}/n)[x]$. Ánh xạ hợp $\bar r \otimes p \mapsto r\bar p$ có tính nhân trên các tensor thuần, nên nó là một đẳng cấu vành. Hoán đổi hai nhân tử bằng $a \otimes b \mapsto b \otimes a$.
2. Như trong @ex:tnsm-gaussian-mod-p, $A \otimes \mathbb{F}_p \cong \mathbb{F}_p[x]/(x^2 + x + 1)$. Với $p = 2$ đa thức không có nghiệm, nên vành là một trường có $4$ phần tử. Với $p = 3$, $x^2 + x + 1 = (x - 1)^2$, và lớp của $x - 1$ là một phần tử lũy linh khác không. Với $p = 7$, $x^2 + x + 1 = (x - 2)(x - 4)$, và vành là $\mathbb{F}_7 \times \mathbb{F}_7$ qua $a + b\bar x \mapsto (a + 2b, a + 4b)$. Các phần tử lũy đẳng là $e = 2 + 3\bar x \mapsto (1, 0)$ và $1 - e = 6 + 4\bar x \mapsto (0, 1)$.
:::

::: solution exr:tnsm-groups-two
1. Các ƯCLN là $\gcd(6, 4) = 2$, $\gcd(6, 24) = 6$, $\gcd(36, 4) = 4$ và $\gcd(36, 24) = 12$. Các số mũ của $2$ là $2, 2, 1, 1$ và các số mũ của $3$ là $1, 1$, nên các nhân tử bất biến là $2, 2, 12, 12$, và cấp là $2 \cdot 6 \cdot 4 \cdot 12 = 576$. Phép thử `TestExercises` của `examples/A6/tensor` kiểm tra các số này.
2. Nếu một số nguyên tố $p$ chia hết $|A|$ và $|B|$, thì nó chia hết các nhân tử bất biến lớn nhất $a_s$ và $b_t$, và $\mathbb{Z}/\gcd(a_s, b_t) \neq 0$ là một hạng tử trực tiếp. Nếu các cấp nguyên tố cùng nhau, thì mỗi $\gcd(a_i, b_j)$ bằng $1$.
3. $\mathbb{Z}/n \otimes \mathbb{Z}/n \cong \mathbb{Z}/n$. Với $A = \mathbb{Z}/2 \oplus \mathbb{Z}/2$, $A \otimes A \cong (\mathbb{Z}/2)^4$.
:::

::: solution exr:tnsm-qi-qi
1. Trên $\mathbb{Q}(i)$, $x^2 + 1 = (x - i)(x + i)$, nên @thm:tnsm-fields cho $\mathbb{Q}(i) \otimes \mathbb{Q}(i) \cong \mathbb{Q}(i) \times \mathbb{Q}(i)$ qua $a \otimes b \mapsto (ab, \bar a b)$, như trong @ex:tnsm-sqrt2. Khi đó $1 \otimes 1 \mapsto (1, 1)$ và $i \otimes i \mapsto (-1, 1)$, nên các phần tử lũy đẳng là $\frac12(1 \otimes 1 - i \otimes i) \mapsto (1, 0)$ và $\frac12(1 \otimes 1 + i \otimes i) \mapsto (0, 1)$.
2. $\mathbb{Q}(\sqrt 2) \subseteq \mathbb{R}$, nên $x^2 + 1$ bất khả quy trên trường này, và tích tensor là trường $\mathbb{Q}(\sqrt 2)[x]/(x^2 + 1)$, có bậc $4$. @alg:tnsm-fields tìm được đa thức bất khả quy $h = t^4 - 2t^2 + 9$ với $s = 1$.
3. $\mathbb{R}[x]/(x^2 + 1) \cong \mathbb{C}$, và $\mathbb{C}[x]/((x - i)(x + i)) \cong \mathbb{C} \times \mathbb{C}$.
:::

::: solution exr:tnsm-compute
`FieldFactors` cho các kết quả sau, và phép thử `TestExercises` kiểm tra các bậc.

1. Với $s = 2$, $h = (t^4 - 2)(t^4 - 162)(t^8 + 28t^4 + 2500)$, nên $K \otimes K \cong K \times K \times F$ với $[F : \mathbb{Q}] = 8$. Các nghiệm $\alpha_i + 2\alpha_j$ giải thích điều này: $\alpha_j = \alpha_i$ cho $3\alpha_i$, các nghiệm của $t^4 - 162$; $\alpha_j = -\alpha_i$ cho $-\alpha_i$; và $\alpha_j = \pm i\alpha_i$ cho $(1 \pm 2i)\alpha_i$, các phần tử này sinh ra trường phân rã $F$ của $x^4 - 2$.
2. Với $s = 2$, $h = (t^4 + 1)(t^4 + 81)(t^4 - 8t^2 + 25)(t^4 + 8t^2 + 25)$, nên $K \otimes K \cong K^4$.
3. Với $s = 1$, $h = t^6 + 9t^4 - 4t^3 + 27t^2 + 36t + 31$ bất khả quy, nên $\mathbb{Q}(\sqrt[3]{2}) \otimes \mathbb{Q}(\sqrt{-3})$ là một trường bậc $6$. Với $s = 1$, $h = t^8 + 4t^6 + 2t^4 + 28t^2 + 1$ bất khả quy, nên $\mathbb{Q}(i) \otimes \mathbb{Q}(\sqrt[4]{2})$ là một trường bậc $8$.
4. Cả hai tích trong phần 3 đều là trường. Phần 2 cho bốn bản sao của $K$. Phần 1 cho hai bản sao của $K$ và một trường lớn hơn, như trong @ex:tnsm-cube-root.
:::

::: solution exr:tnsm-lean
Ánh xạ thứ nhất là `TensorProduct.lid` với $R = \mathbb{Z}$, và mệnh đề thứ hai là `TensorProduct.lid_tmul` với $m$ và $r = 3$.

```lean
open scoped TensorProduct

example (M : Type*) [AddCommGroup M] : ℤ ⊗[ℤ] M ≃ₗ[ℤ] M :=
  TensorProduct.lid ℤ M

example (M : Type*) [AddCommGroup M] (m : M) :
    TensorProduct.lid ℤ M ((3 : ℤ) ⊗ₜ m) = (3 : ℤ) • m :=
  TensorProduct.lid_tmul m 3
```
:::

::: solution exr:tnsm-quaternions
1. $\rho$ là $\mathbb{R}$-tuyến tính và $\rho(1) = I_2$. Ta tính được $\rho(i)^2 = \rho(j)^2 = -I_2$, $\rho(k) = \rho(i)\rho(j) = \begin{pmatrix} 0 & -i \\ -i & 0 \end{pmatrix}$ và $\rho(j)\rho(i) = \begin{pmatrix} 0 & i \\ i & 0 \end{pmatrix} = -\rho(k)$. Các tích của $1, i, j, k$ suy ra từ $i^2 = j^2 = -1$, $k = ij = -ji$ và luật kết hợp, và các ảnh tuân theo cùng các quy tắc đó. Vậy $\rho(qq') = \rho(q)\rho(q')$ trên các phần tử cơ sở, và theo tính song tuyến tính thì đúng ở mọi nơi.
2. Ánh xạ $(z, q) \mapsto z\rho(q)$ là $\mathbb{R}$-song tuyến tính, nên @thm:tnsm-universal cho một ánh xạ $\mathbb{R}$-tuyến tính $h$. Một ma trận vô hướng $z'I_2$ giao hoán với mọi ma trận, nên
$$ h\bigl((z \otimes q)(z' \otimes q')\bigr) = zz'\rho(q)\rho(q') = z\rho(q)\, z'\rho(q') = h(z \otimes q)\, h(z' \otimes q') . $$
Cả hai vế của $h(ww') = h(w)h(w')$ đều song tuyến tính, nên quy tắc này đúng với mọi $w, w'$. Ngoài ra $h(1 \otimes 1) = I_2$.
3. Với $a, b \in \mathbb{C}$, $a\rho(1) + b\rho(i) = \operatorname{diag}(a + bi, a - bi)$, một ma trận chéo bất kỳ, và $c\rho(j) + d\rho(k) = \begin{pmatrix} 0 & -c - di \\ c - di & 0 \end{pmatrix}$, một ma trận bất kỳ có đường chéo bằng không. Vậy $h$ là toàn ánh. Cả hai vế đều có số chiều $2 \cdot 4 = 8$ trên $\mathbb{R}$ (@thm:tp-basis), nên $h$ là một đẳng cấu.
:::

::: solution exr:tnsm-number-fields-reals
1. Theo @thm:tnsm-fields, $K \otimes \mathbb{R} \cong \mathbb{R}[x]/(f)$. Trên $\mathbb{R}$, $f$ là tích của $r$ nhân tử tuyến tính và $c$ nhân tử bậc hai bất khả quy, mỗi nhân tử bậc hai ứng với một cặp nghiệm liên hợp. Các nhân tử đôi một khác nhau, vì $f$ bất khả quy trên $\mathbb{Q}$ nên nguyên tố cùng nhau với $f'$. Phần 3 của @thm:tnsm-fields và $\mathbb{R}[x]/(q) \cong \mathbb{C}$ cho $\mathbb{R}^r \times \mathbb{C}^c$.
2. $x^3 - 2$: $r = 1$, $c = 1$. $x^4 - 2$: $r = 2$, $c = 1$. $x^4 + 1$: $r = 0$, $c = 2$.
:::

::: solution exr:tnsm-whitney1938
1. Theo @cor:snf-abelian-groups, $A \cong \mathbb{Z}^r \oplus A_t$ và $B \cong \mathbb{Z}^s \oplus B_t$. Khai triển bằng @prop:tnsm-direct-sums, và dùng $\mathbb{Z}^r \otimes \mathbb{Z}^s \cong \mathbb{Z}^{rs}$, $\mathbb{Z}^r \otimes B_t \cong B_t^r$ và $A_t \otimes \mathbb{Z}^s \cong A_t^s$ (@thm:tnsm-free).
2. Viết $x = \sum_i a_i \otimes b_i$, và gọi $A'$ và $B'$ là các nhóm con sinh bởi các $a_i$ và các $b_i$. Với khẳng định thứ hai, gọi $y'$ là một phần tử trong nhóm tự do trên $A' \times B'$ đại diện cho $x'$. Trong nhóm tự do trên $A \times B$, $y'$ nằm trong $K$, nên nó là một tổ hợp hữu hạn của các phần tử sinh @eq:tnsm-relations. Các phần tử sinh này chỉ dùng hữu hạn phần tử của $A$ và $B$. Gọi $A''$ và $B''$ là các nhóm con sinh bởi $A'$, $B'$ và các phần tử này. Cùng các phần tử sinh đó nằm trong nhóm con $K''$ ứng với $A'' \otimes B''$, nên $y' \in K''$.
3. Giả sử $nx = 0$ với $n \geq 1$. Chọn $x' \in A' \otimes B'$ như trong phần 2. Khi đó $nx'$ đi đến $0$ trong $A \otimes B$, nên nó đi đến $0$ trong một $A'' \otimes B''$ nào đó. Ở đó $A''$ và $B''$ hữu hạn sinh và không xoắn, nên tự do, và $A'' \otimes B''$ tự do theo phần 1. Vậy ảnh $x''$ của $x'$, với $nx'' = 0$, bằng $0$, và ảnh $x$ của nó cũng vậy.
:::

::: solution exr:tnsm-lam1999
1. Viết $\sum_i q_i \otimes y_i$ với $q_i = c_i/n$ theo một mẫu số chung. Khi đó $q_i \otimes y_i = \frac1n \otimes c_iy_i$, và tổng là $\frac1n \otimes \sum_i c_i y_i$.
2. Nếu $ky = 0$, thì $\frac1n \otimes y = \frac{k}{kn} \otimes y = \frac{1}{kn} \otimes ky = 0$, như trong @prop:tnsm-q-torsion. Ngược lại, gọi $N_{\mathbb{Q}}$ là tập các cặp $y/n$ với $n \geq 1$, trong đó $y/n = y'/n'$ khi $k(n'y - ny') = 0$ với một $k \geq 1$ nào đó, và $y/n + y'/n' = (n'y + ny')/(nn')$. Các bước kiểm tra giống như cho phân số, với thêm thừa số $k$. Ánh xạ $(c/e, y) \mapsto cy/e$ xác định tốt và cộng tính theo từng biến, và nó gửi $(\frac1n, y)$ đến $y/n$. Vậy $\frac1n \otimes y = 0$ cho $y/n = 0/1$, tức là $ky = 0$ với một $k \geq 1$ nào đó.
3. Theo phần 1, một phần tử của $\mathbb{Q} \otimes M$ có dạng $\frac1n \otimes m$. Nếu $(1 \otimes f)(\frac1n \otimes m) = \frac1n \otimes f(m) = 0$, thì theo phần 2, $k f(m) = f(km) = 0$ với một $k \geq 1$ nào đó. Vì $f$ là đơn ánh, $km = 0$, và phần 2 cho $\frac1n \otimes m = 0$.
:::
