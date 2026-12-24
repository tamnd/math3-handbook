---
title: "Các trường sinh bởi căn của đơn vị"
source: content/T5-local-fields/07-ramification-groups/07-lrmg-cyclotomic.md
source_hash: "7ed3c68a"
translator: agent
reviewed_by: ""
---

Cho $p$ là một số nguyên tố, $\zeta$ là một căn của đơn vị có cấp $p^n$ với $n \geq 1$, và $L = \mathbb{Q}_p(\zeta)$. Theo @thm:lunr-cyclotomic, mở rộng $L/\mathbb{Q}_p$ phân nhánh hoàn toàn, $\mathcal{O}_L = \mathbb{Z}_p[\zeta]$, và $G = (\mathbb{Z}/p^n)^\times$. Với $0 \leq m \leq n$, đặt
$$ G(m) = \{a \in (\mathbb{Z}/p^n)^\times : a \equiv 1 \pmod{p^m}\} . $$ {#eq:lrmg-congruence-group}
Vậy $G(0) = G$ và $G(n) = 1$. Với $m > n$, ta cũng đặt $G(m) = 1$.

::: proposition prop:lrmg-cyclotomic (Các nhóm phân nhánh của các trường chia đường tròn) {lean="none: Mathlib không có các trường chia đường tròn p-adic"}
1. Cho $a \not\equiv 1 \pmod{p^n}$, và $p^m$ là lũy thừa lớn nhất của $p$ chia hết $a - 1$. Khi đó $i_G(\sigma_a) = p^m$.
2. Ta có $G_u = G$ khi $-1 \leq u \leq 0$. Khi $1 \leq m \leq n$ và $p^{m - 1} - 1 < u \leq p^m - 1$, ta có $G_u = G(m)$.
3. Ta có $\varphi_{L/\mathbb{Q}_p}(p^m - 1) = m$ với $0 \leq m \leq n$.
4. Với $v \geq 0$, ta có $G^v = G(\lceil v \rceil)$, trong đó $\lceil v \rceil$ là số nguyên nhỏ nhất $\geq v$.
:::

::: proof
*Phần 1.* Theo phần 1 của @prop:lrmg-lower, $i_G(\sigma_a) = v_L(\zeta^a - \zeta) = v_L(\zeta^{a - 1} - 1)$. Số $\zeta' = \zeta^{a - 1}$ là một căn của đơn vị có cấp $p^{n - m}$, và $n - m \geq 1$. Do đó $\zeta' - 1$ là một phần tử đơn trị hóa của $\mathbb{Q}_p(\zeta')$. Định giá $v_L$ của nó là chỉ số phân nhánh của $L/\mathbb{Q}_p(\zeta')$, tức là
$$ \frac{\varphi(p^n)}{\varphi(p^{n - m})} = \frac{p^{n - 1}(p - 1)}{p^{n - m - 1}(p - 1)} = p^m . $$

*Phần 2.* Điều kiện $\sigma_a \in G_u$ có nghĩa là $p^m \geq u + 1$, hoặc $a = 1$. Nếu $p^{m' - 1} < u + 1 \leq p^{m'}$ thì điều này có nghĩa là $m \geq m'$, tức là $a \in G(m')$.

*Phần 3.* Khoảng từ $p^{j - 1} - 1$ đến $p^j - 1$ có độ dài $\varphi(p^j)$. Trên khoảng đó, hệ số góc của $\varphi_{L/\mathbb{Q}_p}$ là $\frac{\lvert G(j) \rvert}{\lvert G \rvert} = \frac1{\varphi(p^j)}$. Do đó hàm này tăng thêm $1$ trên khoảng đó. Ta cộng các lượng này với $j = 1, \dots, m$.

*Phần 4.* Khi $v = 0$, ta có $G^0 = G_0 = G = G(0)$. Khi $m - 1 < v \leq m$ với $1 \leq m \leq n$, phần 3 cho $p^{m - 1} - 1 < \psi(v) \leq p^m - 1$. Do đó $G^v = G(m)$ theo phần 2. Khi $v > n$, ta có $G^v \subseteq G^n = 1$.
:::

