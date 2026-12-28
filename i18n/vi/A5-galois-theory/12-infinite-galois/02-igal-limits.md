---
title: Giới hạn ngược và nhóm profinite
source: content/A5-galois-theory/12-infinite-galois/02-igal-limits.md
source_hash: "7b81db83"
translator: agent
reviewed_by: ""
---

Các số nguyên profinite được dựng từ các nhóm hữu hạn $\mathbb{Z}/n$ và các ánh xạ rút gọn giữa chúng. Cùng phép dựng đó dùng được cho mọi họ các nhóm được nối với nhau bởi các ánh xạ tương thích. Mục này cho công thức tổng quát và các ví dụ đầu tiên của nó, các số nguyên $p$-adic.

## Hệ ngược

Một tập định hướng là một tập $I$ với một thứ tự bộ phận trong đó hai phần tử bất kỳ có một cận trên. Các số nguyên dương được sắp theo quan hệ chia hết tạo thành một tập như vậy: cả $m$ và $n$ đều chia hết $\operatorname{lcm}(m, n)$. Các số nguyên dương với thứ tự thông thường tạo thành một tập khác.

::: definition def:igal-inverse-limit (Giới hạn ngược)
Cho $I$ là một tập định hướng. Một hệ ngược các nhóm trên $I$ là một họ các nhóm $G_i$, $i \in I$, với một đồng cấu $\pi_{ij} \colon G_j \to G_i$ cho mỗi cặp $i \leq j$. Các ánh xạ phải thỏa mãn $\pi_{ii} = \mathrm{id}$ và $\pi_{ij}\pi_{jk} = \pi_{ik}$ với $i \leq j \leq k$. **Giới hạn ngược** của hệ là nhóm con
$$ \varprojlim G_i = \Big\{ (g_i)_{i \in I} \in \prod_{i \in I} G_i : \pi_{ij}(g_j) = g_i \text{ với mọi } i \leq j \Big\} $$
của tích. Ánh xạ $\pi_i \colon \varprojlim G_i \to G_i$ lấy thành phần thứ $i$.
:::

::: lean def:igal-inverse-limit
:::

Điều kiện $\pi_{ij}(g_j) = g_i$ đóng với phép nhân và phép lấy nghịch đảo, vì mỗi $\pi_{ij}$ là một đồng cấu. Vậy giới hạn ngược là một nhóm con. Theo cùng cách đó, một hệ ngược các vành, với các đồng cấu vành, có giới hạn ngược là một vành.

::: definition def:igal-profinite-group (Nhóm profinite)
Một **nhóm profinite** là một nhóm có dạng $\varprojlim G_i$ với một hệ ngược các nhóm hữu hạn $G_i$, cùng với các hạt nhân của các ánh xạ $\pi_i$.
:::

::: lean def:igal-profinite-group
:::

Các hạt nhân quan trọng vì chúng cho nhóm hình dạng của nó. Hai phần tử gần nhau khi chúng trùng nhau trong nhiều $G_i$, tức là khi thương của chúng nằm trong một hạt nhân nhỏ. @sec:igal-krull biến điều này thành một tôpô.

Ta đã có sẵn hai ví dụ. Các nhóm $\mathbb{Z}/n$ với các phép rút gọn $\mathbb{Z}/n \to \mathbb{Z}/m$ cho $m \mid n$ cho $\widehat{\mathbb{Z}} = \varprojlim \mathbb{Z}/n$. Đây là các vành, nên $\widehat{\mathbb{Z}}$ là một vành. Mọi nhóm hữu hạn $G$ đều là nhóm profinite: lấy $I = \{1\}$ và $G_1 = G$.

## Các số nguyên p-adic

Cố định một số nguyên tố $p$ và sắp các số mũ $k \geq 1$ theo thứ tự thông thường. Các vành $\mathbb{Z}/p^k$ với các phép rút gọn $\mathbb{Z}/p^{k+1} \to \mathbb{Z}/p^k$ cho vành $\mathbb{Z}_p = \varprojlim \mathbb{Z}/p^k$ các số nguyên $p$-adic. Một phần tử là một dãy $(x_1, x_2, \dots)$ với $x_k \in \mathbb{Z}/p^k$ và $x_{k+1} \equiv x_k \pmod{p^k}$. Trong N3, cùng vành này là quả cầu đơn vị đóng của $\mathbb{Q}_p$, và dãy là $(x \bmod p^k)_k$.

Với $p = 2$, các lựa chọn tạo thành một cây nhị phân (@fig:igal-tree). Mỗi phần tử của $\mathbb{Z}/2^k$ có hai phần tử nâng lên $\mathbb{Z}/2^{k+1}$, cụ thể là $x$ và $x + 2^k$. Một phần tử của $\mathbb{Z}_2$ là một đường đi trong cây xuất phát từ gốc.

::: figure fig:igal-tree {fig=a5-igal-tree width=0.95}
Hệ ngược $\mathbb{Z}/2 \leftarrow \mathbb{Z}/4 \leftarrow \mathbb{Z}/8 \leftarrow \mathbb{Z}/16$ dưới dạng một cây. Mỗi lớp dư modulo $2^{k+1}$ được nối với phép rút gọn của nó modulo $2^k$. Đường đi $1, 3, 7, 15, \dots$ là số nguyên 2-adic $-1$, và đường đi $1, 3, 3, 11, \dots$ là $1/3$.
:::

