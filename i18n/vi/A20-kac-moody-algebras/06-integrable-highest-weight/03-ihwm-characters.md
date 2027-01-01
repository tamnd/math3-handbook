---
title: "Đặc trưng"
source: content/A20-kac-moody-algebras/06-integrable-highest-weight/03-ihwm-characters.md
source_hash: "87923b5a"
translator: agent
reviewed_by: ""
---

Đặc trưng của một môđun thuộc $\mathcal{O}$ là một tổng hình thức trên các trọng của nó. Ta tính nó cho $M(\Lambda)$, và ta đếm số lần mỗi $L(\mu)$ xuất hiện trong một môđun, xuống đến một trọng cố định.

## Tổng hình thức

Cho $\mathcal{E}$ là tập các tổng hình thức $c = \sum_{\lambda \in \mathfrak{h}^*} c_\lambda e^\lambda$ với các hệ số nguyên $c_\lambda$ sao cho giá $\{\lambda : c_\lambda \ne 0\}$ nằm trong một hợp hữu hạn của các nón $D(\lambda_1) \cup \dots \cup D(\lambda_s)$. Ở đây $e^\lambda$ là một ký hiệu, một ký hiệu cho mỗi $\lambda$, với $e^\lambda e^\mu = e^{\lambda + \mu}$ và $e^0 = 1$. Tích là
$$ \Big(\sum_\lambda a_\lambda e^\lambda\Big)\Big(\sum_\mu b_\mu e^\mu\Big) = \sum_\nu \Big(\sum_{\lambda + \mu = \nu} a_\lambda b_\mu\Big) e^\nu . $$
Tổng bên trong là hữu hạn: nếu $\lambda \le \lambda_j$ và $\mu \le \mu_k$, thì $\lambda_j - \lambda$ và $\mu_k - \mu$ nằm trong $Q_+$ với tổng cố định $\lambda_j + \mu_k - \nu$. Tích có giá nằm trong các nón $D(\lambda_j + \mu_k)$, nên $\mathcal{E}$ là một vành giao hoán.

Các phần tử của $\mathcal{E}$ không phải là hàm, và ta không tính giá trị của chúng. Chương 10 biến một số phần tử trong chúng thành các hàm tại những nơi các tổng hội tụ.

::: definition def:ihwm-character (Đặc trưng của một môđun thuộc $\mathcal{O}$) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
[[formal-character|Đặc trưng hình thức]] của một môđun $V$ thuộc $\mathcal{O}$ là
$$ \operatorname{ch} V = \sum_{\lambda} (\dim V_\lambda)\, e^\lambda \in \mathcal{E} . $$
:::

Với một môđun có chiều hữu hạn trên một đại số nửa đơn, đây là đặc trưng của @def:wchf-formal-character. Nếu $U \subseteq V$ là một môđun con, thì $\dim V_\lambda = \dim U_\lambda + \dim (V/U)_\lambda$ với mỗi $\lambda$ theo @lem:kmal-weight-parts, nên $\operatorname{ch} V = \operatorname{ch} U + \operatorname{ch} V/U$.

*Tích vô hạn.* Cho $x_t = 1 + y_t$ ($t \in T$) với mỗi $y_t$ có giá nằm trong $-(Q_+ \setminus \{0\})$, và giả sử rằng với mỗi $\gamma \in Q_+$ chỉ có hữu hạn $y_t$ có một số hạng $e^{-\beta}$ với $\beta \le \gamma$. Khi đó $\prod_t x_t$ được xác định: hệ số của $e^{-\gamma}$ trong nó là hệ số đó trong tích hữu hạn của các $x_t$ này, vì các nhân tử còn lại không làm thay đổi hệ số đó.

Với $\alpha \in Q_+ \setminus \{0\}$, $1 - e^{-\alpha}$ có nghịch đảo $\sum_{k \ge 0} e^{-k\alpha}$, và chỉ có hữu hạn nghiệm dương $\le \gamma$. Vậy tích trong phát biểu tiếp theo được xác định. Số mũ $\operatorname{mult}\alpha = \dim \mathfrak{g}_\alpha$ của nó bằng $1$ với một nghiệm thực (@prop:rirt-real), nhưng với một nghiệm ảo nó có thể lớn hơn.

Ta viết $K(\beta)$ cho số cách viết $\beta \in Q_+$ thành một tổng của các nghiệm dương, không kể thứ tự, trong đó mỗi nghiệm $\alpha$ có $\operatorname{mult}\alpha$ loại. Đây là [[kostant-partition-function|hàm phân hoạch Kostant]] của A9, có tính đến các bội.

