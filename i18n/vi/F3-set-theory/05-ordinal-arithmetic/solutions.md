---
title: Lời giải
source: content/F3-set-theory/05-ordinal-arithmetic/solutions.md
source_hash: "4fa8cec3"
translator: agent
reviewed_by: ""
---

## Đáp án phần tự kiểm tra

::: answer chk:oar-addition
1. $2 + \omega = \omega$, $\omega + 2$ đã ở dạng chuẩn, và $(\omega + 2) + \omega = \omega + (2 + \omega) = \omega \cdot 2$.
2. Ví dụ $\alpha = \omega + 1$ và $\beta = \omega + 2$: cả $\alpha + \omega$ và $\beta + \omega$ đều là $\omega \cdot 2$. Hai số thứ tự khác nhau bất kỳ $\omega \cdot n + k$ và $\omega \cdot n + k'$ với $n \ge 1$ cũng dùng được theo cùng cách.
3. Vẽ bản sao thứ nhất của $\omega$ tại các điểm $\tfrac{1}{2} \bigl( 1 - \tfrac{1}{n + 1} \bigr)$ trong $[0, \tfrac{1}{2})$ và bản sao thứ hai trong $[\tfrac{1}{2}, 1)$. Điểm $(1, 0)$, điểm đầu tiên của bản sao thứ hai, có toàn bộ bản sao thứ nhất ở dưới nó và không có điểm nào ngay dưới nó. Nó đại diện cho số thứ tự $\omega$.
:::

::: answer chk:oar-multiplication
1. $3 \cdot \omega = \omega$, $\omega \cdot 3 = \omega + \omega + \omega$, và $(\omega \cdot 3) \cdot \omega = \omega \cdot (3 \cdot \omega) = \omega \cdot \omega = \omega^2$.
2. $\omega \cdot (\omega + 2) = \omega \cdot \omega + \omega \cdot 2 = \omega^2 + \omega \cdot 2$.
3. $(\omega + 2) \cdot 3 = (\omega + 2) + (\omega + 2) + (\omega + 2)$. Mỗi $2 + \omega$ ở giữa là $\omega$, nên kết quả là $\omega \cdot 3 + 2$.
:::

::: answer chk:oar-exponentiation
1. $3^\omega = \sup_n 3^n = \omega$, $3^{\omega + 1} = 3^\omega \cdot 3 = \omega \cdot 3$, và $\omega^{1 + \omega} = \omega^\omega$, vì $1 + \omega = \omega$.
2. Hàm với $f(0) = 1$, $f(1) = 7$ và $f(2) = 4$, tức là $(k_0, k_1, k_2) = (1, 7, 4)$.
3. Theo phần 3 của @prop:oar-exp-laws, $(\omega^\omega)^\omega = \omega^{\omega \cdot \omega} = \omega^{\omega^2}$.
:::

::: answer chk:oar-division
1. $\omega \cdot 7 + 4 = \omega \cdot 2 \cdot 3 + (\omega + 4)$, nên $q = 3$ và $r = \omega + 4 < \omega \cdot 2$. Và $(\omega + 1) \cdot \omega^2 = (\omega + 1) \cdot \omega \cdot \omega = \omega^2 \cdot \omega = \omega^3$, nên $q = \omega^2$ và $r = 0$.
2. $\omega^2 - \omega = \omega^2$, vì $\omega + \omega^2 = \omega^2$. Và $(\omega^2 + \omega) - \omega^2 = \omega$.
3. Không: nếu $\xi < \omega^2$, thì $\xi + \omega < \omega^2$, và nếu $\xi \ge \omega^2$, thì $\xi + \omega > \omega^2$. Lại không: $\xi + 1$ là một số thứ tự kế tiếp, còn $\omega^2$ là một giới hạn.
:::

