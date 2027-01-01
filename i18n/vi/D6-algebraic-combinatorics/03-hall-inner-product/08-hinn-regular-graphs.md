---
title: "Đồ thị chính quy"
source: content/D6-algebraic-combinatorics/03-hall-inner-product/08-hinn-regular-graphs.md
source_hash: "60cc44a5"
translator: agent
reviewed_by: ""
---

Tích trong có thể đếm những đối tượng mà thoạt nhìn không liên quan gì đến tính đối xứng. Ở đây một đồ thị trên các đỉnh $1, \dots, n$ là một tập cạnh, và một cạnh là một tập $\{i, j\}$ gồm hai đỉnh khác nhau. Vậy các đỉnh có nhãn, và đồ thị không có khuyên và không có cạnh bội. Đồ thị là $k$-chính quy nếu mỗi đỉnh nằm trên đúng $k$ cạnh. Gọi $r_k(n)$ là số đồ thị $k$-chính quy trên $1, \dots, n$, và đặt $r_k(0) = 1$.

Tổng các bậc bằng hai lần số cạnh. Vậy $r_k(n) = 0$ nếu $n k$ lẻ. Một đồ thị $1$-chính quy là một cặp ghép hoàn hảo, và $r_1(2m) = 1 \cdot 3 \cdots (2m - 1)$. Một đồ thị $2$-chính quy là một tập các chu trình rời nhau phủ mọi đỉnh, trong đó mỗi chu trình có ít nhất $3$ đỉnh.

## Chuỗi của mọi đồ thị

Gọi $\mathbb{Z}[\![x]\!]$ là vành của mọi tổng hình thức $\sum_\alpha c_\alpha x^\alpha$ theo $x_1, x_2, \dots$, có bậc tùy ý, với phép nhân của @sec:hinn-kernel. Vành $\mathbb{Q}[\![x]\!]$ được định nghĩa theo cùng cách với hệ số hữu tỉ. Phép cắt cụt $\pi_N$ đặt $x_i = 0$ với $i > N$, và một chuỗi được xác định bởi các phép cắt cụt của nó. Một đồ thị $\Gamma$ trên các đỉnh $1, 2, \dots$ có hữu hạn cạnh có đơn thức

$$ x^{\Gamma} = \prod_{\{i, j\} \in \Gamma} x_i x_j = \prod_{v \ge 1} x_v^{\deg v} . $$

Gọi $G$ là tổng của các $x^\Gamma$ lấy theo mọi đồ thị như vậy. Hệ số của $x^\alpha$ là số đồ thị trong đó mỗi đỉnh $v$ có bậc $\alpha_v$. Số này hữu hạn, vì mọi cạnh đều nối các đỉnh với $\alpha_v > 0$. Chọn một tập cạnh là chọn một số hạng trong mỗi nhân tử của một tích. Vậy, giống như với @eq:hinn-kernel,

$$ \pi_N(G) = \prod_{1 \le i < j \le N} (1 + x_i x_j) , \qquad G = \prod_{1 \le i < j} (1 + x_i x_j) . $$

Một hoán vị các đỉnh biến đồ thị thành đồ thị và giữ nguyên số cạnh. Vậy phần $G_d$ bậc $d$ là một chuỗi đối xứng có bậc bị chặn với hệ số nguyên, và $G_d \in \Lambda^d$. Bản thân chuỗi $G$ không có bậc bị chặn, và nó không nằm trong $\Lambda$. Để dùng tích trong, ta phải lấy một phần $G_d$.

Chứng minh dùng hàm mũ trong $\mathbb{Q}[\![x]\!]$. Với một chuỗi $A$ có hệ số tự do bằng $0$, đặt $\exp A = \sum_{j \ge 0} A^j / j!$. Mỗi số hạng của $A^j$ có bậc ít nhất là $j$, nên mỗi hệ số của $\exp A$ là một tổng hữu hạn. Chứng minh phần 1 của @lem:smb-exp-log chỉ dùng định lý nhị thức và các tổng hữu hạn của các hệ số. Chứng minh đó vẫn đúng nguyên văn trong $\mathbb{Q}[\![x]\!]$: $\exp(A + B) = \exp A \cdot \exp B$.

