---
title: Khi nào mọi nghiệm của đa thức nằm trong nửa mặt phẳng trái?
source: content/C24-control-theory/01-feedback/06-fbck-routh.md
source_hash: "2f8e08c8"
translator: agent
reviewed_by: ""
---

Trong Mục 1.5, luật điều khiển tích phân hoạt động khi và chỉ khi cả hai nghiệm của $s^2 + p s + q$ có phần thực âm, và điều này đúng khi và chỉ khi $p > 0$ và $q > 0$. Với một đa thức bậc $4$ có một độ lợi tự do $K$, chẳng hạn $s^4 + 2 s^3 + 3 s^2 + 4 s + K$, ta không viết được các nghiệm ra. Tuy vậy, một danh sách hữu hạn các dấu quyết định các nghiệm nằm ở đâu. Mục này suy ra danh sách đó.

::: definition def:fbck-hurwitz (Đa thức Hurwitz và ma trận Hurwitz) {lean="none: chưa có kế hoạch gắn với Lean"}
Một đa thức thực bậc $n \ge 1$ là một **đa thức Hurwitz** nếu mọi nghiệm phức của nó nằm trong nửa mặt phẳng $\operatorname{Re} s < 0$. Một ma trận thực $n \times n$ là một **ma trận Hurwitz** nếu đa thức đặc trưng của nó là một đa thức Hurwitz, tức là mọi trị riêng của nó nằm trong $\operatorname{Re} s < 0$.
:::

Theo @thm:lsys-order-n-basis, mọi nghiệm của $p(D) y = 0$ dần tới $0$ khi và chỉ khi $p$ là một đa thức Hurwitz. Chứng minh trong Mục 1.5 chỉ ra điều này với $n = 2$, và cùng chứng minh đó áp dụng được cho mọi $n$.

## Các nghiệm di chuyển liên tục

::: lemma lem:fbck-roots (Tính liên tục của các nghiệm) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $p_k \to p$ theo từng hệ số, trong đó mỗi $p_k$ có bậc $n$ và $p \ne 0$ có bậc $d \le n$. Cho $\sigma_1, \dots, \sigma_d$ là các nghiệm của $p$, mỗi nghiệm lặp lại theo bội của nó. Khi đó với mọi $\varepsilon > 0$ và $R > 0$ có một $k_0$ sao cho với $k \ge k_0$, các nghiệm của $p_k$, lặp lại theo bội, có thể được đánh số $\rho_{k, 1}, \dots, \rho_{k, n}$ với
$$ |\rho_{k, j} - \sigma_j| < \varepsilon \quad (j \le d) , \qquad |\rho_{k, j}| > R \quad (j > d) . $$
:::

Vậy $d$ nghiệm của $p_k$ dần tới các nghiệm của $p$, và $n - d$ nghiệm dần tới $\infty$. Mỗi bậc mà $p$ mất đi được tính là một nghiệm tại $\infty$.

::: proof
*Bước 1: một dãy con.* Viết $p_k(s) = \gamma_k \prod_j (s - \rho_{k, j})$ với hệ số cao nhất $\gamma_k \ne 0$. Đặt $\beta_{k, j} = (1 + |\rho_{k, j}|^2)^{-1/2}$ và $\alpha_{k, j} = \rho_{k, j} \beta_{k, j}$. Khi đó $|\alpha_{k, j}|^2 + \beta_{k, j}^2 = 1$ và
$$ p_k(s) = c_k \prod_{j = 1}^n (\beta_{k, j} s - \alpha_{k, j}) , \qquad c_k = \gamma_k \prod_{j = 1}^n (1 + |\rho_{k, j}|^2)^{1/2} . $$
Mặt cầu đơn vị của $\mathbb{C}^2$ là compact. Vậy có một dãy con với $(\alpha_{k, j}, \beta_{k, j}) \to (\alpha_j, \beta_j)$ với mọi $j$, trong đó $|\alpha_j|^2 + \beta_j^2 = 1$ và $\beta_j \ge 0$. Dọc theo dãy con đó, các hệ số của $\pi_k = \prod_j (\beta_{k, j} s - \alpha_{k, j})$ hội tụ tới các hệ số của $\pi = \prod_j (\beta_j s - \alpha_j)$.

