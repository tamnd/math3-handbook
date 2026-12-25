---
title: "Định lý Poincaré-Birkhoff-Witt"
source: content/A9-lie-algebras/10-enveloping-pbw/04-pbw-theorem.md
source_hash: "ff44c08a"
translator: agent
reviewed_by: ""
---

## Phát biểu

Cho $(x_i)_{i \in I}$ là một cơ sở của $L$, và chọn một thứ tự toàn phần trên tập chỉ số $I$. Mọi không gian vectơ có một cơ sở, và mọi tập hợp có một thứ tự toàn phần, nên điều này làm được với mỗi đại số Lie, kể cả khi số chiều vô hạn. Một đơn thức có thứ tự là một tích
$$ x_{i_1}x_{i_2} \cdots x_{i_p} \qquad \text{với } i_1 \le i_2 \le \dots \le i_p , \quad p \ge 0 , $$ {#eq:pbw-ordered}
của các phần tử cơ sở trong $U(L)$, trong đó $x_i$ thay cho $\iota(x_i)$. Với $p = 0$ nó là $1$.

::: theorem thm:pbw-theorem (Poincaré-Birkhoff-Witt) {lean="none: Mathlib has no Poincaré Birkhoff Witt theorem in v4.36.0"}
Cho $L$ là một đại số Lie trên một trường $k$, có số chiều bất kỳ.

1. Đồng cấu $\varphi \colon S(L) \to \operatorname{gr} U(L)$ của @prop:pbw-surjection là một đẳng cấu.
2. Với mọi cơ sở $(x_i)_{i \in I}$ của $L$ và mọi thứ tự toàn phần trên $I$, các đơn thức có thứ tự lập thành một cơ sở của $U(L)$. Các đơn thức với $p \le m$ lập thành một cơ sở của $U_m(L)$.
:::

Đây là **định lý Poincaré-Birkhoff-Witt**, hay định lý PBW. Từ @prop:pbw-surjection ta biết rằng các đơn thức có thứ tự sinh ra không gian. Để thấy chúng độc lập, ta cho chúng tác động lên đại số đa thức.

## Một môđun trên các đa thức

Cho $z_i$ là ảnh của $x_i$ trong $S = S(L)$. Khi đó $S$ là đại số đa thức theo các biến $z_i$, $i \in I$. (Với một cơ sở hữu hạn, đây là phần thứ hai của @thm:talg-polynomials, và cùng chứng minh ấy dùng được cho mọi $I$.) Với một dãy $M = (i_1, \dots, i_p)$ mà $i_1 \le \dots \le i_p$, cho $z_M = z_{i_1} \cdots z_{i_p}$ và $|M| = p$. Các $z_M$ lập thành một cơ sở của $S$. Ta viết $i \le M$ khi $i \le i_1$, và cả khi $M$ rỗng. Cho $S_p$ là không gian sinh bởi các $z_M$ với $|M| \le p$.

::: lemma lem:pbw-module-on-s (Tác động lên các đa thức) {lean="none: a step in the proof of the PBW theorem, which Mathlib does not have"}
Có một cấu trúc $L$-môđun trên $S$ với
$$ x_i \cdot z_M = z_iz_M \quad \text{nếu } i \le M , \qquad x_i \cdot z_M - z_iz_M \in S_p \quad \text{với mọi } i \text{ và } |M| = p . $$ {#eq:pbw-action}
:::

::: proof
Ta chứng minh bằng quy nạp theo $p$ rằng có đúng một ánh xạ song tuyến tính $L \times S_p \to S_{p+1}$, $(x, s) \mapsto x \cdot s$, sao cho

1. $(A_p)$: $x_i \cdot z_M = z_iz_M$ với $i \le M$ và $|M| \le p$;
2. $(B_p)$: $x_i \cdot z_M - z_iz_M \in S_q$ với mọi $i$ và mọi $M$ có $|M| = q \le p$;
3. $(C_p)$: $x_i \cdot (x_j \cdot z_N) = x_j \cdot (x_i \cdot z_N) + [x_i, x_j] \cdot z_N$ với mọi $i, j$ và $|N| \le p - 1$.

Theo $(B_p)$ các số hạng trong $(C_p)$ được xác định. Thu hẹp của ánh xạ cho $p$ lên $S_{p-1}$ thỏa mãn các điều kiện cho $p - 1$, nên theo tính duy nhất nó là ánh xạ cho $p - 1$. Vậy các ánh xạ khớp với nhau thành một ánh xạ $L \times S \to S$. Theo $(C_p)$ với mọi $p$, nó là một cấu trúc môđun, và $(A_p)$ và $(B_p)$ cho @eq:pbw-action.

*Bước đầu.* Với $p = 0$ điều kiện $(A_0)$ nói rằng $x_i \cdot 1 = z_i$. Điều này xác định ánh xạ, và các điều kiện khác đúng.

*Định nghĩa.* Cho $p \ge 1$ và giả sử ánh xạ cho $p - 1$ tồn tại và duy nhất. Ta phải định nghĩa $x_i \cdot z_M$ với $|M| = p$. Nếu $i \le M$, thì $(A_p)$ chỉ để lại $z_iz_M$. Trong trường hợp còn lại, viết $M = (j, N)$, trong đó $j$ là chỉ số đầu tiên. Khi đó $j \le N$, $j < i$ và $|N| = p - 1$. Theo $(A_{p-1})$, $z_M = x_j \cdot z_N$. Theo $(B_{p-1})$, $x_i \cdot z_N = z_iz_N + w$ với $w \in S_{p-1}$. Điều kiện $(C_p)$ đòi hỏi
$$ x_i \cdot z_M = x_i \cdot (x_j \cdot z_N) = x_j \cdot (z_iz_N) + x_j \cdot w + [x_i, x_j] \cdot z_N . $$
Ở đây $z_iz_N$ là đơn thức của các chỉ số $i$ và $N$ theo thứ tự tăng, và $j$ không lớn hơn chỉ số nào trong đó. Vậy $(A_p)$ cho $x_j \cdot (z_iz_N) = z_jz_iz_N = z_iz_M$. Vậy lựa chọn duy nhất là
$$ x_i \cdot z_M = z_iz_M + x_j \cdot w + [x_i, x_j] \cdot z_N . $$ {#eq:pbw-define}
Hai số hạng cuối đã biết từ ánh xạ cho $p - 1$, và chúng nằm trong $S_p$. Ta mở rộng bằng tính tuyến tính. Khi đó $(A_p)$ và $(B_p)$ đúng, và tính duy nhất đã được chứng minh. Còn phải kiểm tra $(C_p)$ với $|N| = p - 1$, vì với $N$ ngắn hơn nó là $(C_{p-1})$.

*Điều kiện $(C_p)$, các trường hợp dễ.* Nếu $i = j$, thì hai vế bằng nhau, vì $[x_i, x_i] = 0$. Nếu $(C_p)$ đúng với $(i, j)$, thì nó đúng với $(j, i)$, vì $[x_j, x_i] = -[x_i, x_j]$. Vậy cho $i > j$. Nếu $j \le N$, đặt $M = (j, N)$. Khi đó $x_i \cdot (x_j \cdot z_N) = x_i \cdot z_M$ được cho bởi @eq:pbw-define. Và
$$ x_j \cdot (x_i \cdot z_N) = x_j \cdot (z_iz_N) + x_j \cdot w = z_iz_M + x_j \cdot w . $$
Hiệu là $[x_i, x_j] \cdot z_N$, đúng như $(C_p)$ nói. Vậy $(C_p)$ đúng mỗi khi ít nhất một trong hai chỉ số $\le N$.

*Trường hợp dùng đồng nhất thức Jacobi.* Bây giờ không có $i \le N$ mà cũng không có $j \le N$. Khi đó $N$ không rỗng. Viết $N = (l, Q)$ với $l \le Q$, nên $l < i$, $l < j$ và $|Q| = p - 2$. Ta bỏ các dấu chấm và đọc $xys$ là $x \cdot (y \cdot s)$. Theo $(A_{p-1})$ và $(C_{p-1})$,
$$ x_jz_N = x_jx_lz_Q = x_lx_jz_Q + [x_j, x_l]z_Q . $$ {#eq:pbw-first-swap}
Ta áp dụng $x_i$. Trong số hạng thứ nhất, $x_jz_Q = z_jz_Q + w'$ với $w' \in S_{p-2}$. Đơn thức $z_jz_Q$ có bậc $p - 1$, và $l$ không lớn hơn chỉ số nào của nó. Vậy $(C_p)$ cho cặp $(i, l)$ đúng trên $z_jz_Q$ theo các trường hợp dễ. Trên $w'$ nó đúng theo $(C_{p-1})$. Trong số hạng thứ hai của @eq:pbw-first-swap ta dùng $(C_{p-1})$ trên $z_Q$. Kết quả là
$$ x_ix_jz_N = x_lx_ix_jz_Q + [x_i, x_l]x_jz_Q + [x_j, x_l]x_iz_Q + [x_i, [x_j, x_l]]z_Q . $$
Điều tương tự đúng khi đổi chỗ $i$ và $j$. Trừ hai phương trình cho nhau. Hai số hạng ở giữa đổi chỗ cho nhau, nên chúng triệt tiêu, và
$$ (x_ix_j - x_jx_i)z_N = x_l(x_ix_j - x_jx_i)z_Q + [x_i, [x_j, x_l]]z_Q - [x_j, [x_i, x_l]]z_Q . $$
Theo $(C_{p-1})$ số hạng thứ nhất ở vế phải là $x_l[x_i, x_j]z_Q$. Lại theo $(C_{p-1})$, nó bằng $[x_i, x_j]x_lz_Q + [x_l, [x_i, x_j]]z_Q$, và $x_lz_Q = z_N$. Vậy
$$ (x_ix_j - x_jx_i)z_N = [x_i, x_j]z_N + \bigl([x_l, [x_i, x_j]] + [x_i, [x_j, x_l]] + [x_j, [x_l, x_i]]\bigr)z_Q . $$
Theo đồng nhất thức Jacobi, tổng trong cặp ngoặc lớn bằng $0$. Đây là $(C_p)$.
:::

Đồng nhất thức Jacobi xuất hiện ở một chỗ, nơi ba chữ cái đứng sai thứ tự. @ex:pbw-no-jacobi đã cho thấy rằng không thể bỏ nó đi.

## Chứng minh định lý

::: proof (Chứng minh @thm:pbw-theorem)
Ta chứng minh phần 2 trước. Theo @prop:pbw-surjection các lớp của các đơn thức có thứ tự độ dài $p$ sinh ra không gian $\operatorname{gr}_p U(L)$, vì các $z_M$ với $|M| = p$ sinh ra không gian $S^p(L)$. Bằng quy nạp theo $m$, các đơn thức có thứ tự độ dài không quá $m$ sinh ra không gian $U_m(L)$.

Theo @prop:pbw-modules, môđun $S$ của bổ đề là một $U(L)$-môđun trái. Cho $M = (i_1, \dots, i_p)$ với $i_1 \le \dots \le i_p$, và cho $x_M = x_{i_1} \cdots x_{i_p}$. Quy tắc thứ nhất của @eq:pbw-action, dùng $p$ lần từ bên phải, cho
$$ x_M \cdot 1 = x_{i_1} \cdots x_{i_{p-1}} \cdot z_{i_p} = \dots = z_{i_1} \cdots z_{i_p} = z_M . $$ {#eq:pbw-on-one}
Các $z_M$ độc lập tuyến tính trong $S$. Vậy các $x_M$ độc lập tuyến tính trong $U(L)$.

Với phần 1, ta phải chứng tỏ rằng $\varphi$ là đơn ánh trên mỗi $S^p(L)$. Cho $\varphi(\sum_M c_Mz_M) = 0$ với $|M| = p$ với mọi $M$. Điều này nói rằng $\sum_M c_Mx_M$ nằm trong $U_{p-1}(L)$. Vậy nó là một tổ hợp của các đơn thức có thứ tự ngắn hơn. Theo phần 2, mọi $c_M$ bằng $0$.
:::

::: definition def:pbw-basis (Cơ sở PBW)
Một **cơ sở PBW** của $U(L)$ là cơ sở gồm các đơn thức có thứ tự @eq:pbw-ordered ứng với một cơ sở của $L$ có thứ tự toàn phần.
:::

::: lean def:pbw-basis
:::

## Các hệ quả đầu tiên

::: corollary cor:pbw-injective ($L$ nằm trong $U(L)$) {lean="none: Mathlib does not prove that a Lie algebra embeds in its enveloping algebra over a field"}
1. Ánh xạ $\iota \colon L \to U(L)$ là đơn ánh. Vậy mọi đại số Lie trên một trường đẳng cấu với một đại số con của một đại số kết hợp với móc $ab - ba$.
2. Nếu $M$ là một đại số con của $L$, thì $U(M) \to U(L)$ là đơn ánh, và $U(L)$ là một $U(M)$-môđun trái tự do.
:::

::: proof
1. Các $x_i = \iota(x_i)$ là các đơn thức có thứ tự độ dài $1$, nên chúng độc lập tuyến tính.
2. Chọn một cơ sở của $M$, mở rộng nó thành một cơ sở của $L$, và cho các phần tử cơ sở của $M$ đứng trước. Khi đó mỗi đơn thức có thứ tự của $L$ là $x_Ax_B$ theo đúng một cách, với một đơn thức có thứ tự $x_A$ của $M$ và một đơn thức có thứ tự $x_B$ theo các phần tử cơ sở còn lại. Vậy $U(M) \to U(L)$ đưa một cơ sở đến các phần tử độc lập, và các $x_B$ là một cơ sở của $U(L)$ trên $U(M)$.
:::

Từ đây trở đi ta viết $x$ cho $\iota(x)$ và xem $L$ là một không gian con của $U(L)$. Với $\dim L = n$, cận của @ex:pbw-upper-bound là một đẳng thức:
$$ \dim U_p(L) = \binom{n+p}{p} . $$ {#eq:pbw-dimension}

::: corollary cor:pbw-domain (Không có ước của không) {lean="none: needs the PBW theorem, which Mathlib does not have"}
Đại số $U(L)$ không có ước của không, và bậc của một tích là tổng của các bậc.
:::

::: proof
Theo định lý, $\operatorname{gr} U(L) \cong S(L)$ là một đại số đa thức trên một trường. Hai đa thức chỉ chứa hữu hạn biến, và một vành đa thức hữu hạn biến trên một trường không có ước của không. Bây giờ dùng @lem:pbw-leading.
:::

Chứng minh của @thm:pbw-theorem chỉ dùng trường $k$ để chọn một cơ sở của $L$. Vậy định lý đúng cho một đại số Lie trên một vành giao hoán $R$ nếu $L$ là một $R$-môđun tự do.

@fig:pbw-staircase cho thấy cơ sở của $\mathfrak{sl}_2$ dưới dạng các điểm của một lưới.

::: figure fig:pbw-staircase {fig=a9-pbw-staircase width=0.95}
Cơ sở PBW của $U(\mathfrak{sl}_2)$ đến bậc $3$. Đơn thức $f^ah^be^c$ là điểm $(a, b, c)$, được vẽ trong các lớp $b = 0, 1, 2, 3$. Các lớp có $10$, $6$, $3$ và $1$ điểm, nên có $20 = \binom{6}{3}$ điểm.
:::

Số $N(d, p)$ các đơn thức có thứ tự theo $d$ chữ cái với độ dài không quá $p$ thỏa mãn $N(d, p) = N(d - 1, p) + N(d, p - 1)$: hoặc chữ cái cuối cùng không được dùng, hoặc nó được dùng và ta bỏ nó đi một lần.

::: algorithm alg:pbw-count (Đếm các đơn thức có thứ tự)
Đầu vào: $d = \dim L$ và một cận $m$. Đầu ra: $\dim U_p(L)$ với $p = 0, \dots, m$.

1. Đặt $n_p = 1$ với mọi $p$, đó là các số khi không có chữ cái nào.
2. Với mỗi chữ cái trong $d$ chữ cái, thay $n_p$ bằng $n_p + n_{p-1}$ với $p = 1, 2, \dots, m$ theo thứ tự này.
3. Trả về $n_0, \dots, n_m$.
:::

```go file=examples/A9/pbw/pbw.go region=count
n := make([]*big.Int, top+1) // with no letter there is only the monomial 1
for k := range n {
    n[k] = big.NewInt(1)
}
for range d { // one more letter: use it no time, or once more
    for k := 1; k <= top; k++ {
        n[k].Add(n[k], n[k-1])
    }
}
return n
```

Với $d = 3$ và $m = 5$ chương trình trả về $1, 4, 10, 20, 35, 56$.

::: check chk:pbw-theorem
1. Cho $L$ như trong @ex:pbw-affine. Bạn có thể bỏ phần tử nào trong $1, x, y, xy, yx, x^2, y^2$ để được một cơ sở của $U_2(L)$?
2. Cho $x, y \in L$ độc lập tuyến tính. Chứng tỏ rằng $xy \neq 0$ trong $U(L)$. Khi nào $xy$ và $yx$ độc lập tuyến tính?
3. Chứng minh của @lem:pbw-module-on-s dùng $[x, x] = 0$ ở đâu?
:::
