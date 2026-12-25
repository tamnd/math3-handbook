---
title: Định lý 90 của Hilbert
source: content/A5-galois-theory/08-radicals/04-kumm-hilbert90.md
source_hash: "5f49a133"
translator: agent
reviewed_by: ""
---

Trong @sec:kumm-cyclic, giải thức $\beta$ thỏa $\sigma(\beta) = \zeta^{-1}\beta$, nên $\zeta = \beta/\sigma(\beta)$. Định lý 90 của Hilbert cho biết khi nào một phần tử viết được dưới dạng $\gamma/\sigma(\gamma)$: đúng khi chuẩn của nó bằng 1. Định lý đúng với mọi đặc số. Trong đặc số 0, nó cho một chứng minh thứ hai của @thm:kumm-cyclic và một công thức cho các bộ ba Pythagore. Trong đặc số $p$, nó cho các mở rộng cyclic bậc $p$, mà phương pháp của Kummer bỏ sót.

## Chuẩn như một tích các liên hợp

Chương 1 định nghĩa chuẩn $N_{L/K}(\beta)$ là định thức của phép nhân với $\beta$ (@def:fext-norm-trace). Với một mở rộng Galois, nó là tích các liên hợp.

::: proposition prop:kumm-norm-product (Chuẩn và vết qua các liên hợp)
Cho $L/K$ là một mở rộng Galois có nhóm $G$, và cho $\beta \in L$. Khi đó
$$ N_{L/K}(\beta) = \prod_{\tau \in G} \tau(\beta), \qquad \operatorname{Tr}_{L/K}(\beta) = \sum_{\tau \in G} \tau(\beta) . $$
:::

::: proof
Cho $E = K(\beta)$, cho $m$ là đa thức tối tiểu của $\beta$ trên $K$, có bậc $e$, và cho $s = [L : E]$. Vì $L/K$ chuẩn tắc và tách được, $m$ có $e$ nghiệm phân biệt $\beta_1, \dots, \beta_e$ trong $L$. Vì $m = (x - \beta_1)\cdots(x - \beta_e)$, phần 4 của @prop:fext-norm-multiplicative cho $N_{E/K}(\beta) = \beta_1 \cdots \beta_e$ và $\operatorname{Tr}_{E/K}(\beta) = \beta_1 + \dots + \beta_e$.

Cho $\gamma_1, \dots, \gamma_s$ là một cơ sở của $L$ trên $E$ và $\epsilon_1, \dots, \epsilon_e$ là một cơ sở của $E$ trên $K$. Các tích $\epsilon_i\gamma_j$ tạo thành một cơ sở của $L$ trên $K$, và $\beta\epsilon_i\gamma_j = (\beta\epsilon_i)\gamma_j$. Vậy trong cơ sở này, ma trận của phép nhân với $\beta$ trên $L$ là chéo khối, với $s$ bản sao của ma trận của phép nhân với $\beta$ trên $E$. Do đó $N_{L/K}(\beta) = N_{E/K}(\beta)^s$ và $\operatorname{Tr}_{L/K}(\beta) = s\operatorname{Tr}_{E/K}(\beta)$.

Ở phía bên kia, mỗi $\tau(\beta)$ là một nghiệm $\beta_j$ của $m$. Theo @thm:ftgt-galois-equiv, $L$ là một trường phân rã của một đa thức tách được $f$. Vì $m$ phân rã trong $L$, $L$ cũng là một trường phân rã của tích các nhân tử bất khả quy phân biệt của $fm$. Vậy theo @prop:ftgt-transitive, các nghiệm của $m$ tạo thành một quỹ đạo của $G$. Với mỗi $j$, các $\tau$ với $\tau(\beta) = \beta_j$ khi đó tạo thành một lớp kề của $\operatorname{Gal}(L/E)$, có $s$ phần tử theo @prop:ftgt-galois-over-intermediate. Vậy mỗi $\beta_j$ xuất hiện $s$ lần trong các $\tau(\beta)$, và tích và tổng trên $G$ là $(\beta_1 \cdots \beta_e)^s$ và $s(\beta_1 + \dots + \beta_e)$.
:::

