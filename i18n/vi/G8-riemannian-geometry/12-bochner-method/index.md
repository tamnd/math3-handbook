---
title: "Phương pháp Bochner: dạng điều hòa và trường Killing"
source: content/G8-riemannian-geometry/12-bochner-method/index.md
source_hash: "690e6d68"
translator: agent
reviewed_by: ""
---

Trong chương này $R(X, Y)Z = \nabla_X \nabla_Y Z - \nabla_Y \nabla_X Z - \nabla_{[X, Y]} Z$, nên mặt cầu đơn vị có độ cong $+1$. Trên xuyến phẳng, dạng $dx$ là đóng, và nó có độ dài $1$ tại mỗi điểm. Trên một mặt giống $2$, mỗi $1$-dạng có một không điểm, với mọi mêtric (@fig:boch-opening).

::: figure fig:boch-opening {fig=g8-boch-opening width=1.0}
Các đường mức của các $1$-dạng điều hòa $\omega$: $\omega(v) = 0$ với mỗi vectơ $v$ tiếp xúc với một đường. (a) Dạng $2 \, dx + dy$ trên xuyến phẳng. Các cạnh đối diện của hình vuông được dán với nhau. (b) Một mặt giống $2$ trong $\mathbb{R}^3$, nhìn từ trên xuống. Nửa dưới là ảnh qua gương của nửa trên. Gần điểm đánh dấu chữ thập, các đường tạo thành một yên ngựa: tại đó $\omega = 0$. Không điểm thứ hai nằm ở phía dưới nó.
:::

Các dạng điều hòa là các dạng đóng ngắn nhất trong lớp của chúng. Phương pháp Bochner tính đạo hàm cấp hai của độ dài của chúng. Kết quả chứa độ cong Ricci. Nếu $\operatorname{Ric} \ge 0$ trên một đa tạp compact, thì mỗi $1$-dạng điều hòa có độ dài không đổi, và có không quá $n$ dạng độc lập. Vậy độ cong chặn số Betti thứ nhất, vốn thuộc về tôpô. Cùng phương pháp đó xử lý các trường Killing khi $\operatorname{Ric} \le 0$, và nó cho một cận dưới của trị riêng thứ nhất của toán tử Laplace.

## Mục tiêu

Sau chương này, bạn có thể:

- tính $\delta\omega$ và $\Delta_H\omega$, và quyết định một dạng có điều hòa hay không;
- chứng minh rằng một lớp các dạng đóng có không quá một dạng điều hòa, và dạng đó là dạng ngắn nhất;
- dẫn ra công thức Weitzenböck và công thức Bochner;
- chặn $b_1$ khi $\operatorname{Ric} \ge 0$, và dùng cận này để loại trừ các mêtric như vậy;
- chỉ ra rằng nhóm đẳng cự của một đa tạp compact với $\operatorname{Ric} < 0$ là hữu hạn;
- chứng minh ước lượng Lichnerowicz và xử lý trường hợp đẳng thức;
- tính các trị riêng thứ nhất và các dạng điều hòa bằng một chương trình.

## Kiến thức cần có

Chương 2: độ phân kỳ (@prop:lcc-divergence), [[riemannian-hessian|dạng Hesse]] và phương trình Killing (@prop:lcc-killing). Chương 4: [[ricci-curvature|độ cong Ricci]] và [[curvature-operator|toán tử độ cong]]. Chương 5: [[jacobi-field|các trường Jacobi]]. Chương 6: nhóm đẳng cự (@prop:hori-isometry-compact). Chương 10: định lý Killing-Hopf (@thm:scc-killing-hopf). G4: [[exterior-derivative-on-manifold|đạo hàm ngoài]] và [[de-rham-cohomology|đối đồng điều de Rham]]. A2: [[hodge-star|toán tử sao Hodge]].
