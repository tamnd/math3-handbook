---
title: "Không gian đối tiếp xúc Zariski"
label: sec:rlr-cotangent
source: content/A7-commutative-algebra/11-regular-local-rings/02-rlr-cotangent.md
source_hash: "da60e120"
translator: agent
reviewed_by: ""
---

## Hạng tử tuyến tính không cần tọa độ

Cho $(A, \mathfrak{m}, k)$ là một vành địa phương. Thương $\mathfrak{m}/\mathfrak{m}^2$ là một $A$-môđun bị $\mathfrak{m}$ linh hóa, nên nó là một không gian vectơ trên $k = A/\mathfrak{m}$. Đó là phép đổi cơ sở $\mathfrak{m} \otimes_A k$ của A6, Chương 5.

::: definition def:rlr-cotangent (Không gian đối tiếp xúc Zariski)
**Không gian đối tiếp xúc Zariski** của một vành địa phương $(A, \mathfrak{m}, k)$ là $k$-không gian vectơ $\mathfrak{m}/\mathfrak{m}^2$.
:::

::: lean def:rlr-cotangent
:::

Một phần tử $f \in \mathfrak{m}$ là một hàm triệt tiêu tại điểm đang xét. Lớp $\bar f \in \mathfrak{m}/\mathfrak{m}^2$ của nó là hạng tử tuyến tính của nó, như @fig:rlr-cotangent cho thấy với mặt phẳng. Nếu $g \in A$ có giá trị $c \in k$ tại điểm ấy, thì $\overline{gf} = c\bar f$. Không gian đối ngẫu là không gian tiếp xúc, được nghiên cứu trong G7.

::: figure fig:rlr-cotangent {fig=a7-rlr-cotangent width=0.62}
Các đơn thức của $k[x, y]$ xếp theo số mũ. Miền ghi $\mathfrak{m}^2$ chứa các đơn thức của $\mathfrak{m}^2$, và $1$ không thuộc $\mathfrak{m}$. Nằm giữa hai phần ấy là $x$ và $y$, với các lớp tạo thành một cơ sở của tầng $\mathfrak{m}/\mathfrak{m}^2$.
:::

::: definition def:rlr-edim (Chiều nhúng)
**Chiều nhúng** của một vành địa phương Noether $(A, \mathfrak{m}, k)$ là $\operatorname{edim} A = \dim_k \mathfrak{m}/\mathfrak{m}^2$.
:::

::: lean def:rlr-edim
:::

::: proposition prop:rlr-dim-edim (Chiều và chiều nhúng)
Cho $(A, \mathfrak{m}, k)$ là một vành địa phương Noether.

1. Các phần tử $x_1, \dots, x_r \in \mathfrak{m}$ sinh ra $\mathfrak{m}$ đúng khi các lớp của chúng sinh ra $\mathfrak{m}/\mathfrak{m}^2$. Vậy $\operatorname{edim} A$ hữu hạn, và đó là số phần tử sinh ít nhất của $\mathfrak{m}$.
2. $\dim A \le \operatorname{edim} A$.
:::

::: proof
1. Đây là bổ đề Nakayama cho $M = \mathfrak{m}$ (A6, @prop:jrad-minimal-generators).
2. Theo phần 1, $\mathfrak{m}$ có $\operatorname{edim} A$ phần tử sinh. Đây là cận @eq:hsam-embedding, hay định lý độ cao Krull (@cor:kpit-local-finite).
:::

::: lean prop:rlr-dim-edim
:::

A6 đã báo trước con số $\dim_k \mathfrak{m}/\mathfrak{m}^2$ ở cuối chương về bổ đề Nakayama. Ở đó nó đếm các phần tử sinh. Ở đây nó còn đo xem một điểm cần bao nhiêu tọa độ.

## Chia cho một phần tử

::: lemma lem:rlr-cut (Không gian đối tiếp xúc của một vành thương)
Cho $(A, \mathfrak{m}, k)$ là một vành địa phương Noether và $I \subseteq \mathfrak{m}$ là một iđêan. Gọi $W$ là ảnh của $I$ trong $\mathfrak{m}/\mathfrak{m}^2$. Khi đó $\operatorname{edim} A/I = \operatorname{edim} A - \dim_k W$. Nếu $I = (x)$, số này là $\operatorname{edim} A - 1$ khi $x \notin \mathfrak{m}^2$ và là $\operatorname{edim} A$ khi $x \in \mathfrak{m}^2$.
:::

::: proof
Iđêan tối đại của $A/I$ là $\mathfrak{m}/I$, và bình phương của nó là $(\mathfrak{m}^2 + I)/I$. Vậy không gian đối tiếp xúc của $A/I$ là $\mathfrak{m}/(\mathfrak{m}^2 + I)$, thương của $\mathfrak{m}/\mathfrak{m}^2$ theo $W$. Nếu $I = (x)$, thì $W$ sinh bởi $\bar x$.
:::

