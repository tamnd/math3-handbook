---
title: "Một phép trình bày"
source: content/A20-kac-moody-algebras/04-real-imaginary-roots/03-rirt-coxeter.md
source_hash: "5f37287b"
translator: agent
reviewed_by: ""
---

Các chứng minh của A9 về độ dài và phép trình bày của một nhóm Weyl hữu hạn cần một tính chất của nghiệm: điều kiện trao đổi. Ta chứng minh nó cho $W$, và phép trình bày suy ra từ đó.

## Đối nghiệm của nghiệm thực

::: lemma lem:rirt-coroot (Đối nghiệm di chuyển cùng nghiệm) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Cho $u \in W$ thỏa $u(\alpha_i) = \alpha_j$. Khi đó $u(\alpha_i^\vee) = \alpha_j^\vee$, và $ur_iu^{-1} = r_j$.
:::

::: proof
Cho $\sigma$ là một tự đẳng cấu của $\mathfrak{g}$ ứng với $u$ như trong @thm:rirt-weyl-roots. Nó đưa $\mathfrak{g}_{\pm\alpha_i}$ lên $\mathfrak{g}_{\pm\alpha_j}$, và các không gian này là $\mathbb{C}e_i$, $\mathbb{C}f_i$, $\mathbb{C}e_j$, $\mathbb{C}f_j$. Vậy $\sigma(e_i) = ce_j$ và $\sigma(f_i) = c'f_j$ với các số $c, c'$ nào đó. Khi đó $u(\alpha_i^\vee) = \sigma([e_i, f_i]) = cc'\alpha_j^\vee$. Theo @eq:rirt-pairing, $\langle \alpha_j, u(\alpha_i^\vee) \rangle = \langle u^{-1}\alpha_j, \alpha_i^\vee \rangle = 2$, trong khi $\langle \alpha_j, \alpha_j^\vee \rangle = 2$. Vậy $cc' = 1$. Cuối cùng, $ur_iu^{-1}(\lambda) = \lambda - \langle u^{-1}\lambda, \alpha_i^\vee \rangle u\alpha_i = \lambda - \langle \lambda, \alpha_j^\vee \rangle \alpha_j$.
:::

Cho $\alpha = w(\alpha_i)$ là một nghiệm thực. Nếu cũng có $\alpha = w'(\alpha_j)$, thì $u = w'^{-1}w$ gửi $\alpha_i$ đến $\alpha_j$, nên $w(\alpha_i^\vee) = w'(\alpha_j^\vee)$. Vậy *đối nghiệm* $\alpha^\vee = w(\alpha_i^\vee)$ chỉ phụ thuộc vào $\alpha$. Cùng phép tính như trong chứng minh cho thấy $r_\alpha = wr_iw^{-1} \in W$ là $r_\alpha(\lambda) = \lambda - \langle \lambda, \alpha^\vee \rangle \alpha$.

## Độ dài và điều kiện trao đổi