Các điểm nhảy dưới tăng như các lũy thừa của $p$. Với $p$ lẻ, chúng là $p^m - 1$ với $0 \leq m < n$, và các điểm nhảy trên là $0, 1, \dots, n - 1$. Với $p = 2$, ta có $G(1) = G$, nên các điểm nhảy đầu tiên này không xuất hiện: các điểm nhảy dưới là $1, 3, 7, \dots, 2^{n - 1} - 1$, và các điểm nhảy trên là $1, 2, \dots, n - 1$. @fig:lrmg-cyclotomic minh họa trường hợp $p^n = 27$.

::: figure fig:lrmg-cyclotomic {fig=t5-lrmg-cyclotomic width=0.95}
Nhóm $(\mathbb{Z}/27)^\times$ với $18$ phần tử $a$. Các tập bên trong là $G(1)$, có $9$ phần tử, và $G(2) = \{1, 10, 19\}$. Các nhãn ghi những số $u \geq 0$ và $v \geq 0$ mà $G_u$ và $G^v$ bằng tập đó. Mọi điểm nhảy trên $0, 1, 2$ đều là số nguyên. Các điểm nhảy dưới là $0, 2, 8$.
:::

Số thứ tự theo cách đánh số trên không phụ thuộc vào $n$. Vì thế ta có thể chuyển qua giới hạn.

::: example ex:lrmg-infinite-tower (Mọi căn của đơn vị có cấp là lũy thừa của $p$)
Gọi $\Omega$ là hợp của mọi $\mathbb{Q}_p(\zeta_{p^n})$. Với mỗi $n$, một tự đẳng cấu $\sigma$ của $\Omega$ ứng với một số $a_n \in (\mathbb{Z}/p^n)^\times$, và $a_{n + 1} \equiv a_n \pmod{p^n}$. Do đó $\operatorname{Gal}(\Omega/\mathbb{Q}_p)$ là giới hạn ngược $\mathbb{Z}_p^\times$. Theo @cor:lrmg-infinite và phần 4 của mệnh đề, ta có
$$ \operatorname{Gal}(\Omega/\mathbb{Q}_p)^v = 1 + p^{\lceil v \rceil}\mathbb{Z}_p \quad (v > 0) , $$ {#eq:lrmg-tower-groups}
và nhóm này là $\mathbb{Z}_p^\times$ khi $v = 0$. Các điểm nhảy là các số $0, 1, 2, \dots$, không kể $0$ nếu $p = 2$. Vậy cách đánh số trên chính là lọc $U_{\mathbb{Q}_p}^{(m)}$ của nhóm các phần tử khả nghịch trong Chương 4. Số thứ tự trên đếm từng mức một, trong khi số thứ tự dưới của cùng nhóm đó là $p^m - 1$.
:::

Trong ví dụ này, nhóm Galois là nhóm các phần tử khả nghịch, và các dãy nhóm trùng nhau. Lý thuyết trường các lớp chứng minh điều này với mỗi trường địa phương $K$: nhóm $U_K$ các phần tử khả nghịch là nhóm quán tính của mở rộng abel lớn nhất của $K$, và $U_K^{(m)}$ ứng với nhóm có số thứ tự trên $m$. Đây là một chủ đề của T6. Mục tiếp theo chứng minh một kết quả đầu tiên theo hướng này.

::: check chk:lrmg-cyclotomic
1. Nêu các điểm nhảy dưới và các điểm nhảy trên của $\mathbb{Q}_5(\zeta_{25})$.
2. Tìm $i_G(\sigma_{-1})$ đối với $\mathbb{Q}_2(\zeta_{2^n})$ với $n \geq 2$. Khi $n = 3$, nhóm thương theo $\{1, \sigma_{-1}\}$ có điểm nhảy trên nào?
3. Nhóm $G^{5/2}$ của $\mathbb{Q}_3(\zeta_{81})$ là nhóm nào? Cho biết cấp của nó.
:::
