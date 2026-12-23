---
title: "Các hệ rời nhau"
source: content/N16-ergodic-theory/10-ergodic-decomposition/07-edc-joinings.md
source_hash: "4f443a89"
translator: agent
reviewed_by: ""
---

Hai hệ luôn có ít nhất một phép nối, đó là phép nối tích (@def:orn-joining). Với một số cặp hệ, không có phép nối nào khác.

::: definition def:edc-disjoint (Các hệ rời nhau)
Hai hệ $(X, \mathcal{B}, \mu, T)$ và $(Y, \mathcal{C}, \nu, S)$ là **các hệ rời nhau** nếu $\mu \times \nu$ là phép nối duy nhất của chúng.
:::

Trong mục này $Y$ không nhất thiết là một nhân tử của $X$, các ánh xạ không nhất thiết khả nghịch, và các không gian không nhất thiết là chuẩn.

::: theorem thm:edc-disjoint (Hai trường hợp của các hệ rời nhau)
1. Ánh xạ đồng nhất của một không gian xác suất rời với mỗi hệ ergodic.
2. Một hệ có phổ rời rạc rời với mỗi hệ trộn yếu.
:::

::: proof
Cho $\lambda$ là một phép nối. Với $f \in L^2(\mu)$ ánh xạ $g \mapsto \int \overline{f(x)} \, g(y) \, d\lambda$ là một phiếm hàm tuyến tính bị chặn trên $L^2(\nu)$ với chuẩn không quá $\lVert f \rVert$, vì các phép chiếu của $\lambda$ là $\mu$ và $\nu$. Vậy có đúng một $Pf \in L^2(\nu)$ với
$$ \int f(x) \, \overline{g(y)} \, d\lambda(x, y) = \int (Pf) \, \overline{g} \, d\nu \qquad \text{với mọi } g \in L^2(\nu) . $$ {#eq:edc-coupling-operator}
Ánh xạ $P$ tuyến tính với $\lVert Pf \rVert \le \lVert f \rVert$, và $\int Pf \, d\nu = \int f \, d\mu$ khi lấy $g = 1$. Vì $T \times S$ bảo toàn $\lambda$, ta có $\langle P U_T f, U_S g \rangle = \langle Pf, g \rangle$, tức là $U_S^* P U_T = P$.

*Hàm riêng chuyển thành hàm riêng.* Cho $U_T f = af$ với $\lvert a \rvert = 1$. Khi đó $a U_S^* Pf = Pf$. Toán tử $a U_S^*$ là toán tử liên hợp của toán tử co $\overline{a} U_S$. Theo @lem:bkh-fixed ta cũng có $\overline{a} U_S Pf = Pf$, nên $U_S Pf = a Pf$.

*Hàm $Pf$ là hằng.* Trong phần 1 mỗi $f \in L^2(\mu)$ có $U_T f = f$. Vậy $Pf$ bất biến, và nó là hằng vì $S$ ergodic. Trong phần 2 cho $f$ là một hàm riêng của $T$. Khi đó $Pf$ là $0$ hoặc là một hàm riêng của $S$. Vậy nó là hằng theo @thm:wmx-eigenfunctions. Trong cả hai trường hợp ta có $Pf = \int f \, d\mu$. Phương trình này tuyến tính và liên tục theo $f$. Trong phần 2 các hàm riêng sinh ra một không gian con trù mật, nên phương trình đúng với mọi $f \in L^2(\mu)$.

Với $f = 1_A$ và $g = 1_C$ ta được $\lambda(A \times C) = \mu(A) \nu(C)$ với mọi $A \in \mathcal{B}$ và $C \in \mathcal{C}$. Vậy $\lambda = \mu \times \nu$.
:::

::: example ex:edc-rotation-joinings (Mọi phép nối của một phép quay với chính nó)
Cho $R$ là một phép quay vô tỉ của đường tròn, và cho $\lambda$ là một phép nối của $R$ với chính nó. Ánh xạ $(x, x') \mapsto (x, x' - x)$ chuyển $R \times R$ thành $R \times \mathrm{id}$. Nó chuyển $\lambda$ thành một phép nối của $R$ với ánh xạ đồng nhất trên $(\mathbb{T}, P)$, trong đó $P$ là phân phối của $x' - x$. Theo phần 1 của định lý, phép nối này là $m \times P$. Vậy $\lambda = \int \lambda_c \, dP(c)$, trong đó $\lambda_c$ là phân phối của $(x, x + c)$ với $x$ phân bố đều. Độ đo $\lambda_c$ nằm trên một đường thẳng có hệ số góc $1$ (@fig:edc-disjoint). Nó ergodic, vì nó là một bản sao của $R$. Phép nối tích là trường hợp $P = m$. Phép nối này không ergodic.
:::

::: figure fig:edc-disjoint {fig=n16-edc-disjoint width=0.95 panels=2}
Trái: các phép nối của một phép quay vô tỉ với chính nó. Mỗi đường thẳng có hệ số góc $1$ mang một phép nối ergodic $\lambda_c$, và mỗi phép nối là một trung bình của các phép nối này. Phải: một phép nối của phép quay với một ánh xạ trộn yếu. Chỉ có phép nối tích.
:::

Entropy cho một trường hợp thứ ba. Một hệ có entropy $0$ rời với mỗi K-tự đẳng cấu (@def:orn-k). Về chứng minh, hãy xem de la Rue [@delarue2006, Theorem 3.6]; @exr:edc-zero-entropy xét các phép dịch Bernoulli. Hai hệ rời nhau không có nhân tử chung nào ngoài hệ một điểm (@exr:edc-common-factor). Chiều ngược lại sai [@delarue2006, Proposition 3.4].

::: check chk:edc-joinings
1. Một phép quay vô tỉ có rời với ánh xạ nhân đôi không?
2. Các chu trình có độ dài $2$ và $3$, với các trọng số bằng nhau, có rời nhau không? Còn các chu trình có độ dài $2$ và $4$ thì sao?
3. Chứng minh của phần 2 hỏng ở đâu với hai bản sao của một phép quay vô tỉ?
:::