::: theorem thm:hinn-regular-graphs (Đồ thị chính quy) {lean="none: Mathlib không có vành các hàm đối xứng theo vô hạn biến"}
Cho $n \ge 1$ và $k \ge 0$.

1. $r_k(n)$ là hệ số của $x_1^k x_2^k \cdots x_n^k$ trong $G$, và $r_k(n) = \langle h_k^n, G_{nk} \rangle$.
2. Trong $\mathbb{Q}[\![x]\!]$,

$$ \prod_{1 \le i < j} (1 + x_i x_j) = \exp \Bigl( \sum_{m \ge 1} (-1)^{m-1} \frac{p_m^2 - p_{2m}}{2m} \Bigr) . $$ {#eq:hinn-graphs-exp}
:::

Tổng ở số mũ là một chuỗi: số hạng có chỉ số $m$ của nó thuần nhất bậc $2m$.

::: proof
Kế hoạch của chứng minh có bốn bước:

1. đọc ra $r_k(n)$ như một hệ số của $G_{nk}$ và như một tích trong;
2. chứng minh công thức cho một nhân tử $1 + t$ trong $\mathbb{Q}[\![t]\!]$;
3. thế $t = x_i x_j$ và nhân hữu hạn nhân tử của $\pi_N(G)$ với nhau;
4. viết số mũ bằng các tổng lũy thừa và cho $N$ tăng lên.

Bước 1. Một đồ thị có các bậc $(k, \dots, k, 0, 0, \dots)$, với $n$ thành phần bằng $k$, không có cạnh nào tại một đỉnh $v > n$. Vậy hệ số của $x_1^k \cdots x_n^k$ trong $G$ là $r_k(n)$. Đơn thức này có bậc $nk$, nên nó nằm trong $G_{nk}$. Viết $G_{nk} = \sum_\mu c_\mu m_\mu$. Khi đó $r_k(n) = c_\mu$ với $\mu = (k^n)$, phân hoạch có $n$ phần bằng $k$. Theo @def:hinn-hall-inner-product, $c_\mu = \langle h_\mu, G_{nk} \rangle$, và $h_{(k^n)} = h_k^n$.

Bước 2. Đặt $A = \sum_{m \ge 1} (-1)^{m-1} t^m / m$ và $F = \exp A = \sum_{s \ge 0} b_s t^s$. Khi đó $A' = \sum_{m \ge 1} (-t)^{m-1}$, nên $(1 + t) A' = 1$. Theo phần 2 của @lem:smb-exp-log, $F' = A' F$, nên $(1 + t) F' = F$. Hệ số của $t^s$ cho $(s + 1) b_{s+1} + s b_s = b_s$, tức là $b_{s+1} = (1 - s) b_s / (s + 1)$. Với $b_0 = 1$, ta được $b_1 = 1$ và $b_2 = 0$, rồi $b_s = 0$ với mọi $s \ge 2$. Vậy $\exp A = 1 + t$.

Bước 3. Cố định $i < j$. Ánh xạ $\varphi$ thay $t$ bằng $x_i x_j$ gửi $\sum_s a_s t^s$ đến $\sum_s a_s (x_i x_j)^s$. Nó là một đồng cấu vành, và nó nâng mỗi bậc $s$ lên $2s$. Cố định $M \ge 0$. Ở các bậc nhỏ hơn $2M + 2$, cả $\varphi(\exp A)$ lẫn $\exp \varphi(A)$ chỉ cần các số hạng $A^j / j!$ với $j \le M$. Trên các tổng hữu hạn này, $\varphi$ bảo toàn tổng và tích. Vì $M$ tùy ý, $\varphi(\exp A) = \exp \varphi(A)$, và

$$ 1 + x_i x_j = \exp \Bigl( \sum_{m \ge 1} (-1)^{m-1} \frac{x_i^m x_j^m}{m} \Bigr) . $$

Nhân với nhau hữu hạn nhân tử này, ứng với $1 \le i < j \le N$. Theo $\exp(A + B) = \exp A \cdot \exp B$, tích là hàm mũ của tổng các số mũ. Ở mỗi bậc, tổng này hữu hạn, nên ta có thể lấy tổng theo các cặp trước:

$$ \pi_N(G) = \exp \Bigl( \sum_{m \ge 1} \frac{(-1)^{m-1}}{m} \sum_{1 \le i < j \le N} x_i^m x_j^m \Bigr) . $$

Bước 4. Với $N$ biến, $(x_1^m + \dots + x_N^m)^2$ bằng $\sum_i x_i^{2m}$ cộng hai lần tổng lấy theo $i < j$. Vậy $\sum_{i < j \le N} x_i^m x_j^m = \pi_N(p_m^2 - p_{2m}) / 2$. Ánh xạ $\pi_N$ là một đồng cấu vành giữ nguyên bậc, nên nó giao hoán với $\exp$ theo cùng cách như $\varphi$. Do đó $\pi_N(G)$ là $\pi_N$ của vế phải của @eq:hinn-graphs-exp, với mỗi $N$. Vậy hai chuỗi bằng nhau.
:::

## Tính toán

Định lý biến việc đếm thành đại số tuyến tính theo các tổng lũy thừa. Lấy phần bậc $nk$ của @eq:hinn-graphs-exp, và khai triển $h_k^n$ bằng @eq:symf-power-expansions. Sau đó ghép chúng với nhau bằng $\langle \sum_\lambda a_\lambda p_\lambda, \sum_\lambda b_\lambda p_\lambda \rangle = \sum_\lambda z_\lambda a_\lambda b_\lambda$, từ @cor:hinn-isometry. Gói `regular` tính $G_0, G_1, \dots$ từ $d \, G_d = \sum_{j} j \Phi_j G_{d-j}$. Ở đây $\Phi$ là số mũ, và $\Phi_j$ là phần bậc $j$ của nó. Quy tắc này là phần bậc $d$ của đẳng thức $E(\exp \Phi) = E(\Phi) \exp \Phi$, trong đó $E$ nhân mỗi phần thuần nhất với bậc của nó. Sau đó gói ghép hai hàm:

```go file=examples/D6/regular/regular.go region=count
g := G(n * k)[n*k]
hk := symfun.Const(big.NewRat(1, 1))
for i := 0; i < n; i++ {
    hk = hk.Mul(symfun.H(k))
}
return symfun.Inner(g, hk)
```

Tệp kiểm thử so sánh các số này với một phép đếm trực tiếp. Hàm `Direct` nhân lần lượt từng nhân tử $1 + x_i x_j$ và chỉ giữ các bậc $\le k$. Cả hai cách đều cho các giá trị sau.

| $n$ | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|
| $r_2(n)$ | 1 | 3 | 12 | 70 | 465 | 3507 |
| $r_3(n)$ | 0 | 1 | 0 | 70 | 0 | 19355 |

::: example ex:hinn-graphs-five (Các đồ thị $2$-chính quy trên năm đỉnh) {lean="none: một ví dụ tính cụ thể"}
Một tập các chu trình, mỗi chu trình có ít nhất $3$ đỉnh, phủ $5$ đỉnh thì là một chu trình duy nhất. Một chu trình qua $1, \dots, 5$ là một thứ tự vòng quanh, đọc theo chiều nào cũng được, nên có $4!/2 = 12$ chu trình như vậy. @fig:hinn-graphs cho thấy tất cả các chu trình đó.

Bây giờ đến tích trong. Vì $h_2 = (p_1^2 + p_2)/2$, hàm $h_2^5 = 2^{-5} \sum_{j=0}^{5} \binom{5}{j} p_1^{2j} p_2^{5-j}$ chỉ chứa $p_1$ và $p_2$. Các $p_\lambda$ trực giao với nhau, nên các số hạng của $G_{10}$ chứa một $p_m$ nào đó với $m \ge 3$ ghép cho $0$. Vậy ta có thể áp dụng cho $G_{10}$ đồng cấu của $\Lambda_{\mathbb{Q}} = \mathbb{Q}[p_1, p_2, \dots]$ đặt $p_m = 0$ với $m \ge 3$. Theo @eq:hinn-graphs-exp, $G_{10}$ là phần bậc $10$ của $\sum_{j \le 5} \Phi^j / j!$. Phần này là một đa thức theo các $p_m$. Vậy ảnh của $G_{10}$ là phần bậc $10$ của $\exp \Phi^*$, trong đó $\Phi^* = (p_1^2 - p_2)/2 - p_2^2/4$ là phần còn lại của $\Phi$. Hàm mũ này bằng

$$ \exp \bigl( p_1^2 / 2 \bigr) \cdot \exp \bigl( - p_2 / 2 - p_2^2 / 4 \bigr) = \sum_{i \ge 0} \frac{p_1^{2i}}{2^i \, i!} \cdot \sum_{s \ge 0} c_s \, p_2^s . $$

Ở đây $\sum_s c_s t^s = \exp(-t/2 - t^2/4)$. Đạo hàm của nó cho $(s + 1) c_{s+1} = -(c_s + c_{s-1})/2$, nên $c_0, \dots, c_5$ là $1, -\frac{1}{2}, -\frac{1}{8}, \frac{5}{48}, \frac{1}{384}, -\frac{41}{3840}$. Đơn thức $p_1^{2j} p_2^{5-j}$ có $z = 2^{5-j} (5-j)! \, (2j)!$. Ghép các số hạng bậc $10$:

$$ \begin{aligned} r_2(5) &= \sum_{j=0}^{5} \frac{1}{2^5} \binom{5}{j} \cdot \frac{c_{5-j}}{2^j \, j!} \cdot 2^{5-j} (5-j)! \, (2j)! = 5! \sum_{j=0}^{5} \binom{2j}{j} \frac{c_{5-j}}{4^j} \\ &= 120 \Bigl( -\frac{41}{3840} + \frac{1}{768} + \frac{5}{128} - \frac{5}{128} - \frac{35}{256} + \frac{63}{256} \Bigr) = 120 \cdot \frac{1}{10} = 12 . \end{aligned} $$
:::

::: figure fig:hinn-graphs {fig=d6-hinn-graphs width=1.0}
Tất cả $12$ đồ thị trên các đỉnh $1, \dots, 5$ trong đó mỗi đỉnh có bậc $2$. Mỗi đồ thị là một chu trình qua cả năm đỉnh.
:::

Cùng phép tính đó dùng được với mỗi $n$, khi thay $5$ bằng $n$. Vì $\sum_j \binom{2j}{j} 4^{-j} t^j = (1 - t)^{-1/2}$, nó cho

$$ \sum_{n \ge 0} r_2(n) \frac{t^n}{n!} = \frac{e^{-t/2 - t^2/4}}{\sqrt{1 - t}} . $$

Áp dụng cho các tập chu trình có ít nhất $3$ đỉnh, công thức mũ của D2 (@thm:lbl-exponential-formula) cho cùng chuỗi này. Ở đây chuỗi đó đến từ tích trong Hall.

::: check chk:hinn-regular-graphs
1. Dùng định lý để chỉ ra rằng $G_2 = e_2$. Sau đó tìm $r_1(2)$ như là $\langle h_1^2, e_2 \rangle$.
2. Vì sao $G_d = 0$ với $d$ lẻ? Dùng các đồ thị, rồi dùng công thức.
3. Dùng bảng ở trên để kiểm tra $r_2(6) = 5 \, r_2(5) + \binom{5}{2} r_2(3)$.
:::