::: example ex:igal-two-adic (Hai số nguyên 2-adic)
Số nguyên $-1$ là đường đi $(1, 3, 7, 15, \dots)$, với $x_k = 2^k - 1$. Số $1/3$ cũng là một số nguyên 2-adic. Ở mỗi tầng, 3 là số lẻ, nên nó có nghịch đảo modulo $2^k$:
$$ \begin{aligned} 3 \cdot 1 &\equiv 1 \pmod 2, & 3 \cdot 3 &\equiv 1 \pmod 4 \text{ và} \pmod 8, \\ 3 \cdot 11 &\equiv 1 \pmod{16} \text{ và} \pmod{32}, & 3 \cdot 43 &\equiv 1 \pmod{64} . \end{aligned} $$
Các nghịch đảo này tương thích, vì một nghịch đảo modulo $2^{k+1}$ rút gọn thành một nghịch đảo modulo $2^k$. Vậy $1/3 = (1, 3, 3, 11, 11, 43, \dots)$, và $3 \cdot (1/3) = 1$ trong $\mathbb{Z}_2$. Số nguyên 2 không có nghịch đảo, vì $2x \equiv 1 \pmod 2$ không có nghiệm.
:::

Cùng lập luận đó chỉ ra rằng $x \in \mathbb{Z}_p$ là phần tử khả nghịch khi và chỉ khi $x_1 \neq 0$. Vậy nhóm các phần tử khả nghịch là $\mathbb{Z}_p^\times = \varprojlim (\mathbb{Z}/p^k)^\times$, một nhóm profinite. Hàm `Inverses` tính các tầng của $1/a$.

```go file=examples/A5/profinite/profinite.go region=units
// Order returns the multiplicative order of a modulo m, for gcd(a, m) = 1.
func Order(a, m int) int {
    x := Mod(a, m)
    for k := 1; ; k++ {
        if x == 1%m {
            return k
        }
        x = x * Mod(a, m) % m
    }
}

// Inverses returns the inverses of a modulo p, p^2, ..., p^k. They form a
// compatible family, the p-adic integer 1/a.
func Inverses(a, p, k int) []int {
    var out []int
    q := 1
    for j := 1; j <= k; j++ {
        q *= p
        for x := 1; x < q; x++ {
            if Mod(a*x, q) == 1 {
                out = append(out, x)
                break
            }
        }
    }
    return out
}
```

## Các giới hạn lớn đến mức nào

Một đường đi trong cây của @fig:igal-tree là một dãy các chữ số nhị phân $b_1, b_2, \dots$, với $x_k = b_1 + 2b_2 + \dots + 2^{k-1}b_k$. Mọi dãy chữ số đều cho một đường đi. Vậy $\mathbb{Z}_2$ song ánh với tập mọi dãy 0-1. Theo lập luận đường chéo của Cantor (@thm:cantor-diagonal), $\mathbb{Z}_2$ không đếm được. Các số nguyên là các đường đi có dãy chữ số kết thúc bằng toàn số 0 hoặc toàn số 1.

::: proposition prop:igal-zhat-product (Các số nguyên profinite như một tích) {lean="none: phát biểu so sánh các số nguyên profinite với một tích các số nguyên p-adic, và được để lại cho một lượt sau"}
Ánh xạ gửi $(a_n)_n \in \widehat{\mathbb{Z}}$ tới họ $\big((a_{\ell^k})_{k \geq 1}\big)_{\ell}$, trên mọi số nguyên tố $\ell$, là một đẳng cấu vành
$$ \widehat{\mathbb{Z}} \to \prod_{\ell \text{ nguyên tố}} \mathbb{Z}_\ell . $$
Đặc biệt, $\widehat{\mathbb{Z}}$ không đếm được, trong khi nhóm con $\mathbb{Z}$ của nó đếm được.
:::

::: proof
Ánh xạ này là một đồng cấu vành, vì các phép toán tác động theo từng tầng. Nó là đơn ánh: nếu $a_{\ell^k} = 0$ với mọi lũy thừa nguyên tố, viết $n = \ell_1^{k_1}\cdots\ell_r^{k_r}$. Tính tương thích cho $a_n \equiv 0$ modulo mỗi $\ell_i^{k_i}$, nên $a_n = 0$ theo định lý phần dư Trung Hoa (@cor:rcrt-f1).

Nó là toàn ánh. Cho trước $x^{(\ell)} \in \mathbb{Z}_\ell$ với mỗi $\ell$, gọi $a_n$ là lớp có $a_n \equiv x^{(\ell)}_{k} \pmod{\ell^{k}}$ với mỗi lũy thừa nguyên tố $\ell^{k}$ chia hết đúng $n$. Nếu $m \mid n$ thì $a_n \bmod m$ thỏa mãn các điều kiện xác định $a_m$. Vậy họ này tương thích, và nó được ánh xạ tới họ đã cho. Khẳng định cuối suy ra từ nhân tử không đếm được $\mathbb{Z}_2$.
:::

Qua đẳng cấu này, họ $e$ của @ex:igal-not-power là $(0, 1, 1, 1, \dots)$: bằng không trong $\mathbb{Z}_2$ và bằng một trong $\mathbb{Z}_\ell$ với mỗi $\ell$ lẻ. Điều này giải thích $e^2 = e$, và nó chỉ ra một lần nữa rằng $e$ không phải là một số nguyên. Frobenius là $(1, 1, 1, \dots)$ trong mọi nhân tử.

::: check chk:igal-limits
1. Viết số nguyên 3-adic $-1$ dưới dạng một dãy $(x_1, x_2, x_3)$ các lớp dư modulo $3, 9, 27$.
2. Tìm $1/5$ trong $\mathbb{Z}_2$ đến tầng $2^4$.
3. Phần tử nào của $\mathbb{Z}_2 \times \mathbb{Z}_3 \times \mathbb{Z}_5 \times \cdots$ tương ứng với số nguyên 6?
:::
