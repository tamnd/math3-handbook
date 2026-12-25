---
title: "Phân hoạch sinh"
source: content/N16-ergodic-theory/08-entropy/04-kse-generators.md
source_hash: "49b81b90"
translator: agent
reviewed_by: ""
---

Với phép dịch, ta muốn chỉ dùng phân hoạch theo một ký hiệu. Điều này được phép, vì các bản dịch chuyển của nó biết cả dãy.

::: definition def:kse-generator (Phân hoạch sinh)
Cho $\xi$ là một phân hoạch đếm được với $H(\xi) < \infty$. Nó là một **phân hoạch sinh** nếu các phân hoạch $T^{-j}\xi$ với $j \ge 0$ sinh ra $\mathcal{B}$ sai khác các tập không. Nếu $T$ khả nghịch, $\xi$ là một phân hoạch sinh hai phía nếu các phân hoạch $T^{-j}\xi$ với $j \in \mathbb{Z}$ sinh ra $\mathcal{B}$ sai khác các tập không.
:::

::: theorem thm:kse-kolmogorov-sinai (Kolmogorov và Sinai)
Cho $(X, \mathcal{B}, \mu, T)$ là một hệ.

1. Nếu $\xi$ là một phân hoạch sinh, thì $h_\mu(T) = h_\mu(T, \xi)$.
2. Nếu $T$ khả nghịch và $\xi$ là một phân hoạch sinh hai phía, thì $h_\mu(T) = h_\mu(T, \xi)$.
3. Cho $\xi_1, \xi_2, \dots$ là các phân hoạch có entropy hữu hạn sao cho $\xi_{n+1}$ làm mịn $\xi_n$, và cùng nhau chúng sinh ra $\mathcal{B}$ sai khác các tập không. Khi đó $h_\mu(T, \xi_n)$ tăng tới $h_\mu(T)$.
:::

::: proof
*Phần 3.* Cho $\eta$ là một phân hoạch hữu hạn. Các σ-đại số $\sigma(\xi_n)$ tăng, và mỗi ô của $\eta$ thuộc σ-đại số mà chúng sinh ra. Vậy $H(\eta \mid \xi_n) \to 0$ theo các phần 5 và 7 của @thm:kse-entropy-rules. Theo phần 3 của @prop:kse-rate ta có $h_\mu(T, \eta) \le h_\mu(T, \xi_n) + H(\eta \mid \xi_n)$. Vậy $h_\mu(T, \eta) \le \lim_n h_\mu(T, \xi_n)$. Giới hạn này tồn tại, vì $(\xi_{n+1})_0^{N-1}$ làm mịn $(\xi_n)_0^{N-1}$. Nó không quá $h_\mu(T)$.

