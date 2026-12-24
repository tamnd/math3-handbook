---
title: "Hai bất đẳng thức trên hình cầu"
source: content/N20-geometric-measure-theory/06-finite-perimeter/05-fper-poincare.md
source_hash: "3954ae7b"
translator: agent
reviewed_by: ""
---

Một tập có thể giấu một phần lớn biên của nó ở ngoài một hình cầu $B$. Ở bên trong, nó phải có bao nhiêu biên? Nếu $E$ lấp đầy một nửa của $B$ thì phần biên trong $B$ phải ngăn cách hai nửa. Mục này làm cho phát biểu đó chính xác. Kết quả này là công cụ chính để nghiên cứu địa phương một tập.

Với một hình cầu $B$ và $u \in L^1(B)$, gọi $u_B = \frac{1}{|B|} \int_B u \, dx$ là trung bình.

::: theorem thm:fper-poincare (Bất đẳng thức Poincaré cho hàm BV)
Có một hằng số $C$ chỉ phụ thuộc vào $n$, sao cho với mỗi hình cầu $B$ bán kính $r$ trong $\mathbb{R}^n$ và mỗi $u \in BV(B)$, ta có
$$ \int_B |u - u_B| \, dx \le C r \, |Du|(B) , $$ {#eq:fper-poincare}
và với $n \ge 2$ còn có
$$ \Big( \int_B |u - u_B|^{n/(n-1)} \, dx \Big)^{(n-1)/n} \le C \, |Du|(B) . $$ {#eq:fper-sobolev-poincare}
:::

::: proof
Với $u \in W^{1,1}(B)$, cả hai bất đẳng thức đều có trong @cor:esm-sobolev-poincare với $p = 1$, vì $|Du|(B) = \int_B |\nabla u|$. Với $u \in BV(B)$, lấy $u_h$ như trong @thm:fper-approximation với $U = B$. Các trung bình của $u_h$ tiến tới $u_B$, và một dãy con của $(u_h)$ hội tụ tới $u$ hầu khắp nơi. Theo bổ đề Fatou, vế trái cho $u$ không quá giới hạn dưới của các vế trái cho $u_h$. Các vế phải tiến tới $C r |Du|(B)$ và $C |Du|(B)$.
:::

Hằng số trong @eq:fper-sobolev-poincare không có thừa số $r$. Cả hai vế thay đổi như nhau theo tỉ lệ: nếu $u_\lambda(x) = u(\lambda x)$ thì cả hai được nhân với $\lambda^{1 - n}$.

::: theorem thm:fper-relative (Bất đẳng thức đẳng chu tương đối)
Cho $n \ge 2$. Có một hằng số $C(n)$ sao cho với mỗi hình cầu $B \subset \mathbb{R}^n$ và mỗi tập đo được $E$, ta có
$$ \min \big( |E \cap B|, |B \setminus E| \big)^{(n-1)/n} \le C(n) \, P(E; B) . $$ {#eq:fper-relative}
Đây là **bất đẳng thức đẳng chu tương đối**.
:::

::: proof
Cho $P(E; B) < \infty$, vì nếu không thì chẳng có gì phải chứng minh. Hai tập $E \cap B$ và $B \setminus E$ có cùng chu vi trong $B$. Vậy ta có thể giả sử $m = \frac{|E \cap B|}{|B|} \le \frac12$. Số $m$ là trung bình của $1_E$ trên $B$, và $1_E - m = 1 - m \ge \frac12$ trên $E$. Với $q = \frac{n}{n-1}$, bất đẳng thức @eq:fper-sobolev-poincare cho
$$ \tfrac12 |E \cap B|^{1/q} \le \Big( \int_B |1_E - m|^q \, dx \Big)^{1/q} \le C \, P(E; B) . $$
Vậy @eq:fper-relative đúng với $C(n) = 2C$.
:::

Từ *tương đối* nói rằng ta chỉ tính phần biên nằm trong $B$, như trong @fig:fper-relative (a). Hằng số không phụ thuộc vào bán kính hay vào tâm. Với $n = 1$, số mũ ở vế trái sẽ là $0$. Thay cho định lý, với một khoảng $B$ ta có điều sau: nếu cả $E \cap B$ và $B \setminus E$ có độ đo dương thì $P(E; B) \ge 1$. Điều này suy ra từ @prop:fper-line.

::: figure fig:fper-relative {fig=n20-fper-relative width=0.95}
(a) Một dây cung có nửa góc ở tâm $\alpha = 60°$ cắt hình tròn thành hai phần không bằng nhau. Chỉ dây cung được tính vào $P(E; B)$. (b) Thương @eq:fper-chord là một hàm của $\alpha$.
:::

::: example ex:fper-chord (Các dây cung của một hình tròn)
Cho $B$ là một hình tròn bán kính $r$ trong mặt phẳng, và cho $E$ là phần nhỏ hơn mà một dây cung cắt ra, như trong @fig:fper-relative. Nếu từ tâm ta nhìn dây cung dưới góc $2\alpha \le \pi$ thì $|E| = r^2(\alpha - \sin \alpha \cos \alpha)$ và $P(E; B) = 2r \sin \alpha$. Thương của hai vế của @eq:fper-relative khi bỏ hằng số là
$$ \frac{|E|^{1/2}}{P(E; B)} = \frac{\sqrt{\alpha - \sin \alpha \cos \alpha}}{2 \sin \alpha} . $$ {#eq:fper-chord}
Với một đường kính, thương này là $\frac12 \sqrt{\frac\pi2} = 0.6267$. Vậy $C(2)$ không thể nhỏ hơn số này. Với các dây cung ngắn, thương tiến tới $0$, vì một phần mỏng có diện tích nhỏ so với dây cung của nó. Số này không chứa $r$.
:::

Nếu hình cầu lớn dần ra cả không gian, định lý nói một điều về độ lớn của $E$.

::: corollary cor:fper-one-finite (Một phía hữu hạn)
Cho $n \ge 2$ và $P(E) < \infty$. Khi đó $|E| < \infty$ hoặc $|\mathbb{R}^n \setminus E| < \infty$.
:::

::: proof
Đặt $M = (C(n) P(E))^{n/(n-1)}$. Với mỗi $r > 0$, một trong hai số $|E \cap B(0, r)|$ và $|B(0, r) \setminus E|$ không quá $M$. Một trong hai trường hợp xảy ra với các $r$ lớn tùy ý. Trong trường hợp đó, độ đo của cả tập không quá $M$, vì các số này tăng theo $r$.
:::

Một nửa đường thẳng trong $\mathbb{R}$ có chu vi $1$, nên điều này sai với $n = 1$.

::: check chk:fper-poincare
1. Bất đẳng thức @eq:fper-relative nói gì nếu $P(E; B) = 0$?
2. Nếu thay $B$ bằng hợp của hai hình cầu rời nhau thì @eq:fper-relative có đúng với một hằng số nào đó không?
3. Trong @ex:fper-chord, cho $E$ là một hình tròn nhỏ ở bên trong $B$. Thương là bao nhiêu?
:::
