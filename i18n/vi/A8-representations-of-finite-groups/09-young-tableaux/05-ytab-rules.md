---
title: "Quy tắc rẽ nhánh và quy tắc Young"
source: content/A8-representations-of-finite-groups/09-young-tableaux/05-ytab-rules.md
source_hash: "822b8a40"
translator: agent
reviewed_by: ""
---

Cơ sở chuẩn cho ta biết $S^\lambda$ hành xử ra sao dưới nhóm con $S_{n - 1}$ gồm các hoán vị giữ cố định $n$. Một phép đếm thứ hai bằng các bảng tìm ra bội của các đặc trưng $\chi^\lambda$ trong các đặc trưng hoán vị $\xi^\mu$.

## Bỏ đi số lớn nhất

Một ô của $\lambda$ là một góc nếu nó là ô cuối cùng của hàng và của cột chứa nó. Cho $r_1 < r_2 < \dots < r_m$ là các hàng chứa góc, và cho $\lambda^i$ là $\lambda$ sau khi bỏ góc ở hàng $r_i$. Trong một bảng chuẩn, $n$ là số lớn nhất, nên nó nằm ở một góc. Bỏ nó đi cho ta một bảng chuẩn có hình dạng $\lambda^i$ nào đó, và mỗi bảng chuẩn có hình dạng $\lambda^i$ xuất hiện đúng một lần theo cách này.

::: theorem thm:ytab-branching (Quy tắc rẽ nhánh) {lean="none: chứng minh cần lý thuyết các module Specht, mà Mathlib chưa có, và được để lại cho một lượt sau"}
Cho $\lambda$ là một phân hoạch của $n \ge 2$, với $\lambda^1, \dots, \lambda^m$ như trên. Khi đó
$$ \operatorname{Res}^{S_n}_{S_{n - 1}} S^\lambda \cong S^{\lambda^1} \oplus \dots \oplus S^{\lambda^m}, \qquad \operatorname{Res}^{S_n}_{S_{n - 1}}\chi^\lambda = \sum_{i = 1}^m \chi^{\lambda^i} . $$
:::

::: proof
Với $i = 0, \dots, m$, cho $V^{(i)}$ là không gian sinh bởi các $e_t$ với $t$ chuẩn có $n$ nằm ở một trong các hàng $r_1, \dots, r_i$. Vậy $V^{(0)} = 0$ và $V^{(m)} = S^\lambda$. Theo @thm:ytab-standard-basis, $\dim V^{(i)} = f^{\lambda^1} + \dots + f^{\lambda^i}$.

Ta định nghĩa một ánh xạ tuyến tính $\theta_i: M^\lambda \to M^{\lambda^i}$ trên các tabloid: $\theta_i\{t\}$ là $\{t\}$ bỏ đi $n$ nếu $n$ nằm ở hàng $r_i$ của $\{t\}$, và bằng $0$ trong trường hợp ngược lại. Một $\sigma \in S_{n - 1}$ giữ cố định $n$, nên $\theta_i$ là một đồng cấu biểu diễn của $S_{n - 1}$. Cho $t$ chuẩn, với $n$ nằm ở góc của hàng $r_j$ và cột $c = \lambda_{r_j}$. Các tabloid của $e_t$ là các $\{qt\}$ với $q \in C_t$, và $n$ nằm ở cột $c$ của $qt$.

- Nếu $j = i$ thì $n$ nằm ở hàng $r_i$ của $qt$ đúng khi $q$ giữ cố định $n$. Các $q$ này lập thành nhóm cột của bảng $t'$, tức là $t$ bỏ đi $n$. Vậy $\theta_i(e_t) = e_{t'}$.
- Nếu $j < i$ thì $\lambda_{r_i} < \lambda_{r_j} = c$, nên cột $c$ không có ô nào ở hàng $r_i$, và $\theta_i(e_t) = 0$.

