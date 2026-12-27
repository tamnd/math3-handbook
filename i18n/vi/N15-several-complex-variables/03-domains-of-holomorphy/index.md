---
title: "Miền chỉnh hình và tính lồi chỉnh hình"
source: content/N15-several-complex-variables/03-domains-of-holomorphy/index.md
source_hash: "53500cb8"
translator: agent
reviewed_by: ""
---

Trong mặt phẳng, một chuỗi lũy thừa có thể dừng lại ở mọi điểm của một đường tròn. Với
$$ h(z) = \sum_{k \ge 0} z^{2^k} , \qquad \lvert z \rvert < 1 , $$ {#eq:dhol-gap}
@prop:gz-lacunary cho thấy không điểm nào của đường tròn đơn vị có một lân cận mà $h$ thác triển được vào đó. Với các góc $\pi \cdot \frac{j}{2^m}$, mọi số hạng có $k > m$ đều dương trên bán kính, nên môđun tăng không bị chặn trên bán kính đó (@fig:dhol-gap). Các góc này trù mật trong đường tròn.

::: figure fig:dhol-gap {fig=n15-dhol-gap width=0.95 panels=2}
Tổng của 13 số hạng đầu tiên của $\sum z^{2^k}$. Bên trái: môđun trên các đường tròn bán kính 0.9 và 0.99, theo góc. Đường cong ứng với 0.99 có các đỉnh cao hơn, đỉnh cao nhất ở 0 và một đỉnh lớn ở $\pi$. Bên phải: môđun trên các bán kính ở các góc 0, $\frac{\pi}2$ và $\frac{3\pi}4$, theo số $m$ trong $\lvert z \rvert = 1 - 2^{-m}$. Từ $m = 6$ đến 10, môđun tăng khoảng 1 ở mỗi bước.
:::

Vậy đĩa là phạm vi tồn tại chính xác của $h$. Mỗi tập mở của mặt phẳng cũng có tính chất như vậy: trên tập đó có một hàm không thể đi xa hơn. Với hai biến thì điều này sai. Theo @thm:hart-figure, mỗi hàm chỉnh hình trên một hình Hartogs thác triển được lên song đĩa, nên hình Hartogs không là phạm vi tồn tại chính xác của bất kỳ hàm nào.

Chương này hỏi những tập mở nào của $\mathbb{C}^n$ có một hàm không thể đi xa hơn. Câu trả lời của Cartan và Thullen không nói về biên, mà nói về các tập compact ở bên trong. Lấy một tập compact $K \subset \Omega$, và thêm vào mọi điểm mà tại đó không có hàm nào trong $\mathcal{O}(\Omega)$ có môđun lớn hơn giá trị lớn nhất của môđun trên $K$. Nếu kết quả luôn compact thì có một hàm dừng lại ở toàn bộ biên. Nếu kết quả không compact với một $K$ nào đó thì mọi hàm thác triển được cùng nhau.

Ta có thể kiểm tra điều kiện này. Điều kiện này đúng với các tập lồi, với các tích, với các giao và với các tập cho bởi những bất đẳng thức $\lvert f_j \rvert < 1$. Đối với một miền Reinhardt đầy đủ, đó là tính lồi theo các lôgarit, tức là điều kiện của Chương 2.

## Mục tiêu

Sau chương này bạn có thể:

- nói chính xác một hàm không thể đi xa hơn có nghĩa là gì, và vì sao để nói điều đó cần hai tập mở $V$ và $W$;
- tính bao lồi chỉnh hình của các tập compact đơn giản, và từ bao đó thấy được rằng một miền không là miền chỉnh hình;
- thác triển mọi hàm tại một điểm của bao lên cùng một đa đĩa, nhờ các ước lượng Cauchy;
- chứng minh định lý Cartan-Thullen, và dựng một hàm dừng lại ở toàn bộ biên;
- chỉ ra rằng một tập cho trước là miền chỉnh hình: nhờ tính lồi, nhờ các hàm, hoặc nhờ các lôgarit;
- quyết định xem một số đường cong trong $\mathbb{C}^2$ có lồi đa thức hay không.

## Kiến thức cần có

Từ Chương 1 ta dùng:

- đa đĩa và hình xuyến, @def:hsev-polydisc, và chuỗi hình học @eq:hsev-geometric;
- @thm:hsev-taylor và các ước lượng Cauchy, @prop:hsev-estimates;
- @thm:hsev-identity, @thm:hsev-maximum, @thm:hsev-weierstrass và các tập $K_m$ ở @eq:hsev-exhaustion;
- @thm:hsev-inverse, @def:hsev-biholomorphic và, trong một mục và một bài tập, @def:hsev-submanifold.

Từ Chương 2 ta dùng:

- @def:hart-figure, @thm:hart-figure và @cor:hart-isolated;
- các miền Reinhardt, @def:hart-reinhardt, cùng với @lem:hart-tori, @thm:hart-laurent, @def:hart-log-convex, @prop:hart-log-convex và @thm:hart-reinhardt;
- @ex:hart-bidiscs và, cho các bài tập, @lem:hart-abel và tam giác trong @exr:hart-triangle.

N5 trình bày lý thuyết cho trường hợp một biến: @prop:gz-lacunary, @thm:cif-maximum-modulus cùng với @cor:cif-maximum-boundary, @thm:argp-open-mapping, @thm:laur-riemann-removable và, cho các tích vô hạn, @thm:ent-product-convergence và ước lượng @eq:ent-product-bound. Từ N7 ta dùng các tập lồi đóng, @cor:hahn-closed-convex, và bao lồi đóng, @def:wtop-closed-convex-hull.

Như trước, $P(a, r)$ là một đa đĩa mở, và $\overline{P}(a, r)$ là bao đóng của đa đĩa đó. Với hai biến ta viết $(z, w)$, và $\Delta^2$ là song đĩa đơn vị. Một *thành phần* của một tập mở là một thành phần liên thông. Thành phần này cũng mở, vì các hình cầu liên thông. Các chương trình nằm ở `examples/N15/hulls/`.
