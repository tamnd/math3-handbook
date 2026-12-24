---
title: Tóm tắt
source: content/N3-real-analysis/03-complete-spaces/summary.md
source_hash: "91376b41"
translator: agent
reviewed_by: ""
---

- Một dãy của một không gian mêtric là một dãy Cauchy khi các số hạng của nó tiến sát nhau: $d(x_m, x_n) < \varepsilon$ với mọi $m, n \ge N$ (@def:cmpl-cauchy). Mỗi dãy hội tụ là một dãy Cauchy, và mỗi dãy Cauchy là bị chặn (@prop:cmpl-cauchy-bounded). Các bước co lại như một cấp số nhân cho một dãy Cauchy (@prop:cmpl-geometric-steps).
- Một dãy có là dãy Cauchy hay không phụ thuộc vào mêtric chứ không chỉ vào các tập mở của nó. Mêtric arctan trên $\mathbb{R}$ tương đương với mêtric thông thường, nhưng nó có dãy Cauchy $x_n = n$ không có giới hạn.
- Một không gian mêtric là đầy đủ khi mỗi dãy Cauchy của nó hội tụ (@def:cmpl-complete). Các không gian $\mathbb{R}$ và $\mathbb{R}^m$ là đầy đủ, còn $\mathbb{Q}$ và $(0, 1)$ thì không. Một tập con của một không gian đầy đủ là đầy đủ khi và chỉ khi nó đóng (@thm:cmpl-closed-subspace).
- Không gian $B(X)$ các hàm bị chặn với khoảng cách đều là đầy đủ (@thm:cmpl-bounded-functions), và $C[a, b]$, $\ell^\infty$ và $\ell^2$ cũng vậy. Không gian $C[0, 1]$ với khoảng cách $L^1$ không đầy đủ (@prop:cmpl-l1-incomplete).
- Trong một không gian đầy đủ, các tập đóng khác rỗng lồng nhau có đường kính dần tới $0$ có đúng một điểm chung (@thm:cmpl-cantor-intersection). Mỗi điều kiện đều cần thiết.
- Một bổ sung đầy đủ của $X$ là một không gian đầy đủ $\widehat{X}$ với một phép nhúng đẳng cự của $X$ lên một tập con trù mật (@def:cmpl-completion). Mỗi không gian mêtric có một bổ sung đầy đủ, dựng từ các lớp dãy Cauchy (@thm:cmpl-completion-exists), và nó là duy nhất sai khác một phép đẳng cự giữ nguyên $X$.
- Một ánh xạ liên tục đều từ một tập con trù mật vào một không gian đầy đủ thác triển theo đúng một cách thành một ánh xạ liên tục của toàn bộ không gian (@thm:cmpl-extension). Điều này thác triển $2^q$ từ các số hữu tỉ thành $2^x$ trên $\mathbb{R}$.
- Bổ sung đầy đủ của $\mathbb{Q}$ đối với khoảng cách thông thường là $\mathbb{R}$, và đối với khoảng cách $p$-adic là trường $\mathbb{Q}_p$ các số $p$-adic (@def:cmpl-p-adic-numbers). Trong $\mathbb{Q}_5$, số $-1$ có một căn bậc hai (@prop:cmpl-hensel-five), mà @alg:cmpl-hensel tính các chữ số của nó lần lượt từng chữ số một.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\widehat{X}$ | bổ sung đầy đủ của một không gian mêtric $X$, một không gian đầy đủ trong đó $X$ nằm trù mật | @sec:cmpl-completion |
| $[x_n]$ | lớp của một dãy Cauchy $(x_n)$, gồm các dãy có khoảng cách tới nó dần tới 0 | @sec:cmpl-completion |
| $\mathbb{Q}_p$ | trường các số $p$-adic, bổ sung đầy đủ của $\mathbb{Q}$ đối với khoảng cách $p$-adic | @sec:cmpl-reals-padics |
| $\mathbb{Z}_p$ | vành các số nguyên $p$-adic, hình cầu đóng đơn vị của $\mathbb{Q}_p$ | @sec:cmpl-reals-padics |
