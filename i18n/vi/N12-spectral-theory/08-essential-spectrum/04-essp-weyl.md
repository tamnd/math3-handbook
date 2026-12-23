---
title: "Định lý Weyl"
source: content/N12-spectral-theory/08-essential-spectrum/04-essp-weyl.md
source_hash: "355c70dd"
translator: agent
reviewed_by: ""
---

Một toán tử compact biến một dãy hội tụ yếu tới $0$ thành một dãy hội tụ tới $0$ theo chuẩn (@prop:fred-weak-to-norm). Vì vậy, dọc theo một dãy Weyl kỳ dị, một nhiễu loạn compact chỉ cộng thêm vào $(A - \lambda) x_n$ những số hạng dần tới $0$, và giữ nguyên phổ cốt yếu. Với $A$ không bị chặn, nhiễu loạn chỉ cần compact so với $A$.

::: definition def:essp-relatively-compact (Nhiễu loạn compact tương đối)
Cho $A$ tự liên hợp, và cho $B$ là một toán tử với $D(A) \subset D(B)$. $B$ là một **nhiễu loạn compact tương đối** của $A$, hay compact tương đối đối với $A$, nếu $B (A - i)^{-1}$ compact.
:::

Khi đó $B (A - z)^{-1}$ compact với mọi $z \in \rho(A)$ theo phần 2 của @prop:fred-ideal, mà từ đây ta dùng không nhắc lại, vì $B (A - z)^{-1} = B (A - i)^{-1} \cdot (A - i)(A - z)^{-1}$ và $(A - i)(A - z)^{-1} = I + (z - i)(A - z)^{-1}$ bị chặn. Vậy một toán tử compact $B$ là compact tương đối.

::: theorem thm:essp-weyl (Định lý Weyl về phổ cốt yếu)
1. Cho $A$ và $C$ tự liên hợp, và cho $(A - i)^{-1} - (C - i)^{-1}$ compact. Khi đó $\sigma_{ess}(C) = \sigma_{ess}(A)$.
2. Cho $A$ tự liên hợp, cho $B$ compact tương đối đối với $A$, và cho $C = A + B$ tự liên hợp trên $D(A)$. Khi đó $\sigma_{ess}(C) = \sigma_{ess}(A)$.
:::

Đây là **định lý Weyl về phổ cốt yếu** [@weyl1909].

::: proof
*Phần 1.* Giả thiết đối xứng theo $A$ và $C$, nên chỉ cần chứng minh $\sigma_{ess}(A) \subset \sigma_{ess}(C)$. Cho $\lambda \in \sigma_{ess}(A)$, cho $(x_n)$ là một dãy Weyl của $\lambda$ (@thm:essp-weyl-criterion), và cho $K = (A - i)^{-1} - (C - i)^{-1}$. Với $x \in D(A)$,
$$ (A - i)^{-1} x - \frac{x}{\lambda - i} = \frac{1}{\lambda - i} (A - i)^{-1} (\lambda - A) x , $$
và $\lVert (A - i)^{-1} \rVert \le 1$, nên $\lVert (A - i)^{-1} x_n - (\lambda - i)^{-1} x_n \rVert \le \lVert (A - \lambda) x_n \rVert \to 0$. Ta cũng có $K x_n \to 0$ theo @prop:fred-weak-to-norm. Cho $y_n = (C - i)^{-1} x_n \in D(C)$. Khi đó
$$ y_n - \frac{x_n}{\lambda - i} = \Big( (A - i)^{-1} x_n - \frac{x_n}{\lambda - i} \Big) - K x_n \to 0 , \qquad (C - \lambda) y_n = x_n - (\lambda - i) y_n \to 0 . $$
Vậy $\lVert y_n \rVert \to |\lambda - i|^{-1} > 0$. Ta cũng có $y_n \rightharpoonup 0$, vì $\langle w, y_n \rangle = \langle ((C - i)^{-1})^* w, x_n \rangle \to 0$ với mọi $w$. Với $n$ lớn, các vectơ $z_n = y_n / \lVert y_n \rVert$ lập thành một dãy Weyl kỳ dị cho $C$ và $\lambda$, và $\lambda \in \sigma_{ess}(C)$ theo @thm:essp-weyl-criterion.

