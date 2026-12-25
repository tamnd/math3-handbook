---
title: "Nhóm bất biến và các hàm tử dẫn xuất của nó"
source: content/A10-homological-algebra/06-group-cohomology/02-grco-definition.md
source_hash: "03a27b6f"
translator: agent
reviewed_by: ""
---

## Định nghĩa

Cho $G$ là một nhóm. Một *$G$-môđun* là một nhóm abel $A$ mà $G$ tác động lên bằng các tự đẳng cấu. Điều này cũng là một môđun trái trên vành nhóm $\mathbb{Z}[G]$, mà các phần tử là các tổng hữu hạn $\sum n_g g$. Ta viết $\operatorname{Hom}_G$ và $\otimes_G$ thay cho $\operatorname{Hom}_{\mathbb{Z}[G]}$ và $\otimes_{\mathbb{Z}[G]}$. Nhóm $\mathbb{Z}$ với $gn = n$ là *môđun tầm thường*. Đồng cấu $\varepsilon\colon \mathbb{Z}[G] \to \mathbb{Z}$ với $\varepsilon(g) = 1$ là ánh xạ bổ sung. Hạt nhân $I_G$ của nó là iđêan bổ sung, và các phần tử $g - 1$ với $g \neq 1$ là một cơ sở của $I_G$ như một nhóm abel.

Một $G$-môđun $A$ có một môđun con lớn nhất và một môđun thương lớn nhất mà trên đó mọi $g \in G$ tác động như ánh xạ đồng nhất. Chúng là *nhóm bất biến* và **nhóm đối bất biến**
$$ A^G = \{ a \in A : ga = a \text{ với mọi } g \in G \} , \qquad A_G = A/I_GA . $$
Một đồng cấu $\mathbb{Z} \to A$ của các $G$-môđun là việc chọn một phần tử bất biến, nên $A^G = \operatorname{Hom}_G(\mathbb{Z}, A)$. Tương tự, $A_G = \mathbb{Z} \otimes_G A$. Vậy $A \mapsto A^G$ là khớp trái, và $A \mapsto A_G$ là khớp phải.

::: definition def:grco-cohomology (Đối đồng điều của nhóm)
**Đối đồng điều của nhóm** $H^n(G, A)$ là giá trị tại $A$ của hàm tử dẫn xuất phải bậc $n$ của $A \mapsto A^G$, trên phạm trù các $G$-môđun.
:::

::: lean def:grco-cohomology
:::

::: definition def:grco-homology (Đồng điều của nhóm)
**Đồng điều của nhóm** $H_n(G, A)$ là giá trị tại $A$ của hàm tử dẫn xuất trái bậc $n$ của $A \mapsto A_G$.
:::

::: lean def:grco-homology
:::

