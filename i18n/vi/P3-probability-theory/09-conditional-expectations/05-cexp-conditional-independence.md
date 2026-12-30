---
title: Độc lập có điều kiện
source: content/P3-probability-theory/09-conditional-expectations/05-cexp-conditional-independence.md
source_hash: "d9d74533"
translator: agent
reviewed_by: ""
---

Một cỗ máy sản xuất đồng xu, và mỗi đồng xu có độ lệch riêng $U$, có phân phối đều trên $(0, 1)$. Lấy một đồng xu và tung nó nhiều lần. Hàm Go `BiasRuns` mô phỏng $10^6$ đồng xu với hạt giống $1$, và tung mỗi đồng xu sáu lần. Mỗi lần tung ra mặt ngửa với xác suất $\frac12$. Hai lần tung đầu tiên đều ra mặt ngửa ở tỉ lệ $0.33278$ các lần chạy, chứ không phải $\frac14$. Trong các lần chạy có năm lần tung đầu ra mặt ngửa, lần tung thứ sáu ra mặt ngửa ở tỉ lệ $0.85673$. Vậy các lần tung không độc lập: các mặt ngửa làm cho mặt ngửa tiếp theo dễ xảy ra hơn. Khi biết độ lệch, chúng độc lập. Mục này làm chính xác khái niệm “độc lập khi biết thông tin”.

::: definition def:cexp-conditional-independence (Độc lập có điều kiện)
Cho $\mathcal{A}$, $\mathcal{B}$ và $\mathcal{G}$ là các σ-đại số trong $\mathcal{F}$. Ta nói $\mathcal{A}$ và $\mathcal{B}$ **độc lập có điều kiện** theo $\mathcal{G}$ nếu
$$ \mathbb{P}(A \cap B \mid \mathcal{G}) = \mathbb{P}(A \mid \mathcal{G}) \, \mathbb{P}(B \mid \mathcal{G}) \qquad \text{với mọi } A \in \mathcal{A}, \ B \in \mathcal{B} . $$
Các phần tử ngẫu nhiên độc lập có điều kiện theo $\mathcal{G}$ khi các σ-đại số của chúng có tính chất đó. Với nhiều hơn hai σ-đại số, ta đòi hỏi quy tắc tích cho mỗi họ con hữu hạn.
:::

::: lean def:cexp-conditional-independence
:::

Với $\mathcal{G} = \{\emptyset, \Omega\}$, đây là tính độc lập. Một dạng thứ hai nói rằng một khi đã biết $\mathcal{G}$, thì $\mathcal{B}$ không cho thêm thông tin gì về $\mathcal{A}$.

::: proposition prop:cexp-ci-forms (Một dạng thứ hai của độc lập có điều kiện)
Hai σ-đại số $\mathcal{A}$ và $\mathcal{B}$ độc lập có điều kiện theo $\mathcal{G}$ khi và chỉ khi
$$ \mathbb{P}\big(A \bigm| \sigma(\mathcal{G}, \mathcal{B})\big) = \mathbb{P}(A \mid \mathcal{G}) \qquad \text{với mọi } A \in \mathcal{A} . $$
:::

::: proof
Giả sử công thức đúng. Với $A \in \mathcal{A}$ và $B \in \mathcal{B}$, quy tắc tháp và quy tắc lấy ra phần đã biết cho
$$ \mathbb{P}(A \cap B \mid \mathcal{G}) = \mathbb{E}\big[\mathbf{1}_B \, \mathbb{P}(A \mid \sigma(\mathcal{G}, \mathcal{B})) \bigm| \mathcal{G}\big] = \mathbb{E}\big[\mathbf{1}_B \, \mathbb{P}(A \mid \mathcal{G}) \bigm| \mathcal{G}\big] = \mathbb{P}(A \mid \mathcal{G}) \, \mathbb{P}(B \mid \mathcal{G}) . $$
Ngược lại, giả sử quy tắc tích đúng, và cố định $A \in \mathcal{A}$. Biến $Y = \mathbb{P}(A \mid \mathcal{G})$ là $\sigma(\mathcal{G}, \mathcal{B})$-đo được. Với $G \in \mathcal{G}$ và $B \in \mathcal{B}$,
$$ \mathbb{E}[Y \mathbf{1}_{G \cap B}] = \mathbb{E}\big[Y \mathbf{1}_G \, \mathbb{P}(B \mid \mathcal{G})\big] = \mathbb{E}\big[\mathbf{1}_G \, \mathbb{P}(A \cap B \mid \mathcal{G})\big] = \mathbb{P}(A \cap B \cap G) . $$
Bước thứ nhất lấy điều kiện theo $\mathcal{G}$ bên trong kỳ vọng, và bước thứ hai là quy tắc tích. Các tập $G \cap B$ tạo thành một π-hệ chứa $\Omega$ và sinh ra $\sigma(\mathcal{G}, \mathcal{B})$. Như trong chứng minh của @prop:cexp-independent, @thm:pspace-law-unique mở rộng đẳng thức $\mathbb{E}[Y \mathbf{1}_C] = \mathbb{P}(A \cap C)$ cho mọi $C \in \sigma(\mathcal{G}, \mathcal{B})$, khi $\mathbb{P}(A) > 0$. Nếu $\mathbb{P}(A) = 0$, cả hai vế của công thức đều bằng $0$.
:::

