---
title: "Hàm phụ trợ của Baker"
source: content/T8-diophantine-approximation/06-linear-forms-in-logarithms/03-dbak-auxiliary.md
source_hash: "7109183e"
translator: agent
reviewed_by: ""
---

Hàm một biến của Gelfond xử lý hai lôgarit. Với $n$ lôgarit, cái gì thay thế nó? Câu trả lời của Baker năm 1966 là một hàm của $n - 1$ biến, chỉ được dùng trên đường chéo. Trước hết ta chứng minh @thm:dbak-homogeneous không có số $1$. Trường hợp có $1$ nằm trong @sec:dbak-proof.

## Giả thiết và các hằng số

Cho $\log\alpha_1, \dots, \log\alpha_n$ độc lập tuyến tính trên $\mathbb{Q}$, và giả sử một tổ hợp tuyến tính của chúng bằng $0$, trong đó các hệ số là số đại số không cùng bằng không. Không số $\log\alpha_i$ nào bằng $0$, nên $n \geq 2$. Ta đánh số các $\alpha_i$ sao cho hệ số cuối cùng khác không, rồi chia cho nó. Ta được các số đại số $\beta_1, \dots, \beta_{n-1}$ với
$$ \beta_1\log\alpha_1 + \dots + \beta_{n-1}\log\alpha_{n-1} = \log\alpha_n . $$ {#eq:dbak-relation}
Cho $K \subset \mathbb{C}$ là một trường số chứa mọi $\alpha_i$ và $\beta_r$, và cho $d$ là bậc của nó. Cho $D \geq 1$ là một số nguyên sao cho mọi $D\alpha_i$ và $D\beta_r$ là các số nguyên đại số.

Chứng minh có một tham số $N$, là một số nguyên lớn. Baker gọi nó là $h$, nhưng ở đây $h$ là độ cao. Trong mục này và hai mục tiếp theo, $c$ chỉ một số $c \geq 1$ chỉ phụ thuộc vào $n$, vào $K$ và $D$, và vào các $\alpha_i$, các $\beta_r$ và các lôgarit. Nó không bao giờ phụ thuộc vào $N$ hay vào một chỉ số. Giá trị của nó có thể thay đổi từ công thức này sang công thức khác. Một phát biểu cho $N$ *lớn* đúng với mọi $N$ lớn hơn một số như vậy.

Chứng minh có bốn bước.

1. *Hàm phụ trợ.* Bổ đề Siegel cho $\Phi \neq 0$, một tổng các hàm mũ với hệ số nguyên không quá lớn. Nhiều đạo hàm của $\Phi$ bằng không tại các điểm $(l, \dots, l)$ với $1 \leq l \leq N$.
2. *Nhỏ.* Theo nguyên lý môđun cực đại, một hàm có nhiều không điểm thì nhỏ ở gần chúng, kể cả tại những điểm $(l, \dots, l)$ khác.
3. *Bằng không.* Các giá trị của nó tại đó là các số đại số, sai khác một thừa số đã biết. Bất đẳng thức Liouville nói rằng chúng bằng $0$ hoặc không nhỏ đến thế. Vậy chúng bằng $0$. Các bước 2 và 3 được lặp lại nhiều lần.
4. *Khác không.* Cuối cùng, số không điểm nhiều hơn số hệ số. Một định thức khác $0$ cho thấy mọi hệ số bằng $0$, mâu thuẫn.

## Hàm số

Cho $L = \lfloor N^{2 - 1/(4n)}\rfloor$. Chỉ số $\lambda = (\lambda_1, \dots, \lambda_n)$ chạy trên $(L + 1)^n$ vectơ nguyên với $0 \leq \lambda_i \leq L$. Với một vectơ $\lambda \in \mathbb{Z}^n$, đặt
$$ \ell(\lambda) = \sum_{i=1}^n\lambda_i\log\alpha_i, \qquad \gamma_r(\lambda) = \lambda_r + \lambda_n\beta_r \quad (1 \leq r \leq n - 1) . $$ {#eq:dbak-gamma}
Theo @eq:dbak-relation, ta có $\ell(\lambda) = \sum_{r=1}^{n-1}\gamma_r(\lambda)\log\alpha_r$. Lấy các số nguyên $p(\lambda)$ và định nghĩa
$$ \Phi(z_1, \dots, z_{n-1}) = \sum_\lambda p(\lambda)\exp\Bigl(\sum_{r=1}^{n-1}\gamma_r(\lambda)z_r\log\alpha_r\Bigr) . $$ {#eq:dbak-phi}
Trên đường chéo $z_1 = \dots = z_{n-1} = z$, số mũ là $\ell(\lambda)z$. Vậy tại một số nguyên $z = l$, giá trị là $\sum_\lambda p(\lambda)\alpha_1^{\lambda_1l}\cdots\alpha_n^{\lambda_nl}$, một phần tử của $K$. Như vậy, nhờ hệ thức trên, $n - 1$ biến tạo ra các lũy thừa của cả $n$ số. Với $n = 2$, đây là hàm trong chứng minh của Gelfond.

Còn các đạo hàm thì sao? Với $m = (m_1, \dots, m_{n-1})$ gồm các số nguyên $m_r \geq 0$, ta viết $\lvert m\rvert = m_1 + \dots + m_{n-1}$ và $\gamma(\lambda)^m = \gamma_1(\lambda)^{m_1}\cdots\gamma_{n-1}(\lambda)^{m_{n-1}}$. Mỗi đạo hàm $\partial/\partial z_r$ nhân một số hạng với $\gamma_r(\lambda)\log\alpha_r$. Vậy ta định nghĩa các hàm một biến
$$ \varphi_m(z) = \sum_\lambda p(\lambda)\gamma(\lambda)^me^{\ell(\lambda)z} , $$ {#eq:dbak-phi-m}
và trên đường chéo
$$ \frac{\partial^{\lvert m\rvert}\Phi}{\partial z_1^{m_1}\cdots\partial z_{n-1}^{m_{n-1}}}(z, \dots, z) = (\log\alpha_1)^{m_1}\cdots(\log\alpha_{n-1})^{m_{n-1}}\,\varphi_m(z) . $$ {#eq:dbak-derivatives}
Trong $\varphi_m$, các lũy thừa của lôgarit đã được chia đi, và các số $\varphi_m(l)$ là các số đại số của chứng minh. Từ @eq:dbak-phi-m và $\ell = \sum\gamma_r\log\alpha_r$, ta còn được
$$ \varphi_m' = \sum_{r=1}^{n-1}\log\alpha_r \cdot \varphi_{m + e_r} , $$ {#eq:dbak-phi-prime}
trong đó $e_r$ là vectơ đơn vị thứ $r$.

::: lemma lem:dbak-values (Độ lớn và số học của các giá trị) {lean="none: a step of the proof on paper"}
Cho $N$ lớn, cho $\lvert p(\lambda)\rvert \leq e^{N^3}$ với mọi $\lambda$, và cho $\lvert m\rvert \leq N^2$.

1. $\lvert\varphi_m(z)\rvert \leq \exp\bigl(c(N^3 + L\lvert z\rvert)\bigr)$ với mọi $z \in \mathbb{C}$.
2. Với một số nguyên $l \geq 0$, số $\varphi_m(l)$ thuộc $K$, và $D^{\lvert m\rvert + nLl}\varphi_m(l)$ là một số nguyên đại số.
3. Với một số nguyên $l \geq 0$, hoặc $\varphi_m(l) = 0$, hoặc $\lvert\varphi_m(l)\rvert \geq \exp\bigl(-c(N^3 + Ll)\bigr)$.
:::

::: proof
(1) Có $(L + 1)^n \leq e^{N^3}$ số hạng. Ta có $\lvert\gamma_r(\lambda)\rvert \leq cL$, nên $\lvert\gamma(\lambda)^m\rvert \leq (cL)^{N^2} \leq e^{cN^3}$, và $\lvert e^{\ell(\lambda)z}\rvert \leq e^{cL\lvert z\rvert}$.

(2) Ở đây $e^{\ell(\lambda)l} = \alpha_1^{\lambda_1l}\cdots\alpha_n^{\lambda_nl}$. Đây là một tích của $\lambda_1l + \dots + \lambda_nl \leq nLl$ thừa số $\alpha_i$. Số $\gamma(\lambda)^m$ là một tích của $\lvert m\rvert$ thừa số, và $D\gamma_r(\lambda)$ là một số nguyên đại số.

(3) Ước lượng của phần 1 cũng đúng cho mỗi liên hợp của $\varphi_m(l)$. Để thấy điều đó, thay các $\alpha_i$ và $\beta_r$ bằng ảnh của chúng qua một phép nhúng của $K$. Các ảnh này bị chặn bởi $c$. Vậy nhà của $\varphi_m(l)$ không quá $\exp(c(N^3 + Ll))$. Cùng với phần 2 và @lem:dgsc-liouville, một giá trị khác không thỏa mãn $\lvert\varphi_m(l)\rvert \geq (D^{N^2 + nLl})^{-d}\exp(-c(N^3 + Ll))$, và thừa số thứ nhất có cùng dạng.
:::

::: proposition prop:dbak-auxiliary (Hàm phụ trợ) {lean="none: a step of the proof on paper"}
Với $N$ lớn, có các số nguyên $p(\lambda)$ không cùng bằng không, với $\lvert p(\lambda)\rvert \leq e^{N^3}$, sao cho
$$ \varphi_m(l) = 0 \qquad\text{với } \lvert m\rvert \leq N^2 \text{ và } 1 \leq l \leq N . $$ {#eq:dbak-first-zeros}
Hàm $\Phi$ với các hệ số này không phải là hàm không. Mọi đạo hàm của nó có cấp không quá $N^2$ bằng không tại các điểm $(l, \dots, l)$ với $1 \leq l \leq N$.
:::

::: proof
*Đếm.* Số vectơ $m$ với $\lvert m\rvert \leq N^2$ không quá $(N^2 + 1)^{n-1} \leq 2^{n-1}N^{2n-2}$. Vậy @eq:dbak-first-zeros có nhiều nhất $M = 2^{n-1}N^{2n-1}$ phương trình. Số ẩn là $(L + 1)^n > N^{2n - 1/4}$. Số này ít nhất bằng $2dM$ ngay khi $N^{3/4} \geq 2^nd$.

*Các hệ số.* Nhân phương trình ứng với $(m, l)$ với $D^{\lvert m\rvert + nLl}$. Theo phần 2 của @lem:dbak-values, các hệ số của nó trở thành các số nguyên đại số của $K$. Nhà của một hệ số không quá $A = \exp\bigl(c(N^2\log N + LN)\bigr)$, vì các thừa số $\gamma_r$ và $\alpha_i$ cùng các liên hợp của chúng lần lượt không quá $cL$ và $c$. Do $LN \leq N^{3 - 1/(4n)}$, ta có $A \leq \exp(cN^{3 - 1/(4n)})$ với $N$ lớn.

*Bổ đề Siegel.* Theo @cor:dgsc-siegel-number-field, có một nghiệm nguyên không cùng bằng không. Số mũ của nó là $dM/((L + 1)^n - dM) \leq 1$. Vậy $\lvert p(\lambda)\rvert \leq c(L + 1)^nA \leq \exp(cN^{3 - 1/(4n)})$. Với $N$ lớn, số này không quá $e^{N^3}$.

*Không phải là hàm không.* Các vectơ số mũ $(\gamma_1(\lambda), \dots, \gamma_{n-1}(\lambda))$ của các $\lambda$ khác nhau thì khác nhau, theo @lem:dbak-exponents. Các hàm $\exp(\sum a_rz_r)$ với các vectơ $a$ khác nhau độc lập tuyến tính. Thật vậy, trên một đường thẳng $z_r = s_rz$ với $s$ thích hợp, các số $\sum a_rs_r$ khác nhau, và các hàm mũ một biến với các số mũ khác nhau thì độc lập. Khẳng định cuối cùng của mệnh đề là @eq:dbak-derivatives.
:::

::: lemma lem:dbak-exponents (Các vectơ khác nhau cho các số mũ khác nhau) {lean="none: a step of the proof on paper"}
Cho $\tau \in \mathbb{Z}^n$ sao cho $\gamma_r(\tau) = 0$ với $1 \leq r \leq n - 1$. Khi đó $\tau = 0$.
:::

::: proof
Giả thiết cho $\ell(\tau) = \sum_r\gamma_r(\tau)\log\alpha_r = 0$. Đây là một hệ thức giữa các số $\log\alpha_i$ với các hệ số nguyên $\tau_i$, nên mọi $\tau_i$ bằng $0$. Với $\tau = \lambda - \lambda'$, ta được khẳng định về các số mũ.
:::

Đây là nơi thứ nhất trong hai nơi dùng đến sự độc lập trên $\mathbb{Q}$.

::: example ex:dbak-counting (Phép đếm cho hai và ba lôgarit)
Với $n = 2$, ta có $L \approx N^{15/8}$. Có khoảng $N^{15/4}$ ẩn và nhiều nhất $2N^3$ phương trình trên $K$. Với $n = 3$, ta có $L \approx N^{23/12}$, khoảng $N^{23/4}$ ẩn và nhiều nhất $4N^5$ phương trình. Trong cả hai trường hợp, số ẩn lớn hơn theo thừa số $N^{3/4}$, sai khác một hằng số. Một $L$ lớn hơn sẽ cho nhiều ẩn hơn, nhưng số hạng $L\lvert z\rvert$ của @lem:dbak-values gây bất lợi cho ta trong mục tiếp theo.
:::

::: check chk:dbak-auxiliary
1. Viết $\Phi$ với $n = 3$, $L = 1$, và các hệ số bằng $0$ trừ $p(1, 0, 1) = 1$ và $p(0, 1, 0) = -1$.
2. Với hàm của câu hỏi 1, tính $\varphi_m(l)$ với $m = (1, 0)$. Trường nào chứa nó?
3. Trong chứng minh của @prop:dbak-auxiliary, vì sao ta đòi hỏi $2dM$ ẩn chứ không chỉ nhiều hơn $M$ ẩn?
:::