Vậy $H^0(G, A) = A^G$ và $H_0(G, A) = A_G$, và một dãy khớp ngắn các $G$-môđun cho các dãy khớp dài của cả hai. Theo @def:exto-ext và @def:exto-tor,
$$ H^n(G, A) = \operatorname{Ext}^n_{\mathbb{Z}[G]}(\mathbb{Z}, A) , \qquad H_n(G, A) = \operatorname{Tor}_n^{\mathbb{Z}[G]}(\mathbb{Z}, A) . $$ {#eq:grco-ext}
Đây không chỉ là một tên mới. Ext và Tor có thể tính được bằng một giải thức của biến thứ nhất (@thm:exto-ext-balance, @thm:exto-tor-balance). Cho $P \to \mathbb{Z}$ là một giải thức bởi các $G$-môđun xạ ảnh. Khi đó với mọi $A$
$$ H^n(G, A) = H^n(\operatorname{Hom}_G(P, A)) , \qquad H_n(G, A) = H_n(P \otimes_G A) , $$ {#eq:grco-resolution}
trong đó $P$ thành một phức các môđun phải nhờ $pg = g^{-1}p$. Vi phân của $\operatorname{Hom}_G(P, A)$ là $f \mapsto fd$. Phức Hom của Chương 1 có dấu $(-1)^{n+1}$ ở bậc $n$, nhưng các hạt nhân và các ảnh là như nhau. Chỉ các đồng cấu nối thay đổi. Trong chương này $\delta$ là đồng cấu nối của các phức có vi phân $f \mapsto fd$. Phép nhân với $(-1)^{n(n+1)/2}$ ở bậc $n$ là đẳng cấu đến các hàm tử dẫn xuất tương thích với $\delta$ (@eq:exto-epsilon).

## Giải thức bar

Có một giải thức tồn tại với mọi nhóm. Cho $F_n$ là nhóm abel tự do trên $G^{n+1}$, mà $G$ tác động lên bởi $g(g_0, \dots, g_n) = (gg_0, \dots, gg_n)$. Đặt
$$ d(g_0, \dots, g_n) = \sum_{i=0}^{n} (-1)^i (g_0, \dots, \widehat{g_i}, \dots, g_n) , $$ {#eq:grco-bar-homogeneous}
trong đó dấu mũ có nghĩa là thành phần đó bị bỏ đi. Cho $\varepsilon\colon F_0 = \mathbb{Z}[G] \to \mathbb{Z}$ là ánh xạ bổ sung. Ta cũng viết
$$ [g_1 | g_2 | \cdots | g_n] = (1, \ g_1, \ g_1g_2, \ \dots, \ g_1g_2 \cdots g_n) \in F_n . $$
Đây là đường đi từ $1$ theo các mũi tên $g_1, g_2, \dots, g_n$, như trong @fig:grco-bar.

::: figure fig:grco-bar {fig=a10-grco-bar width=0.95}
Phần tử $[g|h|k]$ là một đường đi gồm ba mũi tên với các đỉnh $1$, $g$, $gh$, $ghk$. Vi phân bỏ đi mỗi lần một đỉnh. Mặt thứ nhất bắt đầu tại $g$, nên nó là $g$ nhân với một đường đi từ $1$. Hai mặt ở giữa nối hai mũi tên, và mặt cuối bỏ một mũi tên.
:::

::: theorem thm:grco-bar (Giải thức bar)
Phức $\cdots \to F_2 \to F_1 \to F_0 \to \mathbb{Z} \to 0$ là khớp, và $F_n$ là một $G$-môđun tự do với cơ sở gồm mọi $[g_1 | \cdots | g_n]$. Trong cơ sở này
$$ d[g_1 | \cdots | g_n] = g_1[g_2 | \cdots | g_n] + \sum_{i=1}^{n-1} (-1)^i [g_1 | \cdots | g_ig_{i+1} | \cdots | g_n] + (-1)^n [g_1 | \cdots | g_{n-1}] . $$ {#eq:grco-bar}
:::

::: proof
Trong $dd(g_0, \dots, g_n)$, bộ không có các thành phần $i < j$ xuất hiện hai lần. Nếu $g_i$ bị bỏ trước, dấu của nó là $(-1)^i(-1)^{j-1}$. Nếu $g_j$ bị bỏ trước, dấu là $(-1)^j(-1)^i$. Vậy $dd = 0$. Ngoài ra $\varepsilon d(g_0, g_1) = 1 - 1 = 0$.

Định nghĩa các đồng cấu nhóm abel bởi $h(1) = (1)$ trên $\mathbb{Z}$ và $h(g_0, \dots, g_n) = (1, g_0, \dots, g_n)$ trên $F_n$. Trong $dh(g_0, \dots, g_n)$ số hạng $i = 0$ là $(g_0, \dots, g_n)$, và các số hạng khác là $-hd(g_0, \dots, g_n)$, trong đó $\varepsilon$ thay chỗ của $d$ khi $n = 0$. Vậy $dh + hd = 1$, và phức này co rút được như một phức các nhóm abel. Vậy nó khớp.

Nhóm $G$ hoán vị cơ sở $G^{n+1}$ của $F_n$, và mỗi quỹ đạo có đúng một bộ có thành phần đầu là $1$. Mỗi bộ như vậy là $[g_1 | \cdots | g_n]$ với đúng một $(g_1, \dots, g_n)$. Vậy các phần tử này là một cơ sở trên $\mathbb{Z}[G]$. Nếu ta bỏ thành phần $1$ của $[g_1 | \cdots | g_n]$, ta được $(g_1, g_1g_2, \dots) = g_1(1, g_2, g_2g_3, \dots)$. Nếu ta bỏ thành phần $g_1 \cdots g_i$ với $0 < i < n$, bước từ thành phần kề bên trái đến thành phần kề bên phải của nó là $g_ig_{i+1}$. Thành phần cuối mang theo $g_n$ khi bị bỏ.
:::

::: lean thm:grco-bar
:::

Đây là **giải thức bar**, gọi theo các vạch đứng (tiếng Anh: bar) trong ký hiệu. Một đồng cấu $F_n \to A$ của các $G$-môđun được cho bởi các giá trị của nó trên cơ sở. Vậy $\operatorname{Hom}_G(F_n, A)$ là nhóm $C^n(G, A)$ của mọi hàm $f\colon G^n \to A$, gọi là các *đối xích*, và $H^n(G, A)$ là đối đồng điều của phức với
$$ (df)(g_1, \dots, g_{n+1}) = g_1f(g_2, \dots, g_{n+1}) + \sum_{i=1}^{n} (-1)^i f(\dots, g_ig_{i+1}, \dots) + (-1)^{n+1} f(g_1, \dots, g_n) . $$ {#eq:grco-cochain}
Một đối xích là *chuẩn hóa* khi nó bằng $0$ ngay khi có một đối số là $1$. Các đối xích chuẩn hóa tạo thành một phức con, và phức con này có cùng đối đồng điều (@exr:grco-normalized).

::: algorithm alg:grco-cochains (Đối đồng điều của một nhóm nhỏ)
Đầu vào: bảng nhân của một nhóm hữu hạn $G$, các ma trận cho tác động của nó lên $A = \mathbb{Z}^r$ hoặc $A = \mathbb{F}_p^r$, và một bậc $n$. Đầu ra: $H^i(G, A)$ với $i \leq n$.

1. Liệt kê các bộ gồm $i$ phần tử của $G$ khác $1$, với $i \leq n + 1$. Chúng đánh chỉ số cho các đối xích chuẩn hóa bậc $i$.
2. Viết ma trận của $d$ ở mỗi bậc theo @eq:grco-cochain. Bỏ mỗi số hạng có một đối số $1$.
3. Lấy đối đồng điều của phức, trên $\mathbb{Z}$ bằng dạng chuẩn Smith như trong @alg:chcx-cohomology, và trên $\mathbb{F}_p$ bằng các hạng.
:::

Bước 2 là phần sau đây của chương trình, cho một bộ `x` có $n + 1$ thành phần. Hàm `add` cộng một bội của một khối vào hàng của `x`, ở các cột của một bộ ngắn hơn, và nó không làm gì nếu có một thành phần là $1$. Bảng `g` chứa các tích, và `m.Act` chứa các ma trận của tác động.

```go file=examples/A10/grco/grco.go region=differential
add(row, x[1:], 1, m.Act[x[0]])
sign := int64(1)
for i := range n {
    sign = -sign
    y := append([]int(nil), x[:i]...)
    y = append(y, g[x[i]][x[i+1]])
    add(row, append(y, x[i+2:]...), sign, id)
}
add(row, x[:n], -sign, id)
```

Các ma trận có $(\lvert G \rvert - 1)^i r$ hàng, nên đây là một công cụ cho các nhóm nhỏ và các bậc nhỏ. Mục sau có các giải thức tốt hơn.

## Các bậc thấp

Ba vi phân đầu tiên là
$$ (da)(g) = ga - a , \qquad (df)(g, h) = gf(h) - f(gh) + f(g) , $$
$$ (df)(g, h, k) = gf(h, k) - f(gh, k) + f(g, hk) - f(g, h) . $$ {#eq:grco-low}
Một đối chu trình bậc $1$ là một hàm $f\colon G \to A$ với
$$ f(gh) = f(g) + gf(h) . $$ {#eq:grco-crossed}
Nó được gọi là một **đồng cấu chéo**. Các đối bờ $g \mapsto ga - a$ là các đồng cấu chéo *chính*. Nếu tác động của $G$ lên $A$ là tầm thường, thì một đồng cấu chéo là một đồng cấu, các đồng cấu chéo chính bằng $0$, và $H^1(G, A) = \operatorname{Hom}(G, A)$.

::: lemma lem:grco-crossed (Đồng cấu chéo và iđêan bổ sung) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Công thức $f(g) = \varphi(g - 1)$ cho một song ánh giữa các đồng cấu $\varphi\colon I_G \to A$ của các $G$-môđun và các đồng cấu chéo $f\colon G \to A$.
:::

::: proof
Các phần tử $g - 1$ với $g \neq 1$ là một cơ sở của nhóm abel $I_G$, và một đồng cấu chéo có $f(1) = f(1) + f(1)$, nên $f(1) = 0$. Vậy các hàm $f$ với $f(1) = 0$ tương ứng với các ánh xạ cộng tính $\varphi$. Ta có $h(g - 1) = (hg - 1) - (h - 1)$. Vậy $\varphi(h(g-1)) = h\varphi(g-1)$ nói rằng $f(hg) - f(h) = hf(g)$.
:::

Nhóm đồng điều thứ nhất đã biết từ A3. Cho $[G, G]$ là nhóm con hoán tử, và cho $G^{\mathrm{ab}} = G/[G, G]$ là nhóm thương abel lớn nhất.

::: proposition prop:grco-h1-homology (Nhóm đồng điều thứ nhất)
$H_1(G, \mathbb{Z}) \cong I_G/I_G^2 \cong G^{\mathrm{ab}}$, trong đó $g - 1$ tương ứng với lớp của $g$.
:::

::: proof
Dãy $0 \to I_G \to \mathbb{Z}[G] \to \mathbb{Z} \to 0$ cho dãy khớp
$$ H_1(G, \mathbb{Z}[G]) \to H_1(G, \mathbb{Z}) \to (I_G)_G \to \mathbb{Z}[G]_G \to \mathbb{Z} \to 0 . $$
Nhóm đầu bằng $0$, vì $\mathbb{Z}[G]$ là xạ ảnh. Môđun $\mathbb{Z}[G]_G = \mathbb{Z}[G]/I_G$ là $\mathbb{Z}$, nên ánh xạ cuối là một đẳng cấu. Vậy $H_1(G, \mathbb{Z}) \cong (I_G)_G = I_G/I_G^2$.

Trong $I_G/I_G^2$ ta có $gh - 1 = (g-1)(h-1) + (g-1) + (h-1) \equiv (g - 1) + (h - 1)$. Vậy $g \mapsto g - 1$ là một đồng cấu từ $G$ đến một nhóm abel, và nó phân tích qua $G^{\mathrm{ab}}$. Ngược lại, cho $\psi\colon I_G \to G^{\mathrm{ab}}$ là ánh xạ cộng tính gửi $g - 1$ đến lớp của $g$. Nhóm $I_G^2$ được sinh bởi các tích $(g-1)(h-1) = (gh - 1) - (g-1) - (h-1)$, và $\psi$ gửi chúng đến $0$. Hai ánh xạ là nghịch đảo của nhau.
:::

::: lean prop:grco-h1-homology
:::

::: check chk:grco-definition
1. Cho $G$ hữu hạn. Tìm $\mathbb{Z}[G]^G$ và $\mathbb{Z}[G]_G$. Điều gì thay đổi khi $G$ vô hạn?
2. Cho $f$ là một đồng cấu chéo. Biểu diễn $f(g^{-1})$ và $f(g^2)$ theo $f(g)$.
3. Đối xích bậc $2$ nào là $d$ của đối xích hằng $c$ bậc $1$?
:::
