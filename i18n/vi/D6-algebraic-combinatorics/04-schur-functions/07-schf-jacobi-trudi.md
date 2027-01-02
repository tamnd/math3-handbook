---
title: "Đường đi và định thức"
source: content/D6-algebraic-combinatorics/04-schur-functions/07-schf-jacobi-trudi.md
source_hash: "cce686ae"
translator: agent
reviewed_by: ""
---

Công thức thứ ba của một hàm Schur, **công thức Jacobi-Trudi**, là một định thức của các hàm đầy đủ $h_k$. Ta đặt $h_0 = 1$ và $h_k = 0$ với $k < 0$, và làm như vậy với $e_k$. Chứng minh biến một bảng Young thành một họ đường đi trên một lưới, rồi bổ đề đường đi của D2 (@thm:lgv-lemma) cho định thức.

Trước hết ta thực hiện phép chuyển này trên một bảng Young. Lấy $\lambda = (3, 2)$, $\mu = (1)$ và $n = 3$ biến, và cho $T$ có các số $1, 2$ ở hàng $1$ và các số $2, 3$ ở hàng $2$. Lưới gồm các điểm $(z, v)$ với $z$ nguyên và độ cao $1 \le v \le 3$. Hàng $i$ của $T$ trở thành một đường đi $P_i$ từ $A_i = (\mu_i - i, 1)$ đến $B_i = (\lambda_i - i, 3)$. Ở độ cao $v$, đường đi đi một bước về phía đông cho mỗi số $v$ trong hàng $i$, rồi đi một bước về phía bắc. Một bước về phía đông ở độ cao $v$ có trọng số $x_v$.

1. Hàng $1$ chứa một số $1$ và một số $2$. Vậy $P_1$ bắt đầu tại $A_1 = (0, 1)$, đi về phía đông đến $(1, 1)$, về phía bắc đến $(1, 2)$, về phía đông đến $(2, 2)$ và về phía bắc đến $B_1 = (2, 3)$. Trọng số của nó là $x_1 x_2$.
2. Hàng $2$ chứa một số $2$ và một số $3$. Vậy $P_2$ bắt đầu tại $A_2 = (-2, 1)$, đi về phía bắc đến $(-2, 2)$, về phía đông đến $(-1, 2)$, về phía bắc đến $(-1, 3)$ và về phía đông đến $B_2 = (0, 3)$. Trọng số của nó là $x_2 x_3$.

Tích các trọng số là $x_1 x_2^2 x_3 = x^T$. Ở mỗi độ cao, các điểm của $P_2$ nằm bên trái các điểm của $P_1$, nên hai đường đi không gặp nhau. @fig:schf-paths vẽ chúng.

::: figure fig:schf-paths {fig=d6-schf-paths width=0.75}
Bảng Young có hình dạng $(3, 2)/(1)$ với các hàng $1, 2$ và $2, 3$, vẽ thành hai đường đi trong lưới có các độ cao $1, 2, 3$. Đường đi $P_1$ đi từ $A_1 = (0, 1)$ đến $B_1 = (2, 3)$, và đường đi $P_2$ đi từ $A_2 = (-2, 1)$ đến $B_2 = (0, 3)$. Mỗi bước về phía đông mang trọng số $x_v$ của nó, trong đó $v$ là độ cao của bước. Hai đường đi không có điểm chung.
:::

::: theorem thm:schf-jacobi-trudi (Các công thức Jacobi-Trudi) {lean="none: dựa trên bổ đề đường đi và trên các hàm Schur, cả hai đều chưa có trong Mathlib"}
Cho $\lambda$ và $\mu$ là hai phân hoạch.

