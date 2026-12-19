---
title: Trường vectơ trên các mặt của G3
source: content/G4-manifolds/05-vector-fields-flows/08-vff-link-g3.md
source_hash: "de5d1028"
translator: agent
reviewed_by: ""
---

G3 đã dùng các trường vectơ tiếp xúc trên các mặt chính quy để chứng minh định lý Poincaré-Hopf. Mục này cho thấy chúng là các trường vectơ của @sec:vff-fields, và đọc các không điểm của G3 bằng các dòng của chương này.

## Trường tiếp xúc và các không điểm của chúng {#sec:vff-link-g3-zeros link=G3}

Cho $S$ là một [[regular-surface|mặt chính quy]]. G3 gọi một ánh xạ $\mathbf{w} \colon S \to \mathbb{R}^3$ với $\mathbf{w}(\mathbf{p})$ nằm trong [[tangent-plane-surface|mặt phẳng tiếp xúc]] tại mỗi $\mathbf{p}$ là một trường vectơ trên $S$, và gọi nó là trơn khi các thành phần của nó trong mỗi tham số hóa đều trơn. Qua phép đồng nhất mặt phẳng tiếp xúc với $T_{\mathbf{p}}S$ trong Chương 2, một $\mathbf{w}$ như vậy là một trường vectơ theo nghĩa của @def:vff-vector-field. Các thành phần của nó trong bản đồ $\mathbf{x}^{-1}$ là các hàm $a$ và $b$ với $\mathbf{w} = a\,\mathbf{x}_u + b\,\mathbf{x}_v$, nên hai khái niệm trơn trùng nhau, như trong @prop:vff-restriction. Các trường của G3 là các trường vectơ trơn trên $S$, xem như một đa tạp $2$ chiều.

G3 đã định nghĩa [[index-of-vector-field|chỉ số]] của một không điểm cô lập bằng số vòng quấn của trường dọc theo một đường tròn nhỏ (@def:ggb-index). Bốn hình của @fig:vff-singular-points có các chỉ số $1$, $1$, $-1$ và $1$: điểm đẩy, điểm hút và tâm quay một vòng cùng với đường tròn, còn điểm yên ngựa quay một vòng theo chiều ngược lại. [[poincare-hopf-theorem|Định lý Poincaré-Hopf]] (@thm:ggb-poincare-hopf) nói rằng trên một mặt compact định hướng, các chỉ số của một trường có các không điểm cô lập cộng lại bằng đặc trưng Euler.

Trường quay của @ex:vff-sphere-rotation có hai không điểm, là hai cực. Cả hai đều là tâm, theo @eq:vff-stereographic-rotation và công thức tương tự cho bản đồ $\varphi_S$, mỗi tâm có chỉ số $1$, và $1 + 1 = 2 = \chi(S^2)$. Trường $\partial/\partial u + \alpha \, \partial/\partial v$ trên mặt xuyến không có không điểm, và $\chi(T^2) = 0$. Gradient của hàm độ cao trên mặt xuyến dựng đứng có bốn không điểm: một điểm đẩy ở đáy, một điểm hút ở đỉnh và hai điểm yên ngựa, với tổng $1 + 1 - 1 - 1 = 0$.

Từ đó suy ra [[hairy-ball-theorem|định lý quả cầu lông]] (@thm:ggb-hairy-ball): mọi trường trên $S^2$ đều có một không điểm. Các mặt cầu lẻ chiều của @prop:vff-odd-spheres cho thấy số chiều có ý nghĩa. Chương 10 chứng minh định lý cho mọi mặt cầu chẵn chiều, bằng bậc của ánh xạ xuyên tâm đối thay cho độ cong.
