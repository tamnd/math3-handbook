---
title: "Tách các kiểu bằng một họ công thức"
source: content/F8-model-theory/07-types-saturation/04-mtyp-separation.md
source_hash: "fdaa65a9"
translator: agent
reviewed_by: ""
---

Chương 4 kiểm tra tính chất khử lượng từ bằng các cấu trúc con chung. Các kiểu cho ta một tiêu chuẩn thứ hai: một lý thuyết có tính chất khử lượng từ khi các công thức không có lượng từ đã phân biệt được mọi kiểu đầy đủ với nhau. Mục này chứng minh một dạng tổng quát của tiêu chuẩn ấy cho một họ công thức bất kỳ, và Mục 7.9 biến kết quả này thành một phương pháp.

## Định lý tách

Cho $T$ là một $\mathcal{L}$-lý thuyết và $n \geq 1$. Nhắc lại rằng $S_n(T)$ là tập các kiểu $\operatorname{tp}^{\mathfrak{M}}(b)$ với $\mathfrak{M} \models T$ và $b \in M^n$. Mỗi $p \in S_n(T)$ chứa mỗi công thức $\psi(x)$ thỏa mãn $T \models \forall x \, \psi$. Ta nói rằng hai công thức $\varphi$ và $\psi$ là *tương đương modulo* $T$ nếu $T \models \forall x \, (\varphi \leftrightarrow \psi)$.

::: theorem thm:mtyp-separation (Tách bằng các kiểu)
Cho $T$ là một $\mathcal{L}$-lý thuyết, $n \geq 1$, và $\Delta$ là một tập $\mathcal{L}$-công thức theo $x = (x_1, \dots, x_n)$ có hai tính chất sau.

1. Tập $\Delta$ đóng đối với $\wedge$, $\vee$ và $\neg$, sai khác tương đương modulo $T$. Nghĩa là với $\delta, \delta' \in \Delta$, trong $\Delta$ có những công thức tương đương modulo $T$ với $\delta \wedge \delta'$, với $\delta \vee \delta'$ và với $\neg \delta$.
2. Tập $\Delta$ chứa một công thức $\bot_\Delta$ không có nghiệm trong mô hình nào của $T$.

Giả sử với mọi $p, q \in S_n(T)$, từ $p \cap \Delta = q \cap \Delta$ suy ra $p = q$. Khi đó mỗi $\mathcal{L}$-công thức $\varphi(x)$ tương đương modulo $T$ với một thành viên của $\Delta$.
:::

::: proof
Cố định $\varphi(x)$. Cho $c = (c_1, \dots, c_n)$ là các ký hiệu hằng mới. Với $p \in S_n(T)$, viết $p_\Delta = p \cap \Delta$. Nếu $\delta_1, \dots, \delta_k \in p_\Delta$, thì thành viên của $\Delta$ tương đương với $\delta_1 \wedge \dots \wedge \delta_k$ cũng thuộc $p$. Vậy $p_\Delta$ đóng đối với phép hội, sai khác tương đương.

*Khẳng định 1.* Với mỗi $p \in S_n(T)$ thỏa mãn $\varphi \in p$, có một $\delta_p \in p_\Delta$ sao cho $T \models \forall x \, (\delta_p \to \varphi)$.

Giả sử không thành viên nào của $p_\Delta$ có tính chất này.

*Bước 1, các ký hiệu mới.* Đó là các hằng $c$.

*Bước 2, các câu.* Đặt $\Sigma = T \cup \{\delta(c) : \delta \in p_\Delta\} \cup \{\neg \varphi(c)\}$.

*Bước 3, một phần hữu hạn.* Mỗi phần hữu hạn của $\Sigma$ là hệ quả của $T \cup \{\delta(c), \neg \varphi(c)\}$, trong đó $\delta \in p_\Delta$ tương đương với hội của hữu hạn thành viên của $p_\Delta$ xuất hiện trong phần ấy, hoặc với $\neg \bot_\Delta$ nếu không có thành viên nào xuất hiện.

*Bước 4, một mô hình của phần hữu hạn.* Theo giả sử trên, $T \not\models \forall x \, (\delta \to \varphi)$. Vậy có một mô hình $\mathfrak{N}$ của $T$ và một bộ $b$ trong mô hình này sao cho $\delta(b)$ và $\neg \varphi(b)$ đúng. Cho $c$ giá trị $b$.

