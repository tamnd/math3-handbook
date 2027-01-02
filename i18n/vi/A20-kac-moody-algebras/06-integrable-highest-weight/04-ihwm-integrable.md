---
title: "Môđun khả tích"
source: content/A20-kac-moody-algebras/06-integrable-highest-weight/04-ihwm-integrable.md
source_hash: "e1ad4417"
translator: agent
reviewed_by: ""
---

Một môđun là khả tích khi mỗi bản sao của $\mathfrak{sl}_2$ trong $\mathfrak{g}(A)$ tác động lên nó như lên một tổng của các môđun có chiều hữu hạn. Khi đó các trọng của nó là nguyên, và nhóm Weyl hoán vị chúng.

Với mỗi chỉ số $i$, các phần tử $e_i, \alpha_i^\vee, f_i$ thỏa mãn $[\alpha_i^\vee, e_i] = 2e_i$, $[\alpha_i^\vee, f_i] = -2f_i$ và $[e_i, f_i] = \alpha_i^\vee$. Vậy bao tuyến tính của chúng là một bản sao $\mathfrak{s}_i$ của $\mathfrak{sl}_2$, và mỗi $\mathfrak{g}$-môđun là một $\mathfrak{s}_i$-môđun. Nhắc lại rằng một toán tử $X$ là [[locally-nilpotent-operator|lũy linh địa phương]] nếu với mỗi vectơ $u$ có một lũy thừa $X^N$ triệt tiêu $u$.

::: definition def:ihwm-integrable (Môđun khả tích) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Theo định nghĩa, một $\mathfrak{g}(A)$-môđun $V$ là một **môđun khả tích** nếu $V = \bigoplus_\lambda V_\lambda$ và mỗi $e_i$ và mỗi $f_i$ tác động lũy linh địa phương lên $V$.
:::

Môđun tầm thường $\mathbb{C}$ là khả tích. Môđun phụ hợp là khả tích: $\mathfrak{g} = \bigoplus_\alpha \mathfrak{g}_\alpha$ với $\mathfrak{g}_0 = \mathfrak{h}$, và $\operatorname{ad} e_i$ và $\operatorname{ad} f_i$ lũy linh địa phương theo @prop:kmal-locally-nilpotent. Một môđun Verma không bao giờ khả tích: theo phần 1 của @prop:ihwm-verma, $f_i^k v_\Lambda \ne 0$ với mọi $k$ (@exr:ihwm-verma-not-integrable). Môđun $L(\Lambda_0)$ của @sec:ihwm-opening là khả tích, như @sec:ihwm-dominant chứng minh.

::: definition def:ihwm-dominant-integral (Trọng nguyên và trọng trội) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Cho
$$ P = \{\lambda \in \mathfrak{h}^* : \langle \lambda, \alpha_i^\vee \rangle \in \mathbb{Z} \text{ với mọi } i\}, \qquad P_+ = \{\lambda \in P : \langle \lambda, \alpha_i^\vee \rangle \ge 0 \text{ với mọi } i\} . $$
Các phần tử của $P$ là các *trọng nguyên*. Theo định nghĩa, các phần tử của $P_+$ là các **trọng trội** của $\mathfrak{g}(A)$.
:::

Với một ma trận kiểu hữu hạn, $\mathfrak{h}'' = 0$, và đây là dàn trọng và các trọng trội của A9 (@def:hwm-weight-lattice, @def:hwm-dominant). Tổng quát, một trọng trong $P$ có thể nhận giá trị bất kỳ trên $\mathfrak{h}''$, nên $P$ không phải là một dàn khi $\det A = 0$. Với mỗi $i$, $r_i$ đưa $P$ vào chính nó, vì $\langle r_i\lambda, \alpha_j^\vee \rangle = \langle \lambda, \alpha_j^\vee \rangle - \langle \lambda, \alpha_i^\vee \rangle a_{ji}$. Vậy $W$ đưa $P$ vào chính nó (@def:rirt-weyl-group).

::: proposition prop:ihwm-weyl-invariance (Các trọng của một môđun khả tích) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Cho $V$ là một $\mathfrak{g}(A)$-môđun khả tích.

1. Với mỗi vectơ trọng $u$ và mỗi $i$, bao tuyến tính của các $f_i^a e_i^b u$ với $a, b \ge 0$ là một $\mathfrak{s}_i$-môđun có chiều hữu hạn. Mỗi trọng của $V$ nằm trong $P$.
2. Tập các trọng ổn định dưới $W$, và $V_{w\lambda} \cong V_\lambda$ như các không gian vectơ với mọi $w \in W$.
3. Nếu $\lambda$ là một trọng và $m = \langle \lambda, \alpha_i^\vee \rangle \ge 0$, thì $\lambda - k\alpha_i$ là một trọng với $k = 0, 1, \dots, m$.
:::

