---
title: "Tính bảng"
source: content/A8-representations-of-finite-groups/04-character-tables/07-ctab-dixon.md
source_hash: "83ada854"
translator: agent
reviewed_by: ""
---

## Phương pháp Burnside

Các hằng số lớp cho lại bảng, bằng đại số tuyến tính. Với mỗi lớp $C_i$, gọi $M_i$ là ma trận cỡ $r \times r$ có các hệ số $(M_i)_{jk} = a_{ijk}$. Với $\chi \in \operatorname{Irr}(G)$, gọi $w^\chi$ là vectơ có các thành phần $w^\chi_k = \omega_\chi(z_k) = |C_k|\chi(g_k)/\chi(1)$, nên $w^\chi_1 = 1$.

1. Các ma trận $M_i$ giao hoán với nhau. Chuyển vị của $M_i$ là ma trận của ánh xạ $u \mapsto z_iu$ trên tâm của $\mathbb{C}[G]$ trong cơ sở $z_1, \dots, z_r$. Các ánh xạ này giao hoán, vì các $z_i$ giao hoán.
2. Mỗi $w^\chi$ là một vectơ riêng của mọi $M_i$, với trị riêng $w^\chi_i$. Áp dụng $\omega_\chi$ vào $z_iz_j = \sum_k a_{ijk}z_k$. Ta được $w^\chi_iw^\chi_j = \sum_k a_{ijk}w^\chi_k = (M_iw^\chi)_j$.
3. Các vectơ $w^\chi$ độc lập tuyến tính. Ma trận có các hàng $w^\chi$ là $D_1^{-1}XD$, trong đó $X$ là bảng, $D$ chứa các cỡ của lớp và $D_1$ chứa các bậc, và $X$ khả nghịch (Mục 4.2).

Vậy các $M_i$ có một cơ sở chung gồm các vectơ riêng. Một không gian riêng chung là tập các $v$ với $M_iv = \lambda_iv$ cho mọi $i$, ứng với một danh sách cố định $\lambda$. Viết $v$ trong cơ sở $w^\chi$. Khi đó chỉ các $w^\chi$ có các trị riêng $w^\chi_i = \lambda_i$ với mọi $i$ mới có thể xuất hiện, tức là $w^\chi = \lambda$. Vậy mỗi không gian riêng chung là một đường thẳng. Burnside đã tính các bảng theo cách này: tách $\mathbb{C}^r$ thành các không gian riêng của $M_2$, tách mỗi không gian đó bằng $M_3$, và cứ thế tiếp tục. Cuối cùng còn lại $r$ đường thẳng, mỗi đường thẳng ứng với một $\chi$.

Từ đường thẳng của $\chi$, nhân $w$ với một vô hướng sao cho $w_1 = 1$. Khi đó $\chi(g_k) = \chi(1)w_k/|C_k|$, và bậc suy ra từ chuẩn. Gọi $k^*$ là lớp của $g_k^{-1}$. Khi đó $w_{k^*} = |C_k|\overline{\chi(g_k)}/\chi(1)$, và $\langle \chi, \chi \rangle = 1$ trở thành
$$ \chi(1)^2 = |G| \Big/ \sum_{k=1}^{r}\frac{w_kw_{k^*}}{|C_k|} . $$
@fig:ctab-dixon thực hiện điều này cho $S_4$. Ở đó, ma trận của các phép chuyển vị có năm trị riêng khác nhau, nên một mình nó đã tách $\mathbb{C}^5$ thành các đường thẳng.

::: figure fig:ctab-dixon {fig=a8-ctab-dixon width=0.95}
Bên trái: ma trận $M$ của lớp các phép chuyển vị của $S_4$, trong cơ sở gồm các lớp của $1$, $(1\ 2)$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$, $(1\ 2\ 3\ 4)$. Bên phải: các trị riêng $6, -6, 0, 2, -2$ của nó, các vectơ riêng với $w_1 = 1$, và các hàng $\chi(1)w_k/|C_k|$ của bảng.
:::