Vậy $\theta_i$ ánh xạ $V^{(i)}$ lên không gian sinh bởi các polytabloid chuẩn có hình dạng $\lambda^i$, tức là $S^{\lambda^i}$, và $V^{(i - 1)}$ nằm trong hạt nhân của nó. Hạt nhân của $\theta_i$ trên $V^{(i)}$ có số chiều $\dim V^{(i)} - f^{\lambda^i} = \dim V^{(i - 1)}$, nên nó là $V^{(i - 1)}$.

Bây giờ $V^{(m)} = S^\lambda$ bất biến dưới $S_{n - 1}$. Nếu $V^{(i)}$ bất biến thì $V^{(i - 1)}$ cũng vậy, vì nó là hạt nhân của một đồng cấu trên $V^{(i)}$. Bằng quy nạp đi xuống, mỗi $V^{(i)}$ đều bất biến, và $\theta_i$ cảm sinh $V^{(i)}/V^{(i - 1)} \cong S^{\lambda^i}$. Theo định lý Maschke (@thm:msk-maschke), $V^{(i)} \cong V^{(i - 1)} \oplus S^{\lambda^i}$, và khẳng định được suy ra.
:::

Đây là **quy tắc rẽ nhánh**. Các thành phần đôi một khác nhau, nên thu hẹp không có thành phần bội. @fig:ytab-branching vẽ quy tắc này thành các cạnh của dàn Young ở @sec:symr-lattice. Ta thu hẹp $\chi^\lambda$ từ $S_n$ về $S_{n - 1}$, rồi về $S_{n - 2}$, và cứ thế xuống tới $S_1$. Các thành phần ở cuối là các đường đi từ $\emptyset$ lên $\lambda$, nên một lần nữa $\chi^\lambda(1) = f^\lambda$. Trong cơ sở chuẩn, mỗi đường đi là một bảng chuẩn.

::: figure fig:ytab-branching {fig=a8-ytab-branching width=0.95}
Dàn Young từ tầng $0$ đến tầng $5$. Một cạnh nối $\mu$ với $\lambda$ khi $\mu$ là $\lambda$ bỏ đi một ô. Theo quy tắc rẽ nhánh, các thành phần của thu hẹp của $\chi^\lambda$ về $S_{n - 1}$ là các biểu đồ ở tầng ngay dưới được nối với $\lambda$. Các cạnh đậm bên dưới $(3, 2)$ cho thấy thu hẹp của $\chi^{(3, 2)}$ về $S_4$ là $\chi^{(3, 1)} + \chi^{(2, 2)}$.
:::

::: proposition prop:ytab-sum-squares (Tổng các bình phương) {lean="none: chứng minh cần số chiều của các module Specht hoặc tương ứng Robinson-Schensted, mà Mathlib chưa có, và được để lại cho một lượt sau"}
Với mỗi $n \ge 1$,
$$ \sum_{\lambda \vdash n} (f^\lambda)^2 = n! . $$
:::

::: proof
Theo @thm:ytab-irreducible và @cor:ytab-dimension, các đặc trưng bất khả quy của $S_n$ là các $\chi^\lambda$ với $\chi^\lambda(1) = f^\lambda$. Ta áp dụng @cor:chor-sum-squares cho $G = S_n$.
:::

Với $n = 4$, đẳng thức này là $1 + 9 + 4 + 9 + 1 = 24$. @exr:ytab-sum-squares-lattice chứng minh đẳng thức từ dàn, và mục Liên kết đưa ra một song ánh.

## Số Kostka

Cho $\mu = (\mu_1, \dots, \mu_l)$ là một phân hoạch của $n$. Một cách điền $\lambda$ với nội dung $\mu$ đặt số $i$ vào $\mu_i$ ô của $\lambda$, với $i = 1, \dots, l$.

::: definition def:ytab-kostka (Số Kostka)
Cho $\lambda$ và $\mu$ là các phân hoạch của $n$. Ta gọi **số Kostka** $K_{\lambda\mu}$ là số các cách điền $\lambda$ với nội dung $\mu$ sao cho các hàng tăng không ngặt từ trái sang phải và các cột tăng ngặt từ trên xuống dưới.
:::