::: answer chk:oar-cantor-normal-form
1. $\omega \cdot 2 + 3 + \omega = \omega \cdot 2 + \omega = \omega \cdot 3$. Và $(\omega^2 + 1) \cdot \omega = \omega^{2 + 1} = \omega^3$, theo phần 3 của @lem:oar-normal-arith, hoặc trực tiếp là $\sup_n (\omega^2 \cdot n + 1)$.
2. $100 = 81 + 18 + 1 = 3^4 + 3^2 \cdot 2 + 1$.
3. $\omega^\omega = (2^\omega)^\omega = 2^{\omega \cdot \omega} = 2^{\omega^2}$, một số hạng với chữ số $1$.
:::

::: answer chk:oar-computing
1. $\omega^\omega \cdot 2 + 1 < \omega^{\omega + 1}$, vì các số mũ dẫn đầu là $\omega < \omega + 1$. Và $\omega^3 \cdot 5 + \omega > \omega^3 \cdot 5 + 7$, vì tại số hạng thứ hai $1 > 0$.
2. Số hạng $\omega \cdot 2 + 1$ bị hấp thụ: tổng là $\omega^3 + \omega^2 \cdot 4 + 3$. Với tích, $(\omega + 1)^2 = (\omega + 1) \cdot \omega + (\omega + 1) = \omega^2 + \omega + 1$, rồi $(\omega^2 + \omega + 1) \cdot (\omega + 1) = \omega^3 + \omega^2 + \omega + 1$.
3. Có: nó là một cây hữu hạn, nên nó nằm dưới $\varepsilon_0$ theo @prop:oar-epsilon-zero. Không: $\omega^{\varepsilon_0 + 1} = \varepsilon_0 \cdot \omega > \varepsilon_0 + 1$.
:::

::: answer chk:oar-goodstein
1. $100 = 3^4 + 3^2 \cdot 2 + 1$ và $4 = 3 + 1$, nên $100 = 3^{3 + 1} + 3^2 \cdot 2 + 1$. Khi đó $o_3(100) = \omega^{\omega + 1} + \omega^2 \cdot 2 + 1$ và $B_3(100) = 4^{4 + 1} + 4^2 \cdot 2 + 1 = 1057$.
2. $2 = 2^1$ được nâng thành $3$, nên $g_1 = 2$, rồi $g_2 = 1$ và $g_3 = 0$. Các số thứ tự là $\omega$, $2$, $1$, $0$.
3. $g_3 = 60 = 5^2 \cdot 2 + 5 \cdot 2$ được nâng thành $6^2 \cdot 2 + 6 \cdot 2 = 84$, nên $g_4 = 83 = 6^2 \cdot 2 + 6 + 5$. Một bản sao của số hạng $6$ đã trở thành chữ số $5 = 6 - 1$, và số thứ tự giảm từ $\omega^2 \cdot 2 + \omega \cdot 2$ xuống $\omega^2 \cdot 2 + \omega + 5$.
:::

## Lời giải các bài tập

::: solution exr:oar-compute-sums
1. $3 + \omega + 5 = \omega + 5$.
2. $\omega + 3 + \omega^2 = \omega^2$.
3. $(\omega + 1) + (\omega + 1) = \omega + (1 + \omega) + 1 = \omega \cdot 2 + 1$.
4. $2 \cdot \omega \cdot 3 = \omega \cdot 3$, vì $2 \cdot \omega = \omega$.
5. $\omega \cdot 2 \cdot \omega = \omega \cdot (2 \cdot \omega) = \omega^2$.
6. $(\omega \cdot 2 + 1) \cdot 2 = \omega \cdot 2 + 1 + \omega \cdot 2 + 1 = \omega \cdot 4 + 1$.
7. $(\omega + 5) \cdot \omega = \omega^2$, theo phần 3 của @lem:oar-normal-arith.
8. $\omega \cdot (\omega + 5) = \omega^2 + \omega \cdot 5$, theo luật phân phối bên trái.
:::

