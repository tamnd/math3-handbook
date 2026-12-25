---
title: Điều kiện của một trị riêng
source: content/C1-numerical-analysis/09-eigenvalue-computation/01-evc-conditioning.md
source_hash: "7fdc55af"
translator: agent
reviewed_by: ""
---

Mọi phương pháp của chương này tính các trị riêng của một ma trận gần đó $A + E$, với $\lVert E \rVert$ là một bội vừa phải của $u \lVert A \rVert$. Vì thế câu hỏi đầu tiên là các trị riêng của $A + E$ có thể cách các trị riêng của $A$ bao xa. A2 đã cho một câu trả lời. Theo định lý Bauer và Fike (@prop:man-bauer-fike), nếu $A = V \Lambda V^{-1}$, mọi trị riêng của $A + E$ nằm trong khoảng cách $\kappa_2(V) \lVert E \rVert_2$ từ một trị riêng của $A$. Cận này xử lý mọi trị riêng như nhau, và nó cần một hệ đầy đủ các vectơ riêng. Bây giờ chúng ta xét từng trị riêng một.

## Số điều kiện

Một [vectơ riêng trái]{.idx} của $A$ ứng với trị riêng $\lambda$ là một $y$ khác không với $y^{*} A = \lambda y^{*}$, tức là một vectơ riêng của $A^{*}$ ứng với $\bar\lambda$. Một trị riêng là [đơn]{.idx} nếu nó là một nghiệm đơn của đa thức đặc trưng.