::: proposition prop:ihwm-verma-character (Đặc trưng của một môđun Verma) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Với mỗi $\Lambda \in \mathfrak{h}^*$,
$$ \operatorname{ch} M(\Lambda) = e^\Lambda \prod_{\alpha \in \Delta_+} (1 - e^{-\alpha})^{-\operatorname{mult}\alpha} = \sum_{\beta \in Q_+} K(\beta)\, e^{\Lambda - \beta} . $$ {#eq:ihwm-verma-character}
:::

::: proof
Sắp thứ tự một cơ sở của $\mathfrak{n}_-$ gồm các cơ sở của các $\mathfrak{g}_{-\alpha}$. Theo @thm:pbw-theorem và phần 1 của @prop:ihwm-verma, các vectơ $y_1^{k_1} \cdots y_r^{k_r} v_\Lambda$ tạo thành một cơ sở của $M(\Lambda)$, và với $y_j \in \mathfrak{g}_{-\beta_j}$ vectơ này có trọng $\Lambda - \sum_j k_j \beta_j$. Vậy $\dim M(\Lambda)_{\Lambda - \beta}$ đếm các cách chọn $k_j \ge 0$ với $\sum_j k_j \beta_j = \beta$. Số này là $K(\beta)$, vì $\alpha$ có $\operatorname{mult}\alpha$ vectơ cơ sở.

Hệ số của $e^{-\beta}$ trong $\prod_\alpha \prod_{s=1}^{\operatorname{mult}\alpha} \big(\sum_{k \ge 0} e^{-k\alpha}\big)$ đếm cùng các cách chọn đó: một số $k$ cho mỗi cặp $(\alpha, s)$. Vậy hai vế của @eq:ihwm-verma-character bằng nhau.
:::

::: example ex:ihwm-kostant-affine (Hàm $K$ cho $\widehat{\mathfrak{sl}}_2$)
Với $\widehat{\mathfrak{sl}}_2$, các nghiệm dương có chiều cao không quá $6$ là các $\alpha_1 + n\delta$, $-\alpha_1 + (n + 1)\delta$ và $(n + 1)\delta$ ($n \ge 0$) có chiều cao không quá $6$, mỗi nghiệm có bội $1$, như chương trình của @sec:kmal-examples tìm ra. Bảng cho $K(a, b)$ với $\beta = a\alpha_0 + b\alpha_1$. Chẳng hạn $\alpha_0 + 3\alpha_1$ bằng $\alpha_0 + 3 \cdot \alpha_1$, $\delta + 2 \cdot \alpha_1$ hoặc $(\alpha_1 + \delta) + \alpha_1$, nên $K(1, 3) = 3$.

| $K(a, b)$ | $b = 0$ | $b = 1$ | $b = 2$ | $b = 3$ |
| --- | --- | --- | --- | --- |
| $a = 0$ | 1 | 1 | 1 | 1 |
| $a = 1$ | 1 | 2 | 3 | 3 |
| $a = 2$ | 1 | 3 | 6 | 8 |
| $a = 3$ | 1 | 3 | 8 | 14 |
:::

## Các nhân tử xuống đến một trọng

Một môđun thuộc $\mathcal{O}$ không nhất thiết có một dãy hợp thành (@exr:ihwm-no-composition), nhưng xuống đến một trọng cố định nó có một bộ lọc tốt.

::: lemma lem:ihwm-local-series (Dãy hợp thành địa phương) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Cho $V$ thuộc $\mathcal{O}$ và $\lambda \in \mathfrak{h}^*$.

1. Có các môđun con $0 = V_0 \subseteq V_1 \subseteq \dots \subseteq V_t = V$ và một tập $J \subseteq \{1, \dots, t\}$ sao cho $V_j / V_{j-1} \cong L(\mu_j)$ với $\mu_j \ge \lambda$ khi $j \in J$, và $(V_j / V_{j-1})_\mu = 0$ với mọi $\mu \ge \lambda$ khi $j \notin J$.
2. Với $\mu \ge \lambda$, số các $j \in J$ với $\mu_j = \mu$ chỉ phụ thuộc vào $V$ và $\mu$, không phụ thuộc vào bộ lọc và không phụ thuộc vào $\lambda$. Ta gọi số đó là *bội* $[V : L(\mu)]$.
3. $\dim V_\nu = \sum_\mu [V : L(\mu)] \dim L(\mu)_\nu$ với mỗi $\nu$, và chỉ có hữu hạn số hạng khác không. Vậy $\operatorname{ch} V = \sum_\mu [V : L(\mu)] \operatorname{ch} L(\mu)$, một tổng hữu hạn ở mỗi hệ số.
4. Nếu $U \subseteq V$ là một môđun con, thì $[V : L(\mu)] = [U : L(\mu)] + [V/U : L(\mu)]$ với mỗi $\mu$.
:::

::: proof
*Phần 1.* Cho $a(V) = \sum_{\mu \ge \lambda} \dim V_\mu$. Số này hữu hạn, vì chỉ có hữu hạn trọng $\ge \lambda$, như trong chứng minh phần 3 của @prop:ihwm-verma. Ta quy nạp theo $a(V)$. Nếu $a(V) = 0$, lấy $t = 1$ và $J = \emptyset$.

Cho $a(V) > 0$. Chọn một trọng $\mu \ge \lambda$ của $V$ cực đại đối với thứ tự, và $u \ne 0$ trong $V_\mu$; như ở đó, $u$ là một vectơ trọng cao nhất. Cho $U = U(\mathfrak{g})u$, với môđun con thực sự lớn nhất $U'$, nên $U/U' \cong L(\mu)$ theo @prop:ihwm-verma. Vì $U'_\mu = 0$ và $U_\mu = \mathbb{C}u$, ta có $a(U') < a(U) \le a(V)$ và $a(V/U) = a(V) - a(U) < a(V)$. Theo giả thiết quy nạp, $U'$ và $V/U$ có các bộ lọc như vậy. Đặt bộ lọc của $U'$ trước, sau đó là $U$, rồi đến nghịch ảnh của bộ lọc của $V/U$, và thêm chỉ số của $U/U'$ vào $J$.