*Bước 2: giới hạn.* Đa thức $\pi$ khác $0$, vì mỗi nhân tử có $\beta_j \ne 0$ hoặc có hằng số $-\alpha_j \ne 0$. Lấy một hệ số $\pi_m \ne 0$ của $\pi$. Hệ số cùng bậc của $p_k = c_k \pi_k$ hội tụ, và hệ số đó của $\pi_k$ dần tới $\pi_m$, nên $c_k$ dần tới một số $c$. Khi đó $p = c \pi$, và $c \ne 0$ vì $p \ne 0$. Các nhân tử với $\beta_j = 0$ là các hằng số khác không. Các nhân tử còn lại là $\beta_j (s - \alpha_j / \beta_j)$. Theo tính phân tích duy nhất, $p$ có bậc $d = \#\{j : \beta_j > 0\}$, và các nghiệm của nó, tính cả bội, là các số $\alpha_j / \beta_j$ với $\beta_j > 0$. Đánh số lại các nhân tử sao cho $\beta_j > 0$ và $\alpha_j / \beta_j = \sigma_j$ với $j \le d$. Với $j \le d$ ta được $\rho_{k, j} = \alpha_{k, j} / \beta_{k, j} \to \sigma_j$. Với $j > d$ ta được $\beta_{k, j} \to 0$ và $|\alpha_{k, j}| \to 1$, nên $|\rho_{k, j}| \to \infty$.

*Bước 3: cả dãy.* Nếu khẳng định sai với một $\varepsilon$ và một $R$ nào đó, thì có vô hạn $k$ mà với chúng không cách đánh số nào thỏa. Bước 1 và Bước 2, áp dụng cho các $k$ này, cho một dãy con nữa mà dọc theo nó có một cách đánh số thỏa với $k$ lớn. Đây là một mâu thuẫn.
:::

## Bước Routh

Viết $p(s) = a_0 s^n + a_1 s^{n - 1} + \dots + a_n$, và đặt $a_j = 0$ với $j < 0$ và $j > n$. Tách $p = E + O$, trong đó
$$ E(s) = a_0 s^n + a_2 s^{n - 2} + a_4 s^{n - 4} + \cdots , \qquad O(s) = a_1 s^{n - 1} + a_3 s^{n - 3} + \cdots . $$

::: theorem thm:fbck-routh (Bước Routh) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $p$ là một đa thức thực bậc $n \ge 2$ với $a_0 > 0$. Khi đó $p$ là một đa thức Hurwitz khi và chỉ khi $a_1 > 0$ và
$$ q(s) = p(s) - \frac{a_0}{a_1} \, s \, O(s) $$
là một đa thức Hurwitz. Ở đây $q$ có bậc $n - 1$ và hệ số cao nhất $a_1$.
:::

Với $n = 1$, nghiệm của $a_0 s + a_1$ là $-a_1 / a_0$, nên $p$ là đa thức Hurwitz khi và chỉ khi $a_1 > 0$.

*Hướng chứng minh.* Ta nối $p$ với $q$ bằng các đa thức $p_t = p - t (a_0 / a_1) s O(s)$ với $0 \le t \le 1$. Trên trục ảo, $p_t$ có cùng các không điểm với mọi $t$. Vậy không nghiệm nào đi qua trục khi $t < 1$, và số nghiệm trong $\operatorname{Re} s < 0$ không đổi. Khi $t \to 1$, một nghiệm chạy tới $-\infty$ dọc theo trục thực, và theo @lem:fbck-roots các nghiệm còn lại dần tới các nghiệm của $q$.

::: proof
*Bậc.* Đa thức $s O(s) = a_1 s^n + a_3 s^{n - 2} + \cdots$ chỉ có các lũy thừa $s^n, s^{n - 2}, \dots$. Vậy $q$ không có số hạng $s^n$, và số hạng chứa $s^{n - 1}$ của nó là $a_1 s^{n - 1}$.