*Phần 2.* Với $y \in \mathcal{H}$ đặt $x = (A - i)^{-1} y \in D(A) = D(C)$. Khi đó $(C - i) x - (A - i) x = B x$, và áp dụng $(C - i)^{-1}$ ta được
$$ (A - i)^{-1} y - (C - i)^{-1} y = (C - i)^{-1} B (A - i)^{-1} y . $$ {#eq:essp-resolvent-difference}
Vế phải là một toán tử bị chặn nhân với một toán tử compact, nên phần 1 áp dụng được.
:::

Phổ rời rạc có thể thay đổi hoàn toàn: một toán tử compact $B$ có thể thêm, bỏ và làm dịch chuyển các trị riêng ở ngoài $\sigma_{ess}$ (@fig:essp-weyl).

::: figure fig:essp-weyl {fig=n12-essp-weyl width=0.95}
Phổ của toán tử Jacobi tự do $(A u)(n) = u(n + 1) + u(n - 1)$ trên $\ell^2(\mathbb{Z})$ và của $A + B$ với ba toán tử $B$ có hạng hữu hạn: $B = -2 \delta_0$, $B = 3 \delta_0 - 3 \delta_{10}$ và $B = -\delta_0 - \delta_1$, trong đó $\delta_m$ là phép nhân với hàm chỉ thị của $\{m\}$. Mọi hàng đều có phổ cốt yếu $[-2, 2]$ (nét đậm). Các trị riêng ở ngoài nó thì khác nhau: $-2\sqrt2$, rồi hai trị riêng ở gần $\pm \sqrt{13}$, rồi một trị riêng $-\frac52$.
:::

::: corollary cor:essp-compact-resolvent (Giải thức compact)
Cho $A$ tự liên hợp trong một không gian vô hạn chiều. Khi đó $A$ có giải thức compact khi và chỉ khi $\sigma_{ess}(A) = \emptyset$. Nói riêng, nếu $A$ có giải thức compact và $B$ như trong phần 2 của @thm:essp-weyl thì $A + B$ có giải thức compact.
:::

Chứng minh là @exr:essp-compact-resolvent. Với chiều đảo, một đoạn $[-N, N]$ gặp $\sigma(A)$ tại hữu hạn điểm, nên $(A - i)^{-1} E([-N, N])$ có hạng hữu hạn. Phần còn lại có chuẩn $\lVert (A - i)^{-1} E(\mathbb{R} \setminus [-N, N]) \rVert \le \sup_{|t| > N} |t - i|^{-1} = (1 + N^2)^{-1/2}$, nên $(A - i)^{-1}$ là giới hạn theo chuẩn của các toán tử có hạng hữu hạn, và nó compact theo phần 1 của @prop:fred-ideal.

::: example ex:essp-diagonal-weyl (Một toán tử đường chéo compact)
Cho $A e_n = \frac1n e_n$ như trong @ex:essp-parts. Khi đó $A$ compact: ảnh của quả cầu đơn vị nằm cách ảnh của quả cầu đó qua phép cắt cụt về $e_1, \ldots, e_N$ không quá $\frac{1}{N + 1}$, và ảnh thứ hai này là một tập bị chặn trong một không gian $N$ chiều, nên ảnh thứ nhất hoàn toàn bị chặn. Vậy $A = 0 + A$ là một nhiễu loạn compact của toán tử không. Trên một không gian vô hạn chiều, $0$ là một trị riêng có bội vô hạn của toán tử không, nên $\sigma_{ess}(0) = \{0\}$, và @thm:essp-weyl lại cho $\sigma_{ess}(A) = \{0\}$. Lập luận này cũng cho thấy $\sigma_{ess}(T) = \{0\}$ với mọi toán tử tự liên hợp compact $T$ (@exr:essp-compact).
:::

::: check chk:essp-weyl
1. Cho $A$ tự liên hợp và $B$ bị chặn và tự liên hợp. Vì sao $A + B$ tự liên hợp trên $D(A)$? Nếu $B$ có hạng hữu hạn thì vì sao phần 2 của @thm:essp-weyl áp dụng được?
2. Trong @fig:essp-weyl, thế $-2\delta_0$ cho trị riêng $-2\sqrt2$ với vectơ riêng $u(n) = r^{|n|}$. Tìm $r$.
:::
