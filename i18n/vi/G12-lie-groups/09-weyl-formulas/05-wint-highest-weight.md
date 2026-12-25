---
title: "Định lý trọng cao nhất"
source: content/G12-lie-groups/09-weyl-formulas/05-wint-highest-weight.md
source_hash: "90d0c645"
translator: agent
reviewed_by: ""
---

Những trọng nào là trọng cao nhất, và trọng cao nhất có xác định biểu diễn không?

## Danh sách các biểu diễn bất khả quy

::: theorem thm:wint-highest-weight (Định lý trọng cao nhất) {lean="none: chứng minh cần công thức đặc trưng Weyl và định lý Peter-Weyl, mà thư viện này chưa phát biểu"}
Cho $G$ là một nhóm Lie compact liên thông với một xuyến tối đại $T$, và cố định các nghiệm dương. Ánh xạ đưa $V$ đến trọng cao nhất của nó là một song ánh từ tập $\widehat G$ các biểu diễn bất khả quy, sai khác một đẳng cấu, đến tập các trọng trội trong $X^*(T)$.
:::

Ta viết $V(\lambda)$ cho biểu diễn có trọng cao nhất $\lambda$, và $\chi_\lambda$ cho đặc trưng của nó.

::: proof
*Các biểu diễn khác nhau có các trọng khác nhau.* Trọng cao nhất $\lambda$ xác định $\chi_V$ trên các phần tử chính quy của $T$ (@thm:wint-character-formula). Các phần tử này trù mật trong $T$, vì phần bù của chúng đóng và có độ đo $0$, và $\chi_V$ liên tục. Vậy $\lambda$ xác định $\chi_V$ trên $T$ và trên $G$, và do đó xác định $V$ (@cor:pewe-characters).

*Mỗi trọng trội đều xuất hiện.* Giả sử một $\lambda \in X^*(T)$ trội không là trọng cao nhất của $V \in \widehat G$ nào. Ta tìm một hàm lớp mâu thuẫn với @cor:pewe-class-functions.