Với $S_3$ và các lớp $1$, $t$ và $c$ như ở Mục 4.6, các hằng số lớp cho
$$ M_t = \begin{pmatrix} 0 & 1 & 0 \\ 3 & 0 & 3 \\ 0 & 2 & 0 \end{pmatrix} . $$
Một vectơ riêng $(1, w_t, w_c)$ với trị riêng $\lambda$ có $w_t = \lambda$, $3 + 3w_c = \lambda^2$ và $2\lambda = \lambda w_c$. Với $\lambda \ne 0$, điều này cho $w_c = 2$ và $\lambda = \pm 3$. Với $\lambda = 0$, nó cho $w = (1, 0, -1)$. Các vectơ $(1, 3, 2)$ và $(1, -3, 2)$ cho $s = \sum_k w_kw_{k^*}/|C_k| = 6$, nên $\chi(1) = 1$, và cho các hàng $1, 1, 1$ và $1, -1, 1$. Vectơ $(1, 0, -1)$ cho $s = 1 + 0 + \frac{1}{2} = \frac{3}{2}$, nên $\chi(1)^2 = 4$, và cho hàng $2, 0, -1$.

## Phương pháp Dixon

Các trị riêng là các số đại số, và tính toán chính xác với chúng thì chậm. Năm 1967, Dixon thực hiện các bước như trên theo modulo một số nguyên tố $p$, và nhờ đó cho ra **thuật toán Burnside-Dixon**. Gọi $e$ là số mũ của $G$. Mỗi $\chi(g)$ là một tổng của các căn bậc $e$ của đơn vị, nên nó nằm trong $\mathbb{Z}[\zeta_e]$ với $\zeta_e = e^{2\pi i/e}$. Chọn một số nguyên tố $p \equiv 1 \pmod{e}$ với $p^2 > 4|G|$. Mọi ước nguyên tố của $|G|$ đều chia hết $e$, nên $p$ không chia hết $|G|$.

Nhóm $\mathbb{F}_p^\times$ là nhóm cyclic cấp $p - 1$, nên nó có một phần tử $z$ cấp $e$. Khi đó $z$ là một nghiệm của đa thức chia đường tròn $\Phi_e$ trong $\mathbb{F}_p$. Đa thức $\Phi_e$ bất khả quy (A5, Chương 7), nên $\mathbb{Z}[\zeta_e] \cong \mathbb{Z}[x]/(\Phi_e)$, và có một đồng cấu vành $\theta: \mathbb{Z}[\zeta_e] \to \mathbb{F}_p$ với $\theta(\zeta_e) = z$. Đồng cấu này mở rộng được cho các phân số $a/b$ với $p \nmid b$. Áp dụng $\theta$ cho mọi thứ ở trên.

- Mỗi $\chi(1)$ nhỏ hơn $p/2$, vì $\chi(1)^2 \le |G| < p^2/4$. Mỗi $|C_k|$ chia hết $|G|$. Vậy $p$ không chia hết số nào trong hai số này, và các $\theta(w^\chi)$ được xác định. Chúng là các vectơ riêng chung của các ma trận $M_i$ theo modulo $p$.
- Chúng độc lập trên $\mathbb{F}_p$. Hệ thức hàng $XDX^* = |G|I$ cho $\det X \cdot \overline{\det X} \cdot \prod_k|C_k| = |G|^r$, và vế phải khác $0$ theo modulo $p$. Vậy $\theta(\det X) \ne 0$.
- Như trên $\mathbb{C}$, mỗi không gian riêng chung theo modulo $p$ là một đường thẳng.

Từ đường thẳng, ta được $d = \chi(1)$ là nghiệm của $d^2 = |G|/s$ trong $\mathbb{F}_p$ với $d < p/2$, rồi được $x_k = \theta(\chi(g_k)) = dw_k/|C_k|$. Bước cuối cùng nâng $x_k$ trở lại $\mathbb{Z}[\zeta_e]$. Đặt $g = g_k$, và gọi $m_t$ là số trị riêng của $\rho(g)$ bằng $\zeta_e^t$, để có $\chi(g) = \sum_t m_t\zeta_e^t$. Tính tổng của một cấp số nhân, ta được
$$ m_t = \frac{1}{e}\sum_{l=0}^{e-1}\chi(g^l)\zeta_e^{-tl} . $$
Áp dụng $\theta$. Vì $0 \le m_t \le \chi(1) < p$, số dư của $m_t$ xác định $m_t$. Các giá trị $\chi(g^l)$ cần đến ánh xạ lũy thừa: lớp của $g_k^l$ với mỗi $k$ và $l$.

