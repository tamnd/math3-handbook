---
title: "Định thức luân phiên"
source: content/D6-algebraic-combinatorics/04-schur-functions/03-schf-alternants.md
source_hash: "706b1341"
translator: agent
reviewed_by: ""
---

Giờ cố định $n \ge 1$ và làm việc với các đa thức theo $x_1, \dots, x_n$. Một đa thức là đối xứng nếu mỗi phép đổi chỗ hai biến giữ nguyên nó. Nó là phản đối xứng nếu mỗi phép đổi chỗ hai biến đổi dấu nó. Các định thức cho các đa thức phản đối xứng, vì một phép đổi chỗ hai biến đổi chỗ hai hàng.

::: definition def:schf-alternant (Định thức luân phiên) {lean="none: Matrix.det của ma trận các lũy thừa của các x_i có sẵn, nhưng lý thuyết định thức luân phiên chưa có trong Mathlib"}
Với $\alpha = (\alpha_1, \dots, \alpha_n) \in \mathbb{N}^n$, **định thức luân phiên** (alternant) $a_\alpha$ là định thức cỡ $n$

$$ a_\alpha = \det \bigl( x_i^{\alpha_j} \bigr)_{i, j = 1}^{n} = \sum_{\sigma \in S_n} \operatorname{sgn}(\sigma) \prod_{j=1}^{n} x_{\sigma(j)}^{\alpha_j} . $$ {#eq:schf-alternant}

Ta viết $\delta = (n - 1, n - 2, \dots, 1, 0)$.
:::

Tổng này là công thức của @thm:det-formula, trong đó nhân tử của cột $j$ lấy từ hàng $\sigma(j)$. Ba sự kiện suy ra từ các quy tắc của định thức.

1. Một phép đổi chỗ hai thành phần của $\alpha$ đổi chỗ hai cột, nên nó đổi dấu $a_\alpha$. Nếu hai thành phần của $\alpha$ bằng nhau, thì $a_\alpha = 0$.
2. Một phép đổi chỗ $x_i$ và $x_j$ đổi chỗ hai hàng, nên $a_\alpha$ là phản đối xứng.
3. Định thức luân phiên $a_\delta$ là định thức Vandermonde: $a_\delta = \prod_{1 \le i < j \le n} (x_i - x_j)$.

Với sự kiện thứ ba, @eq:invol-vandermonde cho $\det(x_i^{j-1}) = \prod_{i < j} (x_j - x_i)$. Ma trận của $a_\delta$ có cùng các cột đó theo thứ tự ngược lại. Đảo ngược $n$ cột cần $\binom{n}{2}$ phép đổi chỗ hai cột kề nhau, và đổi dấu mỗi nhân tử trong $\binom{n}{2}$ nhân tử cho cùng một dấu. Với $n = 2$ ta có $a_\delta = x_1 - x_2$, và với $n = 3$

$$ a_{(2,1,0)} = (x_1 - x_2)(x_1 - x_3)(x_2 - x_3) . $$

Một $\alpha \in \mathbb{N}^n$ giảm ngặt có dạng $\lambda + \delta$ với một phân hoạch $\lambda$ sao cho $\ell(\lambda) \le n$. Thật vậy, đặt $\lambda_i = \alpha_i - (n - i)$. Khi đó $\lambda_i - \lambda_{i+1} = \alpha_i - \alpha_{i+1} - 1 \ge 0$ và $\lambda_n = \alpha_n \ge 0$.

::: proposition prop:schf-alternants (Các đa thức phản đối xứng) {lean="none: cần phép phân tích nhân tử trong Z[x_1, ..., x_n] và tác động của S_n, dài"}
Theo $n$ biến trên $\mathbb{Z}$:

1. các định thức luân phiên $a_{\lambda + \delta}$ với $\ell(\lambda) \le n$ lập thành một $\mathbb{Z}$-cơ sở của các đa thức phản đối xứng;
2. các đa thức phản đối xứng là các tích $a_\delta \, g$ với $g \in \Lambda_n$;
3. do đó mỗi thương $a_{\lambda + \delta}/a_\delta$ nằm trong $\Lambda_n$, và các thương này với $\ell(\lambda) \le n$ lập thành một $\mathbb{Z}$-cơ sở của $\Lambda_n$.
:::

::: proof
Cho $F = \sum_\beta c_\beta x^\beta$ là phản đối xứng. Cho $\beta'$ là dãy nhận được từ $\beta$ khi đổi chỗ hai thành phần ở vị trí $i$ và $j$. Phép đổi chỗ $x_i$ và $x_j$ cho thấy $c_{\beta'} = -c_\beta$. Nếu $\beta_i = \beta_j$, thì $\beta' = \beta$, nên $c_\beta = 0$.

