---
title: "Chứng minh với ba biến"
source: content/T8-diophantine-approximation/09-subspace-theorem/07-dsub-three.md
source_hash: "4b7fa7a1"
translator: agent
reviewed_by: ""
---

Trước hết, ta chứng tỏ rằng siêu phẳng $S(Q)$ của $n - 1$ cực tiểu đầu tiên chỉ nhận hữu hạn giá trị. Sau đó, hai công cụ nữa xử lý các trường hợp mà chỉ $\lambda_1(Q)$ nhỏ.

## Cực tiểu áp chót

::: theorem thm:dsub-penultimate (Định lý Schmidt về cực tiểu áp chót) {lean="none: rests on Roth's lemma, which is not in Mathlib"}
Cho $n \geq 2$, cho $L_1, \dots, L_n$ là các dạng độc lập với hệ số đại số thực, $c \in \mathbb{R}^n$ với $\sum c_i = 0$, và $\delta > 0$. Có $Q_0$ và hữu hạn siêu phẳng sao cho với mọi $Q \geq Q_0$ có $\lambda_{n-1}(Q) \leq Q^{-\delta}$, ta có $\lambda_{n-1}(Q) < \lambda_n(Q)$, và $S(Q)$ là một trong các siêu phẳng này.
:::

Nếu $\lambda_{n-1} < \lambda_n$, thì $S(Q)$ không phụ thuộc vào cách chọn các $v_j$: theo @prop:dgeo-minima-attained, nó là không gian sinh bởi mọi điểm nguyên $x$ với $\lvert x\rvert_{\Pi_c(Q)} < \lambda_n(Q)$.

::: proof
Theo phép đổi thang ở cuối @sec:dsub-parametric, ta có thể giả sử $\lvert c_i\rvert \leq 1$ và $\delta \leq 1$. Vì $\lambda_1 \cdots \lambda_{n-1} \leq Q^{-(n-1)\delta}$, @eq:dsub-product cho $\lambda_n(Q) \geq (\lvert D\rvert/n!)\,Q^{(n-1)\delta} > 1 > \lambda_{n-1}(Q)$ với $Q$ lớn.

Nếu $V(I) \neq 0$, phần 1 của @prop:dsub-dichotomy cho một siêu phẳng duy nhất với mọi $Q$ lớn. Cho $V(I) = 0$, và giả sử tập $\mathcal{Q}$ gồm mọi $Q$ với $\lambda_{n-1}(Q) \leq Q^{-\delta}$ không bị chặn. Ta sẽ suy ra một mâu thuẫn. Khi đó $\mathcal{Q}$ bị chặn, và định lý đúng với một $Q_0$ lớn hơn mọi phần tử của nó. Gọi $C$ và $C'$ là các hằng số của @prop:dsub-polynomial và @lem:dsub-vanishing; chúng chỉ phụ thuộc vào các dạng và $\delta$. Viết $H_h = \lvert N(Q_h)\rvert$. Theo @prop:dsub-dichotomy, $Q^{\gamma/2} \leq \lvert N(Q)\rvert \leq Q^n$ với $Q \in \mathcal{Q}$ lớn, trong đó $\gamma = (n - 1)\delta/(2d)$.

Các số được chọn theo thứ tự sau. Mỗi lựa chọn chỉ phụ thuộc vào các lựa chọn trước nó.

1. Đặt $\varepsilon = \delta/(4n)$ và $\rho = 2n^2/\gamma$.
2. Chọn một số nguyên $m \geq nd\rho/(2\varepsilon^2)$.
3. Đặt $\theta = \delta m/(8\rho)$ và $\omega = \min(10^{-2^{m-1}}, (\theta/20)^{2^{m-1}})$. Khi đó $10\,\omega^{2^{1-m}} \leq \theta/2$.
4. Chọn $Q_1 \in \mathcal{Q}$ lớn đến mức $Q_1 > C'$, $H_1^{\omega/(n-1)} \geq \max(64, C^2)$, và $Q^{\gamma/2} \leq \lvert N(Q)\rvert \leq Q^n$ với mọi $Q \in \mathcal{Q}$ có $Q \geq Q_1$.
5. Với $h = 1, \dots, m - 1$, chọn một số $Q_{h+1} \in \mathcal{Q}$ với $Q_{h+1} \geq Q_h$ và $H_{h+1} \geq H_h^{2(n-1)/\omega}$. Số này tồn tại, vì $H(S(Q)) \geq Q^\gamma$ không bị chặn trên $\mathcal{Q}$.
6. Chọn một số nguyên $r_1$ với $\omega r_1\log H_1 \geq 2\log H_m$, và đặt $r_h = \lceil(n - 1)r_1\log H_1/\log H_h\rceil$ với $h \geq 2$.
7. Lấy đa thức $P$ của @prop:dsub-polynomial cho các $m$, $r$, $\varepsilon$, $\rho$ và $Q_1, \dots, Q_m$ này.