1. Cho $r \ge \ell(\lambda)$ và $r \ge \ell(\mu)$, và viết $\lambda$ và $\mu$ với $r$ thành phần. Khi đó
$$ s_{\lambda/\mu} = \det \bigl( h_{\lambda_i - \mu_j - i + j} \bigr)_{i, j = 1}^{r} . $$ {#eq:schf-jacobi-trudi-h}
2. Cho $r \ge \lambda_1$ và $r \ge \mu_1$. Khi đó
$$ s_{\lambda/\mu} = \det \bigl( e_{\lambda'_i - \mu'_j - i + j} \bigr)_{i, j = 1}^{r} . $$ {#eq:schf-jacobi-trudi-e}

Cả hai công thức đúng trong $\Lambda$ và theo $n$ biến với mọi $n \ge 1$. Nếu $\mu \not\subseteq \lambda$, cả hai định thức đều bằng $0$.
:::

::: proof
Kế hoạch của chứng minh gồm bốn bước:

1. Theo $n$ biến, dựng một đồ thị hữu hạn không có chu trình sao cho ma trận đường đi của nó có các phần tử $h_{\lambda_i - \mu_j - i + j}$.
2. Chứng minh rằng mỗi họ đường đi không giao nhau có $\sigma = \mathrm{id}$.
3. Ghép các họ không giao nhau với các bảng Young có hình dạng $\lambda/\mu$, và áp dụng bổ đề đường đi.
4. Chuyển từ $n$ biến sang $\Lambda$, và áp dụng $\omega$ cho công thức thứ hai.

Bước 1. Cố định $n \ge 1$. Cho $Z_0 = \min(\mu_r - r, \lambda_r - r)$ và $Z_1 = \max(\lambda_1, \mu_1) - 1$, để mọi $A_j$ và $B_i$ dưới đây là các điểm của đồ thị. Đồ thị $G$ có các điểm $(z, v)$ với các số nguyên $Z_0 \le z \le Z_1$ và $1 \le v \le n$. Các cạnh của nó là các bước về phía đông $(z, v) \to (z + 1, v)$ với trọng số $x_v$, và các bước về phía bắc $(z, v) \to (z, v + 1)$ với trọng số $1$. Các trọng số nằm trong vành giao hoán $\mathbb{Z}[x_1, \dots, x_n]$. Đồ thị này hữu hạn, và nó không có chu trình vì $z + v$ tăng dọc theo mỗi cạnh. Các nguồn là $A_j = (\mu_j - j, 1)$ và các đích là $B_i = (\lambda_i - i, n)$, với $i, j = 1, \dots, r$. Lấy một đường đi từ độ cao $1$ đến độ cao $n$. Nó được xác định bởi điểm bắt đầu và bởi các số $c_1, \dots, c_n \ge 0$ các bước về phía đông của nó ở các độ cao $1, \dots, n$. Nó kết thúc ở $c_1 + \dots + c_n$ vị trí về phía đông của điểm bắt đầu, và trọng số của nó là $x_1^{c_1} \cdots x_n^{c_n}$. Mỗi cách chọn như vậy cho một đường đi nằm trong $G$. Vậy các đường đi từ $(z, 1)$ đến $(z + k, n)$ có tổng trọng số $h_k(x_1, \dots, x_n)$. Điều này cũng đúng với $k < 0$, khi không có đường đi nào. Vậy phần tử của ma trận đường đi (@def:lgv-path-matrix) ứng với $A_j$ và $B_i$ là $h_{\lambda_i - \mu_j - i + j}$. Ma trận đường đi là chuyển vị của ma trận trong @eq:schf-jacobi-trudi-h, và nó có cùng định thức theo @prop:det-transpose.

Bước 2. Cho $(\sigma, \mathbf{P})$ là một họ không giao nhau, với $P_j$ đi từ $A_j$ đến $B_{\sigma(j)}$. Ở độ cao $v$, đường đi $P_j$ chiếm các điểm $(z, v)$ với $z$ trong một đoạn $[L_j(v), R_j(v)]$. Ở đây $L_j(1) = \mu_j - j$, đường đi rời độ cao $v$ tại $R_j(v)$, và $L_j(v + 1) = R_j(v)$. Ta chứng minh bằng quy nạp theo $v$ rằng $R_{j+1}(v) < L_j(v)$ với mỗi $j < r$. Tại $v = 1$ ta có $L_{j+1}(1) < L_j(1)$, vì $\mu_j - j$ giảm ngặt. Nếu $R_{j+1}(1) \ge L_j(1)$, thì $L_j(1)$ nằm trong đoạn của $P_{j+1}$, và hai đường đi gặp nhau tại $(L_j(1), 1)$. Điều này sai. Với bước từ $v$ sang $v + 1$, giả thiết quy nạp cho $L_{j+1}(v+1) = R_{j+1}(v) < L_j(v) \le R_j(v) = L_j(v+1)$. Cùng lập luận như tại $v = 1$ cho $R_{j+1}(v+1) < L_j(v+1)$. Tại $v = n$, điều này nói rằng các điểm cuối $R_j(n) = \lambda_{\sigma(j)} - \sigma(j)$ giảm ngặt theo $j$. Các số $\lambda_i - i$ giảm ngặt theo $i$, nên $\sigma$ tăng. Do đó $\sigma = \mathrm{id}$.

Bước 3. Cho $\sigma = \mathrm{id}$, và gọi $c_{i,v}$ là số bước về phía đông của $P_i$ ở độ cao $v$. Đặt $\lambda^{(v)}_i = \mu_i + c_{i,1} + \dots + c_{i,v}$, để $L_i(v) = \lambda^{(v-1)}_i - i$ và $R_i(v) = \lambda^{(v)}_i - i$, với $\lambda^{(0)} = \mu$. Điền vào hàng $i$ của biểu đồ của $\lambda$, sau $\mu_i$ ô đầu tiên, $c_{i,1}$ số $1$, rồi $c_{i,2}$ số $2$, và cứ thế. Vì $R_i(n) = \lambda_i - i$, hàng này kết thúc tại $\lambda_i$. Điều này cần $\mu_i \le \lambda_i$ với mọi $i$. Vậy nếu $\mu \not\subseteq \lambda$ thì không có họ nào, và định thức bằng $0$. Các hàng không giảm, và trọng số của họ đường đi là $x^T$ với cách điền $T$. Theo bước 2, họ đường đi không giao nhau khi và chỉ khi $R_{i+1}(v) < L_i(v)$ với mọi $i$ và $v$, tức là

$$ \lambda^{(v)}_{i+1} \le \lambda^{(v-1)}_i \qquad \text{với } 1 \le i < r , \; 1 \le v \le n . $$ {#eq:schf-paths-columns}

Thật vậy, nếu các bất đẳng thức này đúng, thì các đoạn ở mỗi độ cao rời nhau. Ta chỉ ra rằng @eq:schf-paths-columns nói rằng các cột của $T$ tăng ngặt. $\lambda^{(v)}_i$ ô đầu tiên của hàng $i$ là các ô của $\mu$ và các ô chứa số không quá $v$. Giả sử các cột tăng ngặt, và cho $j \le \lambda^{(v)}_{i+1}$. Khi đó ô $(i, j)$ nằm trong $\mu$ hoặc chứa một số nhỏ hơn số của ô $(i + 1, j)$, tức là không quá $v - 1$. Do đó $j \le \lambda^{(v-1)}_i$. Ngược lại, giả sử @eq:schf-paths-columns đúng, và cho ô $(i + 1, j) \notin \mu$ chứa số $v$. Khi đó $j \le \lambda^{(v)}_{i+1} \le \lambda^{(v-1)}_i$, nên $(i, j)$ nằm trong $\mu$ hoặc chứa một số không quá $v - 1$. Vậy các họ không giao nhau chính là các bảng Young có hình dạng $\lambda/\mu$ với các số không quá $n$. Theo ngôn ngữ của @lem:ptab-strips, $\lambda^{(v)}$ là xích của bảng Young. Bây giờ @thm:lgv-lemma cho $\det = s_{\lambda/\mu}(x_1, \dots, x_n)$.

Bước 4. Toàn bộ lập luận đúng với mọi $r$ sao cho $r \ge \ell(\lambda)$ và $r \ge \ell(\mu)$. Các hàng thêm vào với $\lambda_i = \mu_i = 0$ cho các đường đi thẳng đứng. Cho $d = \lvert \lambda \rvert - \lvert \mu \rvert$. Mỗi số hạng của định thức trong @eq:schf-jacobi-trudi-h là một tích các $h_k$ có tổng bậc $d$. Vậy định thức nằm trong $\Lambda^d$ khi $d \ge 0$, và nó bằng $0$ khi $d < 0$. Trong trường hợp thứ hai, $\mu \not\subseteq \lambda$, và cả hai vế đều bằng $0$. Ánh xạ $\pi_n$ là một đồng cấu vành, nên nó biến định thức trong $\Lambda$ thành định thức theo $n$ biến. Với $n \ge d$, nó là đơn ánh trên $\Lambda^d$ (@prop:symf-truncation), và phần 1 được suy ra. Với phần 2, áp dụng phần 1 cho $\lambda'$ và $\mu'$, là các phân hoạch có $\ell(\lambda') = \lambda_1 \le r$ và $\ell(\mu') = \mu_1 \le r$. Sau đó áp dụng $\omega$. Nó biến $h_k$ thành $e_k$ và là một đồng cấu vành (@thm:symf-omega), và $\omega(s_{\lambda'/\mu'}) = s_{\lambda/\mu}$ theo @thm:schf-skew-adjoint. Sau đó áp dụng $\pi_n$ như trước.
:::

Với ví dụ ở trên, phần 1 với $r = 2$ cho

$$ s_{32/1} = \det \begin{pmatrix} h_2 & h_4 \\ h_0 & h_2 \end{pmatrix} = h_2^2 - h_4 . $$

Quy tắc Pieri cho $h_2^2 = s_4 + s_{31} + s_{22}$, nên $s_{32/1} = s_{31} + s_{22}$. Điều này khớp với @thm:schf-skew-adjoint: các hình dạng $\nu$ với $\langle s_{32}, s_1 s_\nu \rangle = 1$ là $(3, 1)$ và $(2, 2)$.

Gói này tính $s_\lambda$ bằng định thức của các $h_k$. Nó khai triển định thức theo các hàng và lưu lại các định thức con mà nó đã gặp.

```go file=examples/D6/schur/schur.go region=jacobi-trudi
a := make([][]Poly, r)
for i := 1; i <= r; i++ {
    a[i-1] = make([]Poly, r)
    for j := 1; j <= r; j++ {
        a[i-1][j-1] = Complete(lam.Part(i)-mu.Part(j)-i+j, n)
    }
}
return det(a)
```

## Đếm các bảng Young chuẩn

Phép đặc biệt hóa mũ của @def:symf-ex biến định thức thành một số đếm. Nhắc lại rằng $f^{\lambda/\mu}$ là số bảng Young chuẩn có hình dạng $\lambda/\mu$.

::: corollary cor:schf-aitken (Các bảng Young chuẩn như một định thức) {lean="none: dựa trên phép đặc biệt hóa mũ của các hàm đối xứng, chưa có trong Mathlib"}
Cho $\mu \subseteq \lambda$, $d = \lvert \lambda/\mu \rvert$ và $r \ge \ell(\lambda)$. Khi đó

$$ f^{\lambda/\mu} = d! \, \det \Bigl( \frac{1}{(\lambda_i - \mu_j - i + j)!} \Bigr)_{i, j = 1}^{r} , $$ {#eq:schf-aitken}

trong đó $1/k! = 0$ với $k < 0$.
:::

::: proof
Ánh xạ $\operatorname{ex}$ là một đồng cấu vành từ $\Lambda_{\mathbb{Q}}$ vào $\mathbb{Q}[t]$, nên nó biến một định thức của các hàm đối xứng thành định thức của các ảnh của chúng. Theo @prop:symf-exponential, $\operatorname{ex}(h_k) = t^k/k!$ với $k \ge 0$, và $\operatorname{ex}(h_k) = 0$ với $k < 0$. Đặt $k_{ij} = \lambda_i - \mu_j - i + j$. Trong @thm:det-formula, số hạng ứng với $\sigma$ của $\det(t^{k_{ij}}/k_{ij}!)$ chứa lũy thừa của $t$ với số mũ

$$ \sum_{i=1}^{r} k_{i \sigma(i)} = \sum_{i=1}^{r} (\lambda_i - i) - \sum_{i=1}^{r} (\mu_{\sigma(i)} - \sigma(i)) = d . $$

Vậy $\operatorname{ex}$ biến định thức của @eq:schf-jacobi-trudi-h thành $t^d \det(1/k_{ij}!)$. Mặt khác, hệ số của $x_1 x_2 \cdots x_d$ trong $s_{\lambda/\mu}$ là số bảng Young có các số $1, \dots, d$, mỗi số một lần. Đây là các bảng Young chuẩn, nên $\operatorname{ex}(s_{\lambda/\mu}) = f^{\lambda/\mu} t^d/d!$ theo @prop:symf-exponential. So sánh các hệ số của $t^d$.
:::

Lấy $\lambda = (3, 2, 1)$, $\mu = (1)$ và $r = 3$, nên $d = 5$. Các số $k_{ij}$ là $2, 4, 5$ ở hàng $1$, $0, 2, 3$ ở hàng $2$ và $-2, 0, 1$ ở hàng $3$. Vậy

$$ \det \begin{pmatrix} 1/2 & 1/24 & 1/120 \\ 1 & 1/2 & 1/6 \\ 0 & 1 & 1 \end{pmatrix} = \frac{1}{6} - \frac{1}{24} + \frac{1}{120} = \frac{2}{15} , $$

và $f^{321/1} = 120 \cdot 2/15 = 16$. Một phép đếm trực tiếp cho cùng kết quả. Số $1$ nằm ở ô $(1, 2)$ hoặc ở ô $(2, 1)$. Mỗi cách chọn để lại một hình dạng có $8$ bảng Young chuẩn.

::: check chk:schf-jacobi-trudi
1. Viết $s_{(2,2)}$ thành một định thức của các $h_k$, và khai triển nó.
2. Viết $s_{(2,2)}$ thành một định thức của các $e_k$. Nó cần cỡ nào?
3. Tính $f^{(2,2)}$ bằng @eq:schf-aitken.
:::
