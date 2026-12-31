---
title: "Môđun Verma"
source: content/A20-kac-moody-algebras/06-integrable-highest-weight/02-ihwm-verma.md
source_hash: "ef45152d"
translator: agent
reviewed_by: ""
---

Các môđun của chương này tách thành các không gian trọng có chiều hữu hạn, với các trọng bị chặn trên. Các môđun Verma là các môđun lớn nhất như vậy sinh bởi một vectơ.

Từ nay, $A$ là một ma trận Cartan suy rộng cỡ $n$, và $\mathfrak{g} = \mathfrak{g}(A)$ có thể hiện $(\mathfrak{h}, \Pi, \Pi^\vee)$ và các phần tử sinh Chevalley $e_i, f_i$ của @def:kmal-kac-moody. Vậy $\mathfrak{g} = \mathfrak{n}_- \oplus \mathfrak{h} \oplus \mathfrak{n}_+$, trong đó các $e_i$ sinh ra $\mathfrak{n}_+$ và các $f_i$ sinh ra $\mathfrak{n}_-$. Cho $\mathfrak{b} = \mathfrak{h} \oplus \mathfrak{n}_+$. Ta viết $\lambda \ge \mu$ khi $\lambda - \mu \in Q_+$, và
$$ D(\lambda) = \{ \mu \in \mathfrak{h}^* : \mu \le \lambda \} . $$
Với một $\mathfrak{g}$-môđun $V$ và $\lambda \in \mathfrak{h}^*$, cho $V_\lambda = \{u \in V : hu = \langle \lambda, h \rangle u \text{ với mọi } h \in \mathfrak{h}\}$. Nếu $V_\lambda \ne 0$, thì $\lambda$ là một *trọng* của $V$, và $\dim V_\lambda$ là *bội* của nó. Mỗi $x \in \mathfrak{g}_\alpha$ đưa $V_\lambda$ vào $V_{\lambda + \alpha}$.

## Phạm trù

::: definition def:ihwm-category-o (Phạm trù O) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Theo định nghĩa, **phạm trù $\mathcal{O}$** của $\mathfrak{g}(A)$ có các vật là các $\mathfrak{g}$-môđun $V$ có ba tính chất:

1. $V = \bigoplus_{\lambda \in \mathfrak{h}^*} V_\lambda$;
2. $\dim V_\lambda < \infty$ với mỗi $\lambda$;
3. có hữu hạn phần tử $\lambda_1, \dots, \lambda_s \in \mathfrak{h}^*$ sao cho mỗi trọng của $V$ nằm trong $D(\lambda_1) \cup \dots \cup D(\lambda_s)$.

Các cấu xạ là các ánh xạ $\mathfrak{g}$-môđun.
:::

@fig:ihwm-cones cho thấy một giá thuộc loại này. Cho $V$ thuộc $\mathcal{O}$, và cho $N \subseteq V$ là một môđun con. Khi đó $\mathfrak{h}N \subseteq N$, nên $N = \bigoplus_\lambda (N \cap V_\lambda)$ theo phần 2 của @lem:kmal-weight-parts. Do đó $N$ và $V/N = \bigoplus_\lambda V_\lambda / (N \cap V_\lambda)$ thuộc $\mathcal{O}$. Một tổng trực tiếp hữu hạn của các môđun thuộc $\mathcal{O}$ thì thuộc $\mathcal{O}$.

Mỗi $V$ thuộc $\mathcal{O}$ là môđun hạn chế (@def:ivbf-restricted). Thật vậy, nếu $u \in V_\mu$ và $\mathfrak{g}_\alpha u \ne 0$ với $\alpha > 0$, thì $\mu + \alpha \le \lambda_j$ với một $j$ nào đó, và với mỗi $j$ chỉ có hữu hạn $\alpha \in Q_+$ thỏa mãn $\alpha \le \lambda_j - \mu$. Vậy với $A$ đối xứng hóa được, toán tử Casimir $\Omega$ tác động lên $V$ và giao hoán với $\mathfrak{g}$ (@thm:ivbf-casimir).