::: lean lem:rlr-cut
:::

## Đọc từ các phương trình

Cho $P = k[x_1, \dots, x_n]$ với một trường $k$. Phần tuyến tính của một đa thức $f$ có $f(0) = 0$ là tổng các hạng tử bậc $1$ của nó. Đó là một vectơ trong không gian $\langle x_1, \dots, x_n \rangle$ các dạng tuyến tính.

::: lemma lem:rlr-linear (Phần tuyến tính)
Cho $I = (f_1, \dots, f_m)$ là một iđêan của $P$, trong đó $f_i(0) = 0$ với mọi $i$. Gọi $A$ là địa phương hóa của $P/I$ tại iđêan tối đại $(x_1, \dots, x_n)$. Khi đó
$$ \operatorname{edim} A = n - r , $$ {#eq:rlr-linear}
trong đó $r$ là số chiều của không gian sinh bởi các phần tuyến tính của $f_1, \dots, f_m$.
:::

::: proof
Đặt $\mathfrak{n} = (x_1, \dots, x_n)$. Môđun $\mathfrak{n}/(\mathfrak{n}^2 + I)$ bị $\mathfrak{n}$ linh hóa, nên các phần tử của $P \setminus \mathfrak{n}$ tác động lên nó một cách khả nghịch. Phép địa phương hóa không làm nó thay đổi, và nó là không gian đối tiếp xúc của $A$. Phép lấy phần tuyến tính là một toàn ánh từ $\mathfrak{n}$ lên không gian $n$ chiều các dạng tuyến tính, với hạt nhân $\mathfrak{n}^2$. Phần tuyến tính của $\sum_i g_i f_i$ là tổng $\sum_i g_i(0)$ nhân với phần tuyến tính của $f_i$, vì $f_i(0) = 0$. Vậy ảnh của $I$ là không gian sinh bởi các phần tuyến tính của các $f_i$, và thương có số chiều $n - r$.
:::

::: lean lem:rlr-linear
:::

::: example ex:rlr-edim (Bốn vành địa phương tại gốc tọa độ)
- Đường thẳng $y = 0$ trong mặt phẳng có $r = 1$ và $\operatorname{edim} = 1$.
- Đường cong nút $y^2 = x^2 + x^3$ và đường cong lùi $y^2 = x^3$ không có phần tuyến tính. Vậy $r = 0$ và $\operatorname{edim} = 2$, trong khi chiều là $1$.
- Nón $xz = y^2$ trong $k^3$ có $r = 0$ và $\operatorname{edim} = 3$, và chiều của nó là $2$.
- Đường bậc ba xoắn, cắt ra bởi $y - x^2$ và $z - x^3$, có các phần tuyến tính $y$ và $z$. Vậy $\operatorname{edim} = 3 - 2 = 1$.

Chiều của các siêu mặt lấy từ @prop:hsam-plane-curve.
:::

Ở đây mọi việc quy về hạng của một ma trận, nên máy tính làm được bằng phân số chính xác. Chương trình lưu các hệ số nguyên, nên trước hết hãy khử mẫu số.

::: algorithm alg:rlr-edim (Chiều nhúng tại gốc tọa độ)
Đầu vào: các đa thức $f_1, \dots, f_m$ trên $\mathbb{Q}$ của $n$ biến, triệt tiêu tại gốc tọa độ. Đầu ra: $\operatorname{edim}$ của vành địa phương của $\mathbb{Q}[x_1, \dots, x_n]/(f_1, \dots, f_m)$ tại gốc tọa độ.

```go file=examples/A7/regular/regular.go region=edim
m := make([][]*big.Rat, len(fs))
for i, f := range fs {
    m[i] = make([]*big.Rat, n)
    for j := range m[i] {
        m[i][j] = new(big.Rat)
    }
    for _, t := range f {
        if degree, j := linear(t); degree == 1 {
            m[i][j].Add(m[i][j], big.NewRat(t.C, 1)) // the term t is C * x_j
        }
    }
}
return n - Rank(m)
```
:::

Các phép kiểm thử trong `examples/A7/regular` tìm ra $2$ cho đường cong nút và đường cong lùi, $3$ cho nón và $1$ cho đường bậc ba xoắn.

::: check chk:rlr-cotangent
1. Tìm một cơ sở của $\mathfrak{m}/\mathfrak{m}^2$ cho $\mathbb{Z}_{(p)}$, và tọa độ của lớp của $p(p + 1)$ trong cơ sở đó.
2. Chiều nhúng của vành địa phương của $k[x, y]/(x + y^2, xy)$ tại gốc tọa độ là bao nhiêu?
3. Trong các vành địa phương Noether, những vành nào có chiều nhúng $0$?
:::
