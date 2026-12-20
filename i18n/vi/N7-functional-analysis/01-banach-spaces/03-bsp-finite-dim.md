---
title: Số chiều hữu hạn
source: content/N7-functional-analysis/01-banach-spaces/03-bsp-finite-dim.md
source_hash: "c994602f"
translator: agent
reviewed_by: ""
---

Trong số chiều hữu hạn, việc chọn chuẩn không quan trọng lắm. N3 đã chứng minh điều này, và mục này tập hợp các kết quả, vì phần còn lại của cuốn sách thường xuyên dùng chúng.

Mọi chuẩn trên một không gian hữu hạn chiều đều [[equivalent-norms|tương đương]] (@prop:nsp-norms-equivalent): với hai chuẩn, có các hằng số $a, b > 0$ với $a \lVert x \rVert \le \lVert x \rVert' \le b \lVert x \rVert$. N2 đã chứng minh điều này trên $\mathbb{R}^n$. Vậy một không gian định chuẩn hữu hạn chiều là đầy đủ, một không gian con hữu hạn chiều của một không gian định chuẩn bất kỳ là đóng, và mỗi ánh xạ tuyến tính từ một không gian hữu hạn chiều đều bị chặn (@cor:nsp-finite-dim). Trên $\mathbb{R}^n$, các bất đẳng thức $\lVert x \rVert_\infty \le \lVert x \rVert_2 \le \lVert x \rVert_1 \le n \lVert x \rVert_\infty$ cho các hằng số một cách trực tiếp.

Trong số chiều vô hạn, mỗi khẳng định này đều sai. Trên $c_{00}$ với chuẩn sup, phiếm hàm tuyến tính $f(x) = \sum_k k x_k$ có $f(e_k) = k$ và $\lVert e_k \rVert_\infty = 1$, nên nó không bị chặn. Các chuẩn $\lVert \cdot \rVert_1$ và $\lVert \cdot \rVert_\infty$ trên $c_{00}$ không tương đương, vì $x = e_1 + \dots + e_n$ có $\lVert x \rVert_1 = n$ và $\lVert x \rVert_\infty = 1$. Và $c_{00}$ là một không gian con của $c_0$ nhưng không đóng.

## Bổ đề Riesz

Cho $M$ là một không gian con đóng của $X$ với $M \ne X$, và cho $0 < \theta < 1$. Bổ đề Riesz cho một vectơ đơn vị $x$ có khoảng cách ít nhất là $\theta$ đến $M$ (@thm:nsp-riesz-lemma). @fig:bsp-riesz-lemma minh họa bổ đề trong mặt phẳng với chuẩn $\lVert (a, b) \rVert_1 = |a| + |b|$ và đường thẳng $M$ qua $(2, 1)$. Khoảng cách từ $(a, b)$ đến $M$ là giá trị nhỏ nhất của $|a - 2t| + |b - t|$. Hàm lồi theo $t$ này có các điểm gãy tại $t = a/2$ và $t = b$, nên khoảng cách là $|a - 2b|/2$.

::: figure fig:bsp-riesz-lemma {fig=n7-bsp-riesz-lemma width=0.5}
Mặt cầu đơn vị của $\lVert (a, b) \rVert_1 = |a| + |b|$ và đường thẳng $M$ qua $(2, 1)$. Dải tô bóng chứa các điểm có khoảng cách nhỏ hơn $\theta = 0.9$ đến $M$. Các cung đậm của mặt cầu nằm ngoài dải. Các vectơ đơn vị $x = (0, 1)$ và $-x$ có khoảng cách $1$ đến $M$.
:::

Các cung đậm của hình là các vectơ đơn vị mà bổ đề cho phép với $\theta = 0.9$. Trong số chiều hữu hạn, mặt cầu đơn vị là compact, nên tồn tại một vectơ đơn vị có khoảng cách đúng bằng $1$, như $x = (0, 1)$ cho thấy. Trong số chiều vô hạn, bổ đề cho định lý hình cầu compact: hình cầu đơn vị đóng là compact khi và chỉ khi số chiều hữu hạn (@cor:nsp-compact-ball). Trong $\ell^p$ với $p < \infty$, điều này thấy được trực tiếp: $\lVert e_n - e_m \rVert_p = 2^{1/p}$ với $n \ne m$, nên các vectơ đơn vị không có dãy con hội tụ.

## Không có cơ sở Hamel đếm được

Một [[hamel-basis|cơ sở Hamel]] viết mỗi vectơ thành một tổ hợp tuyến tính hữu hạn theo đúng một cách. Trong một không gian Banach có số chiều vô hạn, một cơ sở Hamel không bao giờ đếm được (@exr:baire-hamel). Chứng minh dùng định lý phạm trù Baire: nếu $e_1, e_2, \ldots$ là một cơ sở Hamel, thì không gian sẽ là hợp đếm được của các bao tuyến tính đóng của $e_1, \dots, e_n$, và mỗi bao tuyến tính có phần trong rỗng. Vậy $c_{00}$, với cơ sở Hamel $(e_n)$ của nó, không có chuẩn đầy đủ nào, và các cơ sở hữu ích của một không gian Banach thuộc một loại khác (@sec:bsp-bases).

::: check chk:bsp-finite-dim
1. Hãy tìm các hằng số tốt nhất $a$, $b$ với $a \lVert x \rVert_2 \le \lVert x \rVert_1 \le b \lVert x \rVert_2$ trên $\mathbb{R}^n$.
2. Trong mặt phẳng với $\lVert \cdot \rVert_1$, hãy tìm khoảng cách từ $(1, 1)$ đến đường thẳng $M$ qua $(2, 1)$.
3. Vì sao chứng minh rằng $c_{00}$ không có chuẩn đầy đủ không dùng được cho $\ell^2$?
:::