::: definition def:evc-eigenvalue-condition (Số điều kiện của một trị riêng)
Cho $\lambda$ là một trị riêng đơn của $A$, với một vectơ riêng phải $x$ và một vectơ riêng trái $y$. **Số điều kiện của trị riêng** $\lambda$ là
$$ \kappa(\lambda) = \frac{\lVert y \rVert_2 \, \lVert x \rVert_2}{\lvert y^{*} x \rvert} . $$ {#eq:evc-condition}
:::

::: lean def:evc-eigenvalue-condition
:::

Số này không đổi khi $x$ hoặc $y$ được nhân với một hằng số, và $\kappa(\lambda) \ge 1$ theo bất đẳng thức Cauchy-Schwarz. Mẫu số khác không. Vì $\lambda$ đơn, $\mathbb{C}^{n}$ là tổng trực tiếp của đường thẳng của $x$ và ảnh của $A - \lambda I$. Hàng $y^{*}$ bằng không trên ảnh đó, vì $y^{*}(A - \lambda I) = 0$. Nếu thêm $y^{*} x = 0$, thì $y^{*}$ bằng không trên toàn bộ $\mathbb{C}^{n}$, và $y = 0$.

Ví dụ: với $A = \begin{pmatrix} 1 & a \\ 0 & 2 \end{pmatrix}$ và $\lambda = 1$, ta có $x = (1, 0)$ và $y = (1, -a)$, nên $y^{*} x = 1$ và $\kappa(1) = \sqrt{1 + a^{2}}$. Với $a = 50$, trị riêng 1 nhạy hơn các phần tử khoảng 50 lần.

::: proposition prop:evc-condition-first-order (Thay đổi bậc một của một trị riêng) {lean="none: chứng minh cần định lý hàm ẩn cho một nghiệm đơn của đa thức đặc trưng, và nó dài"}
Cho $\lambda$ là một trị riêng đơn của $A$, với các vectơ riêng phải và trái $x$ và $y$, và cho $E$ là một ma trận. Với $\lvert t \rvert$ nhỏ, $A + tE$ có một trị riêng $\lambda(t)$ phụ thuộc trơn vào $t$, với $\lambda(0) = \lambda$ và
$$ \lambda'(0) = \frac{y^{*} E x}{y^{*} x} , \qquad \lvert \lambda(t) - \lambda \rvert \le \kappa(\lambda) \, \lVert E \rVert_2 \, \lvert t \rvert + O(t^{2}) . $$ {#eq:evc-first-order}
:::

::: proof
Đa thức đặc trưng $p(t, z) = \det(A + tE - zI)$ là một đa thức theo $t$ và $z$, và $\partial p / \partial z \ne 0$ tại $(0, \lambda)$ vì $\lambda$ là một nghiệm đơn. Theo định lý hàm ẩn, có một hàm trơn $\lambda(t)$ với $p(t, \lambda(t)) = 0$ và $\lambda(0) = \lambda$. Ma trận $A + tE - \lambda(t) I$ có hạng $n - 1$ gần $t = 0$, nên một cột của ma trận phụ hợp của nó là một vectơ riêng trơn $x(t)$ với $x(0) = x$ sau khi chuẩn hóa. Lấy đạo hàm $(A + tE) x(t) = \lambda(t) x(t)$ tại $t = 0$:
$$ E x + A x'(0) = \lambda'(0) x + \lambda x'(0) . $$
Nhân bên trái với $y^{*}$. Các số hạng $y^{*} A x'(0)$ và $\lambda y^{*} x'(0)$ bằng nhau, nên $y^{*} E x = \lambda'(0) \, y^{*} x$. Cuối cùng $\lvert y^{*} E x \rvert \le \lVert y \rVert_2 \lVert E \rVert_2 \lVert x \rVert_2$, và công thức Taylor cho cận.
:::

Cận đạt được ở bậc một: với $E = y x^{*} / (\lVert y \rVert_2 \lVert x \rVert_2)$, ta có $\lVert E \rVert_2 = 1$ và $\lvert y^{*} E x \rvert = \lVert y \rVert_2 \lVert x \rVert_2$. Trong dấu phẩy động $\lVert E \rVert_2 \approx u \lVert A \rVert_2$, nên một phương pháp ổn định ngược tính $\lambda$ với sai số khoảng $\kappa(\lambda) \, u \lVert A \rVert_2$. Với ma trận tam giác của @fig:evc-opening, các số điều kiện chạy từ $2 \cdot 10^{6}$ đến $2.7 \cdot 10^{7}$, và các dịch chuyển quan sát được bằng khoảng $0.6$ lần cận.

## Các ma trận chuẩn tắc

Với một ma trận [[normal-operator|chuẩn tắc]], các vectơ riêng có thể được chọn trực chuẩn, và khi đó vectơ riêng trái của $\lambda$ chính là vectơ riêng phải: $A^{*} x = \bar\lambda x$. Vậy $y = x$ và $\kappa(\lambda) = 1$ với mọi trị riêng đơn. Điều này khớp với Bauer và Fike, vì $V$ là unita. Với các ma trận Hermite có một phát biểu chính xác, không chỉ ở bậc một: theo Weyl (@cor:man-weyl), $\lvert \lambda_k(A + E) - \lambda_k(A) \rvert \le \lVert E \rVert_2$ với mỗi $k$, và các trị riêng bội không tệ hơn. Các trị riêng của các ma trận đối xứng luôn có điều kiện tốt, và phần lớn chương này dùng điều đó.

## Các khối Jordan

Một trị riêng bội không có đủ các vectơ riêng hành xử tệ hơn nhiều. A2 đã chỉ ra (@prop:jor-perturbation) rằng $\varepsilon$ ở góc $(n, 1)$ của [[jordan-block|khối Jordan]] $J_n(0)$ dời trị riêng của nó đến $n$ điểm $\varepsilon^{1/n} e^{2\pi i k/n}$. Với $n = 6$ và $\varepsilon = 10^{-6}$, đây là một dịch chuyển $0.1$. Kết quả tiếp theo chỉ ra rằng không có thay đổi nhỏ nào làm tệ hơn.

::: proposition prop:evc-jordan-perturbation (Một khối Jordan dưới một thay đổi nhỏ bất kỳ) {lean="none: chứng minh cần một cận của định thức của một khối Jordan bị nhiễu, và nó dài"}
Cho $J = J_n(\lambda)$ là một khối Jordan, và cho $\lVert E \rVert_2 = \varepsilon \le 1/n$. Khi đó mọi trị riêng $\mu$ của $J + E$ thỏa mãn $\lvert \mu - \lambda \rvert \le (n \varepsilon)^{1/n}$.
:::

::: proof
Viết $J = \lambda I + N$, với $N$ là phép dịch có các số một phía trên đường chéo, nên $N^{n} = 0$ và $\lVert N^{k} \rVert_2 = 1$ với $k < n$. Đặt $\delta = \lvert \mu - \lambda \rvert > 0$. Khi đó $J - \mu I = -(\mu - \lambda)(I - N/(\mu - \lambda))$, và chuỗi hình học hữu hạn cho
$$ (J - \mu I)^{-1} = -\sum_{k = 0}^{n - 1} \frac{N^{k}}{(\mu - \lambda)^{k + 1}} , \qquad \lVert (J - \mu I)^{-1} \rVert_2 \le \sum_{k = 1}^{n} \delta^{-k} . $$
Vì $J + E - \mu I = (J - \mu I)(I + (J - \mu I)^{-1} E)$ suy biến, $\lVert (J - \mu I)^{-1} E \rVert_2 \ge 1$. Nếu $\delta > 1$, tổng nhiều nhất là $n/\delta$, nên $1 \le n\varepsilon/\delta < n \varepsilon \le 1$, mâu thuẫn. Vậy $\delta \le 1$, tổng nhiều nhất là $n \delta^{-n}$, và $1 \le n \delta^{-n} \varepsilon$.
:::

@fig:evc-jordan so sánh thay đổi ở góc với các thay đổi ngẫu nhiên có cùng cỡ. Các thay đổi ngẫu nhiên đặt ít trọng số hơn vào góc và dời các trị riêng ít hơn một chút, nhưng cỡ $\varepsilon^{1/n}$ là như nhau.

::: figure fig:evc-jordan {fig=c1-evc-jordan width=0.5}
Các trị riêng của $J_6(0) + E$ với $\lVert E \rVert_2 = 10^{-6}$. Màu nhấn: $E = 10^{-6} e_6 e_1^{\mathsf T}$, sáu điểm trên vòng tròn bán kính $\varepsilon^{1/6} = 0.1$. Màu xám: 30 ma trận $E$ ngẫu nhiên.
:::

Một ma trận gần một khối Jordan, như ma trận tam giác của @fig:evc-opening, có các trị riêng đơn với các số điều kiện rất lớn. Khi đó cận bậc một chỉ đúng với các thay đổi rất nhỏ, và vượt quá chúng thì hành vi của @prop:evc-jordan-perturbation chiếm ưu thế.

::: pitfall pit:evc-small-residual
Một phần dư nhỏ không có nghĩa là một trị riêng chính xác. Nếu $\lVert A x - \mu x \rVert_2 = r$ với $\lVert x \rVert_2 = 1$, thì $\mu$ là một trị riêng chính xác của $A - r_{\mathrm{vec}} x^{*}$, một thay đổi có chuẩn $r$, với $r_{\mathrm{vec}} = A x - \mu x$. Sai số trong $\mu$ vẫn có thể là $\kappa(\lambda) r$. Chỉ với các ma trận chuẩn tắc thì phần dư mới là một cận của sai số.
:::

::: check chk:evc-conditioning
1. Tìm $\kappa(\lambda)$ cho cả hai trị riêng của $\begin{pmatrix} 1 & 10 \\ 0 & 1.1 \end{pmatrix}$.
2. Vì sao $\kappa(\lambda) = 1$ với mọi trị riêng đơn của một ma trận đối xứng thực?
3. Một thay đổi cỡ $10^{-12}$ được thực hiện trên $J_4(0)$. Trị riêng của nó có thể di chuyển bao xa?
:::