Theo tính compact, $\Sigma$ có một mô hình. Gọi $b$ là giá trị của $c$ trong mô hình này, và $q$ là kiểu của $b$, nên $q \in S_n(T)$ và $q \supseteq p_\Delta$. Cho $\delta \in q_\Delta$. Nếu $\delta \notin p$, thì $\neg \delta \in p$, và một thành viên của $\Delta$ tương đương với $\neg \delta$ thuộc $p_\Delta \subseteq q$. Trường hợp này không thể xảy ra, vì $\delta \in q$. Vậy $q_\Delta = p_\Delta$, và $q = p$ theo giả thiết của định lý. Nhưng $\neg \varphi \in q$ và $\varphi \in p$, mâu thuẫn.

*Khẳng định 2.* Có hữu hạn kiểu $p_1, \dots, p_k$ chứa $\varphi$ sao cho $T \models \forall x \, (\varphi \to \delta_{p_1} \vee \dots \vee \delta_{p_k})$.

Giả sử không có các kiểu như vậy.

*Bước 1, các ký hiệu mới.* Đó là các hằng $c$.

*Bước 2, các câu.* Đặt $\Sigma' = T \cup \{\varphi(c)\} \cup \{\neg \delta_p(c) : p \in S_n(T), \varphi \in p\}$.

*Bước 3, một phần hữu hạn.* Mỗi phần hữu hạn là tập con của $T \cup \{\varphi(c), \neg \delta_{p_1}(c), \dots, \neg \delta_{p_k}(c)\}$ với một số kiểu $p_1, \dots, p_k$ chứa $\varphi$.

*Bước 4, một mô hình của phần hữu hạn.* Theo giả sử trên, $T \not\models \forall x \, (\varphi \to \delta_{p_1} \vee \dots \vee \delta_{p_k})$. Vậy có một mô hình của $T$ và một bộ trong mô hình ấy thỏa mãn $\varphi$ mà không thỏa mãn $\delta_{p_i}$ nào. Mô hình này, với $c$ được diễn giải bằng bộ ấy, là một mô hình của phần hữu hạn.

Theo tính compact, $\Sigma'$ có một mô hình, trong đó $c$ có giá trị là một bộ $b$. Kiểu $q$ của $b$ chứa $\varphi$, nên $\delta_q$ được xác định, và $\delta_q \in q$. Nhưng $\neg \delta_q(c) \in \Sigma'$, nên $\neg \delta_q \in q$, mâu thuẫn.

*Phần kết.* Lấy $\delta \in \Delta$ tương đương với $\delta_{p_1} \vee \dots \vee \delta_{p_k}$, và lấy $\delta = \bot_\Delta$ nếu $k = 0$. Theo Khẳng định 2, $T \models \forall x \, (\varphi \to \delta)$. Theo Khẳng định 1, từ mỗi $\delta_{p_i}$ suy ra $\varphi$ modulo $T$, nên $T \models \forall x \, (\delta \to \varphi)$.
:::

Trường hợp $k = 0$ xảy ra khi không mô hình nào của $T$ có nghiệm của $\varphi$. Đó là lý do $\Delta$ phải chứa một công thức sai.

Chương 4 so sánh hai mô hình thông qua một cấu trúc con chung (@thm:qelm-separation). Ở đây việc so sánh đi qua các kiểu đầy đủ, và $\Delta$ không nhất thiết gồm các công thức không có lượng từ.

## Khử lượng từ thông qua các kiểu

Với một bộ $b$ trong một mô hình của $T$, *kiểu không có lượng từ* $\operatorname{qftp}(b)$ là tập các công thức không có lượng từ trong $\operatorname{tp}(b)$.

::: corollary cor:mtyp-elimination (Kiểu không có lượng từ quyết định kiểu)
Cho $T$ là một $\mathcal{L}$-lý thuyết. Giả sử với mỗi $n \geq 1$, hai bộ bất kỳ có độ dài $n$ trong các mô hình của $T$ mà có cùng kiểu không có lượng từ thì cũng có cùng kiểu. Khi đó mỗi $\mathcal{L}$-công thức $\varphi(x_1, \dots, x_n)$ với $n \geq 1$ tương đương modulo $T$ với một công thức $\theta(x_1, \dots, x_n)$ không có lượng từ. Nếu hơn nữa $\mathcal{L}$ có một ký hiệu hằng hoặc $T$ đầy đủ, thì $T$ có tính chất khử lượng từ.
:::

::: proof
Áp dụng @thm:mtyp-separation với $\Delta$ là tập các công thức không có lượng từ theo $x$. Tập này đóng đối với các phép nối, và chứa $x_1 \neq x_1$. Với hai bộ $b$ và $b'$, điều kiện $\operatorname{tp}(b) \cap \Delta = \operatorname{tp}(b') \cap \Delta$ nói rằng hai bộ có cùng kiểu không có lượng từ.