::: solution exr:oar-normal-forms
1. $\omega \cdot 3 + \omega^2 \cdot 2 + \omega^3 + 4 = \omega^3 + 4$, vì hai số hạng đầu bị hấp thụ. $(\omega^2 + \omega + 1) \cdot 3 = \omega^2 \cdot 3 + \omega + 1$, theo phần 2 của @lem:oar-normal-arith. $(\omega + 2)^2 = (\omega + 2) \cdot \omega + (\omega + 2) \cdot 2 = \omega^2 + \omega \cdot 2 + 2$. Và $\omega^{1 + \omega} = \omega^\omega$ bị hấp thụ bởi $\omega^{\omega + 1}$, nên biểu thức cuối là $\omega^{\omega + 1}$.
2. $2^{\omega + 3} = 2^\omega \cdot 2^3 = \omega \cdot 8$, và $2^{\omega \cdot 2 + 1} = (2^\omega)^2 \cdot 2 = \omega^2 \cdot 2$.
3. $\omega + 5 = 2^\omega + 2^2 + 2^0$.
:::

::: solution exr:oar-which-equalities
1. Sai: $1 + \omega = \omega \ne \omega + 1$.
2. Sai: $(1 + 1) \cdot \omega = \omega$, nhưng $1 \cdot \omega + 1 \cdot \omega = \omega \cdot 2$.
3. Đúng: phần 3 của @prop:oar-mul-laws.
4. Sai: $(2 \cdot 2)^\omega = 4^\omega = \omega$, nhưng $2^\omega \cdot 2^\omega = \omega^2$.
5. Đúng: phần 2 của @prop:oar-exp-laws.
6. Sai: $1 + \omega = 2 + \omega$.
7. Sai, với cùng ví dụ: $1 < 2$, nhưng $1 + \omega = 2 + \omega$.
8. Đúng: $\alpha^2 = \alpha^{1 + 1} = \alpha^1 \cdot \alpha = \alpha \cdot \alpha$.
:::

::: solution exr:oar-order-pictures
1. $\omega + 3$.
2. $3 + \omega = \omega$.
3. Sắp theo tọa độ thứ nhất trước, tập gồm $\omega$ khối $3$ phần tử, có kiểu $3 \cdot \omega = \omega$. Sắp theo tọa độ thứ hai trước, nó là $3$ bản sao của $\mathbb{N}$, có kiểu $\omega \cdot 3$.
4. Với mỗi $m$ các điểm $m - \tfrac{1}{n}$ lấp đầy $[m - 1, m)$ thành một bản sao của $\omega$, và các bản sao nối tiếp nhau. Kiểu là $\omega \cdot \omega = \omega^2$.
5. $\omega^3$, theo @prop:oar-mul-type áp dụng hai lần, hoặc theo @prop:oar-finite-support với $F(3, \omega)$.
6. Các hàm chỉ thị của các tập hữu hạn là tập $F(\omega, 2)$, với thứ tự @eq:oar-finite-support. Vậy kiểu là $2^\omega = \omega$ theo @prop:oar-finite-support. Nói cách khác, $A \mapsto \sum_{a \in A} 2^a$ là một đẳng cấu lên $\mathbb{N}$.
:::

::: solution exr:oar-left-cancellation
1. Nếu $\beta \ne \gamma$, chẳng hạn $\beta < \gamma$, thì $\alpha + \beta < \alpha + \gamma$ theo phần 3, nên $\alpha + \beta \ne \alpha + \gamma$. Với $\alpha > 0$, phần 4 của @prop:oar-mul-laws cho $\alpha \cdot \beta < \alpha \cdot \gamma$ theo cùng cách.
2. $\xi + \omega = \omega$ khi và chỉ khi $\xi < \omega$. Với $\xi = n$, tổng là $\sup_m (n + m) = \omega$. Với $\xi \ge \omega$, tổng ít nhất là $\omega + \omega > \omega$. Tiếp theo, $\xi \cdot \omega = \omega$ khi và chỉ khi $1 \le \xi < \omega$: $0 \cdot \omega = 0$, $n \cdot \omega = \sup_m n \cdot m = \omega$ với $n \ge 1$, và $\xi \cdot \omega \ge \omega \cdot \omega > \omega$ với $\xi \ge \omega$.
3. $1 + \omega = 2 + \omega$ và $1 \cdot \omega = 2 \cdot \omega$, với $1 \ne 2$.
:::

