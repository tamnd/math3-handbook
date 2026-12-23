---
title: "Các định lý so sánh của Rauch và Toponogov"
source: content/G8-riemannian-geometry/09-comparison-theorems/index.md
source_hash: "bfa89296"
translator: agent
reviewed_by: ""
---

Trong chương này $R(X, Y)Z = \nabla_X \nabla_Y Z - \nabla_Y \nabla_X Z - \nabla_{[X, Y]} Z$, nên mặt cầu đơn vị có độ cong $+1$. Hai điểm rời $q$ với tốc độ đơn vị, theo hai hướng tạo với nhau góc $\alpha$. Tại thời điểm $1$ chúng cách nhau bao xa? Trên một mặt có độ cong hằng $k$, một công thức cho câu trả lời. Số $k$ càng lớn thì hai điểm càng gần nhau (@fig:rtop-opening).

::: figure fig:rtop-opening {fig=g8-rtop-opening width=1.0}
(a) Hai cạnh có độ dài $1$ với góc $60°$, trong tọa độ cực quanh điểm chung. Cạnh thứ ba được vẽ cho các độ cong $1$ (đường cong ngoài), $0$ (đường thẳng) và $-1$ (đường cong trong). (b) Khoảng cách giữa hai đầu mút như một hàm của góc, với $k = 1$ (thấp nhất), $0$ và $-1$ (cao nhất). Tại $60°$ nó là $0.86851$, $1$ và $1.11633$.
:::

Chương này bàn về các đa tạp có độ cong không phải là hằng nhưng có một cận. Định lý Rauch so sánh các đường trắc địa ở gần nhau. Định lý Toponogov so sánh cả tam giác khi $K \ge k$, kể cả ở phía sau các điểm cắt, nơi không trường Jacobi nào giúp được. Chúng cho một cận dưới của bán kính đơn ánh, các định lý mặt cầu, và một cận cho số phần tử sinh của $\pi_1(M)$.

## Mục tiêu

Sau chương này, bạn có thể:

- so sánh các nghiệm của $f'' + Kf = 0$ với hai hàm $K$;
- chặn dạng Hesse của một hàm khoảng cách và độ dài của các trường Jacobi bằng các không gian mô hình;
- phát biểu định lý Toponogov với các giả thiết chính xác của nó, và chứng minh nó;
- chặn bán kính đơn ánh của một đa tạp compact có số chiều chẵn với $0 < K \le 1$;
- dùng các điểm tới hạn của một hàm khoảng cách để chứng minh rằng một đa tạp là một mặt cầu;
- chặn số phần tử sinh của $\pi_1(M)$ khi $K \ge 0$;
- tính các bản lề trên một mặt và so sánh chúng với các mô hình.

## Kiến thức cần có

Chương 2: [[riemannian-hessian|dạng Hesse]] (@def:lcc-hessian). Chương 3: bổ đề Gauss (@thm:rgeo-gauss-lemma). Chương 5: [[jacobi-field|các trường Jacobi]], [[conjugate-point-geodesic|các điểm liên hợp]] và phương trình độ cong xuyên tâm (@prop:jac-radial). Chương 6: [[hopf-rinow-theorem|định lý Hopf-Rinow]] (@thm:hori-hopf-rinow). Chương 7: [[cut-locus|quỹ tích cắt]] (@thm:svar-cut-domain), bổ đề Klingenberg (@lem:svar-klingenberg), và các định lý của Synge, của Bonnet và Myers. G4: các phân hoạch đơn vị (@thm:pou-partition-exists).
