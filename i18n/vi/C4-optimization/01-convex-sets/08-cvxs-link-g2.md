---
title: "Liên kết: hình học afin và đại số của bổ đề Farkas"
source: content/C4-optimization/01-convex-sets/08-cvxs-link-g2.md
source_hash: "8426d88a"
translator: agent
reviewed_by: ""
---

Hai cuốn sách khác gặp các ý tưởng của chương này từ những phía khác. G2 nghiên cứu các tập lồi trong một không gian afin, không có tích trong, và F4 chứng minh bổ đề Farkas không dùng giới hạn nào. Mục này so sánh ba quan điểm. Các chương sau không phụ thuộc vào nó.

## Tính lồi không cần tích trong, và Farkas không cần giới hạn {#sec:cvxs-link-affine link=G2,F4}

G2, Chương 5, làm việc trong một không gian afin $\mathcal{A}$ số chiều $n$ trên $\mathbb{R}$, nơi các điểm chỉ có thể kết hợp bằng các [[affine-combination|tổ hợp afin]]. [[convex-hull|Bao lồi]] (@def:afg-convex-hull) và [[affine-span|bao afin]] của nó là các tập $\operatorname{conv} X$ và $\operatorname{aff} X$ của @sec:cvxs-hulls. G2 chứng minh các định lý Radon và Helly (@thm:afg-radon, @thm:afg-helly) bằng sự phụ thuộc afin trong chứng minh của @thm:cvxs-caratheodory. Nó phát biểu định lý Carathéodory (@thm:afg-caratheodory) và để chứng minh, cùng một lập luận, cho @exr:afg-caratheodory. Các phát biểu này chỉ dùng tổ hợp afin và thứ tự của $\mathbb{R}$. Vậy một ánh xạ afin $f$ giữ chúng: $f(\operatorname{conv} X) = \operatorname{conv} f(X)$, và một ánh xạ afin khả nghịch biến điểm cực biên thành điểm cực biên và tập đa diện thành tập đa diện.

Phần còn lại của chương này không afin. Phép chiếu $P_C$, nón đối ngẫu $K^*$ và vectơ pháp tuyến của một siêu phẳng tách đều dùng tích trong. Một ánh xạ afin không giữ chúng. Dù vậy định lý tách và bổ đề Farkas vẫn có dạng afin. Siêu phẳng tách là một tập mức của một hàm afin, và bằng chứng $y$ là một phiếm hàm tuyến tính, một phần tử của không gian đối ngẫu của @def:dual-space.

F4, Mục 7.4, chứng minh [[farkas-lemma|bổ đề Farkas]] ở dạng @thm:auto-farkas. Chứng minh không dùng giới hạn và điểm gần nhất nào: nó khử từng biến một bằng phép khử Fourier và Motzkin (@alg:auto-fourier-motzkin), nên nó đúng trên mọi trường được sắp, như $\mathbb{Q}$. @thm:cvxs-farkas suy ra từ nó. Viết hệ $Ax = b$, $x \ge 0$ thành các bất đẳng thức $Ax \le b$, $-Ax \le -b$ và $-x \le 0$, không bất đẳng thức nào ngặt. Nếu hệ vô nghiệm, @thm:auto-farkas cho các nhân tử $u, v \in \mathbb{R}^m$ và $w \in \mathbb{R}^k$, đều không âm, với
$$ A^{\mathsf T} u - A^{\mathsf T} v - w = 0 , \qquad b^{\mathsf T} u - b^{\mathsf T} v < 0 . $$
Với $y = u - v$ điều này nói $A^{\mathsf T} y = w \ge 0$ và $b^{\mathsf T} y < 0$, hệ thứ hai của @thm:cvxs-farkas. Chứng minh đại số cho nhiều hơn chứng minh của @sec:cvxs-farkas: khi $A$ và $b$ có các phần tử hữu tỉ, bằng chứng $y$ có thể chọn hữu tỉ, và có thể tính chính xác. Cái giá là khối lượng công việc. Mỗi bước khử có thể bình phương số bất đẳng thức, trong khi @alg:cvxs-nnls-cone giải một bài toán bình phương tối thiểu ở mỗi bước.

Chiến thuật `linarith` của F4 tìm đúng những bằng chứng này. Với khẩu phần của @eq:cvxs-diet nó chứng minh $3x + 2y \ge 7$ với các nhân tử $(1, 1, 0, 0, 0)$.
