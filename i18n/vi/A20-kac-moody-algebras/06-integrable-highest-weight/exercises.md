---
title: "Bài tập"
source: content/A20-kac-moody-algebras/06-integrable-highest-weight/exercises.md
source_hash: "e39ba7f4"
translator: agent
reviewed_by: ""
---

Trừ khi một bài tập nói khác, $A$ là một ma trận Cartan suy rộng, $\mathfrak{g} = \mathfrak{g}(A)$, và $\widehat{\mathfrak{sl}}_2$ có các chỉ số $0, 1$ và các bậc $(a, b)$ của @sec:ihwm-opening.

::: exercise exr:ihwm-first-weights {level=1}
Với $\widehat{\mathfrak{sl}}_2$, dùng @eq:ihwm-weights-l0 để liệt kê các trọng $\Lambda_0 + m\alpha_1 - n\delta$ của $L(\Lambda_0)$ với $n \le 1$. Cho biết các bội của chúng, và cho biết trọng nào trong số đó là trọng cực đại.
:::

::: exercise exr:ihwm-trivial {level=1}
Chỉ ra rằng $L(0)$ là môđun tầm thường $\mathbb{C}$, với mọi ma trận Cartan suy rộng.
:::

::: exercise exr:ihwm-integrable-quotient {level=1}
Cho $V$ là một môđun khả tích và $N \subseteq V$ là một môđun con. Chỉ ra rằng $N$ và $V/N$ khả tích.
:::

::: exercise exr:ihwm-tensor-character {level=1}
Cho $V$ và $W$ thuộc $\mathcal{O}$, và giả sử rằng $V \otimes W$ thuộc $\mathcal{O}$ (@exr:ihwm-category-closed). Ở đây $x \in \mathfrak{g}$ tác động bằng $x \otimes 1 + 1 \otimes x$. Chỉ ra rằng $\operatorname{ch}(V \otimes W) = \operatorname{ch} V \operatorname{ch} W$.
:::

::: exercise exr:ihwm-verma-not-integrable {level=2}
Chỉ ra rằng $M(\Lambda)$ không bao giờ khả tích. Sau đó cho $V$ là một môđun trọng cao nhất với trọng cao nhất $\Lambda$ và vectơ trọng cao nhất $v$. Chỉ ra rằng $V$ khả tích khi và chỉ khi $\Lambda \in P_+$ và $f_i^{\langle \Lambda, \alpha_i^\vee \rangle + 1} v = 0$ với mọi $i$.
:::

::: exercise exr:ihwm-adjoint {level=2}
Chỉ ra rằng môđun phụ hợp của $\mathfrak{g}(A)$ thuộc $\mathcal{O}$ khi và chỉ khi $A$ có kiểu hữu hạn. Dùng @cor:rirt-finite-dimensional.
:::

::: exercise exr:ihwm-primitive {level=2}
Cho $\Lambda \in \mathfrak{h}^*$ với $m = \langle \Lambda, \alpha_i^\vee \rangle \in \mathbb{Z}_{\ge 0}$. Chỉ ra rằng $u = f_i^{m+1} v_\Lambda \in M(\Lambda)$ khác $0$ và $\mathfrak{n}_+ u = 0$. Suy ra rằng $M(\Lambda)$ khả quy với mỗi $\Lambda \in P_+$.
:::

::: exercise exr:ihwm-finite-dimensional {level=2}
Cho $A$ là ma trận không phân tích được kiểu afin. Chỉ ra rằng $L(\Lambda)$ có chiều hữu hạn chỉ khi $\Lambda$ có mức $0$ và $\dim L(\Lambda) = 1$. Gợi ý: tính vết của $K$.
:::

::: exercise exr:ihwm-strings-infinite {level=2}
Cho $A$ là ma trận không phân tích được kiểu afin, và cho $\Lambda \in P_+$ có mức $k > 0$. Chỉ ra rằng $\Lambda - n\delta$ là một trọng của $L(\Lambda)$ với mọi $n \ge 0$, nên $L(\Lambda)$ có chiều vô hạn.
:::