::: solution exr:oar-omega-plus-one-squared
1. $(\omega + 1)^2 = (\omega + 1) \cdot \omega + (\omega + 1) = \omega^2 + \omega + 1$, theo luật phân phối bên trái và phần 3 của @lem:oar-normal-arith. Nó nhỏ hơn $\omega^2 + \omega \cdot 2 + 1$: các số hạng thứ hai là $\omega < \omega \cdot 2$.
2. Theo cùng cách $(\omega + 1)^{n + 1} = (\omega + 1)^n \cdot \omega + (\omega + 1)^n = \omega^{n + 1} + (\omega + 1)^n$, nên bằng quy nạp $(\omega + 1)^n = \omega^n + \omega^{n - 1} + \dots + \omega + 1$. Theo @lem:oar-normal-bound, $\omega^n \le (\omega + 1)^n < \omega^{n + 1}$. Vì $\omega$ là một giới hạn, $(\omega + 1)^\omega = \sup_n (\omega + 1)^n$, và số này nằm giữa $\sup_n \omega^n = \omega^\omega$ và $\sup_n \omega^{n + 1} = \omega^\omega$.
3. $(\omega + 1)^{\omega + 1} = (\omega + 1)^\omega \cdot (\omega + 1) = \omega^\omega \cdot \omega + \omega^\omega = \omega^{\omega + 1} + \omega^\omega$.
:::

::: solution exr:oar-absorption
1. Vì $\omega^\gamma \le \beta$, phần 1 của @thm:oar-division cho $\beta = \omega^\gamma + \delta$. Khi đó $\alpha + \beta = (\alpha + \omega^\gamma) + \delta = \omega^\gamma + \delta = \beta$, theo tính kết hợp và @lem:oar-absorb.
2. Giả sử $\alpha \cdot \omega \le \beta$, và viết $\beta = \alpha \cdot \omega + \delta$. Khi đó $\alpha + \alpha \cdot \omega = \alpha \cdot (1 + \omega) = \alpha \cdot \omega$, nên $\alpha + \beta = \beta$. Ngược lại, cho $\alpha + \beta = \beta$. Khi đó $\alpha \cdot n + \beta = \beta$ với mỗi $n$, bằng quy nạp: $\alpha \cdot (n + 1) + \beta = \alpha \cdot n + (\alpha + \beta) = \alpha \cdot n + \beta$. Vậy $\alpha \cdot n \le \beta$ theo phần 6 của @prop:oar-add-laws, và $\alpha \cdot \omega = \sup_n \alpha \cdot n \le \beta$.
:::

::: solution exr:oar-two-to-omega
1. Vì $\omega$ là một giới hạn, $2^\omega = \sup_n 2^n$. Mỗi $2^n$ là một số tự nhiên, và $2^n \ge n$, nên cận trên nhỏ nhất là $\omega$. Cùng lập luận dùng được cho $n^\omega = \sup_m n^m$.
2. $2^{\omega + 1} = 2^\omega \cdot 2 = \omega \cdot 2$. $2^{\omega \cdot 2} = 2^{\omega + \omega} = 2^\omega \cdot 2^\omega = \omega^2$. $4^\omega = \omega$.
3. $(2^2)^\omega = 4^\omega = \omega$ và $2^{2 \cdot \omega} = 2^\omega = \omega$ bằng nhau, còn $2^{\omega \cdot 2} = \omega^2$ thì khác. Phần 3 của @prop:oar-exp-laws cho $(2^2)^\omega = 2^{2 \cdot \omega}$, với các thừa số theo thứ tự của các số mũ.
:::