::: figure fig:ihwm-cones {fig=a20-ihwm-cones width=0.8}
Các trọng của một môđun thuộc $\mathcal{O}$ nằm trong hợp của hai nón $D(\lambda_1)$ và $D(\lambda_2)$, vẽ theo các tọa độ của $Q$ cho một ma trận cỡ $2$. Điểm $\lambda_2 - \lambda_1$ không thuộc $Q$, nên hai lưới chấm không giao nhau. Với một trọng $\mu$, các trọng $\nu \ge \mu$ là mười hai chấm tô màu trong hình chữ nhật; các chấm rỗng trong hình chữ nhật không $\ge \mu$.
:::

Môđun phụ hợp của $\mathfrak{g}(A)$ với một ma trận afin không thuộc $\mathcal{O}$: các trọng của nó gồm mọi $n\delta$ với $n > 0$, và không có hợp hữu hạn nào của các nón $D(\lambda_j)$ chứa chúng.

## Môđun Verma và các thương của chúng

Như trong A9 (@def:hwm-maximal-vector), một [[highest-weight-vector|vectơ trọng cao nhất]] có trọng $\Lambda$ là một vectơ $v \ne 0$ sao cho $e_i v = 0$ với mọi $i$ và $hv = \langle \Lambda, h \rangle v$ với $h \in \mathfrak{h}$. Một [[highest-weight-module|môđun trọng cao nhất]] là một môđun sinh bởi một vectơ như vậy (@def:hwm-highest-weight-module), như trong @eq:ivbf-top.

::: definition def:ihwm-verma (Môđun Verma, $L(\Lambda)$) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Cho $\Lambda \in \mathfrak{h}^*$, và cho $\mathbb{C}_\Lambda$ là $\mathfrak{b}$-môđun $\mathbb{C}$ mà trên đó $h \in \mathfrak{h}$ tác động bằng $\langle \Lambda, h \rangle$ và $\mathfrak{n}_+$ tác động bằng $0$. [[verma-module|Môđun Verma]] của $\mathfrak{g}(A)$ với trọng cao nhất $\Lambda$ là
$$ M(\Lambda) = U(\mathfrak{g}) \otimes_{U(\mathfrak{b})} \mathbb{C}_\Lambda , $$
với $v_\Lambda = 1 \otimes 1$. Cho $M'(\Lambda)$ là tổng của mọi môđun con thực sự của $M(\Lambda)$, và $L(\Lambda) = M(\Lambda) / M'(\Lambda)$. Ta viết $v$ cho ảnh của $v_\Lambda$ trong $L(\Lambda)$.
:::

Đây là @def:hwm-verma của A9 cho $\mathfrak{g}(A)$.

::: proposition prop:ihwm-verma (Môđun Verma) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Cho $\Lambda \in \mathfrak{h}^*$.

1. Ánh xạ $U(\mathfrak{n}_-) \to M(\Lambda)$, $y \mapsto y v_\Lambda$, là một song ánh tuyến tính. Vậy $M(\Lambda)$ là một $U(\mathfrak{n}_-)$-môđun tự do hạng $1$. Nó là một môđun trọng cao nhất thuộc $\mathcal{O}$, các trọng của nó nằm trong $D(\Lambda)$, và $M(\Lambda)_\Lambda = \mathbb{C}v_\Lambda$.
2. Mỗi môđun trọng cao nhất $V$ với trọng cao nhất $\Lambda$ là một thương của $M(\Lambda)$. Nó có một môđun con thực sự lớn nhất, và thương theo môđun con đó là bất khả quy. Nói riêng $L(\Lambda)$ bất khả quy, và mỗi môđun trọng cao nhất bất khả quy với trọng cao nhất $\Lambda$ đẳng cấu với $L(\Lambda)$.
3. Mỗi môđun khác không $V$ thuộc $\mathcal{O}$ chứa một vectơ trọng cao nhất. Mỗi môđun bất khả quy thuộc $\mathcal{O}$ đẳng cấu với $L(\Lambda)$ với đúng một $\Lambda$.
:::

