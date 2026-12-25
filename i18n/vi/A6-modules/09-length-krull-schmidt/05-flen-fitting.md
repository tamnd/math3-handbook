---
title: Bổ đề Fitting
source: content/A6-modules/09-length-krull-schmidt/05-flen-fitting.md
source_hash: "2b6bde61"
translator: agent
reviewed_by: ""
---

## Phân tích của một tự đồng cấu

Cho $f$ là một tự đồng cấu của một môđun $M$. Các lũy thừa của nó cho hai dây chuyền:
$$ \ker f \subseteq \ker f^2 \subseteq \ker f^3 \subseteq \cdots , \qquad f(M) \supseteq f^2(M) \supseteq f^3(M) \supseteq \cdots . $$
Nếu $M$ có độ dài hữu hạn thì cả hai dây chuyền đều dừng, và Fitting đã chứng minh rằng khi đó $M$ tách thành một phần trên đó $f$ lũy linh và một phần trên đó $f$ khả nghịch [@fitting1933].

::: theorem thm:flen-fitting (Bổ đề Fitting)
Cho $M$ có độ dài hữu hạn, và cho $f$ là một tự đồng cấu của $M$. Tồn tại một $n \geq 0$ với
$$ M = \ker f^n \oplus f^n(M) . $$ {#eq:flen-fitting}
Cả hai hạng tử đều được $f$ ánh xạ vào chính nó. Trên $\ker f^n$, $f$ lũy linh, và trên $f^n(M)$, $f$ là một tự đẳng cấu.
:::

::: proof
Theo @thm:flen-finite-length, $M$ là môđun Noether và Artin. Vậy có một $n$ với $\ker f^m = \ker f^n$ và $f^m(M) = f^n(M)$ với mọi $m \geq n$. Cho $x \in \ker f^n \cap f^n(M)$, chẳng hạn $x = f^n(y)$. Khi đó $f^{2n}(y) = f^n(x) = 0$, nên $y \in \ker f^{2n} = \ker f^n$, và $x = f^n(y) = 0$. Tiếp theo, cho $m \in M$. Vì $f^n(m) \in f^n(M) = f^{2n}(M)$, có một $y$ với $f^n(m) = f^{2n}(y)$. Khi đó
$$ m = \bigl(m - f^n(y)\bigr) + f^n(y) , $$
với số hạng thứ nhất thuộc $\ker f^n$ và số hạng thứ hai thuộc $f^n(M)$. Vậy tổng là tổng trực tiếp và bằng $M$.

Nếu $f^n(x) = 0$ thì $f^n(f(x)) = 0$, và $f(f^n(M)) = f^{n+1}(M) \subseteq f^n(M)$. Vậy $f$ ánh xạ cả hai hạng tử vào chính chúng, và $f^n$ bằng $0$ trên $\ker f^n$. Trên $f^n(M)$, $f$ là toàn ánh, vì $f(f^n(M)) = f^{n+1}(M) = f^n(M)$, và là đơn ánh, vì $\ker f \cap f^n(M) \subseteq \ker f^n \cap f^n(M) = 0$.
:::

::: lean thm:flen-fitting
:::

::: example ex:flen-fitting-matrix (Một ma trận $3 \times 3$)
Cho $A = \begin{bmatrix} 2 & 1 & 1 \\ 0 & 0 & 1 \\ 0 & 0 & 0 \end{bmatrix}$ tác động trên $\mathbb{Q}^3$. Khi đó $A^2 = \begin{bmatrix} 4 & 2 & 3 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}$ và $A^3 = 2A^2$. Hạng của $A, A^2, A^3$ là $2, 1, 1$, nên các dây chuyền dừng tại $n = 2$, và
$$ \ker A^2 = \{(a, b, c) : 4a + 2b + 3c = 0\} , \qquad A^2(\mathbb{Q}^3) = \mathbb{Q}e_1 . $$
Trên mặt phẳng $\ker A^2$, với cơ sở $u = (0, 3, -2)$ và $Au = (1, -2, 0)$, $A$ ánh xạ $u \mapsto Au \mapsto 0$. Trên đường thẳng $\mathbb{Q}e_1$, $A$ là phép nhân với $2$. Trong cơ sở $u, Au, e_1$, ma trận là ma trận khối với các khối $\begin{bmatrix} 0 & 0 \\ 1 & 0 \end{bmatrix}$ và $\begin{bmatrix} 2 \end{bmatrix}$.
:::

@fig:flen-fitting cho thấy hai dây chuyền. Trên một trường, các dây chuyền được đọc từ hạng: $\dim f^k(V)$ là hạng $r_k$ của $A^k$, và $\dim \ker f^k = d - r_k$.

