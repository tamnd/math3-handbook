---
title: Phạm trù monoidal
source: content/F6-category-theory/10-monoidal-closed/02-mcc-monoidal.md
source_hash: "b7e897a7"
translator: agent
reviewed_by: ""
---

Mục này định nghĩa phạm trù monoidal, đưa ra bảy ví dụ, và tính các phép kết hợp của các không gian vectơ trong tọa độ.

## Định nghĩa

Một hàm tử $\otimes \colon \mathcal{C} \times \mathcal{C} \to \mathcal{C}$ từ phạm trù tích (@def:cat-product-category) là một hàm tử hai biến (@thm:fnt-bifunctor). Nó gửi các vật $A$ và $B$ tới một vật $A \otimes B$ và các cấu xạ $f \colon A \to A'$ và $g \colon B \to B'$ tới một cấu xạ $f \otimes g \colon A \otimes B \to A' \otimes B'$, với
$$ (f' \circ f) \otimes (g' \circ g) = (f' \otimes g') \circ (f \otimes g) , \qquad 1_A \otimes 1_B = 1_{A \otimes B} . $$

::: definition def:mcc-monoidal (Phạm trù monoidal)
Một **phạm trù monoidal** $(\mathcal{C}, \otimes, I, \alpha, \lambda, \rho)$ là một phạm trù $\mathcal{C}$ cùng với một hàm tử $\otimes \colon \mathcal{C} \times \mathcal{C} \to \mathcal{C}$, một vật $I$, và các đẳng cấu tự nhiên
$$ \alpha_{A, B, C} \colon (A \otimes B) \otimes C \to A \otimes (B \otimes C) , \qquad \lambda_A \colon I \otimes A \to A , \qquad \rho_A \colon A \otimes I \to A , $$
sao cho với mọi vật $A$, $B$, $C$ và $D$, ngũ giác và tam giác giao hoán:
$$ (1_A \otimes \alpha_{B, C, D}) \circ \alpha_{A, B \otimes C, D} \circ (\alpha_{A, B, C} \otimes 1_D) = \alpha_{A, B, C \otimes D} \circ \alpha_{A \otimes B, C, D} , $$ {#eq:mcc-pentagon}
$$ (1_A \otimes \lambda_B) \circ \alpha_{A, I, B} = \rho_A \otimes 1_B . $$ {#eq:mcc-triangle}
Hàm tử $\otimes$ là tích monoidal, $I$ là **vật đơn vị**, $\alpha$ là phép kết hợp, và $\lambda$ và $\rho$ là phép đơn vị trái và phép đơn vị phải. Phạm trù monoidal là ngặt khi $\alpha$, $\lambda$ và $\rho$ là các cấu xạ đồng nhất.
:::

::: lean def:mcc-monoidal
:::

Phép kết hợp là tự nhiên theo cả ba biến cùng lúc, như trong @sec:mcc-opening. Ngũ giác so sánh hai cách chuyển các dấu ngoặc của $((A \otimes B) \otimes C) \otimes D$ sang phải, như trong @fig:mcc-pentagon. Tam giác liên hệ phép kết hợp với các phép đơn vị.

::: figure fig:mcc-pentagon {fig=f6-mcc-pentagon width=0.95}
Ngũ giác của một phạm trù monoidal, và ngũ giác trong $\mathsf{Vect}_\mathbb{Q}$ trên các số chiều $1$, $2$, $2$ và $3$. Bên trái: năm cách đặt dấu ngoặc cho $A \otimes B \otimes C \otimes D$, viết $A B$ cho $A \otimes B$, được nối với nhau bởi các phép kết hợp. Hai đường đi từ $((A \otimes B) \otimes C) \otimes D$ tới $A \otimes (B \otimes (C \otimes D))$ bằng nhau. Bên phải: với $U$, $V$, $W$ và $X$ có số chiều $1$, $2$, $2$ và $3$, vectơ cơ sở có các chỉ số $(i, k, l, m)$ có cùng vị trí trong thứ tự Kronecker của mỗi cách đặt dấu ngoặc. Vậy mỗi phép kết hợp có ma trận đơn vị cỡ $12$. Chương trình theo dõi $12$ vectơ cơ sở dọc theo cả hai đường đi dưới dạng các cặp lồng nhau, và kiểm tra rằng hai đường đi trùng nhau và năm thứ tự trùng nhau.
:::

## Ví dụ

Sau đây là bảy ví dụ.

1. *Tích.* Cho $\mathcal{C}$ là một phạm trù có một vật cuối $1$ và một tích được chọn $A \times B$ cho mỗi cặp vật (@def:lim-terminal, @def:lim-product). Phép kết hợp $(A \times B) \times C \to A \times (B \times C)$ là cấu xạ có các thành phần là ba phép chiếu lên $A$, $B$ và $C$. Phép đơn vị $1 \times A \to A$ là phép chiếu. Cả hai vế của @eq:mcc-pentagon có bốn phép chiếu làm thành phần, nên chúng bằng nhau. Tam giác suy ra theo cùng cách. Đây là cấu trúc monoidal Descartes. Nó cho $(\mathsf{Set}, \times, 1)$, $(\mathsf{Top}, \times, 1)$, $(\mathsf{Cat}, \times, 1)$ và $(\mathsf{Vect}_K, \oplus, 0)$.
2. *Đối tích.* Một cách đối ngẫu, một phạm trù có một vật đầu $0$ và các đối tích $A + B$ là monoidal, với $\alpha$ cho bởi các phép nhúng của đối tích. Trong $\mathsf{Set}$, đây là hợp rời $A + B$ với tập rỗng là vật đơn vị (@exr:mcc-set-sum).
3. *Không gian vectơ.* $(\mathsf{Vect}_K, \otimes, K)$ là monoidal, với các đẳng cấu của @sec:mcc-opening và $\rho(v \otimes c) = c v$. Cả hai vế của @eq:mcc-pentagon gửi $((a \otimes b) \otimes c) \otimes d$ tới $a \otimes (b \otimes (c \otimes d))$. Trong @eq:mcc-triangle, cả hai vế gửi $(a \otimes c) \otimes b$ tới $c (a \otimes b)$ với $c \in K$. Các tensor thuần sinh ra các không gian, nên cả hai đẳng thức đều đúng.
4. *Nhóm abel và môđun.* $(\mathsf{Ab}, \otimes, \mathbb{Z})$ là monoidal với tích tensor của các nhóm abel, theo cùng các công thức. Với một vành giao hoán $R$, các $R$-môđun với $\otimes_R$ và vật đơn vị $R$ lập thành một phạm trù monoidal theo cùng cách. A6 xây dựng tích tensor của các môđun.
5. *Tự hàm tử.* Với một phạm trù $\mathcal{C}$, đặt $F \otimes G = F \circ G$ cho các vật của $[\mathcal{C}, \mathcal{C}]$. Với các phép biến đổi tự nhiên $\theta \colon F \Rightarrow F'$ và $\psi \colon G \Rightarrow G'$, đặt $\theta \otimes \psi = \theta \ast \psi \colon F \circ G \Rightarrow F' \circ G'$ là hợp thành ngang (@def:fnt-horizontal). Luật hoán đổi (@thm:fnt-interchange) nói rằng $\otimes$ là một hàm tử. Với $I = 1_{\mathcal{C}}$, đây là một phạm trù monoidal ngặt.
6. *Một vị nhóm.* Cho $(M, \cdot, e)$ là một vị nhóm. Phạm trù rời rạc trên tập $M$ (@def:cat-discrete) chỉ có các cấu xạ đồng nhất. Với $m \otimes n = m \cdot n$, $1_m \otimes 1_n = 1_{m \cdot n}$ và $I = e$, nó là một phạm trù monoidal ngặt (@exr:mcc-discrete).
7. *Ma trận.* Trong phạm trù $\mathrm{Mat}_K$ các ma trận (@def:cat-matrices), đặt $m \otimes n = m n$ và cho $A \otimes B$ là tích Kronecker. Quy tắc $(A \otimes B)(C \otimes D) = A C \otimes B D$ của @prop:tp-kronecker-rules nói rằng $\otimes$ là một hàm tử. Với $I = 1$, đây là một phạm trù monoidal ngặt, vì $(A \otimes B) \otimes C = A \otimes (B \otimes C)$ và $(1) \otimes A = A = A \otimes (1)$.

Trong bốn ví dụ đầu, phép kết hợp không phải là cấu xạ đồng nhất. Một phạm trù monoidal có tích là tích phạm trù được gọi là Descartes, và $(\mathsf{Vect}_K, \otimes, K)$ không phải là Descartes (@sec:mcc-opening).

## Ngũ giác trong tọa độ

Ví dụ cuối giải thích các phép kết hợp của các không gian vectơ trong tọa độ. Cho $U$, $V$ và $W$ có các cơ sở $e_i$, $f_k$ và $g_l$ với $0 \le i < m$, $0 \le k < n$ và $0 \le l < p$. Sắp thứ tự cơ sở của $U \otimes V$ như tích Kronecker vẫn làm, với $e_i \otimes f_k$ ở vị trí $i n + k$. Khi đó $(e_i \otimes f_k) \otimes g_l$ ở vị trí $(i n + k) p + l$ của $(U \otimes V) \otimes W$, và $e_i \otimes (f_k \otimes g_l)$ ở vị trí $i (n p) + (k p + l)$ của $U \otimes (V \otimes W)$. Hai số này bằng nhau. Vậy ma trận của $\alpha_{U, V, W}$ là ma trận đơn vị cỡ $m n p$. Hàm tử $\mathrm{Mat}_K \to \mathsf{Vect}_K$ gửi $n$ tới $K^n$ là một tương đương lên các không gian hữu hạn chiều (@thm:eqv-mat-vect), và nó biến cấu trúc ngặt của $\mathrm{Mat}_K$ thành cấu trúc của $\mathsf{Vect}_K$. @fig:mcc-pentagon kiểm tra điều này cho bốn không gian.

Gói `monoidal` tính tích tensor của hai ma trận bằng thuật toán sau.

::: algorithm alg:mcc-kronecker (Tích tensor của hai ma trận)
1. cho $A$ cỡ $n \times m$ và $B$ cỡ $p \times q$, và cho $C$ là ma trận không cỡ $n p \times m q$
2. với $0 \le i < n$, $0 \le j < m$, $0 \le k < p$ và $0 \le l < q$
3. | đặt $c_{i p + k, j q + l} = a_{ij} b_{kl}$
4. trả về $C$
:::

::: lean alg:mcc-kronecker
:::

Thuật toán dùng $n m p q$ phép nhân. Gọi $e_i$ và $f_k$ là các cơ sở của đích của $A$ và $B$, còn $e'_j$ và $f'_l$ là các cơ sở của nguồn của chúng. Hàng $i p + k$ của $C$ ứng với $e_i \otimes f_k$ và cột $j q + l$ ứng với $e'_j \otimes f'_l$, nên $C$ là ma trận của $A \otimes B$ theo thứ tự Kronecker.

```go file=examples/F6/monoidal/monoidal.go region=kronecker
n, m, p, q := a.Rows(), a.Cols(), b.Rows(), b.Cols()
c := Zero(n*p, m*q)
for i := 0; i < n; i++ {
    for j := 0; j < m; j++ {
        for k := 0; k < p; k++ {
            for l := 0; l < q; l++ { // (e_i ⊗ f_k)-th row, (e'_j ⊗ f'_l)-th column
                c[i*p+k][j*q+l].Mul(a[i][j], b[k][l])
            }
        }
    }
}
```

Hàm `Assoc` dựng ma trận của $\alpha_{U, V, W}$ từ vị trí của các vectơ cơ sở. Các phép thử kiểm tra rằng nó là ma trận đơn vị, và kiểm tra các quy tắc của @prop:tp-kronecker-rules trên các ma trận hữu tỉ ngẫu nhiên.

::: check chk:mcc-monoidal
1. Trong $(\mathsf{Set}, \times, 1)$, viết $\alpha$, $\lambda$ và $\rho$ trên các phần tử, và kiểm tra tam giác trên phần tử $((a, \ast), b)$.
2. Tính $A \otimes B$ bằng @alg:mcc-kronecker với $A = \begin{pmatrix} 1 & 2 \end{pmatrix}$ và $B = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. Những vật nào của $\mathrm{Mat}_K$ là nguồn và đích của nó?
3. Trong phạm trù monoidal của một vị nhóm $M$, $\alpha_{a, b, c}$, $\lambda_a$ và $\rho_a$ là gì?
:::
