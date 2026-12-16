---
title: Nguyên lý phản chiếu
source: content/F3-set-theory/10-cumulative-hierarchy/06-cum-reflection.md
source_hash: "42cd513a"
translator: agent
reviewed_by: ""
---

ZFC không thể chứng minh rằng một tầng $V_\alpha$ nào đó là một mô hình của toàn bộ ZFC, trừ khi ZFC mâu thuẫn, theo lập luận của Mục 10.5. Nhưng mỗi phát biểu riêng lẻ đúng trong $V$ thì đúng trong nhiều tầng. Đây là **nguyên lý phản chiếu**, và bây giờ ta phát biểu nó một cách chính xác.

::: definition def:cum-reflects (Một lớp phản chiếu một công thức)
Cho $M$ là một lớp và cho $\varphi(x_1, \dots, x_n)$ là một công thức. Lớp $M$ *phản chiếu* $\varphi$ nếu, với mọi $a_1, \dots, a_n \in M$,
$$
\varphi^M(a_1, \dots, a_n) \iff \varphi(a_1, \dots, a_n) .
$$ {#eq:cum-reflects}
:::

Vậy $M$ phản chiếu $\varphi$ khi $\varphi$ có cùng giá trị chân lý trong $M$ như trong $V$, với mỗi cách chọn các tham số trong $M$. Một lớp bắc cầu phản chiếu mỗi công thức có mọi lượng từ đều bị chặn, như $\exists y \in x$. Ví dụ, mỗi $V_\alpha$ phản chiếu “$x \subseteq y$” và “$x$ bắc cầu”. Tầng $V_{\omega + 1}$ không phản chiếu “$x$ có một tập lũy thừa”: công thức này đúng với $\omega$ trong $V$, nhưng $\mathcal{P}(\omega)$ không thuộc $V_{\omega + 1}$.

::: theorem thm:cum-reflection (Nguyên lý phản chiếu)
Cho $\varphi_1, \dots, \varphi_k$ là các công thức. Với mỗi số thứ tự $\beta$ có một số thứ tự giới hạn $\alpha > \beta$ sao cho $V_\alpha$ phản chiếu mỗi $\varphi_i$.
:::

Đây là một sơ đồ: một định lý của ZF cho mỗi danh sách hữu hạn các công thức. Nó không phải là một phát biểu duy nhất về mọi công thức, và @cor:cum-not-finite chỉ ra rằng nó không thể là như thế.

::: proof
Ta có thể thêm vào danh sách mọi công thức con của các $\varphi_i$, và ta có thể viết $\forall$ thành $\neg \exists \neg$. Vậy danh sách đóng với công thức con, và lượng từ duy nhất của nó là $\exists$.

Với mỗi công thức $\exists y\, \psi(\bar x, y)$ trong danh sách và mỗi bộ $\bar x$, đặt $f_\psi(\bar x)$ là số thứ tự $\gamma$ nhỏ nhất sao cho, nếu có $y$ thỏa $\psi(\bar x, y)$, thì có $y \in V_\gamma$ thỏa nó. Nó tồn tại theo @thm:cum-foundation-hierarchy. Với một số thứ tự $\delta$, đặt $g(\delta)$ là số thứ tự nhỏ nhất lớn hơn $\delta$ và lớn hơn $f_\psi(\bar x)$ với mỗi $\psi$ trong danh sách và mỗi bộ $\bar x$ lấy từ $V_\delta$. Nó tồn tại theo tiên đề thay thế, vì $V_\delta$ là một tập. Đặt $\beta_0 = \beta$ và $\beta_{m+1} = g(\beta_m)$, và đặt $\alpha = \sup_m \beta_m$. Khi đó $\alpha > \beta$ là một số thứ tự giới hạn.

Tầng $V_\alpha$ có tính chất khép kín sau: nếu $\bar x \in V_\alpha$ và có $y$ thỏa $\psi(\bar x, y)$ thì có $y \in V_\alpha$ thỏa nó. Thật vậy $\bar x$ nằm trong một $V_{\beta_m}$ nào đó, và một nhân chứng nằm trong $V_{\beta_{m+1}} \subseteq V_\alpha$.

Bây giờ ta chứng minh @eq:cum-reflects bằng quy nạp theo các công thức của danh sách. Các công thức nguyên tử có cùng nghĩa trong $V_\alpha$ và trong $V$, và các bước cho $\neg$ và $\wedge$ là trực tiếp. Cho $\varphi = \exists y\, \psi$, với $\bar x \in V_\alpha$. Nếu $\varphi^{V_\alpha}(\bar x)$ thì có $y \in V_\alpha$ thỏa $\psi^{V_\alpha}(\bar x, y)$, nên $\psi(\bar x, y)$ theo quy nạp, và $\varphi(\bar x)$. Nếu $\varphi(\bar x)$ thì theo tính chất khép kín có $y \in V_\alpha$ thỏa $\psi(\bar x, y)$, nên $\psi^{V_\alpha}(\bar x, y)$ theo quy nạp, và $\varphi^{V_\alpha}(\bar x)$.
:::

Chứng minh cho nhiều hơn một $\alpha$. Mỗi số thứ tự giới hạn $\alpha$ với $g(\delta) < \alpha$ với mọi $\delta < \alpha$ có tính chất khép kín. Các $\alpha$ này tạo thành một lớp đóng và không bị chặn trong các số thứ tự, giống các tập club của Chương 9. @fig:cum-reflection vẽ một club các tầng như thế.

::: figure fig:cum-reflection {fig=f3-cum-reflection width=0.85}
Một công thức $\varphi$ được phản chiếu tại một club các tầng. Các số thứ tự chạy sang phải. Mỗi dãy $\beta_0 < \beta_1 < \beta_2 < \dots$ của chứng minh leo tới một giới hạn $\alpha$, được tô màu, và $V_\alpha$ phản chiếu $\varphi$. Các giới hạn của những tầng như thế cũng phản chiếu $\varphi$.
:::

::: corollary cor:cum-not-finite (ZFC không có tập tiên đề hữu hạn)
Nếu ZFC phi mâu thuẫn thì không có danh sách hữu hạn các định lý của ZFC nào chứng minh được mọi tiên đề của ZFC.
:::

::: proof
Giả sử $\sigma$ là hội của một danh sách hữu hạn các định lý của ZFC, và $\sigma$ chứng minh được mỗi tiên đề của ZFC. Áp dụng @thm:cum-reflection cho $\sigma$: ZFC chứng minh được rằng một $V_\alpha$ nào đó phản chiếu $\sigma$. Vì $\sigma$ đúng, ZFC chứng minh được rằng $\sigma$ đúng trong $V_\alpha$. Một mô hình của $\sigma$ là một mô hình của ZFC, và ZFC chứng minh được sự kiện này. Vậy ZFC chứng minh được rằng tập $V_\alpha$ là một mô hình của ZFC, và do đó ZFC phi mâu thuẫn. Theo @thm:inc-second, ZFC mâu thuẫn.
:::

Vậy các sơ đồ tiên đề tách và thay thế không thể được thay bằng hữu hạn trường hợp của chúng.

::: check chk:cum-reflection
1. $V_\omega$ có phản chiếu công thức “$x$ có một phần tử” không? Nó có phản chiếu “có một tập vô hạn” không?
2. Đặt $\varphi$ là “với mỗi $x$, tập lũy thừa của $x$ tồn tại”. $\varphi$ có đúng trong $V_{\omega + \omega}$ không? $V_{\omega + \omega}$ có phản chiếu $\varphi$ không?
3. Vì sao chứng minh của @cor:cum-not-finite không chỉ ra rằng ZFC chứng minh được tính phi mâu thuẫn của ZFC?
:::