::: solution exr:oar-no-right-division
1. Nếu $\xi < \omega$, thì $\xi + \omega = \omega$. Nếu $\xi \ge \omega \cdot 2$, thì $\xi + \omega > \omega \cdot 2$. Các số thứ tự $\xi$ với $\omega \le \xi < \omega \cdot 2$ là $\omega + n$, theo phép trừ bên trái, và $(\omega + n) + \omega = \omega + (n + \omega) = \omega \cdot 2$.
2. Với $\xi \ge 1$ có số mũ dẫn đầu $\beta_1$, phần 3 của @lem:oar-normal-arith cho $\xi \cdot \omega = \omega^{\beta_1 + 1}$. Nhưng $\omega^1 < \omega \cdot 2 < \omega^2$, và $\beta \mapsto \omega^\beta$ tăng ngặt, nên $\omega \cdot 2$ không là lũy thừa nào của $\omega$.
3. Nếu $q$ là một số tự nhiên, thì $q \cdot 2 + r$ cũng vậy. Nếu $q \ge \omega$, thì $q \cdot 2 + r \ge \omega \cdot 2 > \omega$, theo phần 6 của @prop:oar-mul-laws.
:::

::: solution exr:oar-compute-goodstein
1. Dãy của $2$ là $2, 2, 1, 0$, với các số thứ tự $\omega, 2, 1, 0$. Dãy của $3$ là $3, 3, 3, 2, 1, 0$, với các số thứ tự $\omega + 1, \omega, 3, 2, 1, 0$.
2. Các số hạng là $4, 26, 41, 60, 83, 109, 139, 173, 211, 253, 299, 348$. Trong cơ số $11$, $g_9 = 253 = 11^2 \cdot 2 + 11$, với số thứ tự $\omega^2 \cdot 2 + \omega$. Trong cơ số $12$, $g_{10} = 299 = 12^2 \cdot 2 + 11$, với số thứ tự $\omega^2 \cdot 2 + 11$. Chữ số cuối là $0$ tại $g_0 = 2^2$, $g_3 = 60$ và $g_9 = 253$. Sau mỗi số hạng này, số hạng tiếp theo lấy một bản sao của cơ số từ một số hạng cao hơn, và chữ số cuối bắt đầu lại từ cơ số trừ một.
3. Các số hạng là $5, 27, 255, 467, 775$. Các số thứ tự của chúng là $\omega^\omega + 1$, $\omega^\omega$, $\omega^3 \cdot 3 + \omega^2 \cdot 3 + \omega \cdot 3 + 3$, $\omega^3 \cdot 3 + \omega^2 \cdot 3 + \omega \cdot 3 + 2$ và $\omega^3 \cdot 3 + \omega^2 \cdot 3 + \omega \cdot 3 + 1$. Ví dụ $255 = 4^4 - 1 = 4^3 \cdot 3 + 4^2 \cdot 3 + 4 \cdot 3 + 3$.
:::

