---
title: Đếm được một cách hiệu quả nghĩa là Sigma-một
source: content/F5-computability/09-incompleteness-theorems/02-ginc-definable.md
source_hash: "92d075e2"
translator: agent
reviewed_by: ""
---

Một công thức $\Sigma_1$ $\exists y \, \varphi(x, y)$ là một cuộc tìm kiếm: thử $y = 0, 1, 2, \dots$ và mỗi lần quyết định $\varphi$. Vậy mọi tập $\Sigma_1$ đều là c.e. Mục này chứng minh chiều ngược lại. Nó viết lần chạy của một chương trình thanh ghi thành một công thức $\Sigma_1$, dùng hàm $\beta$ của Gödel để lượng hóa trên toàn bộ lần chạy.

## Đồ thị của một chương trình

Nhắc lại $\beta(c, d, i)$, số dư của $c$ khi chia cho $1 + (i + 1) d$ (@def:inc-beta). Theo @thm:inc-beta, mọi dãy hữu hạn đều có dạng $\beta(c, d, 0), \beta(c, d, 1), \dots$ với một cặp $c$ và $d$ nào đó. F2 đã viết một công thức bị chặn $B(c, d, i, w)$ nói rằng $w = \beta(c, d, i)$ (@sec:inc-beta). Vì $\beta(c, d, i) \leq c$, một lượng từ $\exists u$ trên các phần tử có thể được chặn bởi $S(c)$.

Cho $P$ là một chương trình thanh ghi có $n$ lệnh và các thanh ghi $0, \dots, m$, chạy trên các đầu vào $x_1, \dots, x_k$ với $k \leq m$. Một cấu hình gồm $m + 2$ số: số hiệu $\ell$ của lệnh kế tiếp, rồi đến các thanh ghi. Đặt $b = m + 2$. Lần chạy $c_0, c_1, \dots, c_t$ là một dãy độ dài $b(t + 1)$, trong đó cấu hình $c_s$ chiếm các vị trí $bs, \dots, bs + m + 1$. @fig:ginc-beta minh họa điều này cho chương trình cộng của @prop:rgm-add.

::: figure fig:ginc-beta {fig=f5-ginc-beta width=1.0}
Lần chạy của chương trình cộng trên $(2, 1)$ viết thành một dãy. Mỗi cấu hình trong $12$ cấu hình $c_0, \dots, c_{11}$ cho $5$ phần tử: lệnh kế tiếp $\ell$ và các thanh ghi $R_0$ đến $R_3$. Cấu hình $c_s$ bắt đầu tại vị trí $5s$. $60$ phần tử là $\beta(c, d, i)$ với $d = 59!$ và một số $c$ có $4891$ chữ số.
:::

::: algorithm alg:ginc-sigma-one (Dịch một chương trình thành một công thức $\Sigma_1$)
Đầu vào: một chương trình thanh ghi $P$ và số $k$ các đầu vào. Đầu ra: một công thức $\Sigma_1$ $\mathrm{Graph}_P(x_1, \dots, x_k, y)$. Viết $B(i, u)$ thay cho $B(c, d, i, u)$, và $\ell(s)$, $R_r(s)$ cho các số hạng $\bar{b} \cdot s$ và $\bar{b} \cdot s + \overline{r + 1}$.

1. $\mathrm{Init}$ là hội của $B(\ell(0), \bar{1})$, của $B(R_r(0), x_r)$ với $1 \leq r \leq k$, và của $B(R_r(0), 0)$ với các $r$ còn lại.
2. Với một lệnh $j$ không phải lệnh dừng, $\mathrm{Step}_j(s)$ là hội của $B(\ell(s), \bar{j})$, của tác động của $j$ lên thanh ghi $r$ của nó và lên $\ell(S(s))$, và của $\exists u < S(c) \, (B(R_q(s), u) \wedge B(R_q(S(s)), u))$ với mỗi thanh ghi $q \neq r$.
3. Tác động của $\mathrm{inc}(r)$ là $B(\ell(S(s)), \overline{j + 1}) \wedge \exists u < S(c) \, (B(R_r(s), u) \wedge B(R_r(S(s)), S(u)))$.
4. Tác động của $\mathrm{dec}(r, k')$ là $\exists u < S(c) \, \bigl(B(R_r(s), u) \wedge (Z \vee D)\bigr)$, trong đó $Z$ là $u = 0 \wedge B(R_r(S(s)), 0) \wedge B(\ell(S(s)), \bar{k}')$, và $D$ là $\exists v < u \, (B(R_r(S(s)), v) \wedge S(v) = u \wedge B(\ell(S(s)), \overline{j + 1}))$.
5. $\mathrm{Fin}$ là tuyển của các $B(\ell(t), \bar{h})$ trên các số dừng $h$, cùng với $B(R_0(t), y)$. Các số dừng là các lệnh dừng, $n + 1$ và các đích nhảy không phải là lệnh.
6. Trả về $\exists c \, \exists d \, \exists t \, \bigl(\mathrm{Init} \wedge \forall s < t \, \bigvee_j \mathrm{Step}_j(s) \wedge \mathrm{Fin}\bigr)$.
:::

