---
title: "Các trọng"
source: content/A20-kac-moody-algebras/06-integrable-highest-weight/06-ihwm-weights.md
source_hash: "050370ec"
translator: agent
reviewed_by: ""
---

Với một ma trận afin và $\Lambda \in P_+$ có mức dương, các trọng của $L(\Lambda)$ là các ảnh dưới nhóm Weyl của các trọng trội dưới $\Lambda$. Chúng nằm dưới một paraboloit.

Trong mục này $A$ là ma trận không phân tích được kiểu afin với các chỉ số $0, \dots, \ell$, với $\delta = \sum_i a_i \alpha_i$ và $K = \sum_i a_i^\vee \alpha_i^\vee$ như trong @def:ivbf-normalized; các nhãn và các đối nhãn là các số nguyên dương (@def:gcmx-marks). *Mức* của $\lambda$ là $\langle \lambda, K \rangle$ (@def:afla-level).

Cho $\Lambda \in P_+$ với $m_i = \langle \Lambda, \alpha_i^\vee \rangle$, và cho $P(\Lambda)$ là tập các trọng của $L(\Lambda)$. Mức của $\Lambda$ là $k = \sum_i a_i^\vee m_i \ge 0$. Các nghiệm có mức $0$, nên mọi phần tử của $P(\Lambda)$ có mức $k$. Vì $\langle \delta, \alpha_i^\vee \rangle = 0$, $W$ giữ cố định $\delta$.

## Mức 0

Nếu $k = 0$, thì mọi $m_i = 0$, nên mỗi $f_i$ triệt tiêu $v$ theo @thm:ihwm-integrable, và $L(\Lambda) = \mathbb{C}v$. Ngoài ra $\Lambda = (\langle \Lambda, d \rangle / a_0)\delta$. Vậy ở mức $0$ các môđun khả tích $L(\Lambda)$ có chiều $1$. Từ nay $k > 0$.

## Bổ đề về giá

::: lemma lem:ihwm-support (Một giá trị dương trên giá) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Cho $\lambda \in P_+$ có mức $k > 0$, và cho $\beta = \sum_j b_j \alpha_j \in Q_+$ với $\beta \ne 0$. Khi đó có một chỉ số $j$ với $b_j > 0$ và $\langle \lambda + \beta, \alpha_j^\vee \rangle > 0$.
:::

::: proof
Cho $S$ là tập các $j$ với $b_j > 0$, và giả sử rằng $\langle \lambda + \beta, \alpha_j^\vee \rangle \le 0$ với mọi $j \in S$. Vì $\langle \lambda, \alpha_j^\vee \rangle \ge 0$, điều này cho $\langle \beta, \alpha_j^\vee \rangle = \sum_i a_{ji} b_i \le 0$ với $j \in S$.

*Trường hợp $S \ne \{0, \dots, \ell\}$.* Cho $C$ là một thành phần liên thông của sơ đồ của $A_S$, và cho $b_C$ là vectơ gồm các $b_i$ với $i \in C$. Với $j \in C$ và $i \in S \setminus C$ ta có $a_{ji} = 0$, và $b_i = 0$ ngoài $S$. Vậy $(A_C b_C)_j = \sum_i a_{ji} b_i \le 0$ với $j \in C$, nghĩa là $A_C(-b_C) \ge 0$. Theo @prop:gcmx-affine-submatrix, $A_C$ có kiểu hữu hạn, nên @def:gcmx-types cho $-b_C > 0$ hoặc $b_C = 0$. Cả hai đều sai, vì mọi thành phần của $b_C$ đều dương.

*Trường hợp $S = \{0, \dots, \ell\}$.* Lúc này $A(-b) \ge 0$, và @def:gcmx-types, áp dụng cho kiểu afin, cho $Ab = 0$. Vậy $\langle \lambda, \alpha_j^\vee \rangle = \langle \lambda + \beta, \alpha_j^\vee \rangle \le 0$ với mọi $j$. Do đó $\lambda$ bằng $0$ trên mọi $\alpha_j^\vee$, và mức của nó là $0$. Điều này sai.
:::

## Mọi trọng

::: proposition prop:ihwm-weights (Các trọng của $L(\Lambda)$ trong trường hợp afin) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Cho $A$ là một ma trận không phân tích được kiểu afin, và cho $\Lambda \in P_+$ có mức $k > 0$.

1. $P(\Lambda)$ là tập các $w\lambda$ với $w \in W$, $\lambda \in P_+$ và $\lambda \le \Lambda$.
2. Nếu $\lambda \in P(\Lambda)$, thì $\lambda - \delta \in P(\Lambda)$, và $\lambda + n\delta \notin P(\Lambda)$ với mọi $n$ đủ lớn.
3. Chọn một dạng bất biến chuẩn (@def:ivbf-standard); nó tồn tại, vì $A$ đối xứng hóa được theo @thm:gcmx-form. Khi đó $|\lambda|^2 \le |\Lambda|^2$ với mỗi $\lambda \in P(\Lambda)$, và dấu bằng xảy ra khi và chỉ khi $\lambda \in W\Lambda$.
:::