::: solution exr:oar-division-least
1. Vì $\beta \ge 1$, phần 6 của @prop:oar-mul-laws cho $\beta \cdot (\alpha + 1) \ge 1 \cdot (\alpha + 1) > \alpha$. Vậy tập các $\xi \le \alpha + 1$ với $\alpha < \beta \cdot \xi$ khác rỗng, và nó có một phần tử nhỏ nhất $\xi_0$, cũng là $\xi$ nhỏ nhất như thế trong tất cả.
2. $\beta \cdot 0 = 0 \le \alpha$, nên $\xi_0 \ne 0$. Nếu $\xi_0$ là một giới hạn, phần 8 của @prop:oar-mul-laws sẽ cho $\beta \cdot \xi_0 = \sup_{\xi < \xi_0} \beta \cdot \xi \le \alpha$, vì mỗi $\xi < \xi_0$ có $\beta \cdot \xi \le \alpha$.
3. Theo cách chọn $\xi_0$, $\beta \cdot q \le \alpha < \beta \cdot (q + 1) = \beta \cdot q + \beta$. Theo phần 1 của @thm:oar-division, $\alpha = \beta \cdot q + r$ với một $r$ nào đó. Nếu $r \ge \beta$, thì $\alpha \ge \beta \cdot q + \beta$, theo phần 3 của @prop:oar-add-laws. Vậy $r < \beta$.
:::

::: solution exr:oar-change-of-base
1. Theo các phần 2 và 3 của @prop:oar-exp-laws, $2^{\omega \cdot \eta + n} = (2^\omega)^\eta \cdot 2^n = \omega^\eta \cdot 2^n$.
2. Vì các $\delta_i$ giảm, các thương $\eta_i$ không tăng, nên các $\eta_i$ bằng nhau đứng cạnh nhau. Luật phân phối bên trái biến một nhóm $\omega^\eta \cdot 2^{n_1} + \dots + \omega^\eta \cdot 2^{n_j}$ thành $\omega^\eta \cdot (2^{n_1} + \dots + 2^{n_j})$. Hệ số là một số tự nhiên lớn hơn $0$, và các $\eta$ của các nhóm khác nhau giảm ngặt, nên kết quả là một dạng chuẩn.
3. Các số mũ chia thành $\omega \cdot (\omega + 3) + 1$, $\omega \cdot \omega + 4$, $\omega \cdot 1 + 2$ và $\omega \cdot 1 + 0$. Các số hạng là $\omega^{\omega + 3} \cdot 2$, $\omega^\omega \cdot 16$, $\omega \cdot 4$ và $\omega$. Vậy dạng chuẩn là $\omega^{\omega + 3} \cdot 2 + \omega^\omega \cdot 16 + \omega \cdot 5$.
4. Cho hai dạng chuẩn khác nhau. Khi đó một dạng là một phần đầu thực sự của dạng kia, hoặc chúng khác nhau lần đầu tại một chỉ số nào đó. Trong mỗi trường hợp @prop:oar-normal-compare nói rằng một số thứ tự nhỏ hơn số kia, nên chúng không bằng nhau.
:::

::: solution exr:oar-weak-goodstein
1. Đặt $b = k + 2$. Thay $b$ bằng $b + 1$ không đổi các chữ số, nên số thứ tự vẫn là $\sigma = \sum_i \omega^{e_i} \cdot d_i$. Trừ đi $1$ làm thay đổi số hạng cuối $(b + 1)^{e} \cdot d$. Nếu $e = 0$, chữ số $d$ giảm một, và số thứ tự cũng vậy. Nếu $e > 0$, số hạng trở thành $(b + 1)^e \cdot (d - 1) + b \cdot (b + 1)^{e - 1} + \dots + b \cdot (b + 1) + b$, với số thứ tự $\omega^e \cdot (d - 1) + \omega^{e - 1} \cdot b + \dots + b < \omega^e \cdot d$. Trong cả hai trường hợp số thứ tự giảm, và tất cả đều nằm dưới $\omega^\omega$. Một dãy giảm các số thứ tự là hữu hạn, nên có một $h_k$ bằng $0$.
2. Dãy là $4, 8, 9, 10, 11, 11, 11, 11, 11, 11, 11, 10, 9, \dots, 1, 0$, với các số thứ tự $\omega^2$, $\omega \cdot 2 + 2$, $\omega \cdot 2 + 1$, $\omega \cdot 2$, rồi $\omega + 5$ giảm xuống $\omega$ tại $h_9 = 11$ trong cơ số $11$, rồi $11, 10, \dots, 0$. Vậy $h_{21} = 0$.
3. Trong dãy yếu các số mũ $e_i$ không bao giờ thay đổi, nên các số thứ tự có số mũ là số tự nhiên và nằm dưới $\omega^\omega$. Trong dãy di truyền các số mũ cũng được nâng cơ số, và đến lượt chúng trở thành các số thứ tự. Các tháp có chiều cao bất kỳ đều xuất hiện, chẳng hạn số thứ tự $e_n$ của số $2^{2^{\cdot^{\cdot^{2}}}}$, nên cần toàn bộ $\varepsilon_0$.
:::