::: proof
*Phần 1.* Sắp thứ tự một cơ sở của $\mathfrak{g}$ sao cho một cơ sở gồm các vectơ nghiệm của $\mathfrak{n}_-$ đứng trước và một cơ sở của $\mathfrak{b}$ đứng sau. Theo @thm:pbw-theorem, định lý này đúng với số chiều bất kỳ, các đơn thức có thứ tự tạo thành một cơ sở của $U(\mathfrak{g})$, và mỗi đơn thức là một tích $yb$ của các đơn thức có thứ tự trong $\mathfrak{n}_-$ và trong $\mathfrak{b}$. Vậy $U(\mathfrak{g})$ là một $U(\mathfrak{b})$-môđun phải tự do với các đơn thức $y$ làm cơ sở, và $M(\Lambda) \cong U(\mathfrak{n}_-) \otimes_{\mathbb{C}} \mathbb{C}_\Lambda$. Đây là song ánh $y \mapsto yv_\Lambda$.

Một đơn thức $y_1 \cdots y_k$ với $y_j \in \mathfrak{g}_{-\beta_j}$ có trọng $-\beta$, $\beta = \sum_j \beta_j$, và khi đó $k \le \operatorname{ht}\beta$ và mỗi $\beta_j \le \beta$. Vì các không gian nghiệm có chiều hữu hạn, chỉ có hữu hạn đơn thức có trọng $-\beta$, nên $\dim M(\Lambda)_{\Lambda - \beta} < \infty$; với $\beta = 0$ chỉ còn đơn thức $1$.

*Phần 2.* Cho $V = U(\mathfrak{g})v$. Đại số $U(\mathfrak{b})$ tác động lên $v$ và lên $\mathbb{C}_\Lambda$ bằng cùng một đặc trưng $\chi$, với $\chi(h) = \langle \Lambda, h \rangle$ và $\chi(\mathfrak{n}_+) = 0$. Vậy $(z, u) \mapsto zuv$ là cân bằng trên $U(\mathfrak{b})$, và nó cho một ánh xạ môđun $\varphi$ từ $M(\Lambda)$ lên $V$ với $v_\Lambda \mapsto v$. Theo phần 1, các trọng của $V$ nằm trong $D(\Lambda)$, $V_\Lambda = \mathbb{C}v$, và $V$ thuộc $\mathcal{O}$.

Một môđun con $N$ của $V$ là tổng của các thành phần trọng của nó (@lem:kmal-weight-parts), nên nó là thực sự khi và chỉ khi $N_\Lambda = 0$. Do đó tổng $V'$ của mọi môđun con thực sự là thực sự, nó là môđun con thực sự lớn nhất, và $V/V'$ bất khả quy.

Nếu $V$ bất khả quy, thì hạt nhân của $\varphi \colon M(\Lambda) \to V$ nằm trong $M'(\Lambda)$, và $\varphi(M'(\Lambda))$ là một môđun con thực sự, nên nó bằng $0$. Vậy $\ker \varphi = M'(\Lambda)$, và $V \cong L(\Lambda)$.

*Phần 3.* Cho $\lambda$ là một trọng của $V$. Một trọng $\mu \ge \lambda$ nằm trong một $D(\lambda_j)$ nào đó, và khi đó $\lambda_j - \mu$ và $\mu - \lambda$ là các phần tử của $Q_+$ có tổng là $\lambda_j - \lambda$. Vậy chỉ có hữu hạn trọng $\ge \lambda$. Chọn một trọng $\mu$ trong số đó cực đại đối với thứ tự. Khi đó không có $\mu + \alpha_i$ nào là một trọng, nên $e_i V_\mu = 0$ với mọi $i$, và mỗi $u \in V_\mu$ khác không là một vectơ trọng cao nhất.

Nếu $V$ bất khả quy, thì $U(\mathfrak{g})u = V$, và $V \cong L(\mu)$ theo phần 2. Trọng cao nhất là duy nhất: mọi trọng của $L(\Lambda)$ đều $\le \Lambda$, nên $\Lambda$ là trọng lớn nhất của nó, và một đẳng cấu giữ nguyên các trọng.
:::