Ta kiểm tra các giả thiết theo các bước có đánh số.

*Bước 1: các bậc.* Theo mục 6 của danh sách, $\log H_h \leq \log H_m \leq \frac\omega2r_1\log H_1$. Vậy với $h \geq 2$, số $r_h\log H_h$ nằm giữa $(n - 1)r_1\log H_1$ và $nr_1\log H_1$, và $r_h \geq (n - 1)r_1\log H_1/\log H_m \geq 2/\omega$. Với mục 5,
$$ r_{h+1} \leq \frac{(n-1)r_1\log H_1}{\log H_{h+1}} + 1 \leq \frac\omega{2(n-1)}\cdot\frac{(n-1)r_1\log H_1}{\log H_h} + 1 \leq \frac\omega2r_h + 1 \leq \omega r_h . $$
Với $h \geq 2$, phân số ở giữa không quá $r_h$, và với $h = 1$, nó là $(n - 1)r_1$. Bước cuối dùng $r_h \geq 2/\omega$, còn $r_1 \geq 2/\omega$ đúng theo mục 6. Đây là giả thiết 2 của @thm:dsub-roth-lemma, và $\sum r_h \leq 2r_1$.

*Bước 2: tỉ số $\rho$.* Vì $\frac\gamma2\log Q_h \leq \log H_h \leq n\log Q_h$, Bước 1 (và với $h = 1$ là định nghĩa) cho thấy $E_h = r_h\log Q_h$ nằm giữa $r_1\log H_1/n$ và $(2n/\gamma)r_1\log H_1$ với mọi $h$. Vậy $\beta_h \leq 2n^2/\gamma = \rho$, như @sec:dsub-index giả sử, và @prop:dsub-polynomial áp dụng được theo mục 2 của danh sách.

*Bước 3: sự triệt tiêu.* Mọi $Q_h$ thuộc $\mathcal{Q}$, $Q_h \geq Q_1 > C'$, và $\varepsilon = \delta/(4n)$. Vậy theo @lem:dsub-vanishing, $P$ có chỉ số ít nhất là $\theta$ dọc theo $S(Q_1) \times \dots \times S(Q_m)$.

*Bước 4: bổ đề Roth.* Giả thiết 1 của @thm:dsub-roth-lemma đúng theo mục 3 của danh sách, và giả thiết 2 đúng theo Bước 1. Giả thiết 3 đúng theo mục 6 và mục 4 của danh sách. Giả thiết 4 đúng vì $H(P) \leq C^{\sum r_h} \leq C^{2r_1} \leq H_1^{\omega r_1/(n-1)}$. Vậy chỉ số không quá $10\,\omega^{2^{1-m}} \leq \theta/2$.

Bước 3 và Bước 4 mâu thuẫn với nhau.
:::

Định lý đúng với mọi $n$. Nó không cho @thm:dsub-parametric với $n \geq 3$, vì một nghiệm chỉ làm cho $\lambda_1(Q)$ nhỏ.

## Bổ đề Davenport

Bổ đề tiếp theo nâng một cực tiểu thứ nhất nhỏ lên bằng cách co vật lồi theo một hướng. @fig:dsub-davenport cho thấy điều đó với hai dạng.

::: figure fig:dsub-davenport {fig=t8-dsub-davenport width=0.95}
Dàn $\{(q, q\sqrt2 - p)\}$ theo các tọa độ $u_1 = L_1$, $u_2 = L_2$, với hộp $\lvert u_1\rvert \leq A_1$, $\lvert u_2\rvert \leq A_2$ (bên trái) và với $A_2$ chia cho $R = 3$ (bên phải). Chuẩn của $v_1$ tăng theo thừa số $R$, còn cực tiểu thứ hai tăng theo một thừa số bị chặn.
:::