::: figure fig:flen-fitting {fig=a6-flen-fitting width=0.9}
Các dây chuyền cho ma trận $A$ của @ex:flen-fitting-matrix. Bên trái: số chiều $1, 2, 2, \dots$ của $\ker A^k$ tăng lên và dừng tại $k = 2$. Bên phải: số chiều $2, 1, 1, \dots$ của $A^k(\mathbb{Q}^3)$ giảm xuống và dừng tại $k = 2$. Từ $k = 2$ trở đi, hạt nhân và ảnh chỉ giao nhau tại $0$, và cùng nhau chúng sinh ra $\mathbb{Q}^3$.
:::

::: algorithm alg:flen-fitting (Phân tích Fitting bằng hạng) {lean="none: thư viện này chưa phát biểu vòng lặp trên các hạng"}
Đầu vào: một ma trận $A$ cỡ $d \times d$ trên $\mathbb{Q}$. Đầu ra: số $n$ của @eq:flen-fitting, và các cơ sở của $\ker A^n$ và $A^n(\mathbb{Q}^d)$.

1. $P \gets I$, $r_0 \gets d$, $k \gets 0$
2. lặp: $P \gets PA$, $k \gets k + 1$, $r_k \gets \operatorname{rank} P$, cho tới khi $r_k = r_{k-1}$
3. $n \gets k - 1$, và $P \gets A^n$
4. trả về $n$, một cơ sở của không gian null của $P$, và một cơ sở của không gian cột của $P$
:::

Nếu $A^{k+1}(V) = A^k(V)$ thì $A^{k+2}(V) = A(A^{k+1}(V)) = A^{k+1}(V)$, nên các ảnh dừng ngay khi hai hạng liên tiếp bằng nhau, và các hạt nhân dừng cùng lúc. Vì $r_k$ giảm ở mỗi bước trước đó, $n \leq d$. Hàm `Fitting` trong `examples/A6/length` làm theo thuật toán với các số hữu tỉ chính xác:

```go file=examples/A6/length/length.go region=fitting
p := identity(d)
rank := d
for {
    next := mul(p, a)
    r := Rank(next)
    if r == rank {
        break // the images stop, and p is A^n
    }
    n++
    p, rank = next, r
}
```

## Các môđun không phân tích được

::: definition def:flen-indecomposable (Môđun không phân tích được)
Một môđun $M$ là **không phân tích được** khi $M \neq 0$, và $M = N \oplus K$ kéo theo $N = 0$ hoặc $K = 0$.
:::

::: lean def:flen-indecomposable
:::

Theo @thm:lmod-summands-idempotents, $M \neq 0$ không phân tích được khi và chỉ khi $0$ và $1$ là các lũy đẳng duy nhất của $\operatorname{End}_R(M)$. Một môđun đơn thì không phân tích được. $\mathbb{Z}$ cũng vậy, vì hai nhóm con khác không $a\mathbb{Z}$ và $b\mathbb{Z}$ có giao chứa $ab \neq 0$. Nhóm $\mathbb{Z}/6 \cong \mathbb{Z}/2 \oplus \mathbb{Z}/3$ thì không, và phép nhân với $3$ là một lũy đẳng của $\operatorname{End}(\mathbb{Z}/6)$, vì $9 = 3$ trong $\mathbb{Z}/6$.

::: corollary cor:flen-nilpotent-or-unit (Lũy linh hoặc khả nghịch)
Cho $M$ không phân tích được và có độ dài hữu hạn. Khi đó mỗi tự đồng cấu của $M$ hoặc lũy linh hoặc là một tự đẳng cấu.
:::

::: proof
Trong @eq:flen-fitting, một hạng tử bằng $0$. Nếu $f^n(M) = 0$ thì $f$ lũy linh. Nếu $\ker f^n = 0$ thì $M = f^n(M)$, và $f$ là một tự đẳng cấu.
:::

::: lean cor:flen-nilpotent-or-unit
:::

Giả thiết độ dài hữu hạn là cần thiết. Trên môđun không phân tích được $\mathbb{Z}$, phép nhân với $2$ không lũy linh và cũng không toàn ánh. Các dây chuyền của nó không bao giờ dừng: $\ker 2^k = 0$ với mọi $k$, và các ảnh $2^k\mathbb{Z}$ giảm mãi mãi.

::: check chk:flen-fitting
1. Tìm phân tích Fitting của $\mathbb{Z}/12$ đối với phép nhân với $2$.
2. Cho $A = \begin{bmatrix} 0 & 1 \\ 0 & 1 \end{bmatrix}$ trên $\mathbb{Q}$. Tìm $n$, $\ker A^n$ và $A^n(\mathbb{Q}^2)$.
3. Chứng minh rằng $\mathbb{Q}$, xem như một $\mathbb{Z}$-môđun, không phân tích được.
:::