*Phần 2.* Cố định một bộ lọc cho $\lambda$, và cho $n_\mu$ là số các $j \in J$ với $\mu_j = \mu$. Với mỗi trọng $\nu \ge \lambda$ các số chiều cộng lại dọc theo bộ lọc, và các nhân tử với $j \notin J$ cho $0$. Vậy
$$ \dim V_\nu = \sum_{\mu \ge \nu} n_\mu \dim L(\mu)_\nu \qquad (\nu \ge \lambda) . $$
Vì $\dim L(\mu)_\mu = 1$, phương trình cho $\nu$ cho $n_\nu = \dim V_\nu - \sum_{\mu > \nu} n_\mu \dim L(\mu)_\nu$. Đi xuống từ các trọng cực đại đối với thứ tự, điều này xác định mọi $n_\mu$ qua các số chiều của các $V_\nu$.

Nếu $\lambda' \le \lambda$, thì một bộ lọc cho $\lambda'$ là một bộ lọc cho $\lambda$ sau khi ta bỏ khỏi $J$ mỗi $j$ với $\mu_j \not\ge \lambda$. Vậy $\lambda$ và $\lambda'$ cho cùng các $n_\mu$. Hai trọng $\lambda_1, \lambda_2 \le \mu$ có cận dưới chung $\lambda_1 + \lambda_2 - \mu$, nên chúng cũng cho cùng $n_\mu$.

*Phần 3.* Lấy $\lambda = \nu$ trong công thức của phần 2. Một số hạng với $[V : L(\mu)] \ne 0$ có $V_\mu \ne 0$ và $\mu \ge \nu$, nên chỉ có hữu hạn số hạng như vậy.

*Phần 4.* Lấy $\lambda = \mu$. Một bộ lọc của $U$ như trong phần 1, tiếp theo là các nghịch ảnh trong $V$ của các số hạng của một bộ lọc như vậy của $V/U$, là một bộ lọc của $V$. Các nhân tử của nó là các nhân tử của $U$ và các nhân tử của $V/U$, nên theo phần 2 các số cộng lại.
:::

::: example ex:ihwm-local-affine (Các nhân tử đầu tiên của $M(\Lambda_0)$)
Lấy $V = M(\Lambda_0)$ cho $\widehat{\mathfrak{sl}}_2$ và $\lambda = \Lambda_0 - 2\delta$, bậc $(2, 2)$. Chương trình của ta tìm ra ba nhân tử, $L(\Lambda_0)$, $L(\Lambda_0 - \alpha_1)$ và $L(\Lambda_0 - 2\alpha_0)$, mỗi nhân tử một lần, từ các vectơ của @ex:ihwm-verma-affine. Ở bậc $(2, 2)$ chúng có các số chiều $2$, $3$ và $1$, với tổng $6 = K(2, 2)$. @fig:ihwm-local-series cho thấy các trọng cao nhất của ba nhân tử.
:::

::: figure fig:ihwm-local-series {fig=a20-ihwm-local-series width=0.8}
Các bậc $(a, b)$ với $a, b \le 2$ của $M(\Lambda_0)$ cho $\widehat{\mathfrak{sl}}_2$, với các số $K(a, b) = \dim M(\Lambda_0)_{\Lambda_0 - (a, b)}$. Ba hình vuông đánh dấu các trọng cao nhất của các nhân tử $L(\Lambda_0)$, $L(\Lambda_0 - \alpha_1)$ và $L(\Lambda_0 - 2\alpha_0)$ của @lem:ihwm-local-series. Mỗi số là tổng các số chiều của ba nhân tử ở bậc đó.
:::

::: pitfall pit:ihwm-multiplicity (Hai nghĩa của bội)
Bội $\dim V_\mu$ của một trọng và bội $[V : L(\mu)]$ của một nhân tử là các số khác nhau. Trong @ex:ihwm-local-affine trọng $\Lambda_0 - 2\delta$ có bội $6$ trong $M(\Lambda_0)$, nhưng $[M(\Lambda_0) : L(\Lambda_0 - 2\delta)] = 0$.
:::

::: check chk:ihwm-characters

1. Tính $(1 - e^{-\alpha_1})^{-1}(1 - e^{-\alpha_0})^{-1}$ đến các số hạng $e^{-\beta}$ với $\operatorname{ht}\beta \le 2$, và so sánh với bảng của @ex:ihwm-kostant-affine.
2. Vì sao $\prod_{n \ge 1} (1 + e^{-\alpha_1 + n\delta})$ không phải là một phần tử của $\mathcal{E}$?
:::
