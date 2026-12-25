---
title: Môđun trên một vành ma trận
source: content/A6-modules/14-morita-equivalence/01-mrt-matrices.md
source_hash: "9b0b6fa6"
translator: agent
reviewed_by: ""
---

Mỗi môđun trên $M_n(k)$ là một tổng các bản sao của môđun đơn $k^n$ gồm các cột (@prop:ssm-matrix-simple, @thm:ssm-ring-modules).

## Hai bản sao của một không gian

Cho $S = M_2(k)$ và cho $N$ là một $S$-môđun trái. Các lũy đẳng $E_{11}$ và $E_{22}$ có tổng $1$ và tích $0$, nên $N = E_{11}N \oplus E_{22}N$. Đặt $V = E_{11}N$. Vì $E_{21}E_{11} = E_{22}E_{21}$, ma trận $E_{21}$ ánh xạ $V$ vào $E_{22}N$, và $E_{12}$ ánh xạ ngược lại, với $E_{12}E_{21} = E_{11}$ và $E_{21}E_{12} = E_{22}$. Vậy $N = V \oplus E_{21}V$, và ta viết phần tử $v + E_{21}v'$, với $v, v' \in V$, thành cột $(v, v')$. Khi đó
$$ \begin{bmatrix} a & b \\ c & d \end{bmatrix} \begin{bmatrix} v \\ v' \end{bmatrix} = \begin{bmatrix} av + bv' \\ cv + dv' \end{bmatrix} . $$
Vậy $N$ là hai bản sao của $V$ (@fig:mrt-columns).

::: figure fig:mrt-columns {fig=a6-mrt-columns width=0.85}
Một môđun $N$ trên $M_2(k)$ dưới dạng $V \oplus E_{21}V$ với $V = E_{11}N$. Các ma trận $E_{21}$ và $E_{12}$ chuyển mỗi bản sao của $V$ lên bản sao kia.
:::

## Hai phép chuyển

Cho $R$ là một vành, $n \geq 1$ và $S = M_n(R)$. Viết $E_{ij}$ cho các ma trận đơn vị cơ sở và $rE_{ij}$ cho ma trận có phần tử $r$ ở vị trí $(i, j)$ và $0$ ở mọi chỗ khác. Với một $R$-môđun trái $M$, các cột $M^n$ lập thành một $S$-môđun trái với $(Am)_i = \sum_j a_{ij}m_j$. Với một $S$-môđun trái $N$, tập $E_{11}N$ là một $R$-môđun trái với $r \cdot x = (rE_{11})x$. Đây là một phần tử của $E_{11}N$, vì $E_{11}(rE_{11}) = rE_{11}$.

::: theorem thm:mrt-matrix (Môđun trên một vành ma trận)
Cho $R$ là một vành, $n \geq 1$ và $S = M_n(R)$.

1. Với mỗi $R$-môđun trái $M$, ánh xạ $m \mapsto (m, 0, \dots, 0)$ là một đẳng cấu $R$-môđun $M \to E_{11}M^n$.
2. Với mỗi $S$-môđun trái $N$, ánh xạ
$$ \varphi_N \colon (E_{11}N)^n \to N, \qquad (x_1, \dots, x_n) \mapsto E_{11}x_1 + E_{21}x_2 + \dots + E_{n1}x_n , $$
là một đẳng cấu $S$-môđun.
3. Các ánh xạ $L \mapsto L^n$ và $U \mapsto \{m : (m, 0, \dots, 0) \in U\}$ là các song ánh ngược nhau giữa các môđun con của $M$ và các môđun con của $M^n$, và chúng bảo toàn quan hệ bao hàm.

Một đồng cấu $f \colon M \to M'$ cho ánh xạ $f^n$, áp dụng $f$ vào mỗi phần tử, và một ánh xạ $S$-tuyến tính $g \colon N \to N'$ ánh xạ $E_{11}N$ vào $E_{11}N'$. Các đẳng cấu trong 1 và 2 giao hoán với các ánh xạ này.
:::

::: proof
1. $E_{11}(m_1, \dots, m_n) = (m_1, 0, \dots, 0)$, nên $E_{11}M^n$ là tập các cột $(m, 0, \dots, 0)$, và $(rE_{11})(m, 0, \dots, 0) = (rm, 0, \dots, 0)$.

2. Trong $S$, $A E_{j1} = \sum_i a_{ij}E_{i1}$ và $E_{i1}(aE_{11}) = aE_{i1}$. Vậy
$$ A\varphi_N(x) = \sum_{i,j} a_{ij}E_{i1}x_j = \sum_i E_{i1} \sum_j (a_{ij}E_{11})x_j = \varphi_N(Ax) , $$
trong đó $Ax$ là tích trong $S$-môđun $(E_{11}N)^n$. Vậy $\varphi_N$ là $S$-tuyến tính. Đặt $\psi(y) = (E_{11}y, E_{12}y, \dots, E_{1n}y)$, với các phần tử nằm trong $E_{11}N$ vì $E_{11}E_{1j} = E_{1j}$. Khi đó $\varphi_N\psi(y) = \sum_j E_{j1}E_{1j}y = \sum_j E_{jj}y = y$. Ngoài ra $\psi\varphi_N(x)_i = E_{1i}\sum_j E_{j1}x_j = E_{11}x_i = x_i$, vì $x_i \in E_{11}N$.

3. $L^n$ là một môđun con, và $\{m : (m, 0, \dots, 0) \in L^n\} = L$. Cho $U$ là một môđun con của $M^n$, và cho $L$ là tập các $m$ với $(m, 0, \dots, 0) \in U$. Nó là một môđun con, vì $(rE_{11})(m, 0, \dots, 0) = (rm, 0, \dots, 0)$. Với $u \in U$, cột $E_{1i}u$ là $(u_i, 0, \dots, 0)$, nên $u_i \in L$. Ngược lại, $E_{i1}$ chuyển $(m, 0, \dots, 0)$ thành cột có $m$ ở vị trí $i$. Vậy $U = L^n$, và hai ánh xạ là ngược nhau. Cả hai đều bảo toàn quan hệ bao hàm.

Ánh xạ $f^n$ giao hoán với các ma trận vì $f$ là $R$-tuyến tính, và $g$ giao hoán với mỗi ma trận, nên nó ánh xạ $E_{11}N$ vào $E_{11}N'$ và $g\varphi_N = \varphi_{N'}g^n$.
:::

