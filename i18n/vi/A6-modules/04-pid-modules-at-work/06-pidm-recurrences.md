---
title: Hệ thức truy hồi và phương trình vi phân
source: content/A6-modules/04-pid-modules-at-work/06-pidm-recurrences.md
source_hash: "c8a7aca5"
translator: agent
reviewed_by: ""
---

## Dãy số như một môđun

Cho $k$ là một trường, và cho $S = k^{\mathbb{N}}$ là không gian các dãy $a = (a_0, a_1, a_2, \dots)$. Toán tử dịch chuyển $\sigma(a) = (a_1, a_2, \dots)$ là tuyến tính, nên $S$ là một $k[x]$-môđun với $x \cdot a = \sigma(a)$, như trong @def:canf-module-of-operator. Với một đa thức monic $f = x^d + c_{d-1}x^{d-1} + \dots + c_0$,
$$ (f \cdot a)_n = a_{n+d} + c_{d-1}a_{n+d-1} + \dots + c_0 a_n . $$
Vậy các dãy thỏa hệ thức truy hồi tuyến tính $a_{n+d} = -c_{d-1}a_{n+d-1} - \dots - c_0a_n$ chính là các phần tử của môđun con
$$ S_f = \{ a \in S : f \cdot a = 0 \} . $$
Một dãy trong $S_f$ được xác định bởi $d$ số hạng đầu của nó, và mọi bộ $d$ số hạng đầu đều xuất hiện, nên $S_f$ là một không gian vectơ số chiều $d$ trên $k$. A1 đã giải các hệ thức truy hồi như vậy bằng vectơ riêng (@prop:eig-recurrence), và @ex:eig-repeated-root cho thấy một nghiệm bội đòi hỏi nhiều hơn thế. Cách nhìn môđun tìm ra mọi nghiệm cùng một lúc. Trước hết là một bổ đề tách một môđun bị triệt tiêu bởi một tích.

::: lemma lem:pidm-primary (Tách một môđun bị triệt tiêu bởi một tích)
Cho $F$ là một trường, $M$ là một $F[x]$-môđun, và $f = f_1 f_2 \cdots f_s$ với $f_1, \dots, f_s \in F[x]$ đôi một nguyên tố cùng nhau. Nếu $fM = 0$ thì
$$ M = M_1 \oplus \dots \oplus M_s, \qquad M_i = \{ m \in M : f_i m = 0 \} . $$
:::

::: proof
Đây là chứng minh của @thm:minp-primary-decomposition, phần 1, một chứng minh chỉ dùng việc $f$ triệt tiêu môđun. Đặt $q_i = f / f_i$. Không có đa thức bất khả quy nào chia hết mọi $q_i$, nên có các $s_i$ với $s_1q_1 + \dots + s_sq_s = 1$. Đặt $e_i = s_iq_i$. Mỗi $m \in M$ bằng $m = \sum e_i m$, và $f_i e_i m = s_i f m = 0$, nên $e_i m \in M_i$. Nếu $m_1 + \dots + m_s = 0$ với $m_i \in M_i$, ta nhân với $e_j$: với $i \neq j$, $f_i$ chia hết $q_j$, nên $e_j m_i = 0$, và $e_j m_j = m_j - \sum_{i \neq j} e_i m_j = m_j$. Vậy $m_j = 0$, và tổng là trực tiếp.
:::

## Nghiệm của một hệ thức truy hồi tuyến tính

::: theorem thm:pidm-recurrence (Hệ thức truy hồi tuyến tính)
Cho $k$ là một trường có đặc số $0$, và cho $f = (x - \lambda_1)^{m_1} \cdots (x - \lambda_s)^{m_s}$ với các $\lambda_i \in k$ khác không và đôi một phân biệt.

1. $S_f = S_{(x - \lambda_1)^{m_1}} \oplus \dots \oplus S_{(x - \lambda_s)^{m_s}}$.
2. Với $\lambda \neq 0$ và $m \geq 1$, $S_{(x - \lambda)^m} = \{ (p(n)\lambda^n)_{n \geq 0} : p \in k[t], \ \deg p < m \}$, trong đó $\deg 0 = -\infty$.
3. Các dãy $(n^j \lambda_i^n)_n$ với $1 \leq i \leq s$ và $0 \leq j < m_i$ lập thành một cơ sở của $S_f$.
:::

::: proof
1. Các nhân tử $(x - \lambda_i)^{m_i}$ đôi một nguyên tố cùng nhau, vì các $\lambda_i$ phân biệt. Áp dụng @lem:pidm-primary cho $M = S_f$.

