---
title: "Các phân phối có entropy lớn nhất"
source: content/P5-information-theory/02-divergence-information/09-mutu-max-entropy.md
source_hash: "5be7ad81"
translator: agent
reviewed_by: ""
---

Một con xúc xắc được gieo nhiều lần, và người ta chỉ cho ta biết trung bình: $4.5$ chứ không phải $3.5$. Ta nên gán những xác suất nào cho sáu mặt? Nhiều phân phối có trung bình này. Phân phối có xác suất $\frac12$ trên mỗi mặt $4$ và $5$ có trung bình đó, nhưng phân phối này nói rằng mặt sáu không bao giờ xuất hiện. Không ai cho ta biết điều này.

Một lựa chọn thận trọng là phân phối có entropy lớn nhất trong mọi phân phối có trung bình $4.5$. Phân phối này để ngỏ nhiều nhất trong phạm vi thông tin cho phép. Độ phân kỳ cho thấy phân phối này trông như thế nào.

## Các trung bình cho trước

Cho $f_1, \ldots, f_k$ là các hàm thực trên $\mathcal{X}$ và $\alpha_1, \ldots, \alpha_k$ là các số thực. Ta xét các phân phối $p$ thỏa mãn
$$ \sum_{x \in \mathcal{X}} p(x) f_j(x) = \alpha_j \quad \text{với } j = 1, \ldots, k . $$ {#eq:mutu-moments}

::: theorem thm:mutu-max-entropy (Phân phối có entropy cực đại) {lean="none: chưa có trong Mathlib"}
Cho $\lambda_1, \ldots, \lambda_k$ là các số thực sao cho phân phối
$$ p^*(x) = \frac1Z \, 2^{\lambda_1 f_1(x) + \cdots + \lambda_k f_k(x)} , \qquad Z = \sum_{x \in \mathcal{X}} 2^{\lambda_1 f_1(x) + \cdots + \lambda_k f_k(x)} , $$ {#eq:mutu-gibbs-law}
thỏa mãn @eq:mutu-moments. Khi đó mỗi phân phối $p$ thỏa mãn @eq:mutu-moments có
$$ H(p^*) - H(p) = D(p \,\Vert\, p^*) . $$ {#eq:mutu-entropy-gap}
Vậy $p^*$ là **phân phối có entropy cực đại** duy nhất với các trung bình này.
:::

::: proof
Mọi $p^*(x)$ đều dương, và $\log \frac1{p^*(x)} = \log Z - \sum_j \lambda_j f_j(x)$. Vậy với mỗi phân phối $p$ thỏa mãn @eq:mutu-moments,
$$ \sum_{x \in \mathcal{X}} p(x) \log \frac1{p^*(x)} = \log Z - \sum_{j=1}^k \lambda_j \alpha_j . $$
Vế phải không phụ thuộc vào $p$. Với $p = p^*$, vế trái là $H(p^*)$. Với $p$ bất kỳ, vế trái là $H(p) + D(p \,\Vert\, p^*)$, theo @eq:mutu-cross. Từ đó ta được @eq:mutu-entropy-gap. Theo @thm:mutu-nonnegative, hiệu này dương với $p \ne p^*$.
:::

Khi không có điều kiện nào ($k = 0$), phân phối $p^*$ là phân phối đều, và định lý một lần nữa cho $H(p) \le \log \lvert \mathcal{X} \rvert$. Mỗi điều kiện đặt lên một trung bình cho một thừa số $2^{\lambda_j f_j(x)}$.

Định lý không nói rằng các số $\lambda_j$ tồn tại. Với một điều kiện, ta có thể chứng minh sự tồn tại đó.

::: proposition prop:mutu-max-entropy-one (Một điều kiện) {lean="none: chưa có trong Mathlib"}
Cho $f$ là một hàm khác hằng số trên $\mathcal{X}$, và cho $\min f < \alpha < \max f$. Khi đó có đúng một số thực $\lambda$ để phân phối $p_\lambda(x) = 2^{\lambda f(x)}/Z(\lambda)$ có trung bình $\sum_x p_\lambda(x) f(x) = \alpha$.
:::

::: proof
Gọi $m(\lambda)$ là trung bình của $f$ dưới $p_\lambda$. Đây là một thương của các hàm khả vi với mẫu số dương. Đạo hàm của $2^{\lambda f(x)}$ theo $\lambda$ là $\ln 2 \cdot f(x) \, 2^{\lambda f(x)}$, nên quy tắc đạo hàm của thương cho
$$ m'(\lambda) = \ln 2 \cdot \Big( \sum_{x \in \mathcal{X}} p_\lambda(x) f(x)^2 - m(\lambda)^2 \Big) . $$ {#eq:mutu-mean-derivative}
Biểu thức trong ngoặc là phương sai của $f$ dưới $p_\lambda$. Phương sai này dương, vì $f$ khác hằng số và mọi $p_\lambda(x)$ đều dương. Vậy $m$ tăng ngặt, và có nhiều nhất một $\lambda$.

Đặt $M = \max f$. Chia tử số và mẫu số của $m(\lambda)$ cho $2^{\lambda M}$. Khi $\lambda \to \infty$, mọi thừa số $2^{\lambda (f(x) - M)}$ với $f(x) < M$ tiến tới $0$, và các thừa số khác bằng $1$. Vậy $m(\lambda) \to M$. Tương tự, $m(\lambda) \to \min f$ khi $\lambda \to -\infty$. Theo @thm:intermediate-value, hàm liên tục $m$ nhận giá trị $\alpha$.
:::

Các trường hợp còn lại thì khác. Nếu $\alpha$ nằm ngoài $[\min f, \max f]$, thì không phân phối nào có trung bình này. Nếu $f$ là hằng số, thì giá trị của $f$ là trung bình duy nhất có thể có, và mọi phân phối đều có trung bình đó. Khi đó phân phối đều là phân phối tốt nhất, với $\lambda = 0$. Nếu $\alpha = \max f$, thì $p$ phải tập trung trên các điểm mà $f$ đạt giá trị lớn nhất, và phân phối tốt nhất là phân phối đều trên các điểm này. Trường hợp $\alpha = \min f$ cũng như vậy, với giá trị nhỏ nhất. Nếu $f$ khác hằng số, thì phân phối tốt nhất này có những giá trị bằng không, nên không có dạng @eq:mutu-gibbs-law.

::: example ex:mutu-die (Con xúc xắc có trung bình 4.5)
Ở đây $f(x) = x$ với $x = 1, \ldots, 6$, và xác suất của mỗi mặt gấp $2^\lambda$ lần xác suất của mặt ngay trước. Phương trình $m(\lambda) = 4.5$ có nghiệm $\lambda = 0.5353$, nên hệ số là $2^\lambda = 1.449$. Phân phối là
$$ p^* = (0.054, 0.079, 0.114, 0.165, 0.240, 0.348) , \qquad H(p^*) = 2.328 . $$
Phân phối với $\frac12$ trên $4$ và $5$ có entropy $1$ và độ phân kỳ $D(p \,\Vert\, p^*) = 1.328$, đúng như @eq:mutu-entropy-gap khẳng định. Với trung bình $2.5$, các xác suất xuất hiện theo thứ tự ngược lại, với $-\lambda$. Với trung bình $3.5$, phân phối tốt nhất là con xúc xắc cân đối. @fig:mutu-maxent cho thấy ba phân phối này.
:::

::: figure fig:mutu-maxent {fig=p5-mutu-maxent width=1.0 panels=3}
Các phân phối có entropy lớn nhất trên sáu mặt của một con xúc xắc với các trung bình $2.5$, $3.5$ và $4.5$. Trong mỗi hình, thương của hai số kề nhau là hằng số: $0.690$, $1$ và $1.449$. Các entropy là $2.328$, $2.585$ và $2.328$.
:::

Cùng dạng này xuất hiện trong vật lý. Nếu $f(x)$ là năng lượng của trạng thái $x$ và năng lượng trung bình đã biết, thì phân phối có entropy lớn nhất là phân phối Gibbs $2^{\lambda f(x)}/Z$, với $\lambda$ âm khi nhiệt độ dương. Phương pháp này là một quy tắc để chọn một phân phối. Phương pháp không chứng minh rằng con xúc xắc có các xác suất này.

## Phân phối gần nhất trong một tập lồi

Với phân phối đều $u$ trên $m$ chữ cái, $D(p \,\Vert\, u) = \log m - H(p)$. Vậy phân phối có entropy lớn nhất là phân phối gần $u$ nhất, khi đo bằng độ phân kỳ. Bây giờ ta thay $u$ bằng một phân phối $q$ bất kỳ, và thay các trung bình bằng một tập lồi đóng $C$ bất kỳ gồm các phân phối. Lồi có nghĩa là khi chứa hai phân phối, tập $C$ chứa mọi hỗn hợp của chúng. Đóng có nghĩa là giới hạn của các dãy trong $C$ thuộc $C$.

::: theorem thm:mutu-projection (Phân phối gần nhất) {lean="none: chưa có trong Mathlib"}
Cho $q$ là một phân phối trên $\mathcal{X}$, và cho $C$ là một tập lồi đóng gồm các phân phối trên $\mathcal{X}$, chứa một phân phối có độ phân kỳ hữu hạn so với $q$. Khi đó có đúng một phân phối $p^* \in C$ đạt giá trị nhỏ nhất của $D(p \,\Vert\, q)$ trên mọi $p \in C$. Phân phối này là hình chiếu của $q$ lên $C$ theo **phép chiếu thông tin**. Với mọi $p \in C$,
$$ D(p \,\Vert\, q) \ge D(p \,\Vert\, p^*) + D(p^* \,\Vert\, q) . $$ {#eq:mutu-pythagoras}
:::

::: proof
*Sự tồn tại.* Gọi $S$ là giá của $q$, và gọi $C_S$ là tập các phân phối thuộc $C$ và bằng $0$ ở ngoài $S$. Đó là các phân phối của $C$ có độ phân kỳ hữu hạn so với $q$, nên $C_S$ không rỗng. Tập này đóng và bị chặn trong $\mathbb{R}^{\mathcal{X}}$, do đó compact theo @thm:cpt-heine-borel. Trên $C_S$, hàm
$$ D(p \,\Vert\, q) = \sum_{x \in S} \Big( p(x) \log p(x) + p(x) \log \frac1{q(x)} \Big) $$
liên tục, vì $t \log t$ liên tục trên $[0, 1]$. Tại $t = 0$, đó là giới hạn $t \log t \to 0$. Theo @thm:mcont-extreme-value, hàm này đạt giá trị nhỏ nhất trên $C_S$, tại một $p^*$ nào đó. Mọi phân phối khác của $C$ có độ phân kỳ $\infty$.

*Tính duy nhất.* Hàm $t \log t$ lồi ngặt trên $[0, 1]$: hàm này liên tục trên đoạn đó, và đạo hàm $\log t + \frac1{\ln 2}$ của hàm tăng ngặt trên $(0, 1]$. Vậy với hai phân phối khác nhau trong $C_S$, độ phân kỳ của trung điểm của chúng so với $q$ nhỏ hơn trung bình của hai độ phân kỳ. Nếu hai phân phối khác nhau cùng đạt giá trị nhỏ nhất, thì trung điểm của chúng còn tốt hơn, và phân phối này thuộc $C$.

*Giá.* Cho $p \in C$. Nếu $D(p \,\Vert\, q) = \infty$, thì @eq:mutu-pythagoras đúng. Giả sử độ phân kỳ này hữu hạn, khi đó $p \in C_S$. Với $0 \le t \le 1$, phân phối $p_t = (1 - t) p^* + t p$ thuộc $C_S$. Đặt $g(t) = D(p_t \,\Vert\, q)$. Khi đó $g(t) \ge g(0)$ với mọi $t$. Ta xét thương $\frac{g(t) - g(0)}t$ khi $t \to 0$, lần lượt tại từng điểm $x \in S$.

Một điểm với $p^*(x) > 0$ cho một hàm của $t$ khả vi tại $0$, với đạo hàm $(p(x) - p^*(x)) \big( \log \frac{p^*(x)}{q(x)} + \frac1{\ln 2} \big)$. Một điểm với $p^*(x) = 0 < p(x)$ cho số hạng $t p(x) \log \frac{t p(x)}{q(x)}$. Chia cho $t$, số hạng này tiến tới $-\infty$. Một điểm với $p^*(x) = p(x) = 0$ cho $0$. Nếu có một điểm với $p^*(x) = 0 < p(x)$, thì thương sẽ tiến tới $-\infty$, và $g(t) < g(0)$ với $t$ nhỏ. Điều đó không thể xảy ra. Vậy $p(x) > 0$ chỉ tại những điểm có $p^*(x) > 0$, và $D(p \,\Vert\, p^*) < \infty$.

*Bất đẳng thức.* Thương không bao giờ âm, nên giới hạn của thương không âm. Các phần chứa $\frac1{\ln 2}$ có tổng bằng $0$, vì $p$ và $p^*$ có cùng tổng. Do đó
$$ 0 \le \sum_{x : p^*(x) > 0} (p(x) - p^*(x)) \log \frac{p^*(x)}{q(x)} . $$ {#eq:mutu-projection-derivative}
Phần chứa $p^*(x)$ là $D(p^* \,\Vert\, q)$. Trong phần chứa $p(x)$, viết $\frac{p^*(x)}{q(x)} = \frac{p(x)}{q(x)} \big/ \frac{p(x)}{p^*(x)}$ tại các điểm có $p(x) > 0$. Mọi tổng đều hữu hạn, và phần này là $D(p \,\Vert\, q) - D(p \,\Vert\, p^*)$. Vậy vế phải của @eq:mutu-projection-derivative là $D(p \,\Vert\, q) - D(p \,\Vert\, p^*) - D(p^* \,\Vert\, q)$.
:::

Bất đẳng thức này có dạng của một quy tắc cho các tam giác có một góc ít nhất $90$ độ, trong đó $D$ đóng vai trò bình phương của một khoảng cách.

::: example ex:mutu-projection (Một con xúc xắc có trung bình ít nhất 4.5)
Cho $q = u$ là con xúc xắc cân đối, và gọi $C$ là tập các phân phối có trung bình ít nhất là $4.5$. Gọi $p^*$ là phân phối của @ex:mutu-die. Với $p \in C$ có trung bình $\alpha \ge 4.5$, dòng đầu tiên trong chứng minh của @thm:mutu-max-entropy cho $D(p \,\Vert\, u) - D(p \,\Vert\, p^*) = \log 6 - \log Z + \lambda \alpha$. Vì $\lambda > 0$, nên số này ít nhất là $\log 6 - \log Z + 4.5 \lambda = D(p^* \,\Vert\, u)$. Vậy phân phối gần nhất là $p^*$, với $D(p^* \,\Vert\, u) = 2.585 - 2.328 = 0.257$.

Lấy con xúc xắc luôn ra mặt sáu. Phân phối này thuộc $C$, với $D(p \,\Vert\, u) = 2.585$ và $D(p \,\Vert\, p^*) = 1.525$. Bất đẳng thức nói rằng $2.585 \ge 1.525 + 0.257$. Với phân phối có $\frac12$ trên $4$ và $5$, mà trung bình bằng đúng $4.5$, hai vế bằng nhau: $1.585 = 1.328 + 0.257$.
:::

Phép chiếu này cũng trả lời một câu hỏi về các mẫu. Nếu gieo một con xúc xắc cân đối $n$ lần, thì biến cố hiếm “trung bình ít nhất là $4.5$” có xác suất $2^{-0.257 n}$, sai khác các thừa số có cấp nhỏ hơn. P3 chứng minh kết quả này bằng định lý Sanov. Khi biến cố này xảy ra, với xác suất tiến tới $1$, các tần suất của các mặt ở gần $p^*$. Chúng tôi không chứng minh kết quả thứ hai này. Chương 4 đếm các từ có số lần xuất hiện của mỗi chữ cái cho trước.

::: check chk:mutu-max-entropy
1. Một chữ cái nhận giá trị trong $\{0, 1, 2\}$ với trung bình $1$. Phân phối nào có entropy lớn nhất? Nếu trung bình là $2$ thì là phân phối nào?
2. Trong mọi phân phối trên các cặp bit với $\mathbb{P}(X = 1) = a$ và $\mathbb{P}(Y = 1) = b$, phân phối nào có entropy lớn nhất?
3. Chứng minh của @thm:mutu-projection dùng tính lồi của $C$ ở chỗ nào?
:::