Hàm `Formula` của `examples/F5/arith` thực hiện thuật toán trên các cây công thức của F2, và `Expand` thay mỗi nguyên tử $B$ bằng định nghĩa bị chặn của nó. Với chương trình cộng, công thức có $76$ nguyên tử $B$. @fig:ginc-formula cho thấy chúng nằm ở đâu.

::: figure fig:ginc-formula {fig=f5-ginc-formula width=1.0}
Các phần của $\mathrm{Graph}_P$ cho chương trình cộng, cùng số nguyên tử $B$ trong mỗi phần. $\mathrm{Init}$ có $5$, mỗi bước của $\mathrm{inc}$ có $10$ và mỗi bước của $\mathrm{dec}$ có $12$, còn $\mathrm{Fin}$ có $3$, tổng cộng $76$.
:::

::: proposition prop:ginc-graph (Đồ thị là $\Sigma_1$) {lean="none: chứng minh cần hàm beta bên trong ngôn ngữ của số học, và chứng minh này dài"}
Với mỗi chương trình thanh ghi $P$ và mỗi $k$, công thức $\mathrm{Graph}_P$ của @alg:ginc-sigma-one là $\Sigma_1$. Nó đúng trong $\mathfrak{N}$ tại $n_1, \dots, n_k, m$ khi và chỉ khi $P$ dừng trên $(n_1, \dots, n_k)$ với đầu ra $m$. Ánh xạ $P \mapsto \mathrm{Graph}_P$ tính được.
:::

::: proof
Các cận trong các bước 2 đến 4 là những số hạng không chứa biến bị chặn, nên công thức đứng sau $\exists c \, \exists d \, \exists t$ là bị chặn. Giả sử $P$ dừng sau $t$ bước với đầu ra $m$. Theo @thm:inc-beta, có $c$ và $d$ mã hóa lần chạy. Init đúng, mỗi $s < t$ thỏa mãn bước của lệnh $\ell(s)$, và Fin đúng. Ngược lại, cho $c$, $d$, $t$ thỏa mãn công thức, và cho $c'_s$ là cấu hình đọc từ các vị trí $bs, \dots, bs + m + 1$. Init nói rằng $c'_0$ là cấu hình ban đầu. Với $s < t$, thành phần tuyển đúng chỉ ra một lệnh không phải lệnh dừng, và nó buộc $c'_{s+1}$ là cấu hình kế tiếp. Bằng quy nạp, $c'_s$ là cấu hình của lần chạy sau $s$ bước. Fin nói rằng lần chạy dừng tại $t$ với $m$ trong thanh ghi $0$.
:::

## Nhân chứng

Một trường hợp đúng của $\mathrm{Graph}_P$ có một nhân chứng, và một nhân chứng có thể được kiểm tra.

::: algorithm alg:ginc-witness (Dựng và kiểm tra một nhân chứng)
Đầu vào: một chương trình $P$ và các đầu vào $n_1, \dots, n_k$. Đầu ra: $c$, $d$, $t$ và $m$ thỏa mãn $\mathrm{Graph}_P$, hoặc không gì cả khi $P$ không dừng.