::: solution exr:oar-epsilon-countable
1. Tập $\alpha \oplus \beta$ là hợp của hai tập đếm được, và $\alpha \otimes \beta$ là tích của hai tập đếm được. Cả hai đều đếm được, theo F1.
2. Một hàm trong $F(\beta, \alpha)$ được cho bởi tập hữu hạn các cặp $(x, f(x))$ với $f(x) \ne 0$, một tập con hữu hạn của tập đếm được $\beta \times \alpha$. Các tập con hữu hạn của một tập đếm được tạo thành một tập đếm được. Vậy $\alpha^\beta$ đếm được theo @prop:oar-finite-support.
3. $e_0 = \omega$ đếm được, và $e_{n + 1} = \omega^{e_n}$ đếm được theo phần 2 và quy nạp.
4. Định nghĩa một xâu $s(\alpha)$ với $\alpha < \varepsilon_0$ bằng đệ quy: $s(0)$ là ký hiệu $0$, và với $\alpha$ ở dạng chuẩn, $s(\alpha)$ là xâu $(s(\beta_1), c_1; \dots; s(\beta_k), c_k)$, với mỗi $c_i$ viết trong hệ thập phân. Phép đệ quy có nghĩa, vì $\beta_i < \alpha$ theo @prop:oar-epsilon-zero. Theo tính duy nhất trong @thm:oar-cantor-normal-form và quy nạp, $s$ là đơn ánh. Các xâu trên một bảng chữ cái hữu hạn có thể được liệt kê theo độ dài rồi theo thứ tự từ điển, nên chúng tạo thành một tập đếm được, mà không cần phép chọn nào. Riêng phần 3 không cho điều này, vì một hợp đếm được các tập đếm được nói chung cần tiên đề chọn đếm được (Chương 7).
:::

