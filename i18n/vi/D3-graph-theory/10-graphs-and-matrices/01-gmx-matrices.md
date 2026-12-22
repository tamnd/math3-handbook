---
title: Các ma trận của một đồ thị
source: content/D3-graph-theory/10-graphs-and-matrices/01-gmx-matrices.md
source_hash: "a3acca1f"
translator: agent
reviewed_by: ""
---

Ta có thể “nghe” ra hình dạng của một đồ thị không? Các trị riêng của ma trận kề cho biết số cạnh và số tam giác. Chúng không phải lúc nào cũng cho biết đồ thị. Mục này tìm các trị riêng của các đồ thị quen thuộc, và hai đồ thị khác nhau có cùng các trị riêng.

## Bốn ma trận

Cho $G$ là một đồ thị với các đỉnh $1, \dots, n$. A1 đã gán cho nó các ma trận sau:

- ma trận kề $A$, với $a_{ij} = 1$ khi $ij$ là một cạnh và $a_{ij} = 0$ trong trường hợp còn lại (@def:adjacency-matrix);
- ma trận đường chéo $D$ của các bậc;
- ma trận Laplace $L = D - A$ (@def:graph-laplacian);
- ma trận liên thuộc $B$, ứng với một cách chọn hướng trên mỗi cạnh, có một hàng cho mỗi cạnh, phần tử $-1$ ở đầu của cạnh và $1$ ở cuối của nó (@def:lap-incidence).