::: lean prop:kumm-norm-product
:::

Đặc biệt $N_{L/K}(\sigma(\gamma)) = N_{L/K}(\gamma)$ với $\sigma \in G$, vì $\tau \mapsto \tau\sigma$ hoán vị $G$. Vậy mọi thương $\gamma/\sigma(\gamma)$ đều có chuẩn 1.

## Định lý

::: theorem thm:kumm-hilbert90 (Định lý 90 của Hilbert)
Cho $L/K$ là một mở rộng Galois, với đặc số bất kỳ, có nhóm là cyclic cấp $n$ và sinh bởi $\sigma$. Cho $\beta \in L$.

1. $N_{L/K}(\beta) = 1$ đúng khi $\beta = \gamma/\sigma(\gamma)$ với một $\gamma \in L^\times$ nào đó.
2. $\operatorname{Tr}_{L/K}(\beta) = 0$ đúng khi $\beta = \gamma - \sigma(\gamma)$ với một $\gamma \in L$ nào đó.
:::

::: proof
1. Một chiều đã được chứng minh ở trên. Giả sử $N_{L/K}(\beta) = 1$. Đặt $c_0 = 1$ và $c_k = \beta\sigma(\beta)\cdots\sigma^{k-1}(\beta)$ với $1 \leq k \leq n$. Khi đó $c_n = N_{L/K}(\beta) = 1$ theo @prop:kumm-norm-product, và $\beta\sigma(c_k) = c_{k+1}$. Theo định lý Dedekind (@thm:ftgt-dedekind), ánh xạ
$$ \theta \mapsto c_0\theta + c_1\sigma(\theta) + \dots + c_{n-1}\sigma^{n-1}(\theta) $$
không bằng 0 trên toàn bộ $L^\times$, vì $c_0 = 1$. Cho $\gamma \neq 0$ là một giá trị của nó. Khi đó
$$ \beta\sigma(\gamma) = \sum_{k=0}^{n-1} \beta\sigma(c_k)\sigma^{k+1}(\theta) = \sum_{k=0}^{n-1} c_{k+1}\sigma^{k+1}(\theta) = \gamma , $$
vì số hạng cuối là $c_n\sigma^n(\theta) = \theta = c_0\theta$. Vậy $\beta = \gamma/\sigma(\gamma)$.
2. Nếu $\beta = \gamma - \sigma(\gamma)$ thì $\operatorname{Tr}_{L/K}(\beta) = 0$ theo @prop:kumm-norm-product. Giả sử $\operatorname{Tr}_{L/K}(\beta) = 0$. Theo định lý Dedekind, có $\theta$ với $t = \operatorname{Tr}_{L/K}(\theta) \neq 0$. Đặt $S_0 = 0$ và $S_k = \beta + \sigma(\beta) + \dots + \sigma^{k-1}(\beta)$, để $S_n = 0$ và $\sigma(S_k) = S_{k+1} - \beta$. Cho $D = \sum_{k=0}^{n-1} S_k\sigma^k(\theta)$. Khi đó
$$ \sigma(D) = \sum_{k=0}^{n-1} (S_{k+1} - \beta)\sigma^{k+1}(\theta) = D - \beta t , $$
nhờ $S_0 = S_n = 0$ và $\sum_{k=1}^{n} \sigma^k(\theta) = t$. Vậy $\gamma = D/t$ có $\gamma - \sigma(\gamma) = \beta$.
:::

::: lean thm:kumm-hilbert90
:::

Hilbert chứng minh phần thứ nhất như Satz 90 trong báo cáo của ông về các trường số [@hilbert1897], và con số đó được giữ lại. Phần thứ hai là dạng cộng của **Định lý 90 của Hilbert**. Trong đặc số 0, phần thứ hai dễ hơn, vì $\operatorname{Tr}(1) = n \neq 0$ và $\theta = 1$ là đủ.