*Phần 1.* Đặt $\xi_n = \xi_0^n$. Khi đó $(\xi_n)_0^{N-1} = \xi_0^{N+n-1}$, và
$$ h_\mu(T, \xi_n) = \lim_{N \to \infty} \frac1N H(\xi_0^{N+n-1}) = h_\mu(T, \xi) , $$ {#eq:kse-same-rate}
vì $\frac{N + n}{N} \to 1$. Bây giờ ta dùng phần 3.

*Phần 2.* Đặt $\xi_n = T^n (\xi_0^{2n})$, là phân hoạch mịn chung của các $T^{-j}\xi$ với $-n \le j \le n$. Vì $T$ khả nghịch và bảo toàn $\mu$, các phân hoạch $(\xi_n)_0^{N-1}$ và $(\xi_0^{2n})_0^{N-1}$ có cùng entropy. Vậy $h_\mu(T, \xi_n) = h_\mu(T, \xi_0^{2n}) = h_\mu(T, \xi)$, và ta lại áp dụng phần 3.
:::

::: corollary cor:kse-bernoulli (Phép dịch Bernoulli)
Phép dịch Bernoulli của vectơ xác suất $p$, một phía hoặc hai phía, có entropy $H(p) = -\sum_i p_i \log p_i$.
:::

::: proof
Gọi $\xi$ là phân hoạch theo ký hiệu $x_0$. Các [[cylinder-set|tập trụ]] sinh ra $\mathcal{B}$, nên $\xi$ là một phân hoạch sinh. Với phép dịch hai phía, nó là một phân hoạch sinh hai phía. Các phân hoạch $\sigma^{-j}\xi$ độc lập, nên $H(\xi_0^{n-1}) = n H(p)$ theo @eq:kse-subadditive.
:::

Điều này trả lời câu hỏi của Mục 8.1. Hai đồng xu có entropy là $\log 2$ và $\log 3$, nên hai hệ không đẳng cấu.

::: corollary cor:kse-markov (Phép dịch Markov)
Cho $P$ là một ma trận ngẫu nhiên với phân phối dừng $\pi$. Phép dịch Markov của $P$ và $\pi$ có entropy
$$ h = -\sum_{i, j} \pi_i P_{ij} \log P_{ij} . $$ {#eq:kse-markov}
:::

::: proof
Phân hoạch $\xi$ theo ký hiệu $x_0$ là một phân hoạch sinh. Tập trụ của $x_0 \dots x_{n-1}$ có độ đo $\pi_{x_0} P_{x_0 x_1} \cdots P_{x_{n-2} x_{n-1}}$. Vậy
$$ I(\xi_0^{n-1})(x) = -\log \pi_{x_0} - \sum_{j=0}^{n-2} \log P_{x_j x_{j+1}} . $$
Cặp $(x_j, x_{j+1})$ có phân phối $\pi_i P_{ij}$. Tích phân là $H(\xi_0^{n-1}) = H(\pi) + (n - 1) h$.
:::

Vậy tốc độ này là trung bình của các entropy của các hàng của $P$, với các trọng số $\pi_i$. Với ma trận của @ex:kse-rate, nó là $\frac56 H(0.9, 0.1) + \frac16 \log 2 = 0.3864$, tức $0.5575$ bit. Các ký hiệu độc lập có cùng các tần suất $(\frac56, \frac16)$ sẽ cho $0.6500$ bit. Trí nhớ một bước làm entropy giảm $0.0925$ bit trên mỗi ký hiệu.

::: example ex:kse-rotation (Các phép quay có entropy bằng không)
Cho $R_\alpha x = x + \alpha$ trên đường tròn, với độ đo $m$. Hãy lấy phân hoạch $\xi = \{ [0, 1 - \alpha), [1 - \alpha, 1) \}$ với $0 < \alpha < 1$. Các đầu mút của nó là $0$ và $-\alpha$ theo modulo $1$. Vậy các đầu mút của các ô của $\xi_0^{n-1}$ là các điểm $0, -\alpha, -2\alpha, \dots, -n\alpha$.

Nếu $\alpha$ vô tỉ, đây là $n + 1$ điểm. Mỗi ô là một cung, theo quy nạp: các đầu mút của $T^{-n}\xi$ là $-n\alpha$, vốn đã là một đầu mút, và $-(n + 1)\alpha$. Vậy chỉ cung chứa đầu mút mới ở bên trong bị cắt, thành hai cung. Do đó $\xi_0^{n-1}$ có $n + 1$ ô. Vậy chỉ có $n + 1$ từ có độ dài $n$. Các điểm $-j\alpha$ trù mật, nên $\xi$ là một phân hoạch sinh, và
$$ h_m(R_\alpha) = \lim_{n \to \infty} \frac1n H(\xi_0^{n-1}) \le \lim_{n \to \infty} \frac{\log(n + 1)}{n} = 0 . $$
Nếu $\alpha = \frac pq$, thì $R_\alpha^q$ là ánh xạ đồng nhất. Vậy $\eta_0^{n-1} = \eta_0^{q-1}$ với mỗi phân hoạch hữu hạn $\eta$ và $n \ge q$, và entropy lại bằng $0$.
:::

Vậy quá khứ xác định ký hiệu tiếp theo, sai khác một tập có độ đo không. Điều này đúng trong mỗi hệ với $h_\mu(T, \xi) = 0$ (@exr:kse-zero).

Một phân hoạch sinh có thể nhỏ đến mức nào? Theo phần 1 của @thm:kse-entropy-rules, một phân hoạch sinh có $k$ ô cho $h_\mu(T) \le \log k$. Krieger chứng minh một chiều ngược lại. Một hệ ergodic khả nghịch trên một không gian chuẩn không có nguyên tử có một phân hoạch sinh hai phía với $k$ ô nếu $h_\mu(T) < \log k$ [@krieger1970]. @exr:kse-krieger chứa bước chính.

::: check chk:kse-generators
1. Các phép dịch Bernoulli của $(\frac14, \frac14, \frac14, \frac14)$ và $(\frac12, \frac18, \frac18, \frac18, \frac18)$ có cùng entropy. Hãy kiểm tra điều này.
2. Phân hoạch $\{ [0, \frac12), [\frac12, 1) \}$ có thể là một phân hoạch sinh của một hệ trên $[0, 1)$ có entropy $\log 3$ không?
3. Tính entropy của phép dịch Markov với các hàng $(0, 1)$ và $(\frac12, \frac12)$.
:::
