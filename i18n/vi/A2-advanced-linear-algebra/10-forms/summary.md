---
title: Tóm tắt
source: content/A2-advanced-linear-algebra/10-forms/summary.md
source_hash: "9e41cd1c"
translator: agent
reviewed_by: ""
---

- Một dạng song tuyến tính có ma trận $A$ với $a_{ij} = B(v_i, v_j)$ và $B(u, v) = x^{\mathsf T}Ay$. Một phép đổi cơ sở thay $A$ bằng ma trận tương đẳng $P^{\mathsf T}AP$. Hạng không đổi, và định thức thay đổi theo một bình phương khác không.
- Căn của $B$ là tập các vectơ trực giao với toàn bộ $V$. Dạng không suy biến khi căn của nó bằng 0, điều này xảy ra đúng khi $\det A \neq 0$.
- Khi $1 + 1 \neq 0$, mọi dạng đối xứng đều có một cơ sở trực giao. Phép khử đối xứng tìm ra nó với $O(n^3)$ phép toán, và trên $\mathbb{C}$ hạng là bất biến duy nhất.
- Một dạng toàn phương trên một trường có $Q(av) = a^2Q(v)$ và một dạng song tuyến tính $B_Q(u, v) = Q(u + v) - Q(u) - Q(v)$. Khi $1 + 1 \neq 0$, phép phân cực cho một tương ứng một đối một giữa các dạng toàn phương và các dạng song tuyến tính đối xứng.
- Luật quán tính Sylvester: các số $n_+$, $n_-$ và $n_0$ các bình phương dương, âm và bằng không không phụ thuộc vào cơ sở trực giao. Hai ma trận đối xứng thực tương đẳng đúng khi chúng có cùng ký số.
- Ký số có thể tìm từ dấu của các trị riêng, từ dấu của các phần tử trụ của phép khử đối xứng, hoặc từ số lần đổi dấu của các định thức con chính góc.
- Ký số gọi tên các đường cônic và các mặt bậc hai, và ký số của ma trận Hesse phân loại một điểm tới hạn khi ma trận Hesse không suy biến.
- Một dạng thay phiên có $B(v, v) = 0$. Nó có một cơ sở symplectic, nên hạng của nó là số chẵn và hạng là bất biến duy nhất của nó. Định thức của một ma trận thay phiên là bình phương của Pfaffian của nó.
- Một dạng Hermite thay đổi theo $P^*AP$. Nó có một cơ sở trực giao với các giá trị $1$, $-1$ và $0$, và ký số của nó đếm dấu của các trị riêng của ma trận của nó.
- Phần thực của một dạng Hermite là một dạng đối xứng và phần ảo là một dạng thay phiên. Định thức của một ma trận Hermite $2 \times 2$ là một dạng toàn phương thực có ký số $(1, 3)$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{rad} B$ | căn của một dạng song tuyến tính | @sec:form-bilinear |
| $(n_+, n_-)$ | ký số của một dạng toàn phương thực | @sec:form-inertia |
| $J_m$ | ma trận của dạng thay phiên chuẩn trên $F^{2m}$ | @sec:form-alternating |
| $\operatorname{Pf}(A)$ | Pfaffian của một ma trận thay phiên cấp chẵn | @sec:form-alternating |