Định lý lại cho @thm:kumm-cyclic. Nếu $\zeta \in K$ là một căn nguyên thủy bậc $n$ của đơn vị thì $N_{L/K}(\zeta) = \zeta^n = 1$, vì mọi $\tau$ giữ cố định $\zeta$. Vậy $\zeta = \gamma/\sigma(\gamma)$ với một $\gamma$ nào đó, và khi đó $\sigma(\gamma) = \zeta^{-1}\gamma$. Phần tử $\gamma$ này đóng vai trò của giải thức $\beta$ trong chứng minh của @thm:kumm-cyclic.

## Các điểm hữu tỉ trên đường tròn

Trong $\mathbb{Q}(i)/\mathbb{Q}$, nhóm sinh bởi phép liên hợp phức $\sigma$, và $N(x + yi) = (x + yi)(x - yi) = x^2 + y^2$. Vậy các phần tử có chuẩn 1 là các điểm hữu tỉ $(x, y)$ của đường tròn đơn vị, và Định lý 90 của Hilbert tìm ra tất cả chúng (@fig:kumm-hilbert90).

::: proposition prop:kumm-pythagorean (Các điểm hữu tỉ của đường tròn)
Mọi điểm $(x, y)$ với $x, y \in \mathbb{Q}$ và $x^2 + y^2 = 1$ có dạng
$$ x = \frac{m^2 - n^2}{m^2 + n^2}, \qquad y = \frac{2mn}{m^2 + n^2} $$
với các số nguyên nguyên tố cùng nhau $m, n$. Vậy mọi bộ ba số nguyên dương với $a^2 + b^2 = c^2$ đều tỉ lệ với $(m^2 - n^2, 2mn, m^2 + n^2)$ với một cặp $m, n$ như vậy.
:::

::: proof
Phần tử $\beta = x + yi$ có chuẩn 1, nên $\beta = \gamma/\sigma(\gamma)$ theo @thm:kumm-hilbert90. Nhân $\gamma$ với một số hữu tỉ khác không không làm thay đổi $\gamma/\sigma(\gamma)$. Vậy ta có thể lấy $\gamma = m + ni$ với các số nguyên nguyên tố cùng nhau $m, n$. Khi đó
$$ \beta = \frac{m + ni}{m - ni} = \frac{(m + ni)^2}{m^2 + n^2} = \frac{m^2 - n^2 + 2mni}{m^2 + n^2} . $$
Với bộ ba, áp dụng điều này cho điểm $(a/c, b/c)$.
:::

::: lean prop:kumm-pythagorean
:::

Với $(m, n) = (2, 1)$, điểm là $(3/5, 4/5)$, ứng với bộ ba $(3, 4, 5)$. Với $(3, 2)$, ta được $(5, 12, 13)$. Điểm $(-1, 0)$ đến từ $(m, n) = (0, 1)$.

::: figure fig:kumm-hilbert90 {fig=a5-kumm-hilbert90 width=0.75}
Các điểm hữu tỉ $\gamma/\bar\gamma$ của đường tròn đơn vị với các số nguyên Gauss $\gamma = m + ni$ có $1 \leq n < m \leq 6$ và $\gcd(m, n) = 1$. Mỗi điểm là bình phương của $\gamma/\lvert\gamma\rvert$, nên góc của nó gấp đôi góc của $\gamma$. Các điểm $(3/5, 4/5)$ và $(5/13, 12/13)$ được ghi nhãn.
:::

## Mở rộng Artin-Schreier

Trong đặc số $p$, phương pháp của Kummer thất bại với bậc $p$. Không có căn nguyên thủy bậc $p$ nào của đơn vị, vì $x^p - 1 = (x - 1)^p$. Chẳng hạn $\mathbb{F}_4$ là cyclic bậc 2 trên $\mathbb{F}_2$, nhưng nó không phải là $\mathbb{F}_2(\sqrt a)$, vì $0$ và $1$ là căn bậc hai của chính chúng. Dạng cộng của định lý thay thế.