*Điều kiện cần $a_1 > 0$.* Tổng các nghiệm của $p$ là $-a_1 / a_0$. Nếu $p$ là đa thức Hurwitz, tổng này là số thực có phần thực âm, nên $a_1 > 0$. Từ đây cho $a_1 > 0$, và đặt $c = a_0 / a_1$.

*Trục ảo.* Với $\omega$ thực, $(i \omega)^k$ là số thực khi $k$ chẵn và là số thuần ảo khi $k$ lẻ. Các lũy thừa trong $E(s) - t c s O(s)$ đều cùng tính chẵn lẻ với $n$, còn các lũy thừa trong $O(s)$ có tính chẵn lẻ kia. Vậy trong hai số $E(i \omega) - t c \, i \omega O(i \omega)$ và $O(i \omega)$, một số là thực và số kia là thuần ảo. Do đó $p_t(i \omega) = 0$ khi và chỉ khi $O(i \omega) = 0$ và $E(i \omega) = 0$. Điều kiện này không phụ thuộc vào $t \in [0, 1]$. Vậy $p$, $q$ và mọi $p_t$ có cùng các không điểm trên trục ảo.

*Số nghiệm không đổi khi $t < 1$.* Với $t < 1$, $p_t$ có bậc $n$ và hệ số cao nhất $(1 - t) a_0 > 0$. Cho $N(t)$ là số nghiệm của nó trong $\operatorname{Re} s < 0$, tính cả bội. Giả sử $p$ không có không điểm nào trên trục ảo, và cho $t_k \to t_* < 1$. Chọn $\varepsilon$ nhỏ hơn khoảng cách từ mỗi nghiệm của $p_{t_*}$ tới trục ảo. @lem:fbck-roots với $d = n$ đánh số các nghiệm của $p_{t_k}$ với $k$ lớn sao cho mỗi nghiệm cách nghiệm tương ứng của nó một khoảng nhỏ hơn $\varepsilon$. Các nghiệm tương ứng nằm cùng một phía của trục, nên $N(t_k) = N(t_*)$. Vậy $N$ là một hàm liên tục nhận giá trị nguyên trên $[0, 1)$, nên nó là hằng.

*Giới hạn $t \to 1$.* Cho $q$ không có không điểm nào trên trục ảo, và cho $t_k \to 1$ từ bên dưới. Khi đó $p_{t_k} \to q$, đa thức có bậc $n - 1$. Lấy $\varepsilon$ nhỏ hơn khoảng cách từ các nghiệm của $q$ tới trục, và lấy $R$ lớn hơn $\varepsilon$ cộng môđun của mỗi nghiệm của $q$. Theo @lem:fbck-roots, với $k$ lớn, đa thức $p_{t_k}$ có $n - 1$ nghiệm cách các nghiệm của $q$ một khoảng nhỏ hơn $\varepsilon$ và một nghiệm $r_k$ với $|r_k| > R$. Đa thức này là thực, nên $\bar r_k$ cũng là một nghiệm, và môđun của nó lớn hơn $R$. Vậy $\bar r_k = r_k$, và $r_k$ là số thực. Tổng mọi nghiệm là $-a_1 / ((1 - t_k) a_0) \to -\infty$, và $n - 1$ nghiệm còn lại vẫn bị chặn. Vậy $r_k \to -\infty$.

*Nếu $p$ là đa thức Hurwitz.* Khi đó $p$ không có không điểm nào trên trục, nên $N(t) = N(0) = n$ với mọi $t < 1$, và $q$ không có không điểm nào trên trục. Mỗi nghiệm của $q$ là giới hạn của các nghiệm của $p_{t_k}$, vốn nằm trong $\operatorname{Re} s < 0$. Vậy nó nằm trong $\operatorname{Re} s \le 0$, và không nằm trên trục. Do đó $q$ là đa thức Hurwitz.

*Nếu $q$ là đa thức Hurwitz.* Khi đó $q$, và do đó cả $p$, không có không điểm nào trên trục. Với $k$ lớn, $n - 1$ nghiệm của $p_{t_k}$ gần các nghiệm của $q$ nằm trong $\operatorname{Re} s < 0$, và $r_k$ cũng vậy. Vậy $N(t_k) = n$, do đó $N(0) = n$, và $p$ là đa thức Hurwitz.
:::

