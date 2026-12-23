---
title: "Các toán tử Fredholm"
source: content/N12-spectral-theory/08-essential-spectrum/07-essp-fredholm.md
source_hash: "24e543dc"
translator: agent
reviewed_by: ""
---

Cho $A$ tự liên hợp, và cho $D_A$ là $D(A)$ với chuẩn đồ thị $\lVert x \rVert_A = (\lVert x \rVert^2 + \lVert A x \rVert^2)^{1/2}$. Đó là một không gian Hilbert theo @prop:ubd-closed-graph-norm, và $A - \lambda$ là một toán tử bị chặn từ $D_A$ vào $\mathcal{H}$. Khi đó các toán tử Fredholm giữa các không gian Banach (@def:fred-operator) mô tả phổ cốt yếu mà không cần định lý phổ.

::: proposition prop:essp-fredholm (Phổ cốt yếu và các toán tử Fredholm)
Cho $A$ tự liên hợp và $\lambda \in \mathbb{R}$. Khi đó $\lambda \notin \sigma_{ess}(A)$ khi và chỉ khi $A - \lambda \colon D_A \to \mathcal{H}$ là một toán tử Fredholm. Khi ấy chỉ số của nó (@def:fred-index) là $0$.
:::

Chứng minh là @exr:essp-fredholm. Nếu $\lambda \in \sigma_d(A)$ thì hạt nhân là $\operatorname{ran} E(\{\lambda\})$ và ảnh là phần bù trực giao của nó. Đảo lại, một ảnh đóng cho một cận $\lVert (A - \lambda) x \rVert \ge \delta \lVert x \rVert$ trên các vectơ của $D(A)$ trực giao với hạt nhân hữu hạn chiều, và một dãy Weyl kỳ dị sẽ vi phạm cận này. Chỉ số là $0$ vì $\operatorname{ran}(A - \lambda)^\perp = \ker(A - \lambda)$ với một toán tử tự liên hợp và $\lambda$ thực.

Mệnh đề này cho một chứng minh thứ hai của phần 2 của @thm:essp-weyl. Cho $B$ compact tương đối đối với $A$, và cho $C = A + B$ tự liên hợp trên $D(A)$.

1. $B \colon D_A \to \mathcal{H}$ compact, vì $B = B (A - i)^{-1} \cdot (A - i)$ và $A - i \colon D_A \to \mathcal{H}$ bị chặn.
2. Chuẩn đồ thị của $A$ và của $C$ tương đương trên $D(A)$. Ánh xạ đồng nhất từ $D_A$ vào $D_C$ bị chặn theo bước 1, vì $\lVert C x \rVert \le \lVert A x \rVert + \lVert B x \rVert$, và nó là một song ánh giữa các không gian Hilbert, nên ánh xạ ngược của nó bị chặn theo @thm:omap-bounded-inverse.
3. Với $\lambda$ thực, $C - \lambda = (A - \lambda) + B$ khi xem là các toán tử từ $D_A$ vào $\mathcal{H}$. Nếu $A - \lambda$ là một toán tử Fredholm thì $C - \lambda$ cũng vậy, với cùng chỉ số, theo @thm:fred-index-stable. Theo bước 2, điều này chính là tính Fredholm của $C - \lambda$ từ $D_C$ vào $\mathcal{H}$.

Vậy $\lambda \notin \sigma_{ess}(A)$ kéo theo $\lambda \notin \sigma_{ess}(C)$, và chiều đảo có được với $A = C + (-B)$, vì $-B$ compact tương đối đối với $C$: $-B (C - i)^{-1} = -B (A - i)^{-1} \cdot (A - i)(C - i)^{-1}$, và $(A - i)(C - i)^{-1}$ bị chặn theo bước 2.

Với các toán tử không tự liên hợp, $A - \lambda$ có thể là một toán tử Fredholm với chỉ số khác không, và có nhiều định nghĩa phổ cốt yếu khác nhau cùng được dùng. Phép dịch phải $S$ trên $\ell^2(\mathbb{N})$ là một phép đẳng cự, nên với $|\lambda| < 1$, hạt nhân của $S - \lambda$ là $\{0\}$, còn $\ker(S^* - \bar\lambda)$ sinh bởi $(1, \bar\lambda, \bar\lambda^2, \ldots)$. Vậy $S - \lambda$ có chỉ số $-1$. Với các toán tử tự liên hợp, mệnh đề cho thấy các định nghĩa trùng nhau.

::: check chk:essp-fredholm
1. Cho $P$ là một phép chiếu trực giao mà cả ảnh và hạt nhân đều vô hạn chiều. $P$ có phải là một toán tử Fredholm không? $P - \frac12$ thì sao?
2. Trong bước 2, vì sao $D_C$ đầy đủ?
:::