[[weyl-group-length|Độ dài]] $\ell(w)$ là số $k$ nhỏ nhất sao cho $w$ là một tích của $k$ phép phản xạ đơn. Một từ $(i_1, \dots, i_k)$ có tích $w$ và có $k = \ell(w)$ là một *từ ngắn nhất* của $w$. Vì $\det r_i = -1$, ta được $\ell(wr_j) = \ell(w) \pm 1$, như trong A9. Với $w \in W$, đặt
$$ N(w) = \{\alpha \in \Delta_+ : w\alpha \in \Delta_-\} . $$ {#eq:rirt-inversions}

::: proposition prop:rirt-length (Điều kiện trao đổi và độ dài) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Cho $w = r_{i_1}\cdots r_{i_k}$.

1. Nếu $w\alpha_j \in \Delta_-$, thì $wr_j$ là tích của từ $(i_1, \dots, i_k)$ sau khi bỏ đi một chữ cái.
2. $N(w)$ là một tập gồm $\ell(w)$ nghiệm thực.
3. $\ell(wr_j) = \ell(w) + 1$ nếu $w\alpha_j \in \Delta_+$, và $\ell(wr_j) = \ell(w) - 1$ nếu $w\alpha_j \in \Delta_-$.
4. Nếu $w\alpha_i \in \Delta_+$ với mọi $i$, thì $w = 1$. Vậy $W$ tác động trung thành trên $Q$.
:::

::: proof
1. Đặt $\beta_k = \alpha_j$ và $\beta_{a-1} = r_{i_a}\beta_a$. Khi đó $\beta_k$ dương và $\beta_0 = w\alpha_j$ âm, nên có $a$ sao cho nghiệm $\beta_a$ dương và $r_{i_a}\beta_a$ âm. Theo @lem:rirt-simple-permutes, $\beta_a = \alpha_{i_a}$. Đặt $u = r_{i_{a+1}}\cdots r_{i_k}$. Khi đó $u\alpha_j = \alpha_{i_a}$, nên $r_{i_a}u = ur_j$ theo @lem:rirt-coroot, và
$$ wr_j = r_{i_1}\cdots r_{i_{a-1}}\,(r_{i_a}u)\,r_j = r_{i_1}\cdots r_{i_{a-1}}\,u . $$

2. Với $\alpha \in \Delta_+ \setminus \{\alpha_j\}$, ta có $wr_j(\alpha) = w(r_j\alpha)$, trong đó $r_j\alpha \in \Delta_+ \setminus \{\alpha_j\}$ theo @lem:rirt-simple-permutes. Còn $wr_j(\alpha_j) = -w\alpha_j$. Vậy $N(wr_j) = r_jN(w) \cup \{\alpha_j\}$ nếu $w\alpha_j \in \Delta_+$, và $N(wr_j) = r_j(N(w) \setminus \{\alpha_j\})$ trong trường hợp còn lại. Vì $N(1) = \emptyset$, quy nạp theo số chữ cái cho thấy $N(w)$ là một tập hữu hạn các nghiệm thực, có nhiều nhất $k$ phần tử. Cho $(i_1, \dots, i_k)$ là một từ ngắn nhất, và đặt $w_b = r_{i_1}\cdots r_{i_b}$. Nếu $|N(w)| < k$, thì $|N(w_b)|$ giảm ở một bước nào đó, nên $w_{b-1}\alpha_{i_b} \in \Delta_-$. Theo phần 1, $w_b$ là một tích của $b - 2$ chữ cái, và $w$ là một tích của $k - 2$ chữ cái. Điều này mâu thuẫn với $k = \ell(w)$.

3. Điều này suy ra từ phần 2 và hai công thức cho $N(wr_j)$.

4. Nếu $w \neq 1$, cho $j$ là chữ cái cuối của một từ ngắn nhất. Khi đó $\ell(wr_j) < \ell(w)$, nên $w\alpha_j \in \Delta_-$ theo phần 3. Vậy một phần tử cố định mỗi $\alpha_i$ thì bằng $1$.
:::

Vì $\ell(w^{-1}) = \ell(w)$, phần 2 nói rằng $\ell(w)$ cũng là số các nghiệm thực dương mà $w^{-1}$ biến thành âm. Phần 2 cũng nói rằng $W$ không bao giờ biến một nghiệm ảo dương thành âm. Vậy $W$ đưa $\Delta^{\mathrm{im}}_+$ lên chính nó.

## Hai phép phản xạ

Cho $i \neq j$ và $p = a_{ij}a_{ji}$, một số nguyên $\ge 0$. Trên mặt phẳng $U$ là bao tuyến tính của $\alpha_i$ và $\alpha_j$,
$$ r_ir_j(\alpha_i) = (p - 1)\alpha_i - a_{ji}\alpha_j, \qquad r_ir_j(\alpha_j) = a_{ij}\alpha_i - \alpha_j . $$
Ma trận này có vết $p - 2$ và định thức $1$. Với $p = 0$, nó là $-1$. Với $p = 1, 2, 3$, các trị riêng của nó là $e^{\pm i\varphi}$ với $2\cos\varphi = p - 2$, nên $\varphi = 2\pi/3, \pi/2, \pi/3$, và nó có cấp $3, 4, 6$. Với $p = 4$, cả hai trị riêng là $1$, nhưng ma trận không phải là $1$ vì $a_{ij} \neq 0$; vậy nó có cấp vô hạn. Với $p > 4$, nó có một trị riêng thực lớn hơn $1$, và cấp của nó cũng vô hạn.

Cả hai phép phản xạ cố định từng vectơ của không gian $U'$ gồm các $\lambda$ có $\langle \lambda, \alpha_i^\vee \rangle = \langle \lambda, \alpha_j^\vee \rangle = 0$, một không gian có đối chiều $2$. Một phần tử $x\alpha_i + y\alpha_j$ của $U'$ thỏa $2x + a_{ij}y = 0$ và $a_{ji}x + 2y = 0$, một hệ có định thức $4 - p$. Vậy với $p \neq 4$ ta có $\mathfrak{h}^* = U \oplus U'$, và cấp của $r_ir_j$ trên $\mathfrak{h}^*$ là cấp của nó trên $U$. Với $p \ge 4$, cấp trên $U$ đã vô hạn. Cho $m_{ij}$ là cấp của $r_ir_j$, và $m_{ii} = 1$:

| $a_{ij}a_{ji}$ | $0$ | $1$ | $2$ | $3$ | $\ge 4$ |
| --- | --- | --- | --- | --- | --- |
| $m_{ij}$ | $2$ | $3$ | $4$ | $6$ | $\infty$ |

## Phép trình bày

::: theorem thm:rirt-coxeter (Một phép trình bày của $W$) {lean="none: planned for Math3/A20/Ch04Weyl.lean, which is not written yet"}
Nhóm Weyl $W$ của một ma trận Cartan suy rộng có phép trình bày
$$ W \cong \langle x_1, \dots, x_n \mid (x_ix_j)^{m_{ij}} \text{ với } i \le j \text{ có } m_{ij} < \infty \rangle , $$
trong đó $x_i$ tương ứng với $r_i$, và các $m_{ij}$ là các số trong bảng. Với $m_{ij} = \infty$, không có hệ thức nào.
:::

Kế hoạch chứng minh có bốn ý.

1. Các hệ thức đúng trong $W$, theo bảng.
2. Vậy nhóm $G$ của phép trình bày có một toàn cấu lên $W$.
3. A9 chứng minh tính đơn ánh cho một nhóm Weyl hữu hạn, và chứng minh ấy chỉ dùng điều kiện trao đổi.
4. Ta kiểm tra rằng ba bước của chứng minh ấy vẫn đúng khi dùng @prop:rirt-length, kể cả khi có $m_{ij} = \infty$.

::: proof
Cho $G$ là nhóm của phép trình bày (@def:pres-presentation). Theo định lý von Dyck (@thm:pres-dyck), có một đồng cấu $\varphi : G \to W$ với $\varphi(x_i) = r_i$, và nó là toàn ánh. Chứng minh của @thm:wgrp-presentation cho thấy $\varphi$ là đơn ánh. Chứng minh ấy dùng hai điều về $W$: tính chất trao đổi, là phần 1 của @prop:rirt-length, và quy tắc nói rằng $\ell(wr_j) < \ell(w)$ khi và chỉ khi $w\alpha_j$ âm, là phần 3. Nó không dùng hệ nghiệm ở chỗ nào khác. Ở cuối bước 1 của nó có hai từ luân phiên theo $i$ và $j$, có $k$ chữ cái và có cùng tích. Khi đó $(r_ir_j)^k = 1$, nên $m_{ij}$ hữu hạn, và lập luận ở đó cho $k = m_{ij}$ và một hệ thức của $G$. Bước 2 và bước 3 áp dụng được mà không cần thay đổi.
:::

Một nhóm có một phép trình bày dạng này được gọi là một nhóm Coxeter, và cuốn G25 nghiên cứu các nhóm như vậy.

::: example ex:rirt-dihedral (Nhóm nhị diện vô hạn)
Với $A_1^{(1)}$, ta có $a_{01}a_{10} = 4$, nên $W = \langle x_0, x_1 \mid x_0^2, x_1^2 \rangle$, nhóm nhị diện vô hạn. Đặt $t = r_0r_1$. Theo @eq:rirt-a11-reflections, $t(x, y) = (3x - 2y, 2x - y)$, nên $t(\pm\alpha_1 + n\delta) = \pm\alpha_1 + (n \mp 2)\delta$. Các nghiệm thực dương là $\alpha_1 + n\delta$ với $n \ge 0$ và $-\alpha_1 + n\delta$ với $n \ge 1$. Trong số đó, $t$ biến đúng hai nghiệm $\alpha_1$ và $\alpha_1 + \delta$ thành âm, nên $N(t)$ có hai phần tử và $\ell(t) = 2$. Mọi phần tử có dạng $t^k$ hoặc $t^kr_0$, và $t^k \neq 1$ với $k \neq 0$. Trên các nghiệm, $t$ tác động như một phép tịnh tiến theo $-2\delta$ trên một đường thẳng và theo $2\delta$ trên đường thẳng kia. Mục 4.8 chỉ ra rằng $t$ là phép tịnh tiến $t_{\alpha_1}$ của nhóm Weyl afin.
:::

::: check chk:rirt-coxeter
1. Tìm $m_{12}$ với $(2, -3; -3, 2)$ và với $(2, -1; -3, 2)$.
2. Với $(2, -1; -1, 2)$, tính $N(r_1r_2)$.
:::