Với một hàm lớp liên tục $F$ trên $G$, cho
$$ \Lambda(F) = \frac{1}{|W|}\int_T F|_T\,A_\rho\,\overline{A_{\lambda + \rho}} \, dt . $$ {#eq:wint-functional}
Theo @eq:wint-class và @eq:wint-a-rho, trung bình của $|F|_T A_\rho|^2$ trên $T$ là $|W|\,\lVert F \rVert^2$. Vậy theo bất đẳng thức Cauchy-Schwarz, $|\Lambda(F)| \le \lVert F \rVert$. Cho $V \in \widehat G$ có trọng cao nhất $\mu$. Khi đó $\chi_VA_\rho = A_{\mu + \rho}$ và $\mu \ne \lambda$, nên $\Lambda(\chi_V) = 0$ theo @lem:wint-alternating. Theo @cor:pewe-class-functions, có các tổ hợp hữu hạn $s_n$ của các $\chi_V$ với $\lVert F - s_n \rVert \to 0$. Chúng liên tục, và $\Lambda(s_n) = 0$. Vậy $|\Lambda(F)| = |\Lambda(F - s_n)| \le \lVert F - s_n \rVert \to 0$, và $\Lambda(F) = 0$ với mọi $F$ liên tục.

Bây giờ xét tổng trên nhóm Weyl
$$ S_\lambda = \sum_{u \in W} e^{u\lambda} . $$ {#eq:wint-orbit-sum}
Nó là một hàm liên tục trên $T$ bất biến dưới $W$. Theo @cor:mtor-classes, nó là một hàm liên tục trên không gian các lớp liên hợp, nên nó mở rộng thành một hàm lớp liên tục $F$ trên $G$. Hàm $S_\lambda A_\rho$ phản đối xứng, với các hệ số nguyên. Ta tìm hệ số của $e^{\lambda + \rho}$. Một tích $e^{u\lambda}e^{w\rho}$ cho số hạng này nếu $u\lambda = \lambda + (\rho - w\rho) \ge \lambda$. Nhưng $u\lambda \le \lambda$. Vậy $u\lambda = \lambda$ và $w = e$. Hệ số là số $k$ các $u \in W$ với $u\lambda = \lambda$, và $k \ge 1$. Theo @lem:wint-alternating, $\Lambda(F) = k \ne 0$. Đây là một mâu thuẫn.
:::

Chứng minh này không dựng $V(\lambda)$. Nó cho thấy rằng nếu thiếu $V(\lambda)$ thì các đặc trưng không phải là một hệ đầy đủ. Mục 9.8 tìm $V(\lambda)$ như một không gian hàm trên $G$.

::: example ex:wint-lists (Danh sách cho một số nhóm)
- *$SU(2)$.* Các trọng trội là các $m\frac\alpha2$ với $m \ge 0$, và $V(m\frac\alpha2) = V_m$. Đây là danh sách của @thm:sutw-irreducible và @thm:sutw-complete.
- *$SO(3)$.* Các trọng trội là các $l\alpha$ với $l \ge 0$. Chúng ứng với các $V_m$ có $m = 2l$ chẵn.
- *$SU(3)$.* Có một biểu diễn $V(a, b)$ cho mỗi cặp số nguyên $a, b \ge 0$, với trọng cao nhất $a\omega_1 + b\omega_2$.
- *$U(n)$.* Có một biểu diễn cho mỗi dãy số nguyên $\lambda_1 \ge \dots \ge \lambda_n$. Dãy $(1, \dots, 1)$ ứng với định thức, và $(-1, \dots, -1)$ ứng với nghịch đảo của nó.
:::

Cho $G$ nửa đơn. Đạo hàm của $V(\lambda)$ là một môđun bất khả quy của đại số Lie phức $\mathfrak{g}_{\mathbb{C}}$ với cùng các trọng. Vậy nó là môđun $L(\lambda)$ của A9. Đại số $\mathfrak{g}_{\mathbb{C}}$ có một môđun bất khả quy hữu hạn chiều cho mỗi trọng trội của $P$. Nhóm chỉ giữ lại những môđun có trọng trong $X^*(T)$. Theo @prop:wint-lattices, dàn $X^*(T)$ có chỉ số hữu hạn trong $P$. Chương 10 cho thấy rằng chỉ số này là cấp của nhóm cơ bản của $G$.

## Các trọng của $V(\lambda)$

Mọi trọng $\mu$ của $V(\lambda)$ thỏa mãn $\mu \le \lambda$. Tập các trọng bất biến dưới $W$, và do đó $w\mu \le \lambda$ với mọi $w$. Với $SU(3)$, xem @fig:wint-weights.

::: figure fig:wint-weights {fig=g12-wint-weights width=1.0}
Các trọng của các biểu diễn $V(1, 1)$, $V(3, 0)$ và $V(2, 2)$ của $SU(3)$, có các số chiều $8$, $10$ và $27$. Các số là các bội. Trong các hình lục giác, chúng tăng $1$ từ mỗi lớp đến lớp tiếp theo.
:::

Nếu $\mu$ là một trọng tối đại của một biểu diễn $U$, không nhất thiết bất khả quy, thì $U$ chứa $V(\mu)$: có một thành phần bất khả quy có trọng $\mu$, và trọng cao nhất của nó không thể lớn hơn. Ví dụ, $V(\lambda) \otimes V(\mu)$ chứa $V(\lambda + \mu)$. Đối ngẫu của $V(\lambda)$ có các trọng $-\mu$ với $\mu$ là các trọng của $V(\lambda)$. Trọng cao nhất của nó là phần tử trội của quỹ đạo của $-\lambda$. Với $U(n)$, đó là $(-\lambda_n, \dots, -\lambda_1)$, và $V(a, b)^* \cong V(b, a)$ với $SU(3)$.

::: pitfall pit:wint-integral (Nguyên đối với đại số hay đối với nhóm)
Một trọng trội trong $P$ là chưa đủ. Cho $G = SO(3)$ và $\lambda = \frac\alpha2$. Khi đó $A_{\lambda + \rho}/A_\rho = e^{i\theta/2} + e^{-i\theta/2}$ là một hàm tốt trên $\mathfrak{t}$, nhưng nó không là một hàm trên $T$: nó đổi dấu khi $\theta$ tăng $2\pi$. Vậy hãy kiểm tra các giá trị của $\lambda$ trên $X_*(T)$ chứ không chỉ trên các đối nghiệm.
:::

::: check chk:wint-highest-weight
1. Những $V(\lambda)$ nào của $U(n)$ có số chiều $1$?
2. Chứng minh rằng $\Lambda^2\mathbb{C}^4$ đẳng cấu với đối ngẫu của nó như một biểu diễn của $SU(4)$.
3. Biểu diễn bất khả quy nào của $SU(3)$ có trọng cao nhất $\rho$? Không gian trọng $0$ của nó là gì?
:::