::: lean def:ytab-kostka
:::

Một cách điền với nội dung $(1^n)$ là một cách điền bằng $1, \dots, n$, nên $K_{\lambda(1^n)} = f^\lambda$. Với $\lambda = (3, 1)$ và $\mu = (2, 1, 1)$, hai số $1$ lấp hai ô đầu của hàng trên cùng, và các cách điền là $112|3$ và $113|2$. Vậy $K_{(3, 1)(2, 1, 1)} = 2$.

Trong một cách điền như vậy, các phần tử của cột $c$ tăng ngặt, nên phần tử ở hàng $r$ ít nhất bằng $r$. Vậy các phần tử $\le k$ nằm trong $k$ hàng đầu, và $\mu_1 + \dots + \mu_k \le \lambda_1 + \dots + \lambda_k$. Do đó $K_{\lambda\mu} \ne 0$ kéo theo $\lambda \trianglerighteq \mu$. Nếu $\lambda = \mu$ thì các phần tử $\le k$ lấp đầy $k$ hàng đầu với mọi $k$, nên hàng $i$ chỉ chứa $i$, và $K_{\lambda\lambda} = 1$. Ma trận các số Kostka là tam giác đơn vị theo thứ tự trội.

## Quy tắc Young

::: theorem thm:ytab-young-rule (Quy tắc Young) {lean="none: chứng minh cần lý thuyết các module Specht, mà Mathlib chưa có, và được để lại cho một lượt sau"}
Với mỗi phân hoạch $\mu$ của $n$,
$$ \xi^\mu = \sum_{\lambda \vdash n} K_{\lambda\mu}\,\chi^\lambda . $$ {#eq:ytab-young-rule}
:::

::: proof
Cho $R_1, \dots, R_l$ là các khối của nhóm con Young $S_\mu$ (@def:symr-young-subgroup). Theo @thm:indr-frobenius-reciprocity và @prop:msk-invariants-dim, bội của $\chi^\lambda$ trong $\xi^\mu = \operatorname{Ind}_{S_\mu}^{S_n} 1$ là
$$ \langle 1, \operatorname{Res}_{S_\mu}\chi^\lambda \rangle_{S_\mu} = \dim (S^\lambda)^{S_\mu} . $$
Với một bảng $s$ có hình dạng $\lambda$, cho $T(s)$ là cách điền thay mỗi phần tử bằng chỉ số $i$ của khối $R_i$ chứa nó. Nó có nội dung $\mu$. Đặt $P = \sum_{\sigma \in S_\mu}\sigma$. Khi đó $P/|S_\mu|$ là một phép chiếu từ $S^\lambda$ lên $(S^\lambda)^{S_\mu}$, và $E_s = Pe_s$ có các tính chất sau.

1. Nếu $T(s) = T(s')$ thì $s' = \sigma s$ với một $\sigma \in S_\mu$, và $E_{s'} = P\sigma e_s = E_s$. Vậy ta viết $E_T$ với $T = T(s)$.
2. Nếu một cột của $s$ chứa hai phần tử $a, b$ của cùng một khối thì $\tau = (a\ b)$ thuộc $S_\mu \cap C_s$. Theo @lem:ytab-polytabloid-action, $E_s = P\tau e_s = -E_s$, nên $E_s = 0$.
3. Nếu $s$ chuẩn thì các hàng và các cột của $T(s)$ tăng không ngặt, vì các khối là các đoạn. Nếu thêm nữa $E_s \ne 0$ thì theo 2, các cột tăng ngặt.

Theo 1 đến 3 và @thm:ytab-standard-basis, $(S^\lambda)^{S_\mu}$ được sinh bởi các $E_T$ với $K_{\lambda\mu}$ cách điền $T$ của @def:ytab-kostka. Còn phải chứng tỏ rằng các $E_T$ này độc lập.

Các quỹ đạo của $S_\mu$ trên các tabloid có hình dạng $\lambda$ tương ứng với các lớp hàng $[U]$ của các cách điền $U$ với nội dung $\mu$, trong đó $[U]$ chỉ ghi lại mỗi hàng chứa những số nào. Cho $O_{[U]}$ là tổng các tabloid của quỹ đạo. Khi đó $P\{s\}$ là một bội dương của $O_{[T(s)]}$, nên $E_T = \sum_{q \in C_s}\varepsilon(q)\,P\{qs\}$ là một tổ hợp của các $O_{[T \circ q]}$, trong đó $T \circ q$ là $T$ với mỗi cột được hoán vị bởi $q$. Ta sắp thứ tự các lớp hàng như các tabloid ở @sec:ytab-basis: cho $m_{rk}(U)$ là số các phần tử $\le k$ trong $r$ hàng đầu, và đặt $[U] \trianglerighteq [V]$ nếu $m_{rk}(U) \ge m_{rk}(V)$ với mọi $r, k$.

Cho $T$ là một trong các cách điền của ta, và $U = T \circ q$. Ở cột $c$ của $T$, $a_c(k)$ phần tử $\le k$ chiếm $a_c(k)$ ô trên cùng. Ở cột $c$ của $U$ chúng nằm ở đâu cũng được, nên nhiều nhất $\min(a_c(k), r)$ phần tử trong số đó nằm trong $r$ hàng đầu. Lấy tổng theo $c$, $m_{rk}(U) \le m_{rk}(T)$. Nếu dấu bằng xảy ra với mọi $r$ và $k$ thì mỗi cột của $U$ có các phần tử $\le k$ ở trên cùng, với mỗi $k$, nên cột đó tăng và $U = T$. Các phần tử của một cột của $T$ đôi một khác nhau, nên điều này chỉ xảy ra khi $q = 1$. Do đó $O_{[T]}$ xuất hiện trong $E_T$ với một hệ số khác không, và mọi $O_{[U]}$ khác trong $E_T$ có $[U] \triangleleft [T]$. Vì các hàng của $T$ tăng, $T$ được xác định bởi $[T]$. Bây giờ lập luận về tính độc lập trong @thm:ytab-standard-basis áp dụng được cho một $[T]$ cực đại trong một hệ thức $\sum b_T E_T = 0$.
:::

Một vectơ $v \in (S^\lambda)^{S_\mu}$ xác định đồng cấu $M^\mu \to S^\lambda$ gửi tabloid có các hàng $R_1, \dots, R_l$ tới $v$. Sai khác một phép lấy liên hợp, đây là các đồng cấu nửa chuẩn $S^\lambda \to M^\mu$ của James, và các $E_T$ cho một cơ sở của chúng.

Đây là **quy tắc Young**. Theo các nhận xét sau @def:ytab-kostka, nó làm mịn @prop:symr-triangular: số nguyên $m_{\mu\lambda}$ ở đó chính là $K_{\lambda\mu}$. Với $\mu = (2, 1, 1)$, các cách điền $1123$, $112|3$, $113|2$, $11|23$ và $11|2|3$ cho
$$ \xi^{(2, 1, 1)} = \chi^{(4)} + 2\chi^{(3, 1)} + \chi^{(2, 2)} + \chi^{(2, 1, 1)} , $$
như ở @sec:symr-tables. Với $\mu = (1^n)$, quy tắc Young nói rằng $\chi^\lambda$ xuất hiện $f^\lambda$ lần trong đặc trưng chính quy. Hàm Go `Kostka` của gói đếm các cách điền, và phép kiểm thử kiểm tra @eq:ytab-young-rule với $n \le 7$.

::: check chk:ytab-rules
1. Hãy thu hẹp $\chi^{(3, 2)}$ về $S_4$ bằng quy tắc rẽ nhánh, và so sánh các bậc.
2. Hãy tính $K_{(3, 2)(2, 2, 1)}$.
3. Những $\lambda \vdash 4$ nào thỏa mãn $K_{\lambda(2, 2)} \ne 0$? Hãy phân tích $\xi^{(2, 2)}$.
:::