1. Chạy $P$. Nếu nó dừng sau $t$ bước với đầu ra $m$, viết lần chạy thành một dãy độ dài $b(t + 1)$.
2. Tìm $c$ và $d$ cho dãy đó bằng @alg:inc-beta.
3. Kiểm tra phần bị chặn. Một nguyên tử $B(i, u)$ là một phép lấy số dư. Một lượng từ $\exists u < S(c)$ có thành phần hội đầu tiên là $B(i, u)$ chỉ có một ứng viên, $u = \beta(c, d, i)$. Lượng từ $\forall s < t$ chạy qua $t$ giá trị.
:::

Bước 3 là lối tắt duy nhất. Cận $S(c)$ có hàng nghìn chữ số, và cuộc tìm kiếm qua nó trong @alg:pa-delta-zero sẽ không bao giờ kết thúc. Đáp số vẫn như nhau, vì $B(i, u)$ chỉ đúng với một $u$. Đoạn mã sau của `examples/F5/arith` dựng tác động của các bước 3 và 4.

```go file=examples/F5/arith/sigma.go region=effect
if in.Op == regm.Inc {
    return fol.Conj(Beta(l, Num(j+1)),
        Ex("u", fol.F("S", fol.V("c")), fol.Conj(Beta(a, u), Beta(b, fol.F("S", u)))))
}
zero := conj([]*fol.Formula{fol.Equals(u, Num(0)), Beta(b, Num(0)), Beta(l, Num(in.K))})
down := Ex("v", u, conj([]*fol.Formula{Beta(b, v), fol.Equals(fol.F("S", v), u), Beta(l, Num(j+1))}))
return Ex("u", fol.F("S", fol.V("c")), fol.Conj(Beta(a, u), fol.Disj(zero, down)))
```

Với chương trình cộng trên $(2, 1)$, lần chạy mất $11$ bước. Nhân chứng có $d = 59!$, và $c$ có $4891$ chữ số. Các bài kiểm thử kiểm tra nhân chứng của các chương trình cộng, nhân và trừ cắt cụt trên các đầu vào nhỏ, và kiểm tra rằng một đầu ra sai thì không qua được.

## Các tập Sigma-một

::: theorem thm:ginc-ce-sigma-one (Các tập c.e. là $\Sigma_1$) {lean="none: chứng minh cần kết quả rằng đồ thị của các hàm đệ quy bộ phận là Sigma một, mà thư viện này chưa phát biểu"}
Một tập $A \subseteq \mathbb{N}^k$ là c.e. khi và chỉ khi nó là $\Sigma_1$. Nó quyết định được khi và chỉ khi $A$ và phần bù của nó đều là $\Sigma_1$.
:::

::: proof
Cho $\exists y_1 \cdots \exists y_n \, \varphi$ định nghĩa $A$. Theo @alg:pa-delta-zero, $\varphi$ định nghĩa một quan hệ quyết định được, và $A$ là phép chiếu của nó. Vậy $A$ là c.e. theo @prop:cenum-projection, dùng qua hàm ghép cặp (@alg:rgm-pair). Ngược lại, cho $A$ là miền xác định của hàm của một chương trình $P$ (@def:cenum-ce). Khi đó $A$ được định nghĩa bởi $\exists y \, \mathrm{Graph}_P(x_1, \dots, x_k, y)$, công thức này là $\Sigma_1$ sau khi chuyển $\exists y$ vào khối lượng từ. Khẳng định thứ hai suy ra từ @thm:cenum-complement, cũng qua phép ghép cặp.
:::

Đặc biệt, tập dừng $K$ (@def:halt-halting-set) là $\Sigma_1$. Cho $U$ là chương trình phổ dụng của @alg:halt-universal, và đặt $\kappa(x) = \exists y \, \mathrm{Graph}_U(x, x, y)$. Khi đó $e \in K$ khi và chỉ khi $\mathfrak{N} \models \kappa(\bar{e})$. Chương 10 đếm các lượng từ xa hơn nữa: các tập của mục này là tầng đầu tiên của một hệ phân cấp.

::: check chk:ginc-definable
1. Với một chương trình có các thanh ghi $0$ đến $3$, $\mathrm{Init}$ có bao nhiêu nguyên tử $B$?
2. Vì sao các bước của $\mathrm{Graph}_P$ phải loại trừ các lệnh dừng?
3. Phần bù của $K$ có phải là một tập $\Sigma_1$ không?
:::
