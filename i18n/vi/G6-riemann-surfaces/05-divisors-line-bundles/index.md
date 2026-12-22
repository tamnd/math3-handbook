---
title: "Ước và phân thớ đường"
source: content/G6-riemann-surfaces/05-divisors-line-bundles/index.md
source_hash: "a9abb7aa"
translator: agent
reviewed_by: ""
---

Một đa thức được xác định bởi các không điểm và bội của chúng, sai khác một thừa số hằng. Điều đó cũng đúng với một hàm phân hình trên một mặt Riemann compact, nếu ta liệt kê cả các cực điểm. Danh sách các điểm với hệ số nguyên này là ước của hàm. Hình @fig:divl-opening vẽ nó cho hai hàm $x$ và $y$ trên một mặt giống $2$. Không phải danh sách nào có số không điểm bằng số cực điểm cũng thuộc về một hàm. Chương này nghiên cứu ba câu hỏi. Những danh sách nào thuộc về một hàm? Có bao nhiêu hàm có cực điểm không tệ hơn các cực điểm cho trước? Các hàm này ánh xạ mặt vào không gian xạ ảnh ra sao?

::: figure fig:divl-opening {fig=g6-divl-opening width=1}
Mặt $y^2 = x^5 - 1$. Phép quay nửa vòng quanh trục nét đứt là ánh xạ $(x, y) \mapsto (x, -y)$. Nó giữ cố định sáu điểm: điểm $\infty$ và năm điểm $Q_0, \dots, Q_4$ có $y = 0$. (a) Hàm $x$ có các không điểm đơn tại $P_+$ ở mặt trước và $P_-$ ở mặt sau (chấm rỗng), và một cực điểm kép tại $\infty$. (b) Hàm $y$ có các không điểm đơn tại năm điểm $Q_k$ và một cực điểm cấp $5$ tại $\infty$. Số ghi tại $\infty$ là cấp của hàm ở đó.
:::

Mục 5.1 gom các ví dụ. Mục 5.2 định nghĩa ước, bậc và lớp của ước, rồi tìm các lớp trên mặt cầu và trên một xuyến. Mục 5.3 nghiên cứu không gian vectơ $L(D)$ gồm các hàm có cực điểm bị chặn bởi $D$. Các Mục 5.4 và 5.5 cho một cách nhìn thứ hai: một ước là ước của một lát cắt của một phân thớ đường, và bậc của phân thớ là một tích phân của độ cong. Mục 5.6 dùng một cơ sở của $L(D)$ làm tọa độ thuần nhất và vẽ mặt trong không gian xạ ảnh. Mục 5.7 là một liên kết tới lý thuyết bó.

## Mục tiêu

Sau chương này bạn có thể:

- tính ước của một hàm hay một vi phân, trên $\mathbb{P}^1$, trên một xuyến và trên $y^2 = h(x)$, bằng tay và bằng gói Go `divisors`;
- quyết định khi nào hai ước trên $\mathbb{P}^1$ hay trên $\mathbb{C}/\Lambda$ tương đương tuyến tính;
- tìm một cơ sở của $L(D)$ trong các ví dụ này, và chặn $\dim L(D)$ bởi bậc của $D$ trên mọi mặt compact;
- viết các hàm chuyển của phân thớ đường $O(D)$, và chuyển qua lại giữa các lát cắt của nó và các hàm trong $L(D)$;
- tính bậc của một phân thớ đường từ một mêtric Hermite;
- tìm các điểm cơ sở của một hệ tuyến tính và ánh xạ của nó vào không gian xạ ảnh, và chứng minh rằng $(\wp : \wp' : 1)$ nhúng một xuyến thành một đường bậc ba.

## Kiến thức cần có

Từ Chương 1, bạn cần cấp của các hàm phân hình (@eq:rsurf-order), định lý đồng nhất (@prop:rsurf-identity), @thm:rsurf-compact-constant, các hàm hữu tỉ trên $\mathbb{P}^1$ (@prop:rsurf-sphere-functions), các đường cong phẳng xạ ảnh (@thm:rsurf-projective-curve) và mặt $y^2 = x^5 - 1$ cùng @eq:rsurf-second-chart. Từ Chương 2, bạn cần bậc của một ánh xạ chỉnh hình (@thm:brc-degree, @cor:brc-simple-pole). Từ Chương 3, bạn cần các vi phân và cấp của chúng (@def:sdf-meromorphic-differential, @def:sdf-order, @prop:sdf-quotient), cùng bậc của chúng (@thm:sdf-degree). Bạn cũng cần các toán tử $\partial$ và $\bar{\partial}$ (@def:sdf-dolbeault) và thặng dư (@def:sdf-residue). Từ Chương 4, bạn cần một định lý: mỗi mặt Riemann compact có một hàm phân hình khác hằng (@thm:hodg-functions-exist). Từ N5, bạn cần hàm $\wp$, phương trình vi phân của nó (@thm:ell-differential-equation), và các định lý về không điểm và cực điểm của một hàm eliptic (@thm:ell-zeros-poles, @thm:ell-abel). Từ G4, bạn cần phân thớ vectơ và hàm chuyển (@def:vbd-vector-bundle, @def:vbd-transition, @thm:vbd-cocycle) và định lý Stokes (@thm:stk-stokes).
