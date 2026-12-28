---
title: "Tóm tắt"
source: content/G14-cohomology-of-schemes/06-riemann-roch-curves/summary.md
source_hash: "8d6ba7a2"
translator: agent
reviewed_by: ""
---

- Bậc của một phân thớ vectơ hạng $r$ là $\deg\mathcal{E} = \chi(\mathcal{E}) - r\chi(\mathcal{O}_C)$. Bậc này là cộng tính, và $\deg\mathcal{O}_C(D) = \dim_k\Gamma(D, \mathcal{O}_D)$ (@thm:rrcv-degree). Phép kéo lùi qua một cấu xạ hữu hạn nhân bậc này với bậc của cấu xạ (@prop:rrcv-pullback). Một phân thớ đường là dồi dào khi và chỉ khi bậc của nó trên mỗi thành phần là dương (@prop:rrcv-ample).
- Trên mọi đường cong xạ ảnh, $h^0(\mathcal{E}) - \dim_k\operatorname{Hom}(\mathcal{E}, \omega^\circ) = \deg\mathcal{E} + r(1 - p_a)$. Nếu $\omega^\circ$ là khả nghịch thì bậc của bó này là $2p_a - 2$ (@thm:rrcv-riemann-roch). Với một đường cong trơn có giống $g$, công thức trở thành $h^0(D) - h^0(K - D) = \deg D + 1 - g$.
- Trên một đường cong trơn có giống $g$, một phân thớ đường có bậc ít nhất là $2g$ thì sinh bởi các lát cắt toàn cục, và từ bậc $2g + 1$ trở lên thì nó rất dồi dào (@thm:rrcv-embedding).
- Một đường cong trơn có giống $0$ là một đường conic. Nó là $\mathbb{P}^1$ nếu nó có một điểm hữu tỉ (@prop:rrcv-genus-zero). Một đường cong có giống $1$ với một điểm hữu tỉ là một đường bậc ba phẳng trơn, và các điểm của nó lập thành nhóm $\operatorname{Pic}^0(E)$ (@prop:rrcv-genus-one).
- Một điểm kỳ dị cộng thêm $\delta_P$ vào giống số học (@prop:rrcv-singular-genus). Một điểm nút cộng thêm $k^\times$ vào nhóm Picard, và một điểm lùi cộng thêm $k$ (@thm:rrcv-singular-picard). Tại một điểm nút, các lát cắt của $\omega^\circ$ có các cực điểm đơn với các thặng dư đối nhau (@prop:rrcv-nodal-dualizing).
- Với một cấu xạ hữu hạn tách được bậc $n$ giữa các đường cong trơn liên thông hình học trên một trường hoàn chỉnh, ta có $2g_C - 2 = n(2g_D - 2) + \sum_P d_P\deg P$ (@thm:rrcv-hurwitz). Ở đây $d_P = e_P - 1$ nếu sự phân nhánh là hiền, và $d_P \geq e_P$ nếu sự phân nhánh là hoang dã (@prop:rrcv-different). Nếu $m$ nguyên tố cùng nhau với đặc số $p$ thì đường cong $y^p - y = x^m$ có giống $(p-1)(m-1)/2$ (@ex:rrcv-artin-schreier).
- Một ước đặc biệt thỏa mãn $h^0(D) - 1 \leq \frac{1}{2}\deg D$. Đẳng thức chỉ xảy ra với $0$, với $K$ và với các bội của chùm siêu eliptic (@thm:rrcv-clifford).
- Với $g \geq 2$, các lát cắt của $\Omega_C$ nhúng $C$ vào $\mathbb{P}^{g-1}$ khi và chỉ khi $C$ không là siêu eliptic (@thm:rrcv-canonical). Với $g = 3$ và $g = 4$, các đường cong chính tắc lần lượt là các giao đầy đủ trơn kiểu $(4)$ và kiểu $(2, 3)$ (@prop:rrcv-low-genus).
- Mỗi phân thớ vectơ trên một đường cong chính quy có một bộ lọc bởi các phân thớ đường (@prop:rrcv-filtration). Trên một đường cong có giống $1$, có một phân thớ $\mathcal{F}_2$ hạng $2$ và bậc $0$ không là tổng của các phân thớ đường (@prop:rrcv-elliptic-extension).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\deg\mathcal{E}$ | bậc của một bó tự do địa phương trên một đường cong | @sec:rrcv-degree |
| $e_P$ | chỉ số phân nhánh của một cấu xạ tại $P$ | @sec:rrcv-degree |
| $K$ | một ước chính tắc | @sec:rrcv-riemann-roch |
| $h^i(D)$ | số chiều của $H^i(C, \mathcal{O}_C(D))$ | @sec:rrcv-riemann-roch |
| $D \sim E$ | tương đương tuyến tính, $\mathcal{O}_C(D) \cong \mathcal{O}_C(E)$ | @sec:rrcv-riemann-roch |
| $\operatorname{Pic}^0(E)$ | nhóm các lớp bậc $0$ trên một đường cong có giống $1$ | @sec:rrcv-embedding |
| $\widetilde{C}$ | chuẩn hóa của một đường cong rút gọn $C$ | @sec:rrcv-singular |
| $\delta_P$ | số chiều của $\widetilde{\mathcal{O}}_P/\mathcal{O}_{C, P}$ | @sec:rrcv-singular |
| $d_P$ | số mũ của iđêan sai phân tại $P$ | @sec:rrcv-hurwitz |
| $R$ | ước phân nhánh $\sum_P d_PP$ | @sec:rrcv-hurwitz |
| $\varphi_K$ | cấu xạ vào $\mathbb{P}^{g-1}$ cho bởi các lát cắt của $\Omega_C$ | @sec:rrcv-canonical |
| $\mathcal{F}_2$ | mở rộng không chẻ ra của $\mathcal{O}_E$ bởi $\mathcal{O}_E$ | @sec:rrcv-bundles |
