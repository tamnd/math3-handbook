---
title: Tóm tắt
source: content/G4-manifolds/02-tangent-spaces/summary.md
source_hash: "29697c55"
translator: agent
reviewed_by: ""
---

- Một ánh xạ $F \colon M \to N$ giữa các đa tạp trơn là trơn khi các biểu diễn địa phương $\psi \circ F \circ \varphi^{-1}$ của nó trơn (@def:tgt-smooth-map). Hợp của các ánh xạ trơn là trơn (@prop:tgt-composition). Hàm độ cao của $S^2$, ánh xạ thương $S^2 \to \mathbb{R}P^2$ và ánh xạ $A \mapsto A\mathbf{e}_3$ của $SO(3)$ là trơn.
- Một vi phôi giữa các đa tạp là một song ánh trơn có ánh xạ ngược trơn (@def:tgt-diffeomorphism). Đường thẳng với bản đồ $t \mapsto t^3$ vi phôi với $\mathbb{R}$, qua ánh xạ $t \mapsto t^3$ chứ không qua ánh xạ đồng nhất (@prop:tgt-cube-root).
- Với một mặt trong $\mathbb{R}^3$, một vectơ tiếp xúc tác động lên các hàm như một đạo hàm theo hướng, và đạo hàm này tuân theo quy tắc tích. Một đạo hàm tại $p$ là một ánh xạ tuyến tính $C^\infty(M) \to \mathbb{R}$ thỏa quy tắc Leibniz này, và không gian tiếp xúc $T_pM$ là không gian các đạo hàm tại $p$ (@def:tgt-tangent-space).
- Các đạo hàm tại một điểm có tính địa phương, nhờ các hàm bướu (@prop:tgt-local). Bổ đề Hadamard viết $f(\mathbf{x}) = f(\mathbf{a}) + \sum_i (x^i - a^i) g_i(\mathbf{x})$ (@prop:tgt-hadamard), và nó cho thấy các đạo hàm riêng tại $\mathbf{a}$ là một cơ sở của $T_{\mathbf{a}}\mathbb{R}^n$ (@thm:tgt-basis). Vậy $\dim T_pM = \dim M$.
- Vi phân $dF_p(v)(f) = v(f \circ F)$ là một ánh xạ tuyến tính $T_pM \to T_{F(p)}N$ (@def:tgt-differential). Nó tuân theo quy tắc dây chuyền (@thm:tgt-chain-rule), và ma trận của nó trong các vectơ tiếp xúc tọa độ là ma trận Jacobi của biểu diễn địa phương (@prop:tgt-jacobian).
- Khi đổi bản đồ, các vectơ tiếp xúc tọa độ và các thành phần của một vectơ đều biến đổi qua ma trận Jacobi của ánh xạ chuyển (@prop:tgt-change-of-coordinates). Vận tốc của một đường cong là vi phân của đường cong áp dụng vào $d/dt$ (@def:tgt-velocity), và mỗi vectơ tiếp xúc là một vận tốc. Với một đa tạp trong $\mathbb{R}^N$, $T_pM$ là không gian tiếp xúc của N2 (@prop:tgt-level-set).
- Phân thớ tiếp xúc $TM$ là hợp của các không gian tiếp xúc. Các bản đồ tự nhiên của nó làm nó thành một đa tạp trơn có số chiều $2n$, với các ánh xạ chuyển $(\mathbf{x}, \mathbf{v}) \mapsto (\tau(\mathbf{x}), D\tau(\mathbf{x})\mathbf{v})$ (@thm:tgt-tangent-bundle). $TS^1$ là mặt trụ $S^1 \times \mathbb{R}$.
- Một ánh xạ trơn có vi phân khả nghịch tại $p$ là một vi phôi địa phương gần $p$ (@thm:tgt-inverse-function). Ánh xạ thương $S^2 \to \mathbb{R}P^2$ là một vi phôi địa phương, hai đối một (@prop:tgt-double-cover). Số chiều và các điểm biên bất biến qua các vi phôi (@thm:tgt-invariance).
- Không gian đối tiếp xúc $T^*_pM$ là không gian đối ngẫu của $T_pM$. Vi phân $df_p$ của một hàm là một đối vectơ, và các $dx^i|_p$ là cơ sở đối ngẫu của các $\partial/\partial x^i|_p$ (@prop:tgt-dual-basis). Các thành phần của đối vectơ biến đổi theo ma trận chuyển vị của ma trận Jacobi. Phân thớ đối tiếp xúc $T^*M$ là một đa tạp có số chiều $2n$ (@def:tgt-cotangent-bundle).
- Mặt phẳng tiếp xúc và vi phân của G3 chính là không gian tiếp xúc và vi phân của một mặt chính quy, xem như một đa tạp $2$ chiều (@sec:tgt-link-g3).
- Trên máy tính, một đạo hàm tại một điểm có thể ước lượng bằng sai phân trung tâm, với sai số cấp $h^2$, và vi phân của một ánh xạ trong các bản đồ có thể ước lượng bằng ma trận Jacobi của nó (@alg:tgt-derivation, @alg:tgt-pushforward).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $C^\infty(M)$ | đại số các hàm trơn trên một đa tạp $M$ | @sec:tgt-smooth-maps |
| $T_pM$ | không gian tiếp xúc của một đa tạp $M$ tại một điểm $p$, gồm các đạo hàm tại $p$ | @sec:tgt-derivations |
| $\frac{\partial}{\partial x^i}\Big\vert_p$ | vectơ tiếp xúc tọa độ của một bản đồ $(x^i)$ tại $p$ | @sec:tgt-differential |
| $dF_p$ | vi phân của một ánh xạ trơn $F$ tại một điểm $p$, một ánh xạ tuyến tính giữa các không gian tiếp xúc | @sec:tgt-differential |
| $TM$ | phân thớ tiếp xúc của một đa tạp $M$, hợp của các không gian tiếp xúc của nó | @sec:tgt-tangent-bundle |
| $T_p^*M$ | không gian đối tiếp xúc của $M$ tại $p$, không gian đối ngẫu của không gian tiếp xúc | @sec:tgt-cotangent |
| $df_p$ | vi phân của một hàm trơn $f$ tại $p$, một đối vectơ | @sec:tgt-cotangent |
| $T^*M$ | phân thớ đối tiếp xúc của một đa tạp $M$, hợp của các không gian đối tiếp xúc của nó | @sec:tgt-cotangent |
