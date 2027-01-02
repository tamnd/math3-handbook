---
title: "Tích ba"
source: content/A20-kac-moody-algebras/08-macdonald-identities/02-macd-triple.md
source_hash: "8648b210"
translator: agent
reviewed_by: ""
---

Đồng nhất thức mẫu thức của ma trận afin nhỏ nhất là một đồng nhất thức hai biến. Ta liệt kê nhóm Weyl cùng với các dấu và các số mũ của nó, và ta được tích ba Jacobi.

## Bối cảnh

Lấy $A = \begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix}$ với các chỉ số $0, 1$, và ký hiệu của @sec:wkch-opening. Ta viết $(a, b)$ cho $a\alpha_0 + b\alpha_1$ và
$$ u = e^{-\alpha_0}, \qquad v = e^{-\alpha_1}, \qquad e^{-(a, b)} = u^a v^b . $$
Các nghiệm dương là $(n, n - 1)$, $(n - 1, n)$ và $(n, n)$ với $n \ge 1$, mỗi nghiệm có bội $1$. Đây là @prop:afla-roots cho $\mathfrak{sl}_2$, với $\delta = \alpha_0 + \alpha_1$. Nhóm Weyl $W$ sinh bởi $r_0$ và $r_1$. Nó là nhóm nhị diện vô hạn của @ex:rirt-dihedral, và $\varepsilon(w) = (-1)^{\ell(w)}$ (@lem:wkch-sign).

Một tổng hình thức $\sum_{a, b \ge 0} c_{ab}\, e^{-(a, b)}$ nằm trong $\mathcal{E}$, và tích của hai tổng như vậy trong $\mathcal{E}$ có các hệ số $\sum c_{ab} c'_{a'b'}$ lấy trên $a + a' = a''$ và $b + b' = b''$. Vậy các tổng này lập thành vành $\mathbb{Z}[\![u, v]\!]$ các chuỗi lũy thừa hình thức, và một tích vô hạn trong $\mathcal{E}$ là cùng tích vô hạn đó trong $\mathbb{Z}[\![u, v]\!]$. Với $j \in \mathbb{Z}$, đặt
$$ T_j = \frac{j(j + 1)}{2} . $$
Khi đó $T_j \ge 0$ và $T_{-1-j} = T_j$ với mọi $j$. Các giá trị $T_0, T_1, T_2, \dots$ là các số tam giác $0, 1, 3, 6, \dots$.

## Đồng nhất thức