::: algorithm alg:ctab-dixon (Thuật toán Burnside và Dixon)
Đầu vào: một nhóm hữu hạn $G$ cho bởi bảng nhân của nó. Đầu ra: bảng đặc trưng của $G$, với các giá trị trong $\mathbb{Z}[\zeta_e]$.

1. Tính các lớp, với lớp của $1$ đứng đầu, các hằng số lớp $a_{ijk}$, số mũ $e$, các ánh xạ lũy thừa, và số nguyên tố nhỏ nhất $p \equiv 1 \pmod e$ với $p^2 > 4|G|$.
2. Bắt đầu với danh sách gồm một không gian, $\mathbb{F}_p^r$. Với $i = 2, \dots, r$, thay mỗi không gian có số chiều lớn hơn $1$ bằng các không gian riêng của nó đối với $M_i$ theo modulo $p$. Thất bại nếu số đường thẳng còn lại khác $r$.
3. Với mỗi đường thẳng, chọn $w$ với $w_1 = 1$. Tính $s = \sum_k w_kw_{k^*}/|C_k|$ và nghiệm $d < p/2$ của $d^2 = |G|/s$ theo modulo $p$.
4. Đặt $x_k = dw_k/|C_k|$. Với mỗi lớp $k$ và mỗi $t < e$, tính $m_t = \frac{1}{e}\sum_l x_{k,l}z^{-tl}$ theo modulo $p$, trong đó $x_{k,l}$ là giá trị $x$ tại lớp của $g_k^l$. Trả về $\chi(g_k) = \sum_t m_t\zeta_e^t$.
:::

Gói `examples/A8/chartab` làm theo các bước này. Nó đếm các cặp cho $a_{ijk}$ trên bảng nhân. Bước 2 là vòng lặp sau, trong đó `eigenspace` trả về một cơ sở của không gian riêng của $M_i$ ứng với $\lambda$ bên trong không gian sinh bởi `B`.

```go file=examples/A8/chartab/chartab.go region=dixon
start := make([][]int64, r)
for k := range start {
    start[k] = make([]int64, r)
    start[k][k] = 1
}
spaces := [][][]int64{start}
for i := 1; i < r; i++ {
    var next [][][]int64
    for _, B := range spaces {
        if len(B) == 1 {
            next = append(next, B)
            continue
        }
        for lambda := int64(0); lambda < p; lambda++ {
            if E := eigenspace(a[i], B, lambda, p); len(E) > 0 {
                next = append(next, E)
            }
        }
    }
    spaces = next
}
```

Các bước 3 và 4 cho một vectơ `w` như sau. Ở đây `z` có cấp $e$ theo modulo $p$, `pow[k][l]` là lớp của $g_k^l$, và giá trị được lưu dưới dạng một đa thức theo $\zeta_e$, như ở Chương 3.

```go file=examples/A8/chartab/chartab.go region=values
s := int64(0)
for k := range w {
    s = mod(s+w[k]*w[inv[k]]%p*inverse(int64(cl.Size[k]), p), p)
}
d2 := order % p * inverse(s, p) % p
d := int64(1)
for d < p && d*d%p != d2 {
    d++
}
x := make([]int64, r) // chi(Rep[k]) modulo p
for k := range x {
    x[k] = d * w[k] % p * inverse(int64(cl.Size[k]), p) % p
}
for k := range x {
    v := characters.Int(e, 0)
    for t := 0; t < e; t++ {
        m := int64(0)
        for l := 0; l < e; l++ {
            m = mod(m+x[pow[k][l]]*power(z, int64((e-t)*l%e), p), p)
        }
        m = m * inverse(int64(e), p) % p
        v.C[t].SetInt64(m)
    }
    T[n] = append(T[n], v)
}
```

