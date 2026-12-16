---
title: Tóm tắt
source: content/F3-set-theory/10-cumulative-hierarchy/summary.md
source_hash: "b401b46d"
translator: agent
reviewed_by: ""
---

- Các tầng là $V_0 = \emptyset$, $V_{\alpha + 1} = \mathcal{P}(V_\alpha)$ và $V_\lambda = \bigcup_{\alpha < \lambda} V_\alpha$ (@def:cum-stage). Mỗi tầng là bắc cầu, và các tầng lớn dần (@prop:cum-stage-transitive). Các tầng hữu hạn có $0, 1, 2, 4, 16, 65536$ phần tử, và $V_\omega$ là tập đếm được các tập hữu hạn di truyền (@prop:cum-stage-sizes).
- Bao đóng bắc cầu $\operatorname{TC}(x)$ là tập bắc cầu nhỏ nhất chứa $x$ (@def:cum-transitive-closure). Với nó, tiên đề chính quy đặt mỗi tập vào một tầng nào đó (@thm:cum-foundation-hierarchy).
- Hạng của $x$ là $\alpha$ nhỏ nhất với $x \subseteq V_\alpha$ (@def:cum-rank). Các phần tử có hạng nhỏ hơn, $\operatorname{rank}(x) = \sup\{\operatorname{rank}(y) + 1 : y \in x\}$, và $\operatorname{rank}(\alpha) = \alpha$ (@prop:cum-rank-properties).
- Tiên đề chính quy cho quy nạp theo $\in$ (@thm:cum-epsilon-induction) và đệ quy theo $\in$; hạng và bao đóng bắc cầu là các phép đệ quy theo $\in$.
- Các đối tượng của toán học hằng ngày nằm ở thấp: $\omega \in V_{\omega + 1}$ và $\mathbb{R} \in V_{\omega + 6}$. Với một số thứ tự giới hạn $\lambda > \omega$, $V_\lambda$ là một mô hình của ZFC không có tiên đề thay thế, và $V_{\omega + \omega}$ không thỏa tiên đề thay thế (@prop:cum-zermelo-model).
- Một bản số không đạt tới được là một bản số giới hạn mạnh, chính quy và không đếm được (@def:cum-inaccessible). Nếu $\kappa$ không đạt tới được thì $V_\kappa$ là một mô hình của ZFC (@thm:cum-inaccessible-model), nên ZFC không chứng minh được rằng $\kappa$ tồn tại, nếu ZFC phi mâu thuẫn.
- Mỗi danh sách hữu hạn các công thức được phản chiếu bởi các tầng $V_\alpha$ với $\alpha$ lớn tùy ý (@def:cum-reflects, @thm:cum-reflection). Vậy ZFC không có tập tiên đề hữu hạn nào, nếu nó phi mâu thuẫn (@cor:cum-not-finite).
- Các chương trình của `examples/F3/hfset` tính các tầng, các hạng và các bao đóng bắc cầu của các tập được mã hóa (@alg:cum-stage, @alg:cum-rank, @alg:cum-transitive-closure).
