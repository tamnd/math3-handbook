---
title: "Hàm đầy đủ và một phép đối hợp"
source: content/D6-algebraic-combinatorics/02-ring-of-symmetric-functions/05-symf-complete.md
source_hash: "5fb9a3ec"
translator: agent
reviewed_by: ""
---

Các hàm $e_k$ cộng các tích của các biến khác nhau. Nếu ta cho phép các biến lặp lại, ta được một họ thứ hai. Hai họ thỏa mãn một đẳng thức, và đẳng thức này cho một phép đối xứng của $\Lambda$ đổi chỗ hai họ.

::: definition def:symf-complete (Hàm đối xứng thuần nhất đầy đủ) {lean="none: Mathlib chỉ có hsymm theo hữu hạn biến"}
Với $k \ge 1$, **hàm đối xứng thuần nhất đầy đủ** $h_k$ là tổng của mọi đơn thức bậc $k$, nên $h_k = \sum_{\lambda \vdash k} m_\lambda$. Ta đặt $h_0 = 1$, và $h_\lambda = h_{\lambda_1} h_{\lambda_2} \cdots h_{\lambda_\ell}$.
:::

Vậy $h_1 = e_1$ và $h_2 = m_2 + m_{11}$. Khác với $e_k$, đa thức $h_k(x_1, \dots, x_n)$ khác $0$ với $k > n$: nó chứa $x_1^k$. Ta gom hai họ vào các chuỗi $E(t) = \sum_{k \ge 0} e_k t^k$ và $H(t) = \sum_{k \ge 0} h_k t^k$, với hệ số trong $\Lambda$.

## Một đẳng thức, hai chứng minh

::: theorem thm:symf-omega (Phép đối hợp omega) {lean="none: Mathlib không có vành các hàm đối xứng"}
Với mọi $n \ge 1$,