2. Vì $\lambda \neq 0$, mỗi dãy đều viết được duy nhất dưới dạng $a_n = \lambda^n b_n$ với một dãy $b$. Đặt $\Delta b = (b_{n+1} - b_n)_n$ là dãy sai phân. Khi đó
$$ ((x - \lambda) \cdot a)_n = \lambda^{n+1}b_{n+1} - \lambda^{n+1}b_n = \lambda^{n+1}(\Delta b)_n , $$
và bằng quy nạp $((x - \lambda)^m \cdot a)_n = \lambda^{n+m}(\Delta^m b)_n$. Vậy $a \in S_{(x - \lambda)^m}$ khi và chỉ khi $\Delta^m b = 0$. Đặt $\binom{t}{j} = t(t - 1) \cdots (t - j + 1)/j!$, một đa thức bậc $j$ trong $k[t]$; định nghĩa này cần $j! \neq 0$ trong $k$. Quy tắc Pascal cho $\Delta \binom{n}{j} = \binom{n}{j - 1}$ với $j \geq 1$, và $\Delta \binom{n}{0} = 0$. Các $\binom{t}{j}$ với $j < m$ lập thành một cơ sở của các đa thức bậc nhỏ hơn $m$, nên $\Delta^m$ triệt tiêu $(p(n))_n$ khi $\deg p < m$. Ngược lại, giả sử $\Delta^m b = 0$. Với $m = 1$, $b$ là dãy hằng. Với $m > 1$, theo giả thiết quy nạp $\Delta b = \sum_{j < m - 1} c_j \binom{n}{j}$, và
$$ b_n = b_0 + \sum_{l < n} (\Delta b)_l = b_0 + \sum_{j < m - 1} c_j \binom{n}{j + 1} , $$
nhờ tổng $\sum_{l < n} \binom{l}{j} = \binom{n}{j + 1}$. Vậy $b_n = p(n)$ với $\deg p < m$.

3. Các đa thức $t^j$, $j < m$, lập thành một cơ sở của các đa thức bậc nhỏ hơn $m$. Ánh xạ $p \mapsto (p(n)\lambda^n)_n$ là đơn ánh: nếu $p(n) = 0$ với mọi $n \in \mathbb{N}$, thì $p$ có vô hạn nghiệm, vì $0, 1, 2, \dots$ phân biệt trong một trường có đặc số $0$, nên $p = 0$. Vậy các $(n^j\lambda^n)_n$ với $j < m$ lập thành một cơ sở của $S_{(x - \lambda)^m}$, và phần 1 ghép các cơ sở này lại với nhau.
:::

Định lý vẫn đúng với các $\lambda_i$ nằm trong một trường mở rộng khi $f$ không tách trên $k$; trên $\mathbb{Q}$ ta có thể lấy $\lambda_i \in \mathbb{C}$. Nếu $f(0) = 0$, nhân tử $x^m$ thêm vào các dãy bằng $0$ kể từ sau vị trí $m - 1$.

::: example ex:pidm-recurrence (Một nghiệm kép)
Hệ thức truy hồi $a_{n+2} = 4a_{n+1} - 4a_n$ của @ex:eig-repeated-root có $f = x^2 - 4x + 4 = (x - 2)^2$. Theo định lý, các nghiệm của nó là $a_n = (c_0 + c_1n)2^n$. Điều kiện ban đầu $a_0 = 1$, $a_1 = 4$ cho $c_0 = 1$ và $2(1 + c_1) = 4$, nên $a_n = (1 + n)2^n$: $1, 4, 12, 32, 80, \dots$ Điều kiện ban đầu $a_0 = 0$, $a_1 = 2$ cho $a_n = n2^n$, gấp đôi nghiệm $n2^{n-1}$ tìm được ở đó. Các kiểm thử của `examples/A6/pidwork` chạy hệ thức truy hồi và so sánh các số hạng với các công thức này.
:::

::: figure fig:pidm-recurrence {fig=a6-pidm-recurrence width=0.9}
Các số hạng của $a_{n+2} = 4a_{n+1} - 4a_n$ với $n = 0, \dots, 8$, chia cho $2^n$, ứng với các điều kiện ban đầu $(1, 4)$ và $(0, 2)$. Các thương $1 + n$ và $n$ nằm trên các đường thẳng: trong $a_n = p(n)2^n$, đa thức $p$ có bậc nhỏ hơn $2$, số mũ của nghiệm $2$.
:::