::: solution exr:oar-normal-product
1. Các số hạng $\omega^{\beta_1 + \beta'_i} \cdot c'_i$ với $\beta'_i > 0$ có số mũ giảm ngặt, theo phần 3 của @prop:oar-add-laws, và tất cả đều lớn hơn $\beta_1 = \beta_1 + 0$. Một số hạng cuối $\alpha \cdot c'_m$ là $\omega^{\beta_1} \cdot (c_1 c'_m) + \rho$, có các số mũ nhiều nhất là $\beta_1$. Vậy các số hạng ở dạng chuẩn như đã viết, và số mũ dẫn đầu là $\beta_1 + \beta'_1$. Khi $\alpha'$ là một số tự nhiên, số mũ này là $\beta_1 + 0$.
2. Bằng quy nạp: $\alpha^{n + 1} = \alpha^n \cdot \alpha$ có số mũ dẫn đầu $\beta_1 \cdot n + \beta_1 = \beta_1 \cdot (n + 1)$.
3. Nếu $\alpha \ge \omega$, thì $\beta_1 \ge 1$. Theo phần 2 và @lem:oar-normal-bound, $\omega^{\beta_1 \cdot n} \le \alpha^n < \omega^{\beta_1 \cdot n + 1} \le \omega^{\beta_1 \cdot (n + 1)}$. Lấy cận trên nhỏ nhất, $\alpha^\omega = \sup_n \omega^{\beta_1 \cdot n} = \omega^{\beta_1 \cdot \omega}$, theo phần 7 của @prop:oar-exp-laws và phần 8 của @prop:oar-mul-laws. Vậy $(\omega^2 + 1)^\omega = \omega^{2 \cdot \omega} = \omega^\omega$ và $(\omega^\omega + \omega)^\omega = \omega^{\omega \cdot \omega} = \omega^{\omega^2}$.
:::

::: solution exr:oar-cantor-paper
Phác thảo. Cantor định nghĩa tổng và tích của các số thứ tự thông qua tổng và tích của các tập được sắp thứ tự tốt [@cantor1897], mà ông đã định nghĩa cho các kiểu thứ tự năm 1895 [@cantor1895]. Tổng là tập thứ nhất theo sau bởi tập thứ hai, như trong @def:oar-ordered-sum. Trong bài báo này ông viết số bị nhân ở bên trái và số nhân ở bên phải, như ta làm, nên $\omega \cdot 2$ là $\omega$ lấy hai lần. Công trình trước đó năm 1883 của ông dùng thứ tự ngược lại. Các mục của ông về lũy thừa và dạng chuẩn bàn về các số của lớp số thứ hai, các số thứ tự đếm được, và mục 19 viết mỗi số như vậy trong cơ số $\omega$, như trong @thm:oar-cantor-normal-form. Mục 20 bàn về các số epsilon, các nghiệm của $\omega^\xi = \xi$, và số nhỏ nhất trong chúng, $\varepsilon_0$. Lý thuyết của ta bao quát mọi số thứ tự, không chỉ các số đếm được, vì phép đệ quy siêu hạn (Chương 4) định nghĩa các phép toán cho tất cả chúng cùng một lúc.
:::

::: solution exr:oar-goodstein-paper
Phác thảo, theo Rathjen [@rathjen2015]. Định lý số thứ tự hạn chế nói rằng mỗi dãy giảm ngặt các số thứ tự dưới $\varepsilon_0$ là hữu hạn. Goodstein chứng minh nó tương đương với một phát biểu về số tự nhiên [@goodstein1944]: rằng các dãy được xây dựng bằng các phép đổi cơ số trong biểu diễn di truyền và bằng phép trừ đều đạt tới $0$. Các dãy của @def:oar-goodstein thuộc loại này. Chứng minh của @thm:oar-goodstein là chiều từ số thứ tự sang số tự nhiên: một dãy không đạt tới $0$ sẽ cho một dãy giảm vô hạn dưới $\varepsilon_0$. Gentzen đã chứng minh tính nhất quán của số học Peano bằng quy nạp siêu hạn tới $\varepsilon_0$ [@gentzen1936], nên một dạng của phép quy nạp này chỉ nói về số tự nhiên là đáng quan tâm. Ban đầu Goodstein đặt tên bài báo của mình theo định lý của Gentzen.
:::

::: solution exr:oar-kirby-paris
Phác thảo. Kirby và Paris chứng minh rằng phát biểu “mỗi dãy Goodstein đều đạt tới 0” có thể phát biểu trong số học Peano nhưng không chứng minh được trong đó [@kirby1982]. Chứng minh của họ dùng các mô hình không chuẩn của số học. Trong trò chơi hydra, một người chơi chặt các đầu khỏi một cây hữu hạn, và cây mọc thêm các đầu mới sau mỗi lần chặt. Mỗi cây đại diện cho một số thứ tự dưới $\varepsilon_0$, và mỗi lần chặt làm nó giảm, nên mỗi ván chơi đều kết thúc. Kirby và Paris chứng tỏ rằng sự kiện này cũng không chứng minh được trong số học Peano. Không có mâu thuẫn với @thm:oar-goodstein: chứng minh của ta làm việc trong ZF, lý thuyết chứng minh được thứ tự tốt của $\varepsilon_0$ và do đó chứng minh được nhiều hơn số học Peano.
:::