@fig:fbck-roots theo dõi các nghiệm của $p_t$ với $p = s^4 + 2 s^3 + 3 s^2 + 4 s + 1$.

::: figure fig:fbck-roots {fig=c24-fbck-roots width=0.85}
(a) Các nghiệm của $p_t = (1 - t) s^4 + 2 s^3 + (3 - 2 t) s^2 + 4 s + 1$ với $0 \le t < 1$. Các chấm là các nghiệm của $p$, tại $t = 0$, và các vòng tròn nhỏ là các nghiệm của $q = 2 s^3 + s^2 + 4 s + 1$. Một nghiệm thực chạy tới $-\infty$. (b) Ô được tô màu, phóng to. Không đường đi nào chạm trục ảo.
:::

## Các định thức con Hurwitz

Lặp lại bước này: $p$ bậc $n$ cho $q$ bậc $n - 1$, và cứ thế xuống tới bậc $1$. Vậy $p$ là đa thức Hurwitz khi và chỉ khi mỗi đa thức của dãy này có hệ số thứ hai dương. Hurwitz viết cùng phép kiểm tra này bằng các định thức. Ma trận các hệ số của $p$ là ma trận $H(p)$ cỡ $n \times n$ với các phần tử $H_{i j} = a_{2 j - i}$:
$$ H(p) = \begin{bmatrix} a_1 & a_3 & a_5 & \cdots \\ a_0 & a_2 & a_4 & \cdots \\ 0 & a_1 & a_3 & \cdots \\ 0 & a_0 & a_2 & \cdots \\ \vdots & & & \ddots \end{bmatrix} . $$
Cho $\Delta_k(p)$ là định thức của khối $k \times k$ ở góc trên bên trái của nó.

::: corollary cor:fbck-hurwitz-minors (Tiêu chuẩn Hurwitz) {lean="none: chưa có kế hoạch gắn với Lean"}
Một đa thức thực $p$ bậc $n \ge 1$ với $a_0 > 0$ là một đa thức Hurwitz khi và chỉ khi $\Delta_k(p) > 0$ với $k = 1, \dots, n$.
:::

::: proof
Với $n = 1$, $\Delta_1 = a_1$, và khẳng định là trường hợp $n = 1$ ở trên. Cho $n \ge 2$. Vì $\Delta_1(p) = a_1$, cả hai vế đều sai khi $a_1 \le 0$. Vậy cho $a_1 > 0$, và cho $q = \sum_k b_k s^{n - 1 - k}$ với $c = a_0 / a_1$. So sánh các hệ số trong định nghĩa của $q$ cho, với mọi số nguyên $k$,
$$ b_k = a_{k + 1} - c \, a_{k + 2} \quad (k \text{ lẻ}) , \qquad b_k = a_{k + 1} \quad (k \text{ chẵn}) . $$
Các số này bằng $0$ với $k < 0$ và với $k > n - 1$, vì $b_{-1} = a_0 - c a_1 = 0$.

*Phép biến đổi hàng.* Với mỗi $i$ chẵn, trừ $c$ lần hàng $i - 1$ khỏi hàng $i$ của $H(p)$. Hàng $i - 1$ là hàng lẻ và không thay đổi, nên các phép biến đổi này không làm thay đổi $\Delta_k(p)$ nào. Với $i$ lẻ, phần tử $a_{2 j - i}$ bằng $b_{2 j - i - 1}$, vì $2 j - i - 1$ chẵn. Với $i$ chẵn, phần tử mới $a_{2 j - i} - c a_{2 j - i + 1}$ bằng $b_{2 j - i - 1}$, vì $2 j - i - 1$ lẻ. Vậy ma trận mới $H'$ có các phần tử $H'_{i j} = b_{2 j - i - 1}$.

