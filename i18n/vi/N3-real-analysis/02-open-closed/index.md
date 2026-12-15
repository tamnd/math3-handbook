---
title: Tập mở, tập đóng và sự hội tụ
source: content/N3-real-analysis/02-open-closed/index.md
source_hash: "968740a9"
translator: agent
reviewed_by: ""
---

Trong N1, khoảng mở $(0, 1)$ và khoảng đóng $[0, 1]$ có cách hành xử khác nhau. Một hàm liên tục trên $[0, 1]$ có giá trị lớn nhất, còn $f(x) = 1/x$ trên $(0, 1)$ thì không có. Một dãy trong $[0, 1]$ hội tụ thì có giới hạn thuộc $[0, 1]$, còn dãy $1/n$ trong $(0, 1)$ hội tụ về $0$, nằm ngoài khoảng. Sự khác biệt nằm ở hai đầu mút. Mỗi điểm của $(0, 1)$ có chỗ trống ở cả hai phía bên trong khoảng, và $[0, 1]$ giữ lại giới hạn của các dãy của nó.

::: figure fig:mtop-opening {fig=n3-mtop-opening width=0.7}
Một tập mở $U$ của mặt phẳng. Quanh mỗi điểm $x$ của nó có một hình cầu $B(x, r)$ nằm trong $U$. Gần mép của $U$, bán kính phải nhỏ, và bản thân một điểm trên mép không thuộc $U$.
:::

Chương này làm cho hai ý tưởng đó trở nên chính xác trong mỗi không gian mêtric. Một tập là mở khi mỗi điểm của nó là tâm của một hình cầu nằm trong tập, như trong @fig:mtop-opening. Một tập là đóng khi nó chứa giới hạn của các dãy của nó. Cùng với hai từ này là các điểm giới hạn, phần trong, bao đóng và biên của một tập, các tập trù mật và các không gian khả li. Phần lớn các chứng minh chỉ dùng hình cầu và bất đẳng thức tam giác, nên chúng đúng trong mỗi không gian mêtric. Các ví dụ của Chương 1 cho thấy những chỗ mà mặt phẳng là một chỉ dẫn kém. Trong mêtric rời rạc, mỗi tập vừa mở vừa đóng, và trong $\ell^\infty$ có không đếm được các điểm đôi một cách nhau một khoảng bằng 1.

## Mục tiêu

Sau chương này, bạn có thể:

- xác định một tập của một không gian mêtric là mở, đóng, cả hai hay không phải cả hai, bằng hình cầu hoặc bằng dãy;
- chứng minh giới hạn trong một không gian mêtric, và so sánh sự hội tụ trong $\ell^\infty$ với sự hội tụ theo từng tọa độ;
- tìm các điểm giới hạn, các điểm cô lập, phần trong, bao đóng và biên của một tập;
- chứng minh một tập là trù mật, và xác định một không gian có khả li hay không;
- xác định hai mêtric có tương đương hay không, và kiểm tra các quy tắc của một mêtric bằng máy tính;
- tìm các tập mở và các tập đóng của một không gian con.

## Kiến thức cần có

Từ Chương 1, bạn cần không gian mêtric, hình cầu, không gian con, khoảng cách đến một tập và các không gian $\ell^1$, $\ell^\infty$, $B(X)$ và $C[a, b]$ (@def:ms-metric-space, @def:ms-ball, @def:ms-subspace-metric, @def:ms-distance-to-set, @def:ms-sequence-spaces). Từ N1, bạn cần giới hạn của dãy và dãy con (@def:sequence-limit, @def:subsequence), tính trù mật của $\mathbb{Q}$ (@thm:reals-rationals-dense) và định lý xấp xỉ Weierstrass (@thm:weierstrass-approximation). Từ F1, bạn cần phần bù và các quy tắc De Morgan cho họ tập hợp (@def:complement, @prop:sets-de-morgan-families), tập đếm được (@def:countable, @prop:card-countable-union) và lập luận đường chéo (@thm:cantor-diagonal).