Một câu $\sigma$ cũng là một công thức theo $x_1$. Vậy $\sigma$ tương đương modulo $T$ với một công thức $\theta(x_1)$ không có lượng từ. Nếu $\mathcal{L}$ có một ký hiệu hằng $e$, thì $T \models \sigma \leftrightarrow \theta(e)$, vì $T \models \forall x_1 \, (\sigma \leftrightarrow \theta(x_1))$ và mỗi cấu trúc đều không rỗng. Nếu $T$ đầy đủ, thì $T \models \sigma$ hoặc $T \models \neg \sigma$, và $\sigma$ tương đương modulo $T$ với $\neg \bot$ hoặc với $\bot$.
:::

Khi không có ký hiệu hằng và lý thuyết không đầy đủ, phần cuối có thể sai, theo @ex:qelm-empty. Khẳng định đảo của hệ quả cũng đúng. Nếu $T$ có tính chất khử lượng từ, thì mỗi công thức tương đương với một thành viên của $\operatorname{qftp}(b)$ hoặc với phủ định của một thành viên. Vậy $\operatorname{qftp}(b)$ quyết định $\operatorname{tp}(b)$.

## Hai kiểu bằng nhau và hai kiểu khác nhau

::: example ex:mtyp-square-root (Các căn bậc hai của hai)
Cho $\mathcal{L}_{\mathrm{ring}}$ là ngôn ngữ của vành, và xét các trường $\mathbb{R}$ và $\mathbb{C}$ trong ngôn ngữ này.

Một công thức $\theta(x)$ không có lượng từ và không có tham số là một tổ hợp Boole của các phương trình $f(x) = 0$ với $f \in \mathbb{Z}[x]$. Đa thức $x^2 - 2$ bất khả quy trên $\mathbb{Q}$, nên là đa thức tối tiểu của $\sqrt{2}$ và của $-\sqrt{2}$. Do đó $f(\sqrt{2}) = 0$ khi và chỉ khi $x^2 - 2$ chia hết $f$ trong $\mathbb{Q}[x]$, và điều kiện cuối đúng khi và chỉ khi $f(-\sqrt{2}) = 0$. Vậy trong mỗi trường của hai trường này, ta có $\operatorname{qftp}(\sqrt{2}) = \operatorname{qftp}(-\sqrt{2})$.

*Trong $\mathbb{C}$, hai kiểu bằng nhau.* Trường nguyên tố $\mathbb{Q}$ gồm các phần tử định nghĩa được không cần tham số, nên một kiểu trên $\emptyset$ xác định kiểu trên $\mathbb{Q}$. Theo @prop:mtyp-prime-ideals, cả hai kiểu trên $\mathbb{Q}$ có iđêan $(x^2 - 2)$, nên hai kiểu ấy bằng nhau. Kết quả này phù hợp với @cor:acfm-complete: lý thuyết $\operatorname{ACF}_0$ có tính chất khử lượng từ.

*Trong $\mathbb{R}$, hai kiểu khác nhau.* Công thức $\exists y \, (y \cdot y = x)$ đúng tại $\sqrt{2}$ và sai tại $-\sqrt{2}$, vì các bình phương trong $\mathbb{R}$ không âm. Vậy kiểu không có lượng từ không quyết định kiểu, và lý thuyết của trường $\mathbb{R}$ trong $\mathcal{L}_{\mathrm{ring}}$ không có tính chất khử lượng từ. Công thức ấy định nghĩa thứ tự: $x \geq 0$. Trong $\mathcal{L}_{\mathrm{or}}$, công thức nguyên tử $0 < x$ tách hai kiểu, và lý thuyết có tính chất khử lượng từ theo @thm:rcfm-tarski.
:::

@fig:mtyp-separation cho thấy công thức tách hai kiểu trong $\mathbb{R}$.

::: figure fig:mtyp-separation {fig=f8-mtyp-separation width=0.75}
Đường cong $y^2 = x$ trong mặt phẳng thực. Phía trên điểm $\sqrt{2}$ của trục $x$, đường cong có hai điểm, nên $\exists y \, (y \cdot y = x)$ đúng tại đó. Phía trên $-\sqrt{2}$, đường cong không có điểm nào. Hình vẽ chỉ cho thấy các điểm thực; trên $\mathbb{C}$, đường cong có điểm ở phía trên mỗi điểm.
:::

::: check chk:mtyp-separation

1. Trong @thm:mtyp-separation, cho $\Delta$ là tập mọi $\mathcal{L}$-công thức theo $x$. Giả thiết có đúng không? Khi đó định lý nói gì?
2. Chứng minh dùng công thức $\bot_\Delta$ ở đâu? Những công thức $\varphi$ nào tương đương với công thức này?
3. Trong trường $\mathbb{Q}$, công thức nào tách $\operatorname{tp}(2)$ và $\operatorname{tp}(3)$? Hai phần tử này có cùng kiểu không có lượng từ không?
:::