$$ \sum_{i=0}^{n} (-1)^i e_i h_{n-i} = 0 , $$ {#eq:symf-eh}

tức là $E(-t) H(t) = 1$. Có đúng một đồng cấu vành $\omega \colon \Lambda \to \Lambda$ sao cho $\omega(e_k) = h_k$ với mọi $k \ge 1$. Đồng cấu này thỏa mãn $\omega(h_k) = e_k$ và $\omega^2 = 1$, và nó là toàn ánh từ mỗi $\Lambda^n$ lên chính $\Lambda^n$.
:::

Ta chứng minh @eq:symf-eh hai lần. Chứng minh thứ nhất là một phép đếm. Ta khai triển $e_i h_{n-i}$: mỗi số hạng là một cặp $(S, \beta)$, trong đó $S$ là một tập gồm $i$ chỉ số và $x^\beta$ là một đơn thức bậc $n - i$. Cặp này có trọng số $x^\beta \prod_{j \in S} x_j$ và dấu $(-1)^{\lvert S \rvert}$. @fig:symf-involution cho thấy tám cặp có trọng số $x_1 x_2^2 x_3$.

::: figure fig:symf-involution {fig=d6-symf-involution width=0.7}
Tám cặp $(S, \beta)$ có trọng số $x_1 x_2^2 x_3$. Biến $x_3$ có chỉ số lớn nhất. Phép đối hợp chuyển biến này qua lại giữa phần từ $e$ (bên trái vạch) và phần từ $h$ (bên phải vạch). Mỗi hàng là một cặp số hạng có dấu ngược nhau.
:::

::: proof
Chứng minh thứ nhất. Cố định một cặp $(S, \beta)$ với $\lvert S \rvert + \lvert \beta \rvert = n \ge 1$. Trọng số của cặp có ít nhất một biến, nên có một chỉ số lớn nhất $j$ xuất hiện trong trọng số đó. Nếu $j \in S$, ta chuyển $x_j$ từ tập sang đơn thức: cặp mới là $(S \setminus \{j\}, \beta + \epsilon_j)$, trong đó $\epsilon_j$ là số mũ của $x_j$. Nếu $j \notin S$, thì $x_j$ chia hết $x^\beta$, và ta chuyển $x_j$ vào tập. Trọng số không đổi, nên $j$ vẫn là chỉ số lớn nhất, và thực hiện phép chuyển hai lần cho lại cặp ban đầu. Vậy đây là một phép đối hợp. Phép này làm $\lvert S \rvert$ tăng hoặc giảm $1$, nên nó đổi dấu. Nó không có điểm bất động. Các cặp có cùng một trọng số tạo thành một tập hữu hạn: $S$ là một tập các chỉ số xuất hiện trong trọng số, và trọng số cùng với $S$ xác định $\beta$. Vậy @thm:invol-signed-sum áp dụng được, và với mỗi trọng số, tổng có dấu của mọi cặp có trọng số đó bằng $0$.

Chứng minh thứ hai. Lấy $m \ge 1$ biến. Khi đó $(1 - x_i t)(1 + x_i t + x_i^2 t^2 + \cdots) = 1$ với mỗi $i$. Ta lấy tích trên $i = 1, \dots, m$ trong $\mathbb{Z}[x_1, \dots, x_m][\![t]\!]$. Tích của các nhân tử thứ nhất là $\sum_k (-1)^k e_k t^k$, vì một số hạng bậc $k$ theo $t$ chọn $k$ nhân tử $-x_i t$ khác nhau. Tích của các nhân tử thứ hai có tại $t^j$ tổng của mọi đơn thức bậc $j$, tức là $h_j(x_1, \dots, x_m)$. Vậy @eq:symf-eh đúng trong $\Lambda_m$ với mọi $n \ge 1$. Vế trái của nó có bậc $n$. Ta lấy $m = n$, và @prop:symf-truncation chuyển đẳng thức sang $\Lambda$.

Bây giờ ta xét ánh xạ. Theo @thm:symf-fundamental, mỗi $f \in \Lambda$ là $F(e_1, e_2, \dots)$ với một đa thức hệ số nguyên $F$ duy nhất. Ta đặt $\omega(f) = F(h_1, h_2, \dots)$. Đây là một đồng cấu vành, và nó là đồng cấu vành duy nhất sao cho $\omega(e_k) = h_k$. Nó biến $e_\lambda$ thành $h_\lambda$, nên nó biến $\Lambda^n$ vào chính $\Lambda^n$.

Ta chứng minh $\omega(h_n) = e_n$ bằng quy nạp theo $n$. Ta giải @eq:symf-eh theo $h_n$, và cũng giải theo $e_n$ sau phép đổi $i \mapsto n - i$ và phép nhân với $(-1)^n$:

$$ h_n = \sum_{i=1}^{n} (-1)^{i-1} e_i h_{n-i} , \qquad e_n = \sum_{i=1}^{n} (-1)^{i-1} h_i e_{n-i} . $$

Áp dụng $\omega$ vào công thức thứ nhất. Theo giả thiết quy nạp, $\omega(h_{n-i}) = e_{n-i}$ với $i \ge 1$, nên $\omega(h_n) = \sum_{i \ge 1} (-1)^{i-1} h_i e_{n-i} = e_n$ theo công thức thứ hai. Khi đó $\omega^2(e_k) = \omega(h_k) = e_k$. Đồng cấu vành $\omega^2$ giữ cố định các phần tử sinh, nên $\omega^2 = 1$. Do đó $\omega$ là song ánh trên mỗi $\Lambda^n$.
:::

Ta gọi $\omega$ là **phép đối hợp omega**. Vì mỗi phần tử của $\Lambda_{\mathbb{Q}}$ là một bội hữu tỉ của một phần tử của $\Lambda$, ánh xạ $\omega$ mở rộng lên $\Lambda_{\mathbb{Q}}$ với cùng các tính chất.

::: example ex:symf-omega-m (Omega trên các hàm đơn thức bậc 2) {lean="none: một ví dụ tính cụ thể"}
Từ $e_1^2 = m_2 + 2 m_{11}$, ta được $m_2 = e_1^2 - 2 e_2$. Vậy $\omega(m_2) = h_1^2 - 2 h_2 = (m_2 + 2 m_{11}) - 2(m_2 + m_{11}) = -m_2$. Mặt khác, $\omega(m_{11}) = \omega(e_2) = h_2 = m_2 + m_{11}$. Vậy $\omega$ không biến cơ sở $m_\lambda$ thành chính nó, kể cả khi bỏ qua dấu.
:::

Ánh xạ $\omega$ chỉ có trên $\Lambda$, không có trên các vành $\Lambda_n$. Không có đồng cấu vành $\omega_1$ nào của $\Lambda_1$ sao cho $\omega_1 \circ \pi_1 = \pi_1 \circ \omega$: ta có $\pi_1(e_2) = 0$, nhưng $\pi_1(\omega(e_2)) = \pi_1(h_2) = x_1^2 \neq 0$.

## Các hàm đầy đủ là phần tử sinh

::: corollary cor:symf-complete-generators (Các hàm đầy đủ sinh ra vành) {lean="none: Mathlib không có vành các hàm đối xứng"}
Với mỗi $d \ge 0$, các $h_\lambda$ với $\lambda \vdash d$ tạo thành một cơ sở của $\Lambda^d$. Vậy $\Lambda = \mathbb{Z}[h_1, h_2, \dots]$, và các $h_k$ là độc lập đại số. Trong $n$ biến, $h_1, \dots, h_n$ sinh ra $\Lambda_n$, và chúng là độc lập đại số trong $\Lambda_n$.
:::

::: proof
Song ánh $\omega$ của $\Lambda^d$ biến cơ sở $e_\lambda$ thành $h_\lambda$, nên các $h_\lambda$ là một cơ sở. Phần còn lại của khẳng định thứ nhất suy ra như trong Bước 3 của chứng minh @thm:symf-fundamental.

Với $n$ biến, $\omega$ không giúp được, và ta lập luận trực tiếp. Ta viết $\bar{f}$ cho $\pi_n(f)$. Áp dụng $\pi_n$ vào công thức cho $e_k$ trong chứng minh của @thm:symf-omega. Bằng quy nạp theo $k$, mỗi $\bar{e}_k$ với $k \le n$ là một đa thức theo $\bar{h}_1, \dots, \bar{h}_k$. Theo @thm:symf-fundamental, $\bar{h}_1, \dots, \bar{h}_n$ sinh ra $\Lambda_n$.

Mỗi $\bar{h}_k$ thuần nhất bậc $k$. Vậy phần bậc $d$ của một đa thức theo $\bar{h}_1, \dots, \bar{h}_n$ là một tổ hợp của các tích $\bar{h}_\nu$ với $\nu \vdash d$ và $\nu_1 \le n$. Do đó $\Lambda_n^d$ là bao tuyến tính của các tích này. Qua phép liên hợp, số các $\nu$ như vậy bằng số các $\lambda \vdash d$ sao cho $\ell(\lambda) \le n$. Số này là hạng $r$ của $\Lambda_n^d$, theo @prop:symf-monomial-basis. Mà $\Lambda_n^d$ nằm trong không gian vectơ trên $\mathbb{Q}$ có cơ sở $m_\lambda(x_1, \dots, x_n)$, có số chiều $r$. Không gian này là bao tuyến tính của $r$ tích của ta, nên các tích này độc lập tuyến tính trên $\mathbb{Q}$, và do đó độc lập tuyến tính trên $\mathbb{Z}$. Các đơn thức khác nhau theo $\bar{h}_1, \dots, \bar{h}_n$ là các $\bar{h}_\nu$ khác nhau, nên một hệ thức đa thức giữa chúng chỉ có các hệ số bằng 0.
:::

Chứng minh không thể dùng các đa thức $\bar{h}_k$ với $k > n$ làm phần tử sinh. Các đa thức này khác $0$, nhưng chúng là các đa thức theo $\bar{h}_1, \dots, \bar{h}_n$. Ví dụ, trong một biến $\bar{h}_2 = x_1^2 = \bar{h}_1^2$, trong khi trong $\Lambda$, phần tử $h_2 - h_1^2 = -m_{11}$ khác $0$.

::: check chk:symf-complete
1. Kiểm tra @eq:symf-eh với $n = 2$ trong cơ sở $m_\lambda$.
2. Viết $h_3(x_1, x_2)$ như một đa thức theo $e_1(x_1, x_2)$ và $e_2(x_1, x_2)$, và thử lại đáp số tại $x_1 = x_2 = 1$.
3. Tính $\omega(m_{21})$ trong cơ sở $m_\mu$.
:::