::: theorem thm:macd-triple (Tích ba Jacobi) {lean="none: planned for Math3/A20/Ch08Macdonald.lean, which is not written yet"}
Trong $\mathbb{Z}[\![u, v]\!]$,
$$ \prod_{n \ge 1} (1 - u^n v^{n-1})(1 - u^{n-1} v^n)(1 - u^n v^n) = \sum_{j \in \mathbb{Z}} (-1)^j u^{T_j} v^{T_{j-1}} . $$ {#eq:macd-triple}
Cả hai vế nằm trong vành con $\mathbb{Z}[v][\![u]\!]$ gồm các chuỗi lũy thừa theo $u$ có hệ số là các đa thức theo $v$, và đồng nhất thức đúng trong vành con đó.
:::

Kế hoạch của chứng minh gồm bốn dòng.

1. Đồng nhất thức mẫu thức biến tích thành một tổng trên $W$.
2. Một bước từ $w$ đến $r_iw$ dời điểm $\rho - w\rho$ bởi một ánh xạ afin.
3. Các điểm $\rho - w\rho$ là các điểm $E(j) = (T_j, T_{j-1})$, và dấu của $E(j)$ là $(-1)^j$.
4. Các phần tử khác nhau của $W$ cho các điểm khác nhau.

::: proof
*Bước 1.* Ma trận $A$ đối xứng, nên nó đối xứng hóa được. Theo @thm:wkch-denominator,
$$ \prod_{n \ge 1} (1 - u^n v^{n-1})(1 - u^{n-1} v^n)(1 - u^n v^n) = \sum_{w \in W} \varepsilon(w)\, e^{-(\rho - w\rho)} . $$
Theo @def:ivbf-weyl-vector, $\langle \rho, \alpha_i^\vee \rangle = 1$, nên $r_i\rho = \rho - \alpha_i$.

*Bước 2.* Với $w \in W$ và $i \in \{0, 1\}$,
$$ \rho - r_iw\rho = (\rho - r_i\rho) + r_i(\rho - w\rho) = \alpha_i + r_i(\rho - w\rho) . $$
Ở đây $r_0(a, b) = (2b - a, b)$ và $r_1(a, b) = (a, 2a - b)$, vì $\langle (a, b), \alpha_0^\vee \rangle = 2a - 2b$ và $\langle (a, b), \alpha_1^\vee \rangle = 2b - 2a$. Vậy nếu $\rho - w\rho = (a, b)$ thì
$$ \rho - r_0w\rho = (2b - a + 1,\ b), \qquad \rho - r_1w\rho = (a,\ 2a - b + 1) . $$

*Bước 3.* Đặt $E(j) = (T_j, T_{j-1})$ với $j \in \mathbb{Z}$. Một phép tính ngắn cho $2T_{j-1} - T_j + 1 = T_{j-2} = T_{1-j}$ và $2T_j - T_{j-1} + 1 = T_{j+1} = T_{-2-j}$. Ngoài ra $T_{j-1} = T_{-j}$ và $T_j = T_{-1-j}$. Vậy hai ánh xạ của Bước 2 gửi $E(j)$ đến
$$ E(\sigma_0(j)) \text{ với } \sigma_0(j) = 1 - j, \qquad E(\sigma_1(j)) \text{ với } \sigma_1(j) = -1 - j . $$
Ánh xạ $E$ là đơn ánh. Thật vậy, $T_j = T_{j'}$ cho $j' = j$ hoặc $j' = -1 - j$. Trong trường hợp thứ hai $T_{j'-1} = T_{j+1}$, và $T_{j+1} = T_{j-1}$ sẽ đòi hỏi $j + 1 = -j$, nhưng không có số nguyên nào thỏa phương trình này.

Điểm $\rho - 1\rho = (0, 0)$ là $E(0)$. Mỗi $w$ là một tích các phần tử sinh $r_i$, nên bằng quy nạp theo độ dài của một tích như vậy, $\rho - w\rho = E(j(w))$ với một $j(w) \in \mathbb{Z}$, và $j(r_iw) = \sigma_i(j(w))$. Mỗi $\sigma_i$ đổi tính chẵn lẻ của $j$, và $\varepsilon(r_iw) = -\varepsilon(w)$ theo @lem:wkch-sign. Vậy $\varepsilon(w) = (-1)^{j(w)}$. Mọi $j$ đều xuất hiện: $\sigma_0\sigma_1(j) = j + 2$ và $\sigma_1\sigma_0(j) = j - 2$, nên từ $j(1) = 0$, $j(r_0) = 1$ và $j(r_1) = -1$ ta đạt tới mọi số nguyên.

*Bước 4.* Cho $j(w) = j(w')$. Khi đó $w\rho = w'\rho$, nên $x = w'^{-1}w$ giữ cố định $\rho$. Ta có thể lấy $\rho$ nhận giá trị thực trên $\mathfrak{h}_{\mathbb{R}}$, vì việc đổi $\rho$ một lượng $c\delta$ không làm thay đổi $\rho - w\rho$. Cho $h = \nu^{-1}(\rho) \in \mathfrak{h}_{\mathbb{R}}$. Khi đó $\langle \alpha_i, h \rangle = (\alpha_i \mid \rho) = \frac12(\alpha_i \mid \alpha_i) > 0$ theo @eq:ivbf-rho, nên $h$ nằm trong buồng cơ bản $C$. Vì $\nu$ giao hoán với $W$, ta có $xh = h$. Theo @lem:rirt-chamber, $x$ là một tích các phép phản xạ $r_i$ với $\langle \alpha_i, h \rangle = 0$. Không có $i$ nào như vậy, nên $x = 1$ và $w = w'$.

Vậy $w \mapsto j(w)$ là một song ánh từ $W$ lên $\mathbb{Z}$. Số hạng ứng với $w$ là $(-1)^j u^{T_j} v^{T_{j-1}}$ với $j = j(w)$, và đây là @eq:macd-triple.

*Vành con.* Chỉ có một nhân tử có bậc theo $u$ bằng $0$, đó là $1 - v$ (trường hợp $n = 1$ của nhân tử ở giữa). Modulo $u^{N+1}$, tích bằng tích hữu hạn của các nhân tử có $n \le N + 1$, và tích hữu hạn này nằm trong $\mathbb{Z}[v][\![u]\!]$. Ở vế phải, chỉ có hữu hạn $j$ có $T_j \le N$. Vậy cả hai vế nằm trong $\mathbb{Z}[v][\![u]\!]$, và tích vô hạn ở đó là cùng chuỗi với tích vô hạn trong $\mathbb{Z}[\![u, v]\!]$.
:::

Vậy tổng trên nhóm nhị diện vô hạn trong @eq:wkch-opening là tổng trên $j \in \mathbb{Z}$ trong @eq:macd-triple. Phần tử có $j(w) = j$ là tích luân phiên của $|j|$ phần tử sinh, với nhân tử ngoài cùng bên trái là $r_0$ khi $j > 0$ và là $r_1$ khi $j < 0$. Macdonald gọi trường hợp $A_1$ của đồng nhất thức của ông là một dạng của một đồng nhất thức theta nổi tiếng của Jacobi [@macdonald1972, p. 93]. Dạng của chính Jacobi dùng hai biến $q$ và $x$ với $u = qx$ và $v = q/x$; ta đến dạng đó trong @cor:macd-jacobi.

@fig:macd-lattice vẽ quỹ đạo như một đường đi. Đường đi luân phiên giữa các bước ngang và các bước dọc, và nó đi ra vô cực theo cả hai hướng, giống như nhóm nhị diện vô hạn. Hàm `TripleProduct` nhân các nhân tử của @eq:macd-triple, và hàm `TripleSum` cộng các số hạng $(-1)^j u^{T_j} v^{T_{j-1}}$.

::: figure fig:macd-lattice {fig=a20-macd-lattice width=0.8}
Các điểm $E(j) = (T_j, T_{j-1})$ với $|j| \le 4$ trong mặt phẳng các bậc $(a, b)$, với giá trị của $j$ tại mỗi điểm. Các điểm tô đặc có $j$ chẵn và dấu $+$; các điểm rỗng có $j$ lẻ và dấu $-$. Một bước ngang là $r_0$, ánh xạ gửi $j$ đến $1 - j$; một bước dọc là $r_1$, ánh xạ gửi $j$ đến $-1 - j$. Mọi điểm nằm trên parabol $(a - b)^2 = a + b$.
:::

```go file=examples/A20/macdonald/macdonald.go region=triple
// TripleProduct returns Π_{n>=1} (1 - u^n v^n)(1 - u^{n-1} v^n)(1 - u^n v^{n-1}), cut after a, b <= N.
func TripleProduct(n int) Bi {
    s := newBi(n)
    s[0][0] = 1
    for k := 1; k <= n+1; k++ {
        s.mulBinom(k, k)
        s.mulBinom(k-1, k)
        s.mulBinom(k, k-1)
    }
    return s
}

// TripleSum returns Σ_{j in Z} (-1)^j u^{j(j+1)/2} v^{j(j-1)/2}, cut after a, b <= N.
func TripleSum(n int) Bi {
    s := newBi(n)
    for j := -2*n - 2; j <= 2*n+2; j++ {
        a, b := j*(j+1)/2, j*(j-1)/2
        if a <= n && b <= n {
            s[a][b] = add(s[a][b], sign(j))
        }
    }
    return s
}

```

Phép kiểm thử `TestTriple` kiểm tra rằng hai vế trùng nhau với mọi bậc $a, b \le 60$. Nó cũng tính các điểm $\rho - w\rho$ có chiều cao không quá $60$ bằng các phép phản xạ, như trong Chương 7. Đó là các điểm $E(j)$ với $j^2 \le 60$, với các dấu $(-1)^j$.

::: check chk:macd-triple

1. Tìm $j(r_0r_1r_0)$ bằng các ánh xạ $\sigma_i$ (nhân tử ngoài cùng bên phải tác động trước), và kiểm tra dấu.
2. Những điểm $E(j)$ nào có chiều cao $a + b = 16$? Tìm $j$ và $w$ ứng với mỗi điểm.
:::