::: proof
*Phần 1.* Cho $u \in V_\lambda$. Có một $e_i^B$ triệt tiêu $u$, và với mỗi $b < B$ có một $f_i^{A_b}$ triệt tiêu $e_i^b u$. Vậy bao tuyến tính $X$ của các $f_i^a e_i^b u$ có chiều hữu hạn. Nó ổn định dưới $f_i$, và dưới $\alpha_i^\vee$, phần tử này tác động lên $f_i^a e_i^b u$ bằng $\langle \lambda, \alpha_i^\vee \rangle + 2b - 2a$. Theo @lem:sltw-commutation, với $w = e_i^b u$,
$$ e_i f_i^a w = f_i^a e_i w + a f_i^{a-1} (\alpha_i^\vee - a + 1) w , $$
và $e_i w = e_i^{b+1} u$. Vậy $X$ cũng ổn định dưới $e_i$. Trên một môđun có chiều hữu hạn trên $\mathfrak{sl}_2$, $\alpha_i^\vee$ chỉ có các trị riêng nguyên, theo @prop:sltw-complete-reducibility và @thm:sltw-classification. Vậy $\langle \lambda, \alpha_i^\vee \rangle \in \mathbb{Z}$ với mọi $i$.

*Phần 2.* Với mỗi $i$ lấy $E = e_i$ và $F = f_i$. Chúng lũy linh địa phương, và trong $\mathfrak{g}$ ta có $[e_i, f_i] = \alpha_i^\vee$, $[h, e_i] = \langle \alpha_i, h \rangle e_i$ và $[h, f_i] = -\langle \alpha_i, h \rangle f_i$. Đây là các hệ thức của @lem:rirt-integrable-invariant, và $V = \bigoplus_\lambda V_\lambda$. Bổ đề đó cho phần 2.

*Phần 3.* Cho $u \in V_\lambda$ khác không, và cho $X$ như trong phần 1. Theo @prop:sltw-complete-reducibility, $X = X_1 \oplus \dots \oplus X_r$ với các $\mathfrak{s}_i$-môđun bất khả quy $X_j$. Mỗi $X_j$ ổn định dưới $\alpha_i^\vee$, nên các thành phần $u_j \in X_j$ của $u$ là các vectơ riêng với trị riêng $m$. Chọn $j$ với $u_j \ne 0$, và cho $X_j$ có chiều $N + 1$. Theo @thm:sltw-classification, các trị riêng trên $X_j$ là $N, N - 2, \dots, -N$, mỗi trị riêng một lần, và $f_i$ đưa không gian riêng của $p$ lên không gian riêng của $p - 2$ khi $p > -N$. Ở đây $m \le N$. Với $k \le m$, các trị riêng $m, m - 2, \dots, m - 2k + 2$ đều $\ge -m + 2 > -N$, nên $f_i^k u_j \ne 0$. Do đó $f_i^k u \ne 0$, và nó nằm trong $V_{\lambda - k\alpha_i}$.
:::

Áp dụng cho môđun phụ hợp, phần 2 lại cho @thm:rirt-weyl-roots: $W$ hoán vị các nghiệm và giữ nguyên các bội của chúng. Với $e_i$ thay cho $f_i$, phần 3 cũng chứng tỏ: nếu $m \le 0$, thì $\lambda + k\alpha_i$ là một trọng với $k = 0, \dots, -m$.

::: pitfall pit:ihwm-integrable-not-o (Khả tích không giống với thuộc $\mathcal{O}$)
Hai điều kiện này độc lập với nhau. Môđun phụ hợp của một đại số afin là khả tích, nhưng nó không thuộc $\mathcal{O}$ (@sec:ihwm-verma). Môđun Verma $M(\Lambda)$ thuộc $\mathcal{O}$, nhưng nó không khả tích. @sec:ihwm-reducibility cần cả hai điều kiện.
:::

::: check chk:ihwm-integrable

1. Với $\widehat{\mathfrak{sl}}_2$, phần tử nào trong $\Lambda_0$, $\Lambda_0 - \alpha_1$, $\tfrac12\alpha_1$ và $\Lambda_0 + \tfrac12\delta$ nằm trong $P$, và phần tử nào nằm trong $P_+$?
2. Cho $V$ khả tích với trọng $\lambda$, và $\langle \lambda, \alpha_i^\vee \rangle = 3$. Phần 3 cho các trọng nào có dạng $\lambda - k\alpha_i$? Trọng nào trong số đó là $r_i\lambda$?
:::