::: lean thm:mrt-matrix
:::

Theo phần 3, $M$ là đơn đúng khi $M^n$ là đơn, và phần 4 của @thm:mrt-keeps chỉ ra điều tương tự cho các môđun xạ ảnh. Hàm `Glue` của `examples/A6/morita` tính $\varphi_N$ cho các môđun cho bởi ma trận (@alg:mrt-columns).

::: example ex:mrt-lattices (Hai dàn môđun con)
Với $R = k$ và $M = k$, môđun cột $M^n = k^n$ trên $M_n(k)$ có hai môđun con, như $k$, và nó là đơn, như trong @prop:ssm-matrix-simple. Với $M = k^2$ và $n = 2$, môđun $M^2$ là tập các ma trận cỡ $2 \times 2$ có các hàng nằm trong $k^2$, với $A$ tác động bởi $X \mapsto AX$. Vậy $M^2 = M_2(k)$, chính vành đó xem như một môđun trái trên chính nó. Các môđun con của nó là $L^2$ với $L$ chạy qua các không gian con của $k^2$: các ma trận có các hàng nằm trong $L$. Trên $\mathbb{F}_q$ có $q + 1$ đường thẳng, nên $M_2(\mathbb{F}_q)$ có $q + 3$ iđêan trái. Đây lại là @prop:artw-left-ideals (@fig:mrt-lattices).
:::

::: figure fig:mrt-lattices {fig=a6-mrt-lattices width=0.95}
Các dàn tương ứng với nhau trên $\mathbb{F}_2$. Bên trái: các môđun con của $\mathbb{F}_2^2$ trên $M_2(\mathbb{F}_2)$ và của $\mathbb{F}_2$ trên $\mathbb{F}_2$, mỗi môđun có hai. Bên phải: năm iđêan trái của $M_2(\mathbb{F}_2)$ và năm không gian con của $\mathbb{F}_2^2$.
:::

::: algorithm alg:mrt-columns (Hai phép chuyển cho các môđun cho bởi ma trận) {lean="none: chứng minh cần các môđun trên một đại số tự do cho bởi ma trận và một phép tính dài, mà Lean chưa có"}
Đầu vào: một số nguyên tố $p$, $n \geq 1$, và một môđun $N = \mathbb{F}_p^D$ trên $M_n(R)$, $R = \mathbb{F}_p\langle t_1, \dots, t_s \rangle$, cho bởi các ma trận của các $E_{ij}$ và các $t_kI$. Đầu ra: môđun $E_{11}N$ và ma trận của $\varphi_N$.

1. kiểm tra rằng $E_{ij}E_{kl}$ bằng $E_{il}$ khi $j = k$ và bằng $0$ trong trường hợp còn lại, rằng $\sum_i E_{ii} = 1$, và rằng mỗi $t_kI$ giao hoán với mỗi $E_{ij}$
2. cho $B$ là một ma trận có các cột là một cơ sở của ảnh của $E_{11}$; với mỗi $k$, giải $BT_k = t_kB$ để tìm tác động $T_k$ của $t_k$ trên $E_{11}N$
3. đặt các khối $E_{j1}B$, $j = 1, \dots, n$, cạnh nhau để lập thành $\Phi$
4. kiểm tra rằng $\Phi$ khả nghịch và rằng nó chuyển tác động trên $(E_{11}N)^n$ thành tác động trên $N$; trả về $T_1, \dots, T_s$ và $\Phi$
:::

```go file=examples/A6/morita/morita.go region=glue
// Glue returns the matrix Phi of steps 3 and 4, in the basis B of Corner,
// and checks it.
func Glue(m MatModule) (Mat, error) {
    c, b, err := Corner(m)
    if err != nil {
        return nil, err
    }
    d := c.D // Check gives dim N = n d, as the E_ii are conjugate
    phi := Zero(m.D, m.D)
    for j := range m.N {
        col := Mul(m.P, m.E[j][0], b) // the image of block j
        for r := range m.D {
            copy(phi[r][j*d:j*d+d], col[r])
        }
    }
    if err := IsoCheck(Columns(c, m.N), m, phi); err != nil {
        return nil, err
    }
    return phi, nil
}
```

Phương trình ở bước 2 có nghiệm, vì $t_k$ giao hoán với $E_{11}$ nên ánh xạ ảnh của $E_{11}$ vào chính nó.

::: check chk:mrt-matrices
1. $R$-môđun nào cho môđun cột $R^3$ trên $M_3(R)$?
2. $M_2(\mathbb{F}_3)$ có bao nhiêu iđêan trái?
3. Môđun nào trên $M_2(R)$ đến từ $R \oplus R$?
:::
