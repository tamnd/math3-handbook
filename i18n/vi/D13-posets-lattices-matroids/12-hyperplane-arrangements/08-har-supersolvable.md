---
title: "Khi đa thức tách thành nhân tử"
source: content/D13-posets-lattices-matroids/12-hyperplane-arrangements/08-har-supersolvable.md
source_hash: "b6f9963e"
translator: agent
reviewed_by: ""
---

Sắp xếp bện, sắp xếp Shi và sắp xếp Catalan đều có đa thức đặc trưng với các nghiệm nguyên. Với các sắp xếp tâm, Chương 9 cho một lý do: một dàn siêu giải được. Mục này chuyển lý do đó sang các sắp xếp, nêu một lý do thứ hai, và kết thúc bằng một câu hỏi mở cùng một cái nhìn về phía trước.

## Các sắp xếp siêu giải được

Một sắp xếp tâm $\mathcal{A}$ là *siêu giải được* nếu tập sắp thứ tự các giao $L(\mathcal{A})$ của nó là một dàn siêu giải được (@def:glt-supersolvable). Theo @prop:har-geometric, phần 1, $L(\mathcal{A})$ là một dàn hình học, nên định nghĩa này có nghĩa.

::: theorem thm:har-supersolvable (Các sắp xếp siêu giải được) {lean="none: Mathlib has `IsModularLattice` but no modular elements and no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Cho $\mathcal{A}$ là một sắp xếp tâm trong $\mathbb{K}^n$ có hạng $r$, và cho $x_0 \lessdot x_1 \lessdot \dots \lessdot x_r$ là một xích môđula của $L(\mathcal{A})$. Với $1 \le i \le r$, cho $e_i$ là số siêu phẳng $H \in \mathcal{A}$ có $x_i \subseteq H$ và $x_{i-1} \not\subseteq H$. Khi đó
$$ \chi(\mathcal{A}, t) = t^{n - r} \, (t - e_1)(t - e_2) \cdots (t - e_r) . $$ {#eq:har-supersolvable}
:::

::: proof
Theo @prop:har-geometric, phần 1, $L(\mathcal{A})$ là một dàn hình học có hạng $r$ với $\rho(x) = n - \dim x$. Các nguyên tử của nó là các phần tử có hạng $1$, tức là các siêu phẳng của $\mathcal{A}$. Thứ tự là quan hệ bao hàm ngược, nên một siêu phẳng $H$ nằm dưới $x_i$ khi và chỉ khi $x_i \subseteq H$. Vậy $e_i$ là số nguyên tử nằm dưới $x_i$ và không nằm dưới $x_{i-1}$. Theo @eq:har-characteristic và @def:glt-characteristic, ta có
$$ \chi(\mathcal{A}, t) = \sum_{x} \mu(x) \, t^{n - \rho(x)} = t^{n - r} \sum_{x} \mu(x) \, t^{r - \rho(x)} = t^{n - r} \, \chi(L(\mathcal{A}), t) , $$
trong đó các tổng lấy theo $x \in L(\mathcal{A})$. Bây giờ @cor:glt-supersolvable cho @eq:har-supersolvable.
:::

Một dàn hình học có hạng $2$ luôn siêu giải được. Mỗi phần tử $x$ có hạng $1$ đều là môđula: với $y = x$, $y = \hat{0}$ hoặc $y = \hat{1}$, đẳng thức về hạng @eq:glt-modular là rõ ràng, còn với mọi nguyên tử $y$ khác, cả hai vế đều bằng $2$. Vậy mọi sắp xếp tâm có hạng $2$ đều siêu giải được. Trong @ex:har-four-lines, xích $\hat{0} \lessdot \{x = 0\} \lessdot \{0\}$ cho $e_1 = 1$ và $e_2 = 3$, và ta lại được $\chi = (t - 1)(t - 3)$.

Với $n = 4$, Chương 9 cho xích môđula $\hat{0} \lessdot 12|3|4 \lessdot 123|4 \lessdot 1234$ của $\Pi_4$, ngay sau @prop:glt-chordal. Trong $L(\mathcal{B}_4)$, đó là xích gồm các không gian con $\mathbb{K}^4$, $x_1 = x_2$, $x_1 = x_2 = x_3$ và $x_1 = x_2 = x_3 = x_4$. Các siêu phẳng mới ở ba bước là $x_1 = x_2$, rồi $x_1 = x_3$ và $x_2 = x_3$, rồi ba siêu phẳng $x_j = x_4$. Vậy $e = (1, 2, 3)$, và @eq:har-supersolvable với $r = 3$ cho $\chi(\mathcal{B}_4, t) = t(t - 1)(t - 2)(t - 3)$, như trong @eq:har-braid.

Các đồ thị cho thêm nhiều ví dụ. Cho $G$ là một đồ thị dây cung (@def:vcol-chordal). Theo @thm:vcol-chordal-peo, nó có một thứ tự khử hoàn hảo. Theo @prop:glt-chordal, $L(M(G))$ siêu giải được, và theo @prop:har-graphical, $\mathcal{A}_G$ cũng vậy. Chiều ngược lại cũng đúng: nếu $\mathcal{A}_G$ siêu giải được, thì $G$ là đồ thị dây cung [@stanley2007, Corollary 4.10]. @exr:har-chordal chứng minh điều này.

## Các sắp xếp tự do

Có một lý do thứ hai cho các nghiệm nguyên, do H. Terao tìm ra. Trong phần này, mọi siêu phẳng của $\mathcal{A}$ đều đi qua $0$, nên $b_H = 0$ với mỗi $H$. Cho $\mathbb{K}[x] = \mathbb{K}[x_1, \dots, x_n]$ là vành các đa thức $n$ biến, và cho $\alpha_H = a_H \cdot x$ là đa thức bậc nhất của $H$. Đặt
$$ D(\mathcal{A}) = \Bigl\{ (p_1, \dots, p_n) \in \mathbb{K}[x]^n : \alpha_H \text{ chia hết } \sum_{i=1}^{n} (a_H)_i \, p_i \text{ với mọi } H \in \mathcal{A} \Bigr\} . $$
Tổng của các phần tử của $D(\mathcal{A})$ và tích của chúng với các đa thức vẫn thuộc $D(\mathcal{A})$. Một đa thức là *thuần nhất bậc $d$* khi mọi hạng tử của nó có bậc toàn phần $d$. Sắp xếp $\mathcal{A}$ là *tự do* nếu $D(\mathcal{A})$ chứa các phần tử $\theta_1, \dots, \theta_n$ có hai tính chất sau. Thứ nhất, với mỗi $k$, mọi tọa độ của $\theta_k$ đều thuần nhất và có cùng một bậc $d_k$. Thứ hai, mỗi phần tử của $D(\mathcal{A})$ có dạng $q_1 \theta_1 + \dots + q_n \theta_n$ với một cách chọn duy nhất các $q_1, \dots, q_n \in \mathbb{K}[x]$.

Với một trường vô hạn, $\alpha_H$ chia hết một đa thức khi và chỉ khi đa thức đó bằng $0$ tại mỗi điểm của $H$. Khi đó điều kiện trên nói rằng $(p_1, \dots, p_n)$ biến $H$ vào trong $H$, và đây là dạng của định nghĩa trong các bài giảng của Stanley [@stanley2007, Lecture 4].

Hai trường hợp nhỏ cho thấy cách dùng định nghĩa này. Sắp xếp rỗng có $D(\emptyset) = \mathbb{K}[x]^n$, với cơ sở $u_1, \dots, u_n$ có bậc $0$. Với $n$ siêu phẳng tọa độ $x_i = 0$, điều kiện nói rằng $x_i$ chia hết $p_i$ với mỗi $i$. Vậy $(p_1, \dots, p_n) = \sum_i (p_i / x_i) \, x_i u_i$ theo một cách duy nhất, và cơ sở $x_1 u_1, \dots, x_n u_n$ có các bậc $1, \dots, 1$. Hãy so sánh định lý tiếp theo với $\chi = t^n$ và $\chi = (t - 1)^n$ trong hai trường hợp này.

::: theorem thm:har-terao (Phân tích thành nhân tử của Terao) {lean="none: Mathlib has `MvPolynomial` and `Module.Free` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Cho $\mathbb{K}$ là một trường vô hạn, và cho $\mathcal{A}$ là một sắp xếp tự do trong $\mathbb{K}^n$ với một cơ sở có các bậc $d_1, \dots, d_n$. Khi đó
$$ \chi(\mathcal{A}, t) = (t - d_1)(t - d_2) \cdots (t - d_n) . $$
:::

Chúng tôi không chứng minh định lý này. Đó là Định lý 4.14 trong các bài giảng của Stanley, lấy từ bài báo năm 1981 của Terao [@stanley2007, Theorem 4.14; @terao1981]. Các bài giảng này cũng nói rằng các sắp xếp siêu giải được là tự do, nhưng điều ngược lại không đúng.

## Một câu hỏi mở

Tính tự do có được xác định bởi tập sắp thứ tự các giao không? Nói cách khác, với một trường $\mathbb{K}$ cố định, nếu $L(\mathcal{A}) \cong L(\mathcal{A}')$ và $\mathcal{A}$ là tự do, thì $\mathcal{A}'$ có tự do không? Các bài giảng năm 2007 của Stanley nói rằng chưa ai biết câu trả lời [@stanley2007, Lecture 4], và giả thuyết Terao là khẳng định rằng câu trả lời là “có”. Ngày 18 tháng 11 năm 2026, S. Tsujie đăng một bản thảo tuyên bố có một phản ví dụ trên trường hữu hạn có $121 = 11^2$ phần tử [@tsujie2026]. Khi chương này được viết, bản thảo chưa được bình duyệt. Phần tóm tắt của nó không nói gì về các trường có đặc số $0$, chẳng hạn $\mathbb{Q}$, $\mathbb{R}$ và $\mathbb{C}$.

## Tiếp theo là gì

Trong mọi ví dụ thực của chương này, $(-1)^n \chi(\mathcal{A}, -1)$ là số phần của $\mathbb{R}^n$ còn lại khi bỏ đi các siêu phẳng. Các phần này là các *miền* của $\mathcal{A}$. Định lý Zaslavsky phát biểu rằng điều này đúng với mọi sắp xếp trong $\mathbb{R}^n$, và nó cũng đếm các miền bị chặn [@stanley2007, Theorem 2.5; @zaslavsky1975]. Chương 13 chứng minh định lý này.

::: check chk:har-supersolvable

1. Cho $\mathcal{A}$ gồm $m \ge 2$ đường thẳng khác nhau đi qua $0$ trong $\mathbb{K}^2$. Tìm $\chi(\mathcal{A}, t)$ bằng @thm:har-supersolvable.
2. Cho $G$ có các cạnh $12$, $13$, $23$ và $34$. Tìm một thứ tự khử hoàn hảo và $\chi(\mathcal{A}_G, t)$.
3. Tìm một cơ sở của $D(\mathcal{A})$ cho một đường thẳng duy nhất $x_1 = 0$ trong $\mathbb{K}^2$, và so sánh các bậc của nó với $\chi(\mathcal{A}, t)$.
:::