::: lemma lem:dsub-davenport (Bổ đề Davenport) {lean="none: Mathlib has no successive minima of a lattice"}
Cho $K$ là vật lồi $\lvert L_k(x)\rvert \leq A_k$ với $k = 1, \dots, n$, với các cực tiểu $\lambda_1, \dots, \lambda_n$ đối với $\mathbb{Z}^n$, và cho $v_1$ đạt $\lambda_1$. Chọn $k$ với $\lvert L_k(v_1)\rvert = \lambda_1A_k$. Cho $R \geq 1$ với $R\lambda_1 \leq \lambda_2$, và gọi $K'$ là vật lồi khi thay $A_k$ bằng $A_k/R$, với các cực tiểu $\nu_j$. Khi đó
$$ \nu_1 = R\lambda_1 , \qquad \lambda_j \leq \nu_j \leq \frac{C_n\,n!}{2^n}\,\lambda_j \quad (j = 2, \dots, n) . $$
Với $n = 3$, hằng số là $\frac34C_3 = 59.54\ldots$.
:::

::: proof
Chuẩn của $K'$ là $\lvert x\rvert_{K'} = \max(R\lvert L_k(x)\rvert/A_k, \max_{l\neq k}\lvert L_l(x)\rvert/A_l)$. Vậy $\lvert x\rvert_K \leq \lvert x\rvert_{K'} \leq R\lvert x\rvert_K$, và $\lambda_j \leq \nu_j$ với mọi $j$.

*Cực tiểu thứ nhất.* Ta có $\lvert v_1\rvert_{K'} = \max(R\lambda_1, \text{các số} \leq \lambda_1) = R\lambda_1$. Vectơ $v_1$ là nguyên thủy, vì $v_1/t$ với một số nguyên $t \geq 2$ sẽ ngắn hơn. Vậy một điểm nguyên $x \neq 0$ trên đường thẳng của $v_1$ là $tv_1$ với $\lvert t\rvert \geq 1$, và $\lvert x\rvert_{K'} \geq R\lambda_1$. Một điểm $x$ ngoài đường thẳng này có $\lvert x\rvert_{K'} \geq \lvert x\rvert_K \geq \lambda_2 \geq R\lambda_1$, theo @prop:dgeo-minima-attained. Vậy $\nu_1 = R\lambda_1$.

*Các cực tiểu khác.* Ta có $\operatorname{vol}K' = \operatorname{vol}K/R$. Áp dụng @cor:dgeo-second-general cho $K'$ và phần 1 của @thm:dgeo-second-theorem cho $K$, ta được
$$ \nu_1\cdots\nu_n \leq \frac{C_nR}{\operatorname{vol}K} \leq \frac{C_n\,n!}{2^n}\,R\,\lambda_1\cdots\lambda_n . $$
Chia cho $\nu_1 = R\lambda_1$. Mỗi thừa số $\nu_j/\lambda_j$ với $j \geq 2$ ít nhất là $1$, nên mỗi thừa số không quá tích $\prod_{j\geq2}\nu_j/\lambda_j \leq C_nn!/2^n$.
:::

Một chương trình đã kiểm tra bổ đề trên $1000$ dàn ngẫu nhiên với $n = 3$, mỗi dàn với ba giá trị của $R$ nằm giữa $1$ và $\lambda_2/\lambda_1$. Tỉ số $\nu_j/\lambda_j$ lớn nhất là $1.68\ldots$, và $\nu_1 = R\lambda_1$ đúng trong mọi lần.

## Ba biến

::: theorem thm:dsub-three (Định lý dạng tham số với ba biến) {lean="none: rests on Roth's lemma, which is not in Mathlib"}
Khẳng định của @thm:dsub-parametric đúng với $n = 3$. Vậy khẳng định của @thm:dsub-subspace đúng với $n = 3$.
:::

::: proof
Câu thứ hai suy ra từ câu thứ nhất theo @prop:dsub-reduction. Cho $\lvert c_i\rvert \leq 1$ và $\delta \leq 1$, và cho $x \neq 0$ là một điểm nguyên với $\lvert x\rvert_{\Pi_c(Q)} \leq Q^{-\delta}$, nên $\lambda_1(Q) \leq Q^{-\delta}$. Có ba trường hợp đối với $\lambda_2(Q)$. Mỗi trường hợp dùng @thm:dsub-penultimate cho một trong hữu hạn hệ, và $Q_0$ là cận lớn nhất trong các cận của chúng.

*Trường hợp 1: $\lambda_2 \leq Q^{-\delta/2}$.* Theo @thm:dsub-penultimate với $\frac\delta2$, $S(Q)$ thuộc một tập hữu hạn. Vì $\lvert x\rvert_{\Pi_c(Q)} \leq Q^{-\delta} < \lambda_3(Q)$, điểm $x$ nằm trong $S(Q)$.

*Trường hợp 2: $Q^{-\delta/2} < \lambda_2 \leq Q^{\delta/12}$.* Ở đây chỉ $\lambda_1$ nhỏ, và bổ đề Davenport làm cho $\lambda_2$ cũng nhỏ. Lấy $R = Q^{\delta/2}$, nên $R\lambda_1 \leq Q^{-\delta/2} < \lambda_2$. Cho $k$ như trong @lem:dsub-davenport, và $c'' = c + \frac\delta6(1, 1, 1) - \frac\delta2e_k$. Khi đó $\sum c''_i = 0$, và $\Pi_{c''}(Q) = Q^{\delta/6}K'$. Các cực tiểu của nó là $\nu''_j = Q^{-\delta/6}\nu_j$, nên $\nu''_1 \leq Q^{-2\delta/3}$ và $\nu''_2 \leq 59.6\,Q^{-\delta/12} \leq Q^{-\delta/24}$ với $Q$ lớn. Vậy theo @thm:dsub-penultimate cho $c''$ và $\frac\delta{24}$, mặt phẳng $S''(Q)$ của $\Pi_{c''}(Q)$ thuộc một tập hữu hạn. Có ba vectơ $c''$, mỗi $k$ cho một vectơ. Cuối cùng, $\lvert x\rvert_{\Pi_{c''}(Q)} \leq Q^{-2\delta/3}$, và số này nhỏ hơn $\nu''_3$ theo @eq:dsub-product. Vậy $x \in S''(Q)$.

*Trường hợp 3: $\lambda_2 > Q^{\delta/12}$.* Ở đây, và chỉ ở đây, ta dùng tính đối ngẫu. Xét vật lồi $\Pi^\dagger$ của các dạng đối ngẫu $L^*_i$ với các số mũ $-c$. Theo @eq:dsub-dual-minima với $i = 2$, cực tiểu thứ hai của nó là $\mu_2 \leq c(3)/\lambda_2 \leq Q^{-\delta/24}$ với $Q$ lớn. Các dạng $L^*_i$ có hệ số đại số thực, là các phần tử của $M^{-\mathsf T}$. Vậy theo @thm:dsub-penultimate cho chúng và $\frac\delta{24}$, mặt phẳng $T(Q)$ sinh bởi $w_1, w_2$ thuộc một tập hữu hạn, trong đó các $w_j$ đạt $\mu_1$ và $\mu_2$. Bây giờ
$$ \lvert w_j \cdot x\rvert = \Bigl\lvert\sum_iL^*_i(w_j)L_i(x)\Bigr\rvert \leq \sum_i\mu_jQ^{-c_i}\,Q^{c_i-\delta} \leq 3\mu_jQ^{-\delta} < 1 , $$
nên $w_j \cdot x = 0$ với $j = 1, 2$. Vậy $x$ nằm trên đường thẳng $T(Q)^\perp$. Một mặt phẳng của vật lồi đối ngẫu cho một đường thẳng của vật lồi ban đầu, và hữu hạn mặt phẳng cho hữu hạn đường thẳng.

*Trường hợp $Q$ nhỏ.* Với $Q < Q_0$, ta có $\lvert L_i(x)\rvert \leq Q_0$, nên $x$ thuộc một tập bị chặn, và chỉ có hữu hạn điểm như vậy.
:::

::: check chk:dsub-three
1. Trong Trường hợp 2, hãy kiểm tra rằng $\sum c''_i = 0$ và $\Pi_{c''}(Q) = Q^{\delta/6}K'$.
2. Vì sao Trường hợp 3 cho một đường thẳng chứ không phải một mặt phẳng?
3. Trong mục 5 của danh sách, vì sao $Q_{h+1}$ phải ít nhất là $Q_h$?
:::