*Khai triển.* Cột thứ nhất của $H'$ là $(b_0, b_{-1}, b_{-2}, \dots) = (a_1, 0, 0, \dots)$. Ngoài ra $H'_{i + 1, j + 1} = b_{2 j - i} = H_{i j}(q)$. Khai triển theo cột thứ nhất cho
$$ \Delta_k(p) = a_1 \, \Delta_{k - 1}(q) \qquad (2 \le k \le n) . $$ {#eq:fbck-minors}
Bây giờ $q$ có bậc $n - 1$ và hệ số cao nhất $a_1 > 0$. Theo @thm:fbck-routh và quy nạp theo $n$, $p$ là đa thức Hurwitz khi và chỉ khi $\Delta_1(q), \dots, \Delta_{n - 1}(q) > 0$. Theo @eq:fbck-minors, điều này có nghĩa là $\Delta_2(p), \dots, \Delta_n(p) > 0$.
:::

Với $n = 2$, phép kiểm tra là $a_1 > 0$ và $a_2 > 0$. Với $n = 3$ và $a_0 = 1$, phép kiểm tra là $a_1 > 0$, $a_1 a_2 > a_3$ và $a_3 > 0$, vì $\Delta_2 = a_1 a_2 - a_3$ và $\Delta_3 = a_3 \Delta_2$. **Tiêu chuẩn Routh-Hurwitz** là tên gọi chung của @thm:fbck-routh và @cor:fbck-hurwitz-minors.

## Ví dụ

Cho $p = s^4 + 2 s^3 + 3 s^2 + 4 s + K$. Ở đây $c = 1 / 2$ và $s O(s) = 2 s^4 + 4 s^2$, nên $q = 2 s^3 + s^2 + 4 s + K$. Bước tiếp theo có $c = 2$ và cho $q - 2 (s^3 + K s) = s^2 + (4 - 2 K) s + K$. Các hệ số thứ hai $2$, $1$, $4 - 2 K$ và $K$ phải dương, nên $p$ là đa thức Hurwitz khi và chỉ khi $0 < K < 2$. Các định thức con cho cùng kết quả: $\Delta_1 = 2$, $\Delta_2 = 2$, $\Delta_3 = 8 - 4 K$ và $\Delta_4 = K (8 - 4 K)$. Tại $K = 2$ ta được $p = (s^2 + 2) (s + 1)^2$, với các nghiệm $\pm i \sqrt 2$ trên trục. Với $K = 1$, máy tính cho các nghiệm $-0.10176 \pm 1.47110 i$, $-0.30921$ và $-1.48726$.

Trong số học hữu tỉ chính xác, bước Routh là một vòng lặp ngắn. Vòng lặp tính các số $b_k$ từ chứng minh của @cor:fbck-hurwitz-minors. Các kiểm thử của gói dùng hàm này để kiểm tra miền $0 < K < 2$, và cũng kiểm tra các định thức con.

```go file=examples/C24/simulate/routh.go region=routh
func RouthStep(p Poly) Poly {
    c := new(big.Rat).Quo(p[0], p[1])
    q := make(Poly, len(p)-1)
    for j := 1; j < len(p); j++ {
        q[j-1] = new(big.Rat).Set(p[j])
        if j%2 == 0 {
            q[j-1].Sub(q[j-1], new(big.Rat).Mul(c, p.coef(j+1)))
        }
    }
    return q
}
```

Mọi hệ số của một đa thức Hurwitz đều dương. Thật vậy, đa thức đó bằng $a_0$ nhân với một tích các nhân tử $s + r$ với $r > 0$ và $s^2 + 2 \alpha s + \alpha^2 + \beta^2$ với $\alpha > 0$. Với $n \ge 3$, điều ngược lại không đúng. Đa thức $s^3 + s^2 + 2 s + 8$ có các hệ số dương, nhưng $a_1 a_2 = 2 < 8 = a_3$. Thực ra nó bằng $(s + 2)(s^2 - s + 4)$, với các nghiệm $(1 \pm i \sqrt{15}) / 2$ trong nửa mặt phẳng phải.

::: check chk:fbck-routh
1. $s^3 + 3 s^2 + 3 s + 1$ có phải là một đa thức Hurwitz không? Hãy dùng các định thức con.
2. Với $K$ nào thì $s^3 + 2 s^2 + 3 s + K$ là một đa thức Hurwitz?
3. Vì sao @lem:fbck-roots cần $p \ne 0$?
:::
