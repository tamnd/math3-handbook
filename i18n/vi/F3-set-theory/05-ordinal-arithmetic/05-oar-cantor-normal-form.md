---
title: Dạng chuẩn Cantor
source: content/F3-set-theory/05-ordinal-arithmetic/05-oar-cantor-normal-form.md
source_hash: "92f22db8"
translator: agent
reviewed_by: ""
---

Mỗi số tự nhiên có đúng một cách viết trong cơ số 10, và trong mỗi cơ số khác $b \ge 2$. Điều tương tự đúng với số thứ tự, với mọi cơ số là số thứ tự $b \ge 2$. Trong cơ số $\omega$ các chữ số là số tự nhiên, và cách viết đó là dạng chuẩn Cantor.

## Dạng chuẩn

::: definition def:oar-normal-form (Dạng chuẩn)
Cho $b \ge 2$ là một số thứ tự. Một *dạng chuẩn cơ số $b$* của một số thứ tự $\alpha$ là một biểu thức

$$
\alpha = b^{\beta_1} \cdot \gamma_1 + b^{\beta_2} \cdot \gamma_2 + \dots + b^{\beta_k} \cdot \gamma_k
$$ {#eq:oar-normal-form}

với $k \ge 0$, các số mũ $\beta_1 > \beta_2 > \dots > \beta_k$, và các chữ số $0 < \gamma_i < b$. Với $k = 0$ tổng là rỗng và $\alpha = 0$. Với $b = \omega$ các chữ số là các số tự nhiên $c_i > 0$, và biểu thức là **dạng chuẩn Cantor** của $\alpha$:

$$
\alpha = \omega^{\beta_1} \cdot c_1 + \dots + \omega^{\beta_k} \cdot c_k .
$$
:::

::: lean def:oar-normal-form
:::

Với một số tự nhiên $b$ và một số tự nhiên $\alpha$, các số mũ cũng là số tự nhiên, và dạng chuẩn cơ số $b$ là cách viết thông thường trong cơ số $b$, bỏ đi các chữ số $0$. Ví dụ $35 = 2^5 + 2^1 + 2^0$ trong cơ số 2.

Bổ đề đầu tiên chặn một dạng chuẩn bởi số hạng dẫn đầu của nó.

::: lemma lem:oar-normal-bound (Một dạng chuẩn nằm dưới lũy thừa tiếp theo của nó)
Nếu $\beta_1 > \dots > \beta_k$ và $0 < \gamma_i < b$, với $k \ge 1$, thì

$$
b^{\beta_1} \le b^{\beta_1} \cdot \gamma_1 + \dots + b^{\beta_k} \cdot \gamma_k < b^{\beta_1} \cdot (\gamma_1 + 1) \le b^{\beta_1 + 1} .
$$
:::

::: proof
Bất đẳng thức đầu đúng vì $\gamma_1 \ge 1$. Bất đẳng thức cuối đúng vì $\gamma_1 + 1 \le b$. Với bất đẳng thức ở giữa ta dùng quy nạp trên $k$. Với $k = 1$, số hạng $b^{\beta_1} \cdot \gamma_1$ nhỏ hơn $b^{\beta_1} \cdot \gamma_1 + b^{\beta_1} = b^{\beta_1} \cdot (\gamma_1 + 1)$. Với $k > 1$, phần đuôi $b^{\beta_2} \cdot \gamma_2 + \dots$ nhỏ hơn $b^{\beta_2 + 1} \le b^{\beta_1}$, theo giả thiết quy nạp. Cộng $b^{\beta_1} \cdot \gamma_1$ vào bên trái, và dùng phần 3 của @prop:oar-add-laws.
:::

::: lean lem:oar-normal-bound
:::

## Sự tồn tại và tính duy nhất

::: theorem thm:oar-cantor-normal-form (Dạng chuẩn Cantor)
Cho $b \ge 2$. Mỗi số thứ tự $\alpha$ có đúng một dạng chuẩn cơ số $b$. Nói riêng, mỗi số thứ tự $\alpha > 0$ có thể được viết theo đúng một cách dưới dạng

$$
\alpha = \omega^{\beta_1} \cdot c_1 + \dots + \omega^{\beta_k} \cdot c_k
$$

với $\beta_1 > \dots > \beta_k$ và các số tự nhiên $c_i > 0$.
:::

::: proof
*Sự tồn tại.* Ta dùng quy nạp trên $\alpha$. Với $\alpha = 0$ lấy $k = 0$. Cho $\alpha > 0$, và đặt $S = \{\beta : b^\beta \le \alpha\}$. Nó chứa $0$, và mỗi phần tử nhiều nhất là $\alpha$, theo phần 6 của @prop:oar-exp-laws. Đặt $\beta_1 = \sup S$. Theo phần 7 của @prop:oar-exp-laws, $b^{\beta_1} = \sup \{b^\beta : \beta \in S\} \le \alpha$, nên $\beta_1$ là phần tử lớn nhất của $S$. Chia theo @thm:oar-division:

$$
\alpha = b^{\beta_1} \cdot \gamma_1 + \rho , \qquad \rho < b^{\beta_1} .
$$

Ở đây $\gamma_1 > 0$, vì nếu không thì $\alpha = \rho < b^{\beta_1}$. Và $\gamma_1 < b$, vì nếu không thì $\alpha \ge b^{\beta_1} \cdot b = b^{\beta_1 + 1}$, và $\beta_1 + 1 \in S$. Giờ $\rho < b^{\beta_1} \le \alpha$, nên $\rho$ có một dạng chuẩn theo giả thiết quy nạp. Nếu $\rho > 0$, số mũ dẫn đầu $\beta_2$ của nó có $b^{\beta_2} \le \rho < b^{\beta_1}$, nên $\beta_2 < \beta_1$ theo phần 4 của @prop:oar-exp-laws. Đặt số hạng $b^{\beta_1} \cdot \gamma_1$ trước dạng chuẩn của $\rho$.

*Tính duy nhất.* Lại bằng quy nạp trên $\alpha$. Lấy một dạng chuẩn @eq:oar-normal-form của $\alpha > 0$. Theo @lem:oar-normal-bound, $b^{\beta_1} \le \alpha < b^{\beta_1 + 1}$, nên $\beta_1$ là $\beta$ lớn nhất với $b^\beta \le \alpha$. Phần đuôi $\rho = b^{\beta_2} \cdot \gamma_2 + \dots$ nhỏ hơn $b^{\beta_2 + 1} \le b^{\beta_1}$, nên $\alpha = b^{\beta_1} \cdot \gamma_1 + \rho$ là một phép chia $\alpha$ cho $b^{\beta_1}$, và $\gamma_1$ và $\rho$ là thương và số dư của @thm:oar-division. Vậy $\beta_1$, $\gamma_1$ và $\rho$ chỉ phụ thuộc vào $\alpha$. Vì $\rho < \alpha$, giả thiết quy nạp nói rằng $\rho$ chỉ có một dạng chuẩn.
:::

::: lean thm:oar-cantor-normal-form
:::

Chứng minh là một thuật toán, nếu bạn tính toán được với các số thứ tự liên quan: lấy lũy thừa lớn nhất $b^{\beta_1}$ nhiều nhất là $\alpha$, chia, và lặp lại với số dư. Với số tự nhiên trong cơ số 10, đây là cách thông thường để tìm các chữ số.

::: example ex:oar-normal-forms (Các dạng chuẩn)
1. $(\omega + 1) \cdot 2 = \omega \cdot 2 + 1 = \omega^1 \cdot 2 + \omega^0 \cdot 1$, theo @sec:oar-multiplication.
2. $\omega \cdot 3 + \omega^2 = \omega^2$: lũy thừa dẫn đầu của $\alpha = \omega \cdot 3 + \omega^2$ là $\omega^2$, thương khi chia cho $\omega^2$ là $1$, và số dư là $0$. Số hạng nhỏ ở bên trái bị hấp thụ.
3. $2^{\omega + 1} = 2^\omega \cdot 2 = \omega \cdot 2$. Trong cơ số 2 số thứ tự này là một số hạng duy nhất $2^{\omega + 1}$, và trong cơ số $\omega$ nó là $\omega \cdot 2$.
4. Số thứ tự $\omega^{\omega + 1} \cdot 2 + \omega^3 + 5$ ở dạng chuẩn Cantor. Các số mũ $\omega + 1$, $3$ và $0$ của nó cũng có dạng chuẩn: $\omega + 1 = \omega^1 + \omega^0$, $3 = \omega^0 \cdot 3$, và số mũ $1$ của $\omega^1$ là $\omega^0$.
:::

## Dạng chuẩn như cây

Phần 4 của ví dụ viết cả các số mũ ở dạng chuẩn, rồi các số mũ của chúng, và cứ thế. Kết quả là một cây, vẽ trong @fig:oar-cnf-tree. Mỗi nút là một số hạng $\omega^\beta \cdot c$; nó giữ hệ số $c$, và các con của nó là các số hạng của dạng chuẩn của $\beta$. Các lá là các số hạng $\omega^0 \cdot c = c$.

::: figure fig:oar-cnf-tree {fig=f3-oar-cnf-tree width=0.85}
Dạng chuẩn Cantor của $\omega^{\omega + 1} \cdot 2 + \omega^3 + 5$ dưới dạng một cây. Gốc có một con cho mỗi số hạng. Dưới một số hạng $\omega^\beta \cdot c$ treo các số hạng của dạng chuẩn của số mũ $\beta$. Một số hạng có số mũ $0$ là một lá.
:::

Các số mũ không nhất thiết nhỏ hơn $\alpha$. Phần 6 của @prop:oar-exp-laws cho $\beta_1 \le \omega^{\beta_1} \le \alpha$, nhưng đẳng thức có thể xảy ra: nếu $\omega^\varepsilon = \varepsilon$, thì dạng chuẩn của $\varepsilon$ là $\omega^\varepsilon$, và cây của nó không hữu hạn. Mục tiếp theo chỉ ra rằng điều này không xảy ra dưới số thứ tự $\varepsilon_0$.

::: check chk:oar-cantor-normal-form
1. Viết $\omega \cdot 2 + 3 + \omega$ và $(\omega^2 + 1) \cdot \omega$ ở dạng chuẩn Cantor.
2. Viết số tự nhiên $100$ ở dạng chuẩn cơ số $3$.
3. Viết $\omega^\omega$ ở dạng chuẩn cơ số $2$. (Dùng $2^\omega = \omega$.)
:::