::: exercise exr:ihwm-form-unique {level=2}
Cho $\Lambda \in \mathfrak{h}^*_{\mathbb{R}}$. Chỉ ra rằng $M(\Lambda)$ có một dạng Hermite phản biến $H$ với $H(v_\Lambda, v_\Lambda) = 1$, và mỗi dạng Hermite phản biến trên $M(\Lambda)$ là một bội thực của $H$. Chỉ ra rằng căn của $H$ là $M'(\Lambda)$.
:::

::: exercise exr:ihwm-tensor-top {level=2}
Cho $A$ đối xứng hóa được và $\Lambda, \Lambda' \in P_+$. Chỉ ra rằng $L(\Lambda) \otimes L(\Lambda')$ chứa $L(\Lambda + \Lambda')$ đúng một lần. Chỉ ra thêm rằng nó chứa $L(\Lambda + \Lambda' - \alpha_i)$ một lần nếu $\langle \Lambda, \alpha_i^\vee \rangle$ và $\langle \Lambda', \alpha_i^\vee \rangle$ đều dương, và không chứa lần nào trong trường hợp ngược lại.
:::

::: exercise exr:ihwm-gram-determinants {level=2 compute=true}
Với $L(\Lambda_0)$ của $\widehat{\mathfrak{sl}}_2$, chọn một cơ sở của mỗi bậc $(a, b)$ như chương trình của @sec:ihwm-examples làm. Đi qua các vectơ $f_0 u$ với $u$ trong cơ sở của $(a - 1, b)$, rồi các $f_1 u$ với $u$ trong cơ sở của $(a, b - 1)$. Giữ lại mỗi vectơ độc lập tuyến tính với các vectơ đã giữ lại trước đó. Với $a \le 5$ và $|a - b| \le 1$, tính các định thức của các ma trận Gram của $H$. Vì sao định thức phụ thuộc vào cơ sở, trong khi dấu của nó thì không?
:::

::: exercise exr:ihwm-no-composition {level=3}
Với $\widehat{\mathfrak{sl}}_2$, chỉ ra rằng $M(0)$ có một dãy giảm ngặt vô hạn các môđun con. Suy ra rằng $M(0)$ không có dãy hợp thành. Gợi ý: bắt đầu với $f_1 v_0$, và dùng @exr:ihwm-primitive nhiều lần.
:::

::: exercise exr:ihwm-not-unitary {level=3}
Với $\widehat{\mathfrak{sl}}_2$ và $\Lambda = -\Lambda_0$, tìm một vectơ $u$ của $L(\Lambda)$ với $H(u, u) < 0$. Chỉ ra rằng dạng không xác định dấu trên bậc $(2, 1)$. Bước nào của chứng minh phần 1 của @thm:ihwm-unitary không còn đúng ở đây, và @eq:ihwm-unitary có dạng thế nào với $u = f_0 v$?
:::

::: exercise exr:ihwm-category-closed {level=3}
Chỉ ra rằng $\mathcal{O}$ đóng với các tổng trực tiếp hữu hạn, các môđun con, các môđun thương và các tích tensor. Chỉ ra bằng ví dụ rằng một tổng trực tiếp vô hạn của các môđun thuộc $\mathcal{O}$, và môđun $\bigoplus_\lambda (V_\lambda)^*$ với $(x\varphi)(u) = -\varphi(xu)$, không nhất thiết thuộc $\mathcal{O}$.
:::

::: exercise exr:ihwm-lean-primitive {level=2 lean=true}
Trong Mathlib, `IsSl2Triple.HasPrimitiveVectorWith t m μ` nói rằng $m \ne 0$, $[h, m] = \mu m$ và $[e, m] = 0$. Tìm bổ đề tính $[e, f^{n+1} m]$, và dùng nó để phát biểu và chứng minh trong Lean rằng $[e, f^{n+1} m] = 0$ khi $\mu = n$. Khi đó bổ đề `pow_toEnd_f_eq_zero_of_eq_nat` cho $f^{n+1} m = 0$. Giả thiết nào của bổ đề này không được thỏa mãn với $L(\Lambda)$, và điều gì thay thế nó trong @thm:ihwm-integrable?
:::