::: proof
*Phần 1.* Cho $\lambda \in P(\Lambda)$. Theo @cor:ihwm-dominant-orbit có một $w$ với $w\lambda \in P_+$, và $w\lambda \in P(\Lambda)$, nên $w\lambda \le \Lambda$. Khi đó $\lambda = w^{-1}(w\lambda)$ có dạng đã nêu.

Ngược lại, $P(\Lambda)$ ổn định dưới $W$ theo @cor:ihwm-dominant-orbit, nên chỉ cần chỉ ra $\lambda \in P(\Lambda)$ với $\lambda \in P_+$ và $\lambda \le \Lambda$. Một $\lambda$ như vậy có mức $k$. Trong số các $\mu \in P(\Lambda)$ với $\mu \ge \lambda$, chọn một phần tử sao cho chiều cao của $\beta = \mu - \lambda$ nhỏ nhất; có một phần tử như vậy, vì $\Lambda$ là một $\mu$ như thế. Giả sử $\beta \ne 0$. Theo @lem:ihwm-support có một $j$ với $b_j > 0$ và $\langle \mu, \alpha_j^\vee \rangle = \langle \lambda + \beta, \alpha_j^\vee \rangle > 0$. Phần 3 của @prop:ihwm-weyl-invariance cho $\mu - \alpha_j \in P(\Lambda)$. Vì $b_j > 0$, cũng có $\mu - \alpha_j \ge \lambda$, với hiệu có chiều cao nhỏ hơn. Điều này sai, nên $\beta = 0$ và $\lambda = \mu \in P(\Lambda)$.

*Phần 2.* Cho $w\lambda = \mu \in P_+$ như trên. Khi đó $\langle \mu - \delta, \alpha_j^\vee \rangle = \langle \mu, \alpha_j^\vee \rangle \ge 0$, nên $\mu - \delta \in P_+$, và $\Lambda - (\mu - \delta) = (\Lambda - \mu) + \delta \in Q_+$. Theo phần 1, $\mu - \delta \in P(\Lambda)$, và do đó $\lambda - \delta = w^{-1}(\mu - \delta) \in P(\Lambda)$. Với khẳng định thứ hai, $\lambda + n\delta \le \Lambda$ không còn đúng khi $n \operatorname{ht}\delta > \operatorname{ht}(\Lambda - \lambda)$.

*Phần 3.* Dạng trên $\mathfrak{h}^*$ là $W$-bất biến theo phần 5 của @prop:rirt-real. Với $\mu = w\lambda \in P_+$ như trên, $|\lambda|^2 = |\mu|^2$. Cho $\beta = \Lambda - \mu = \sum_j b_j \alpha_j \in Q_+$. Khi đó
$$ |\Lambda|^2 - |\mu|^2 = (\Lambda - \mu \mid \Lambda + \mu) = \sum_j b_j \frac{\langle \Lambda + \mu, \alpha_j^\vee \rangle}{\varepsilon_j} , $$
vì $(\alpha_j \mid \nu) = \langle \nu, \alpha_j^\vee \rangle / \varepsilon_j$ với dạng chuẩn (@def:ivbf-standard). Mỗi số hạng đều $\ge 0$, nên $|\lambda|^2 \le |\Lambda|^2$. Giả sử có dấu bằng và $\beta \ne 0$. Khi đó $\langle \Lambda, \alpha_j^\vee \rangle = 0$ với mỗi $j$ có $b_j > 0$. Nhưng @lem:ihwm-support cho $\mu$ và $\beta$ cho một $j$ với $b_j > 0$ và $\langle \mu + \beta, \alpha_j^\vee \rangle = \langle \Lambda, \alpha_j^\vee \rangle > 0$. Vậy dấu bằng cho $\beta = 0$ và $\lambda = w^{-1}\Lambda$. Ngược lại $|w\Lambda|^2 = |\Lambda|^2$.
:::

Phần 1 không đúng ở mức $0$, khi đó $\Lambda - \delta \in P_+$ nhưng $P(\Lambda) = \{\Lambda\}$.

## Dây và trọng cực đại

Theo phần 2, mỗi trọng nằm trên một dây $\mu, \mu - \delta, \mu - 2\delta, \dots$ trong $P(\Lambda)$ đi xuống không có điểm dừng, với $\mu + \delta \notin P(\Lambda)$.