::: example ex:ihwm-verma-affine (Một môđun con của $M(\Lambda_0)$)
Với $\widehat{\mathfrak{sl}}_2$ như trong @sec:ihwm-opening, $e_0 f_1 v_{\Lambda_0} = 0$ và $e_1 f_1 v_{\Lambda_0} = \langle \Lambda_0, \alpha_1^\vee \rangle v_{\Lambda_0} = 0$. Vậy $f_1 v_{\Lambda_0} \ne 0$ là một vectơ trọng cao nhất có trọng $\Lambda_0 - \alpha_1$, và $U(\mathfrak{g}) f_1 v_{\Lambda_0}$ là một môđun con thực sự. Tương tự, $f_0^2 v_{\Lambda_0}$ là một vectơ trọng cao nhất. Cả hai vectơ nằm trong $M'(\Lambda_0)$ và trở thành $0$ trong $L(\Lambda_0)$.
:::

Phát biểu tiếp theo thay cho bổ đề Schur (@thm:ssm-schur).

::: proposition prop:ihwm-schur (Tự đồng cấu và vectơ trọng cao nhất) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Cho $V$ là một môđun trọng cao nhất với trọng cao nhất $\Lambda$ và vectơ trọng cao nhất $v$.

1. Mỗi tự đồng cấu của $\mathfrak{g}$-môđun $V$ là một vô hướng. Nói riêng điều này đúng cho $L(\Lambda)$.
2. Nếu $u \in L(\Lambda)$ thỏa mãn $e_i u = 0$ với mọi $i$, thì $u \in \mathbb{C}v$.
:::

::: proof
*Phần 1.* Một tự đồng cấu $\varphi$ giao hoán với $\mathfrak{h}$, nên $\varphi(v) \in V_\Lambda = \mathbb{C}v$, chẳng hạn $\varphi(v) = cv$. Khi đó $\varphi(xv) = x\varphi(v) = c\,xv$ với mọi $x \in U(\mathfrak{g})$, và các $xv$ này lập thành toàn bộ $V$.

*Phần 2.* Mỗi $e_i$ đưa các không gian trọng vào các không gian trọng, nên mỗi thành phần trọng của $u$ cũng bị mọi $e_i$ triệt tiêu. Cho $u \ne 0$ là một thành phần như vậy, có trọng $\mu \ne \Lambda$. Theo @thm:pbw-theorem với thứ tự $\mathfrak{n}_-$, $\mathfrak{h}$, $\mathfrak{n}_+$, ta có $U(\mathfrak{g}) = U(\mathfrak{n}_-)U(\mathfrak{h})U(\mathfrak{n}_+)$, nên $U(\mathfrak{g})u = U(\mathfrak{n}_-)u$. Các trọng của nó $\le \mu$, và $\Lambda \not\le \mu$ vì $\mu < \Lambda$. Vậy $U(\mathfrak{g})u$ là một môđun con thực sự khác không của môđun bất khả quy $L(\Lambda)$, điều này không thể xảy ra. Do đó $u$ chỉ có thành phần trọng $\Lambda$, và $u \in L(\Lambda)_\Lambda = \mathbb{C}v$.
:::

::: pitfall pit:ihwm-top-vector (Một vectơ trọng cao nhất không nhất thiết cho một môđun bất khả quy)
Phần 2 của @prop:ihwm-schur nói về $L(\Lambda)$. Trong $M(\Lambda_0)$, vectơ $f_1 v_{\Lambda_0}$ của @ex:ihwm-verma-affine bị mọi $e_i$ triệt tiêu, nhưng nó không phải là một bội của $v_{\Lambda_0}$.
:::

::: check chk:ihwm-verma

1. Với $A = (2)$, tức là $\mathfrak{g}(A) = \mathfrak{sl}_2$, và $\langle \Lambda, \alpha_1^\vee \rangle = m \in \mathbb{Z}_{\ge 0}$, chỉ ra rằng $f_1^{m+1}v_\Lambda$ là một vectơ trọng cao nhất của $M(\Lambda)$.
2. Môđun nào trong các môđun sau thuộc $\mathcal{O}$: tổng của môđun tầm thường $\mathbb{C}$ và $M(\Lambda)$; $\bigoplus_{k \ge 0} M(\Lambda - k\alpha_1)$; $\bigoplus_{k \ge 0} M(\Lambda + k\alpha_1)$?
:::