Một bảng cần được kiểm tra trước khi dùng. Thuật toán thứ hai kiểm tra một bảng theo các sự kiện của các Chương 3 và 4.

::: algorithm alg:ctab-check (Kiểm tra một bảng)
Đầu vào: các lớp của $G$ và một bảng $T$ với các giá trị trong $\mathbb{Q}(\zeta_m)$. Đầu ra: thành công, hoặc phép kiểm tra đầu tiên bị thất bại.

1. Kiểm tra rằng các hàng trực chuẩn, bằng @alg:chor-inner.
2. Kiểm tra rằng $\sum_\chi \chi(g_c)\overline{\chi(g_d)} = \delta_{cd}|G|/|C_c|$ với mọi lớp $c$ và $d$.
3. Kiểm tra rằng mỗi bậc là một số nguyên dương chia hết $|G|$, và rằng tổng các bình phương của các bậc bằng $|G|$.
:::

```go file=examples/A8/chartab/chartab.go region=check
for i := range T {
    for j := range T {
        want := characters.Int(m, 0)
        if i == j {
            want = characters.Int(m, 1)
        }
        if !characters.Equal(characters.Inner(cl, T[i], T[j]), want) {
            return fmt.Errorf("the rows %d and %d are not orthonormal", i, j)
        }
    }
}
for c := range r {
    for d := range r {
        s, want := characters.Int(m, 0), characters.Int(m, 0)
        for _, chi := range T {
            s = s.Add(chi[c].Mul(chi[d].Conj()))
        }
        if c == d {
            want = characters.Int(m, int64(n/cl.Size[c]))
        }
        if !characters.Equal(s, want) {
            return fmt.Errorf("the columns %d and %d fail column orthogonality", c, d)
        }
    }
}
sum := int64(0)
for _, chi := range T {
    q, ok := chi[cl.Of[0]].Rational()
    if !ok || !q.IsInt() || q.Sign() <= 0 || int64(n)%q.Num().Int64() != 0 {
        return fmt.Errorf("the degree %v does not divide %d", chi[cl.Of[0]].C, n)
    }
    sum += q.Num().Int64() * q.Num().Int64()
}
if sum != int64(n) {
    return fmt.Errorf("the squares of the degrees add up to %d, not %d", sum, n)
}
```

Tính chia hết ở bước 3 là một định lý của Chương 7, và ở đây nó là thêm một phép kiểm tra. Các phép kiểm thử chạy thuật toán trên các nhóm của cuốn sách này và kiểm tra từng kết quả. Các số nguyên tố là $7$ cho $S_3$, $13$ cho $S_4$ và $\mathrm{SL}_2(\mathbb{F}_3)$, $31$ cho $A_5$, $61$ cho $S_5$ và $73$ cho $\mathrm{GL}_2(\mathbb{F}_3)$. Bảng của $S_4$ là bảng của Mục 4.1. Với $A_5$, chương trình tìm ra $\varphi$ dưới dạng $1 + \zeta_{30}^6 + \zeta_{30}^{24}$, và nó kiểm tra $\varphi^2 = \varphi + 1$. Các bậc là $1, 1, 4, 4, 5, 5, 6$ cho $S_5$, $1, 1, 1, 2, 2, 2, 3$ cho $\mathrm{SL}_2(\mathbb{F}_3)$, và $1, 1, 2, 2, 2, 3, 3, 4$ cho $\mathrm{GL}_2(\mathbb{F}_3)$. Các phép kiểm thử cũng xác nhận rằng $D_4$ và $Q_8$ cho cùng một bảng.

::: check chk:ctab-dixon
1. Vì sao trị riêng của $M_i$ trên $w^\chi$ bằng thành phần $w^\chi_i$?
2. Với $A_5$, tìm $e$ và kiểm tra rằng $p = 31$ thỏa mãn cả hai điều kiện.
3. Trong @fig:ctab-dixon, tính $\chi(1)$ từ vectơ riêng $(1, 2, -1, 0, -2)$.
:::