::: lean prop:cexp-ci-forms
:::

## Đồng xu có độ lệch ngẫu nhiên

Cho $U$ có phân phối đều trên $(0, 1)$, và cho $X_1, X_2, \ldots$ nhận các giá trị $0$ và $1$, với
$$ \mathbb{P}(X_1 = x_1, \ldots, X_n = x_n \mid U) = U^{k} (1 - U)^{n - k} , \qquad k = x_1 + \cdots + x_n , $$ {#eq:cexp-bias-model}
với mỗi $n$ và mỗi $x \in \{0, 1\}^n$. Một dãy như vậy tồn tại. Lấy $U, V_1, V_2, \ldots$ độc lập có phân phối đều, và đặt $X_i = \mathbf{1}\{V_i < U\}$. Với một tập Borel $B$, phân phối tích của $(U, V_1, \ldots, V_n)$ (@prop:indep-product-law) và định lý Tonelli (N6, @thm:fub-tonelli) cho $\mathbb{P}(X_1 = x_1, \ldots, X_n = x_n, U \in B) = \int_B u^k (1 - u)^{n - k} \, du$, chính là @eq:cexp-bias-model. Theo @eq:cexp-bias-model, các $X_i$ độc lập có điều kiện theo $\sigma(U)$, và mỗi lần tung ra mặt ngửa với xác suất $U$.

::: proposition prop:cexp-random-bias (Đồng xu có độ lệch ngẫu nhiên) {lean="none: thư viện này chưa định nghĩa mô hình các lần tung đồng xu độc lập khi biết độ lệch ngẫu nhiên"}
Đặt $S_n = X_1 + \cdots + X_n$.

1. $\mathbb{P}(X_1 = x_1, \ldots, X_n = x_n) = \dfrac{k! \, (n - k)!}{(n + 1)!}$ với $k = x_1 + \cdots + x_n$. Vậy phân phối của $(X_1, \ldots, X_n)$ chỉ phụ thuộc vào $k$, và $\mathbb{P}(S_n = k) = \frac{1}{n + 1}$ với $k = 0, \ldots, n$.
2. $\mathbb{P}(X_1 = X_2 = 1) = \frac13$, nên $X_1$ và $X_2$ không độc lập.
3. $\mathbb{P}(X_{n+1} = 1 \mid X_1, \ldots, X_n) = \dfrac{S_n + 1}{n + 2}$.
4. Khi biết $X_1, \ldots, X_n$, phân phối của $U$ có hàm mật độ $\dfrac{(n + 1)!}{S_n! \, (n - S_n)!} \, u^{S_n} (1 - u)^{n - S_n}$ trên $(0, 1)$: đó là phân phối Beta với các tham số $S_n + 1$ và $n - S_n + 1$.
:::

::: proof
1. Lấy kỳ vọng trong @eq:cexp-bias-model, và dùng tích phân Beta $\int_0^1 u^k (1 - u)^{n - k} \, du = \frac{k! \, (n - k)!}{(n + 1)!}$. Có $\binom{n}{k}$ dãy có $k$ số một, và $\binom{n}{k} \frac{k! (n - k)!}{(n + 1)!} = \frac{1}{n + 1}$.

2. Đây là phần 1 với $n = k = 2$. Vì $\mathbb{P}(X_1 = 1) = \frac12$, quy tắc tích sẽ cho $\frac14$.

3. Biến $(X_1, \ldots, X_n)$ là rời rạc. Theo phần 1, trên biến cố $\{X_1 = x_1, \ldots, X_n = x_n\}$ có $k$ số một, xác suất có điều kiện bằng
$$ \frac{(k + 1)! \, (n - k)!/(n + 2)!}{k! \, (n - k)!/(n + 1)!} = \frac{k + 1}{n + 2} . $$

4. Với $t \in (0, 1)$, @eq:cexp-defining với $G = \{U \le t\}$ và @eq:cexp-bias-model cho $\mathbb{P}(U \le t, X_1 = x_1, \ldots, X_n = x_n) = \int_0^t u^k (1 - u)^{n - k} \, du$. Chia cho xác suất ở phần 1.
:::

Mô phỏng khớp với lý thuyết: $\frac13$ so với $0.33278$, và $\frac{6}{7} = 0.85714$ so với $0.85673$. Phần 3 là quy tắc kế tiếp của Laplace, người đã dùng nó để tính xác suất mặt trời mọc vào ngày mai [@laplace1814]. Theo phần 1, phân phối của $(X_1, \ldots, X_n)$ không thay đổi khi ta hoán vị các lần tung. @exr:cexp-exchangeable tiếp tục chủ đề này.

@fig:cexp-random-bias cho thấy cả hai mặt của câu chuyện. Tỉ lệ mặt ngửa trong một lần chạy ổn định tại độ lệch của đồng xu, và độ lệch này khác nhau giữa các lần chạy. Khi biết các lần tung, phân phối của độ lệch tập trung gần tỉ lệ đó.

::: figure fig:cexp-random-bias {fig=p3-cexp-random-bias width=1.0 panels=2}
Các đồng xu có độ lệch ngẫu nhiên phân phối đều. (a) Tỉ lệ mặt ngửa $S_n/n$ theo $n$ cho năm đồng xu, với độ lệch của mỗi đồng xu vẽ bằng nét đứt. Các giới hạn khác nhau, nên các lần tung không độc lập. (b) Hàm mật độ của phân phối có điều kiện của $U$ khi biết các lần tung của một đồng xu, sau $0$, $5$ và $50$ lần tung (phần 4 của @prop:cexp-random-bias). Đường nét đứt là độ lệch của đồng xu.
:::

## Tính chất Markov

Độc lập có điều kiện là ngôn ngữ của tính chất Markov. Cho $(X_n)$ là một xích Markov trên một tập đếm được $S$ với ma trận chuyển $P$ (P1, @def:markov-chain), và đặt $\mathcal{F}_n = \sigma(X_0, \ldots, X_n)$. Phân hoạch của $\Omega$ theo các giá trị của $(X_0, \ldots, X_n)$ sinh ra $\mathcal{F}_n$, và trên mỗi ô có xác suất dương, @eq:markov-property cho $\mathbb{P}(X_{n+1} = j \mid \mathcal{F}_n) = P(X_n, j)$. Vế phải là $\sigma(X_n)$-đo được, nên theo quy tắc tháp nó cũng là $\mathbb{P}(X_{n+1} = j \mid X_n)$. Bây giờ, với $n \ge 1$, @prop:cexp-ci-forms với $\mathcal{G} = \sigma(X_n)$ và $\mathcal{B} = \mathcal{F}_{n-1}$ nói rằng trạng thái tiếp theo độc lập có điều kiện với quá khứ khi biết hiện tại. Chương 12 mở rộng điều này cho toàn bộ tương lai.

::: check chk:cexp-conditional-independence
1. Chứng minh rằng mọi $\mathcal{A}$ và $\mathcal{B}$ đều độc lập có điều kiện theo $\mathcal{G} = \mathcal{F}$.
2. Với đồng xu có độ lệch ngẫu nhiên, tìm $\mathbb{P}(S_3 = 3)$ và $\mathbb{P}(X_4 = 1 \mid S_3 = 3)$.
3. Trong phần 3 của @prop:cexp-random-bias, xác suất ra mặt ngửa sau $n$ lần tung đều ra mặt ngửa bằng bao nhiêu khi $n \to \infty$?
:::