Định lý này khớp với dạng Jordan. Trong cơ sở $e_j = \bigl(\binom{n}{j}\lambda^{n - j}\bigr)_n$, $j = 0, \dots, m - 1$, của $S_{(x - \lambda)^m}$, quy tắc Pascal cho $\sigma(e_j) = \lambda e_j + e_{j-1}$, nên toán tử dịch chuyển có ma trận $J_m(\lambda)$. Đây chính là các phần tử của $J_m(\lambda)^n$ trong @prop:jor-power.

## Phương trình vi phân tuyến tính

Lập luận tương tự cũng dùng được cho các hàm. Cho $C^\infty$ là không gian các hàm trơn $\mathbb{R} \to \mathbb{C}$, một $\mathbb{C}[x]$-môđun với $x \cdot g = g'$ là đạo hàm, mà ta ký hiệu là $D$.

::: proposition prop:pidm-exp-jordan (Nghiệm của $(D - \lambda)^m g = 0$)
Với $\lambda \in \mathbb{C}$ và $m \geq 1$,
$$ \{ g \in C^\infty : (D - \lambda)^m g = 0 \} = \{ p(t)e^{\lambda t} : p \in \mathbb{C}[t], \ \deg p < m \} . $$
Vậy với đa thức monic $f = \prod (x - \lambda_i)^{m_i}$ có các $\lambda_i$ phân biệt, các nghiệm của $f(D)g = 0$ có cơ sở $t^je^{\lambda_it}$, $0 \leq j < m_i$, và lập thành một không gian có số chiều $\deg f$.
:::

::: proof
Viết $g = e^{\lambda t}h$. Khi đó $(D - \lambda)g = \lambda e^{\lambda t}h + e^{\lambda t}h' - \lambda e^{\lambda t}h = e^{\lambda t}h'$, và bằng quy nạp $(D - \lambda)^m g = e^{\lambda t}h^{(m)}$. Vậy $(D - \lambda)^m g = 0$ khi và chỉ khi $h^{(m)} = 0$, tức là khi $h$ là một đa thức bậc nhỏ hơn $m$: ta dùng sự kiện một hàm trên $\mathbb{R}$ có đạo hàm $0$ là hàm hằng, áp dụng cho phần thực và phần ảo, rồi lấy tích phân $m$ lần. Với khẳng định thứ hai, @lem:pidm-primary áp dụng cho môđun $\{g : f(D)g = 0\}$ cho thấy môđun này là tổng trực tiếp của các hạt nhân của các $(D - \lambda_i)^{m_i}$, và theo khẳng định thứ nhất, hạt nhân ứng với $\lambda_i$ là tập các $p(t)e^{\lambda_it}$ với $\deg p < m_i$. Trong hạt nhân này, các $t^je^{\lambda_it}$ với $j < m_i$ độc lập tuyến tính: nếu $p(t)e^{\lambda_it} = 0$ với mọi $t$, thì $p(t) = 0$ với mọi $t$ thực, vì $e^{\lambda_it} \neq 0$, nên $p = 0$. Gộp lại, các cơ sở của các hạng tử cho một cơ sở của tổng.
:::

Với một hệ $u' = Au$, trong đó $A$ là một ma trận phức cỡ $n \times n$, cách nhìn môđun cho biết dạng của các nghiệm trước khi tính bất cứ điều gì. Cho $u$ là một nghiệm. Khi đó $D^ju = A^ju$ với mọi $j$, nên $p(D)u = p(A)u$ với mọi đa thức $p$. Với $p = m_A$ là đa thức tối tiểu, ta có $m_A(D)u = 0$, nên mỗi tọa độ của $u$ bị triệt tiêu bởi $m_A(D)$. Nếu $m_A = \prod (x - \lambda_i)^{e_i}$, thì mỗi tọa độ của mỗi nghiệm là một tổ hợp của các $t^je^{\lambda_it}$ với $j < e_i$, theo @prop:pidm-exp-jordan. Số mũ $e_i$ là cỡ của khối Jordan lớn nhất ứng với $\lambda_i$, phù hợp với @thm:jor-exp-block, và @thm:linear-ode của A1, có chứng minh vẫn đúng theo cùng cách trên $\mathbb{C}$, cho nghiệm với giá trị ban đầu đã cho là $e^{tA}u(0)$.

::: check chk:pidm-recurrences
1. Giải $a_{n+2} = 6a_{n+1} - 9a_n$ với $a_0 = 1$ và $a_1 = 6$.
2. Hãy cho một cơ sở của các nghiệm của $g''' - 3g'' + 3g' - g = 0$.
3. Một ma trận $A$ cỡ $3 \times 3$ có $m_A = (x - 1)^2$. Những hàm nào có thể xuất hiện làm tọa độ của các nghiệm của $x' = Ax$?
:::