::: proposition prop:kumm-artin-schreier (Mở rộng Artin-Schreier) {lean="none: Mathlib không có lý thuyết Artin-Schreier"}
Cho $K$ là một trường có đặc số $p > 0$.

1. Nếu $L/K$ là Galois và cyclic bậc $p$ thì $L = K(\beta)$ với $\beta^p - \beta \in K$.
2. Cho $a \in K$. Khi đó hoặc $x^p - x - a$ có mọi nghiệm nằm trong $K$, hoặc nó bất khả quy trên $K$. Trong trường hợp thứ hai, trường phân rã $K(\beta)$ của nó là Galois và cyclic bậc $p$ trên $K$, với phần tử sinh $\beta \mapsto \beta + 1$.
:::

::: proof
1. Cho $\sigma$ sinh ra nhóm. Phần tử $-1$ có vết $-p = 0$, nên theo @thm:kumm-hilbert90 có $\beta$ với $\beta - \sigma(\beta) = -1$, tức là $\sigma(\beta) = \beta + 1$. Khi đó $\sigma(\beta^p - \beta) = (\beta + 1)^p - \beta - 1 = \beta^p - \beta$, nhờ ánh xạ Frobenius. Vậy $\beta^p - \beta \in K$. Các phần tử $\sigma^j(\beta) = \beta + j$ với $0 \leq j < p$ phân biệt, nên chỉ có phần tử đơn vị giữ cố định $\beta$, và $L = K(\beta)$ theo định lý cơ bản.
2. Nếu $\beta$ là một nghiệm thì $\beta + j$ cũng vậy với mọi $j \in \mathbb{F}_p$, vì $(\beta + j)^p - (\beta + j) = \beta^p - \beta$. Đây là $p$ nghiệm phân biệt, nên chúng là tất cả các nghiệm. Cho $g$ là một nhân tử monic bậc $d$ với $0 < d < p$. Các nghiệm của nó là một số $\beta + j$, nên hệ số của $x^{d-1}$ là $-(d\beta + c)$ với một $c \in \mathbb{F}_p$ nào đó. Vì $d$ khả nghịch trong $K$, $\beta \in K$, và khi đó mọi nghiệm đều nằm trong $K$. Nếu không có nhân tử như vậy thì $x^p - x - a$ bất khả quy, và $K(\beta)$ chứa cả $p$ nghiệm. Vậy $K(\beta)$ là một trường phân rã của một đa thức tách được, Galois bậc $p$. Theo @thm:splf-extension có một tự đẳng cấu với $\beta \mapsto \beta + 1$, và nó có cấp $p$.
:::

Một mở rộng $K(\beta)/K$ với $\beta^p - \beta \in K$ và $\beta \notin K$ là một **mở rộng Artin-Schreier**. Trên $\mathbb{F}_2$, lấy $a = 1$: đa thức $x^2 + x + 1$ không có nghiệm trong $\mathbb{F}_2$, nên nó bất khả quy, và trường phân rã của nó là $\mathbb{F}_4$. Phần tử sinh $\beta \mapsto \beta + 1$ là tự đẳng cấu Frobenius, vì $\beta^2 = \beta + 1$.

::: check chk:kumm-hilbert90
1. Tính $N(3 + 2\sqrt 2)$ với $\mathbb{Q}(\sqrt 2)/\mathbb{Q}$, và tìm $\gamma$ với $3 + 2\sqrt 2 = \gamma/\sigma(\gamma)$.
2. Cặp $(m, n)$ nào cho bộ ba $(7, 24, 25)$?
3. $x^3 - x - 1$ có bất khả quy trên $\mathbb{F}_3$ không? @prop:kumm-artin-schreier nói gì về nó?
:::