1. Mỗi $\beta$ có các thành phần đôi một khác nhau là một cách sắp xếp lại của đúng một dãy giảm ngặt $\lambda + \delta$. Theo quy tắc trên, hệ số của $x^{\sigma(\lambda+\delta)}$ trong $F$ là $\operatorname{sgn}(\sigma) c_{\lambda + \delta}$, và theo @eq:schf-alternant, điều này cũng đúng trong $c_{\lambda+\delta} a_{\lambda+\delta}$. Vậy $F - \sum_\lambda c_{\lambda+\delta} a_{\lambda+\delta}$ không có đơn thức nào với các số mũ đôi một khác nhau, và cũng không có đơn thức nào có hai số mũ bằng nhau. Nó bằng $0$. Các định thức luân phiên độc lập tuyến tính, vì $a_{\lambda+\delta}$ chứa $x^{\lambda + \delta}$ với hệ số $1$, và các $\lambda$ khác nhau cho các tập đơn thức rời nhau.
2. Cố định $i < j$ và đặt $x_i = x_j$ trong $F$. Kết quả $F_0$ không thay đổi khi ta đổi chỗ $x_i$ và $x_j$, nhưng $F$ đổi dấu, nên $F_0 = -F_0$ và $F_0 = 0$. Theo định lý về nghiệm và nhân tử (@prop:pring-factor-theorem) trên vành của các biến còn lại, $x_i - x_j$ chia hết $F$. Các nhân tử $x_i - x_j$ có bậc $1$ và các hệ số $\pm 1$, nên chúng bất khả quy, và không có hai nhân tử nào sai khác nhau một phần tử khả nghịch. Vì $\mathbb{Z}[x_1, \dots, x_n]$ là một miền nhân tử hóa duy nhất (@cor:pring-z-ufd), tích $a_\delta$ của chúng chia hết $F$. Viết $F = a_\delta g$. Một phép đổi chỗ hai biến đổi dấu $F$ và đổi dấu $a_\delta$, nên nó giữ nguyên $g$, vì vành này là một miền nguyên. Vậy $g$ đối xứng. Ngược lại, $a_\delta g$ là phản đối xứng khi $g$ đối xứng.
3. Phép nhân với $a_\delta$ là đơn ánh, và theo phần 2, nó biến $\Lambda_n$ lên tập các đa thức phản đối xứng. Nó biến $a_{\lambda+\delta}/a_\delta$ thành $a_{\lambda+\delta}$, nên phần 1 cho khẳng định.
:::

## Nhân một định thức luân phiên với h_k

@sec:schf-bialternant và @sec:schf-pieri cần tích của $a_{\mu + \delta}$ với $h_k$ và với $e_k$. Trước hết ta khai triển tích với một đa thức đối xứng bất kỳ. Cho $g = \sum_\beta g_\beta x^\beta$ là đối xứng. Trong số hạng ứng với $\sigma$ của @eq:schf-alternant, đổi tên các biến của $g$ theo $x_j \mapsto x_{\sigma(j)}$. Việc này không làm thay đổi $g$, và nó cho