::: definition def:ihwm-maximal (Trọng cực đại) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Theo định nghĩa, một trọng $\lambda \in P(\Lambda)$ là một **trọng cực đại** của $L(\Lambda)$ nếu $\lambda + \delta \notin P(\Lambda)$.
:::

Vậy $P(\Lambda)$ là hợp rời của các dây $\lambda - n\delta$ ($n \ge 0$) dưới các trọng cực đại $\lambda$. Vì $W$ giữ cố định $\delta$, nó hoán vị các trọng cực đại, nên mỗi trọng cực đại nằm trong quỹ đạo của một trọng cực đại trội.

Chỉ có hữu hạn trọng cực đại trội. Với một trọng như vậy, $\lambda$, các số nguyên $\langle \lambda, \alpha_j^\vee \rangle \ge 0$ thỏa mãn $\sum_j a_j^\vee \langle \lambda, \alpha_j^\vee \rangle = k$, nên chúng tạo thành một trong hữu hạn bộ số. Nếu $\lambda'$ có cùng bộ số đó, thì $\lambda - \lambda' = \sum_j c_j \alpha_j$ với $c \in \mathbb{Z}^{\ell + 1}$, vì cả hai đều nằm trong $\Lambda - Q_+$, và $Ac = 0$. Hạt nhân của $A$ là bao tuyến tính của các nhãn, và các nhãn có ước chung lớn nhất bằng $1$, nên $\lambda - \lambda' \in \mathbb{Z}\delta$, và $\lambda = \lambda'$ vì cả hai đều là trọng trên cùng của các dây. Với $A$ không xoắn, điều này phù hợp với phần 3 của @prop:afla-weights.

::: example ex:ihwm-weights-affine (Các trọng của ba môđun của $\widehat{\mathfrak{sl}}_2$)
Lấy $(2, -2; -2, 2)$ với các chỉ số $0, 1$, nên $\delta = \alpha_0 + \alpha_1$, và dạng chuẩn hóa. Theo @eq:ivbf-light-cone, $|\Lambda_0 + m\alpha_1 - n\delta|^2 = 2m^2 - 2n$.

Với $\lambda = \Lambda_0 - a\alpha_0 - b\alpha_1$ ta được $\langle \lambda, \alpha_1^\vee \rangle = 2(a - b)$ và $\langle \lambda, \alpha_0^\vee \rangle = 1 - 2(a - b)$, cả hai đều $\ge 0$ chỉ khi $a = b$. Vậy các trọng trội dưới $\Lambda_0$ là các $\Lambda_0 - n\delta$, và
$$ P(\Lambda_0) = \{\Lambda_0 + m\alpha_1 - n\delta : n \ge m^2\} . $$ {#eq:ihwm-weights-l0}
Biên $n = m^2$ là quỹ đạo $W\Lambda_0$, trên đó $|\lambda|^2 = |\Lambda_0|^2 = 0$ (@fig:ihwm-parabola).

Với $2\Lambda_0$ cùng phép tính đó cho phép $a - b \in \{0, 1\}$. Với $\Lambda_1 = \Lambda_0 + \tfrac12\alpha_1$, các trọng cực đại trội là $2\Lambda_0$ và $2\Lambda_1 - \delta$. Với $\Lambda_0 + \Lambda_1$ các giá trị là $1 \pm 2(a - b)$, và trọng duy nhất là $\Lambda_0 + \Lambda_1$.
:::

::: figure fig:ihwm-parabola {fig=a20-ihwm-parabola width=0.95}
Các trọng $\Lambda_0 + m\alpha_1 - n\delta$ của $L(\Lambda_0)$ cho $\widehat{\mathfrak{sl}}_2$ với $n \le 8$, tại các điểm $(m, -n)$. Chúng lấp đầy miền $n \ge m^2$ dưới parabol $-n = -m^2$. Các điểm trên parabol tạo thành quỹ đạo $W\Lambda_0$, và mỗi cột là một dây $\lambda - n\delta$ dưới một trọng cực đại.
:::

::: pitfall pit:ihwm-maximal-not-dominant (Cực đại không có nghĩa là trội)
Các trọng cực đại của $L(\Lambda_0)$ là các $\Lambda_0 + m\alpha_1 - m^2\delta$, $m \in \mathbb{Z}$, và trong số đó chỉ có $\Lambda_0$ là trội. Ngược lại $\Lambda_0 - \delta$ là trội nhưng không cực đại.
:::

::: check chk:ihwm-weights

1. $\Lambda_0 + 2\alpha_1 - 3\delta$ có phải là một trọng của $L(\Lambda_0)$ không? Còn $\Lambda_0 + 2\alpha_1 - 5\delta$ thì sao? Dùng @eq:ihwm-weights-l0.
2. Với $\widehat{\mathfrak{sl}}_2$ và $\Lambda = 3\Lambda_0$, hãy liệt kê các trọng cực đại trội.
:::