Chúng thỏa $L = B^{\mathsf T}B$ (@prop:lap-incidence) và
$$ \mathbf{x}^{\mathsf T}L\mathbf{x} = \sum_{ij \in E(G)} (x_i - x_j)^2 $$ {#eq:gmx-laplacian-form}
với mỗi $\mathbf{x} \in \mathbb{R}^n$ (@prop:laplacian-form). Phần tử $(i, j)$ của $A^k$ là số hành trình độ dài $k$ từ $i$ tới $j$ (@thm:walks). Vậy đường chéo của $A^2$ liệt kê các bậc, và phần tử $(i, i)$ của $A^3$ bằng hai lần số tam giác tại $i$, vì một tam giác tại $i$ cho hai hành trình đóng, mỗi chiều một hành trình. Do đó
$$ \operatorname{tr} A = 0 , \qquad \operatorname{tr} A^2 = 2m , \qquad \operatorname{tr} A^3 = 6 \cdot (\text{số tam giác}) . $$ {#eq:gmx-traces}

## Phổ

Các ma trận $A$ và $L$ là đối xứng. Vậy các trị riêng của chúng là số thực (@thm:symmetric-real-eigenvalues), và $\mathbb{R}^n$ có một cơ sở trực chuẩn gồm các vectơ riêng của mỗi ma trận (@thm:spectral-real).

::: definition def:gmx-spectrum (Phổ của đồ thị)
**Phổ của đồ thị** $G$ là danh sách $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_n$ các trị riêng của ma trận kề của nó, mỗi trị riêng xuất hiện số lần bằng bội của nó. Phổ Laplace là danh sách $\mu_1 \le \mu_2 \le \dots \le \mu_n$ các trị riêng của $L$.
:::

::: lean def:gmx-spectrum
:::

Một cách đánh số mới cho các đỉnh thay $A$ bởi $P^{\mathsf T}AP$ với một ma trận hoán vị $P$, và ma trận này có cùng các trị riêng. Vậy phổ chỉ phụ thuộc vào đồ thị. Tổng các trị riêng là vết, và các trị riêng của $A^k$ là các số $\lambda_i^k$. Vậy @eq:gmx-traces cho
$$ \sum_i \lambda_i = 0 , \qquad \sum_i \lambda_i^2 = 2m , \qquad \sum_i \lambda_i^3 = 6 \cdot (\text{số tam giác}) . $$
Với $L$, vectơ $\mathbf{1}$ gồm toàn số 1 thỏa $L\mathbf{1} = \mathbf{0}$, nên $\mu_1 = 0$. Theo @eq:gmx-laplacian-form, $\mathbf{x}^{\mathsf T}L\mathbf{x} \ge 0$ với mọi $\mathbf{x}$, nên mọi $\mu_i \ge 0$. Nếu $G$ là $k$-chính quy, thì $L = kI - A$ và $\mu_i = k - \lambda_i$.

::: proposition prop:gmx-spectra-examples (Một số phổ) {lean="none: needs the spectra of six families of graphs, and each one is a long computation"}
1. $K_n$ có trị riêng $n - 1$ một lần và $-1$ với bội $n - 1$.
2. $K_{p,q}$ có các trị riêng $\sqrt{pq}$ và $-\sqrt{pq}$ mỗi trị một lần, và $0$ với bội $p + q - 2$.
3. Chu trình $C_n$ có các trị riêng $2\cos(2\pi j/n)$ với $j = 0, 1, \dots, n - 1$.
4. Đường đi $P_n$ trên $n$ đỉnh có các trị riêng $2\cos(\pi j/(n+1))$ với $j = 1, \dots, n$.
5. Khối lập phương $Q_d$ có trị riêng $d - 2i$ với bội $\binom{d}{i}$, với $i = 0, 1, \dots, d$.
6. Đồ thị Petersen có các trị riêng $3$ một lần, $1$ năm lần và $-2$ bốn lần.
:::

::: proof
1. $A = J - I$, trong đó $J$ là ma trận gồm toàn số 1. $J\mathbf{1} = n\mathbf{1}$, và $J\mathbf{x} = \mathbf{0}$ với không gian $n - 1$ chiều các vectơ $\mathbf{x}$ trực giao với $\mathbf{1}$. Trừ đi 1.
2. Mọi hàng của $A$ ứng với cùng một phía đều bằng nhau, nên $A$ có hạng 2, và 0 có bội $p + q - 2$. Đặt $\mathbf{x}$ bằng $\sqrt{q}$ trên phía có $p$ đỉnh và bằng $\sqrt{p}$ trên phía kia. Một đỉnh của phía thứ nhất có $q$ đỉnh kề, nên $(A\mathbf{x})_v = q\sqrt{p} = \sqrt{pq}\, x_v$. Trên phía kia điều tương tự cũng đúng. Với $-\sqrt{p}$ trên phía thứ hai ta được $-\sqrt{pq}$.
3. Đặt $\omega = e^{2\pi i j/n}$ và $x_v = \omega^v$. Khi đó $(A\mathbf{x})_v = \omega^{v-1} + \omega^{v+1} = (\omega^{-1} + \omega)\, x_v = 2\cos(2\pi j/n)\, x_v$. $n$ vectơ ứng với $j = 0, \dots, n - 1$ độc lập tuyến tính, vì chúng là các cột của một ma trận Vandermonde với các nút phân biệt. Vậy đây là tất cả các trị riêng, cùng với bội của chúng.
4. Đặt $\theta = \pi j/(n+1)$ và $x_v = \sin(v\theta)$ với $v = 1, \dots, n$. Khi đó $x_0 = x_{n+1} = 0$, và $\sin((v-1)\theta) + \sin((v+1)\theta) = 2\cos\theta \sin(v\theta)$ cho $(A\mathbf{x})_v = 2\cos\theta\, x_v$ tại mọi đỉnh. $n$ số $2\cos\theta$ đôi một khác nhau, nên chúng là tất cả các trị riêng.
5. Các đỉnh là các từ $v \in \{0, 1\}^d$, và $v$ kề với $d$ từ khác nó ở đúng một vị trí. Với một tập $S \subseteq \{1, \dots, d\}$, đặt $x_v = (-1)^{|\{i \in S : v_i = 1\}|}$. Một thay đổi ở vị trí $i$ đổi dấu của $x$ đúng khi $i \in S$, nên $(A\mathbf{x})_v = (d - 2|S|)\, x_v$. $2^d$ vectơ này trực giao, nên chúng độc lập, và có $\binom{d}{i}$ tập $S$ với $|S| = i$.
6. Đồ thị Petersen là 3-chính quy, hai đỉnh kề nhau không có đỉnh kề chung, và hai đỉnh không kề nhau có đúng một đỉnh kề chung. Theo @thm:walks điều này nói rằng $A^2 = 3I + (J - I - A)$, tức là $A^2 + A - 2I = J$. Lấy một cơ sở trực chuẩn gồm các vectơ riêng với $\mathbf{1}/\sqrt{10}$ là vectơ đầu tiên. Với mỗi vectơ $\mathbf{x}$ khác của cơ sở, với $A\mathbf{x} = \lambda\mathbf{x}$, ta được $(\lambda^2 + \lambda - 2)\mathbf{x} = J\mathbf{x} = \mathbf{0}$. Vậy $\lambda = 1$ hoặc $\lambda = -2$. Nếu $a$ trong chín trị riêng bằng 1 và $b$ trị riêng bằng $-2$, thì $a + b = 9$ và $3 + a - 2b = \operatorname{tr} A = 0$. Vậy $a = 5$ và $b = 4$.
:::

@fig:gmx-spectra vẽ sáu phổ trong số này. Các phổ của $K_{2,3}$, $C_6$, $P_5$ và $Q_3$ đối xứng qua 0. Bốn đồ thị này là hai phía, và @sec:gmx-eigenvalues chứng minh rằng đây không phải là tình cờ.

::: figure fig:gmx-spectra {fig=d3-gmx-spectra width=0.8}
Phổ của sáu đồ thị, mỗi phổ trên một đường thẳng từ $-3$ tới $4$. Một chấm là một trị riêng, và các chấm chồng lên nhau chỉ ra bội. Trị riêng lớn nhất, ở đầu bên phải, bằng bậc đối với các đồ thị chính quy $K_5$, $C_6$, $Q_3$ và đồ thị Petersen.
:::

## Đồ thị đồng phổ

::: definition def:gmx-cospectral (Đồ thị đồng phổ)
Hai đồ thị là **đồ thị đồng phổ** nếu chúng có cùng phổ.
:::

::: lean def:gmx-cospectral
:::

Các đồ thị đẳng cấu thì đồng phổ. Chiều ngược lại sai. Hình sao $K_{1,4}$ có phổ $2, 0, 0, 0, -2$ theo @prop:gmx-spectra-examples. Chu trình $C_4$ có các trị riêng $2, 0, 0, -2$, và một đỉnh cô lập thêm trị riêng 0. Vậy $K_{1,4}$ và $C_4$ cùng một đỉnh thêm vào là đồng phổ, như @fig:gmx-cospectral cho thấy. Một đồ thị liên thông còn đồ thị kia thì không, và bậc của chúng khác nhau. Vậy phổ không cho biết một đồ thị có liên thông hay không. Nó cho biết $n$, $m$ và số tam giác. Phổ Laplace của hai đồ thị khác nhau: $0, 1, 1, 1, 5$ với hình sao và $0, 0, 2, 2, 4$ với đồ thị kia. Hai số 0 chỉ ra hai thành phần liên thông, theo @thm:laplacian-components.

::: figure fig:gmx-cospectral {fig=d3-gmx-cospectral width=0.55}
Hai đồ thị đồng phổ trên năm đỉnh. Bên trái: hình sao $K_{1,4}$. Bên phải: chu trình $C_4$ và một đỉnh không có cạnh. Cả hai có phổ $2, 0, 0, 0, -2$.
:::

## Tính phổ

Các trị riêng của một ma trận đối xứng cỡ 30 không được tìm bằng các nghiệm của đa thức đặc trưng. Một phương pháp ổn định có từ C. G. J. Jacobi. Một phép quay trong mặt phẳng của hai tọa độ $p$ và $q$ là một ma trận trực giao $J$, và $J^{\mathsf T}MJ$ có các trị riêng của $M$. Chọn góc sao cho phần tử $(p, q)$ của $J^{\mathsf T}MJ$ trở thành 0.

::: algorithm alg:gmx-jacobi (Các trị riêng của một ma trận đối xứng bằng các phép quay Jacobi)
Đầu vào: một ma trận đối xứng thực $M$ cỡ $n$. Lặp lại cho tới khi các phần tử ngoài đường chéo nhỏ hơn một ngưỡng sai số:

1. với mỗi cặp $p < q$ có $m_{pq} \ne 0$: đặt $\theta = (m_{qq} - m_{pp}) / (2 m_{pq})$, đặt $t$ là nghiệm có giá trị tuyệt đối nhỏ hơn của $t^2 + 2\theta t - 1 = 0$, và đặt $c = 1/\sqrt{1 + t^2}$ và $s = tc$
2. thay các cột $p$ và $q$ của $M$, rồi các hàng $p$ và $q$ của nó, bởi các cột và hàng tương ứng của $J^{\mathsf T}MJ$, trong đó $J$ là phép quay với $c$ và $s$

Đầu ra: đường chéo của $M$.
:::

Mỗi bước làm giảm tổng bình phương các phần tử ngoài đường chéo đi $2m_{pq}^2$. Khối cỡ 2 tại các hàng và cột $p$ và $q$ giữ nguyên tổng bình phương của nó. Vậy đường chéo của khối nhận được đúng phần mà các phần tử $(p, q)$ và $(q, p)$ mất đi, và các phần tử đường chéo khác không đổi. Hàm `Eigenvalues` trong `examples/D3/spectral` chạy phương pháp này trong `float64`:

```go file=examples/D3/spectral/spectral.go region=jacobi
// the rotation with c = cos(phi) and s = sin(phi) where cot(2 phi) = theta
theta := (m[q][q] - m[p][p]) / (2 * m[p][q])
t := math.Copysign(1, theta) / (math.Abs(theta) + math.Sqrt(theta*theta+1))
c := 1 / math.Sqrt(t*t+1)
s := t * c
for k := range n { // the columns p and q: m J
    mkp, mkq := m[k][p], m[k][q]
    m[k][p] = c*mkp - s*mkq
    m[k][q] = s*mkp + c*mkq
}
for k := range n { // the rows p and q: J^T m J, which has 0 at (p, q)
    mpk, mqk := m[p][k], m[q][k]
    m[p][k] = c*mpk - s*mqk
    m[q][k] = s*mpk + c*mqk
}
```

Các phép thử của gói kiểm tra mọi phổ của @prop:gmx-spectra-examples bằng hàm này.

::: check chk:gmx-matrices
1. Một đồ thị có phổ $2, 0, 0, 0, -2$. Nó có bao nhiêu cạnh và bao nhiêu tam giác?
2. Tìm phổ Laplace của $K_n$.
3. Tìm phổ của đồ thị có bốn đỉnh và hai cạnh rời nhau.
:::