$$ a_\alpha \, g = \sum_{\sigma \in S_n} \operatorname{sgn}(\sigma) \sum_\beta g_\beta \prod_{j=1}^{n} x_{\sigma(j)}^{\alpha_j + \beta_j} = \sum_\beta g_\beta \, a_{\alpha + \beta} . $$ {#eq:schf-alternant-product}

Với $g = h_k$, mọi $\beta \in \mathbb{N}^n$ với $\lvert \beta \rvert = k$ có $g_\beta = 1$. Phần lớn các định thức luân phiên $a_{\mu + \delta + \beta}$ triệt tiêu nhau theo từng cặp. Ta hãy xem điều này xảy ra thế nào với $\mu = (2, 1, 0)$, $n = 3$ và $k = 2$, khi đó $\mu + \delta = (4, 2, 0)$. Sáu dãy $\beta$ cho

$$ \begin{aligned} &a_{(6,2,0)}, \quad a_{(5,3,0)}, \quad a_{(5,2,1)}, \quad a_{(4,3,1)}, \quad a_{(4,4,0)} = 0, \quad a_{(4,2,2)} = 0 , \end{aligned} $$

ứng với $\beta = (2,0,0), (1,1,0), (1,0,1), (0,1,1), (0,2,0), (0,0,2)$. Bốn số hạng đầu là $a_{\lambda + \delta}$ với $\lambda = (4, 1), (3, 2), (3, 1, 1), (2, 2, 1)$. Đây là bốn phân hoạch $\lambda$ sao cho $\lambda/(2, 1)$ là một dải ngang gồm hai ô. Trong hai số hạng cuối, hàng $i + 1$ của $\mu + \beta$ đã trở nên dài hơn hàng $i$ của $\mu$. Một chỉ số $i$ như vậy được gọi là xấu. Ở đây hai số hạng xấu bằng $0$. Với $k = 3$, chúng không nhất thiết bằng $0$: $\beta = (0, 0, 3)$ cho $a_{(4,2,3)}$ và $\beta = (0, 1, 2)$ cho $a_{(4,3,2)}$. Hai số hạng này triệt tiêu nhau, và bổ đề sau ghép cặp chúng trong trường hợp tổng quát.

::: lemma lem:schf-alternant-pieri (Các quy tắc Pieri cho định thức luân phiên) {lean="none: dựa trên định thức luân phiên và một phép đối hợp trên các vectơ số mũ, chưa có trong Mathlib"}
Cho $n \ge 1$, cho $\mu$ là một phân hoạch với $\ell(\mu) \le n$, được viết với $n$ thành phần, và cho $k \ge 0$. Trong $\mathbb{Z}[x_1, \dots, x_n]$,

$$ a_{\mu + \delta} \, h_k(x_1, \dots, x_n) = \sum_\lambda a_{\lambda + \delta} , $$ {#eq:schf-alternant-pieri-h}

trong đó tổng chạy qua các phân hoạch $\lambda$ với $\ell(\lambda) \le n$ sao cho $\lambda/\mu$ là một dải ngang gồm $k$ ô. Điều này cũng đúng khi thay $h_k$ bằng $e_k$ và thay các dải ngang bằng các dải dọc.
:::

::: proof
Theo @eq:schf-alternant-product, vế trái của @eq:schf-alternant-pieri-h là tổng của $a_\gamma$ theo các $\beta \in \mathbb{N}^n$ với $\lvert \beta \rvert = k$, trong đó $\gamma = \mu + \delta + \beta$. Vậy $\gamma_i = \mu_i + n - i + \beta_i$. Một chỉ số $i$ với $1 \le i < n$ được gọi là xấu nếu

$$ \gamma_{i+1} \ge \mu_i + n - i . $$

Điều kiện này nói rằng $\mu_{i+1} + \beta_{i+1} > \mu_i$: hàng mới $i + 1$ dài hơn hàng cũ $i$. Gọi $B$ là tập các $\beta$ có một chỉ số xấu. Với $\beta \in B$, gọi $i$ là chỉ số xấu lớn nhất. Gọi $\gamma'$ là $\gamma$ sau khi đổi chỗ $\gamma_i$ và $\gamma_{i+1}$, và đặt $\beta' = \gamma' - \mu - \delta$. Ta kiểm tra ba điều.

1. Mỗi thành phần của $\gamma'$ ít nhất bằng thành phần tương ứng của $\mu + \delta$, nên $\beta' \in \mathbb{N}^n$, và $\lvert \beta' \rvert = k$. Chỉ các vị trí $i$ và $i + 1$ thay đổi. Ở đó $\gamma'_i = \gamma_{i+1} \ge \mu_i + n - i$ vì $i$ xấu, và $\gamma'_{i+1} = \gamma_i \ge \mu_i + n - i > \mu_{i+1} + n - i - 1$.
2. Chỉ số $i$ lại là chỉ số xấu lớn nhất của $\beta'$. Nó xấu, vì $\gamma'_{i+1} = \gamma_i \ge \mu_i + n - i$. Với $j > i$, phép kiểm tra cho $j$ dùng $\gamma_{j+1}$ với $j + 1 \ge i + 2$, và các thành phần này không thay đổi. Vậy không có $j > i$ nào trở thành xấu.
3. Một $\beta \notin B$ cho $\gamma = \lambda + \delta$ với $\lambda/\mu$ là một dải ngang, và ngược lại. Thật vậy, đặt $\lambda = \mu + \beta$. Không có chỉ số xấu nghĩa là $\lambda_{i+1} \le \mu_i$ với mọi $i < n$. Cùng với $\mu_i \le \lambda_i$, điều này cho $\lambda_1 \ge \mu_1 \ge \lambda_2 \ge \mu_2 \ge \dots \ge \lambda_n \ge \mu_n$. Vậy $\lambda$ là một phân hoạch, và $\lambda/\mu$ là một dải ngang gồm $k$ ô theo @eq:ptab-interlace. Ngược lại, một $\lambda$ như vậy cho $\beta = \lambda - \mu$ không có chỉ số xấu.

Theo các điểm 1 và 2, $\beta \mapsto \beta'$ biến $B$ vào $B$, và làm hai lần thì ta lại được $\beta$. Phép đổi chỗ hai cột cho $a_{\gamma'} = -a_\gamma$. Nếu $\gamma_i = \gamma_{i+1}$, thì $\beta' = \beta$, và $a_\gamma = 0$ theo sự kiện 1. Nếu không, thì $\beta' \ne \beta$, và hai số hạng triệt tiêu nhau. Vậy tổng theo $B$ bằng $0$, và điểm 3 cho đúng vế phải của @eq:schf-alternant-pieri-h.

Với $e_k$, tổng trong @eq:schf-alternant-product chạy qua các $\beta \in \{0, 1\}^n$ với $\lvert \beta \rvert = k$, và không cần phép đối hợp nào. Ở đây

$$ \gamma_i - \gamma_{i+1} = (\mu_i - \mu_{i+1}) + 1 + \beta_i - \beta_{i+1} \ge 0 + 1 + 0 - 1 = 0 , $$

nên các thành phần của $\gamma$ vẫn không tăng. Nếu hai thành phần kề nhau bằng nhau, thì $a_\gamma = 0$. Nếu không, $\gamma$ giảm ngặt, nên $\gamma = \lambda + \delta$ với phân hoạch $\lambda = \mu + \beta$. Vì $\beta$ có các thành phần $0$ và $1$, hình dạng $\lambda/\mu$ có nhiều nhất một ô trong mỗi hàng. Vậy nó là một dải dọc gồm $k$ ô. Ngược lại, mỗi $\lambda$ như vậy với $\ell(\lambda) \le n$ cho $\beta = \lambda - \mu \in \{0, 1\}^n$.
:::

@fig:schf-involution cho cặp ứng với $k = 3$. Trước phép đổi chỗ, $\beta = (0, 0, 3)$ và hàng $3$ của $\mu + \beta$ có $3$ ô, nhiều hơn $1$ ô của hàng $2$ của $\mu$. Sau phép đổi chỗ, $\beta' = (0, 1, 2)$, và hàng $3$ vẫn quá dài.

::: figure fig:schf-involution {fig=d6-schf-involution width=0.8}
Bên trái: các hàng của $\mu + \beta$ với $\mu = (2, 1, 0)$ và $\beta = (0, 0, 3)$, với $\gamma = (4, 2, 3)$. Bên phải: các hàng ứng với $\beta' = (0, 1, 2)$, với $\gamma' = (4, 3, 2)$. Các ô trắng thuộc $\mu$, các ô tô đậm thuộc $\beta$. Một đường nét đứt đánh dấu chỗ kết thúc hàng 2 của $\mu$, và hàng 3 vượt qua đường này trong cả hai hình, nên chỉ số 2 là xấu.
:::

::: check chk:schf-alternants
1. Tính $a_{(3,1,0)}$ với $n = 3$ và chia nó cho $a_\delta$.
2. Vì sao $a_{(2,2,0)} = 0$, và vì sao $a_{(0,1,2)} = -a_{(2,1,0)}$?
3. Liệt kê các số hạng của @eq:schf-alternant-pieri-h với $\mu = (1, 1, 0)$, $n = 3$ và $k = 1$, cả với $h_1$ và với $e_1$.
:::
