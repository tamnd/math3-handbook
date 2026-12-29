---
title: "Tóm tắt"
source: content/F11-homotopy-type-theory/09-covering-types-hopf-fibration/summary.md
source_hash: "ca23b977"
translator: agent
reviewed_by: ""
---

- Một phủ của một kiểu là một họ tập hợp trên kiểu đó (@def:hfib-covering). Trên một kiểu $0$-liên thông có điểm gốc, các phủ chính là các tập hợp có tác động của $\pi_1$: phép vận chuyển cho tác động, và một thương tập hợp cho ánh xạ nghịch đảo (@thm:hfib-coverings). Các đường giữa các tập hợp có cấu trúc là các tương đương giữ nguyên cấu trúc (@lem:hfib-action-paths).
- Phủ phổ dụng $a \mapsto \lVert a_0 = a \rVert_0$ có không gian toàn phần $1$-liên thông. Với mỗi phủ kèm một điểm đã chọn trên $a_0$, có đúng một ánh xạ từ phủ phổ dụng tới phủ đó đưa $\lvert \mathrm{refl} \rvert_0$ tới điểm đã chọn. Phủ phổ dụng ứng với $\pi_1$ tác động lên chính mình (@prop:hfib-universal). Ta đếm các phủ nhỏ của đường tròn và của hình số tám bằng các lớp liên hợp và bằng bổ đề Burnside (@ex:hfib-circle-three, @ex:hfib-figure-eight-three).
- Một ánh xạ bảo toàn điểm gốc $f : E \to B$ với thớ $F$ cho dãy thớ $\Omega B \to F \to E \to B$, và thớ của mỗi ánh xạ là kiểu đứng trước nó (@def:hfib-fibre-sequence, @prop:hfib-fibre-of-fibre).
- Các nhóm $\pi_k(F)$, $\pi_k(E)$ và $\pi_k(B)$ tạo thành một dãy khớp dài với các ánh xạ nối $\partial_k$ (@thm:hfib-long-exact). Ở bậc $0$, một ánh xạ bảo toàn điểm gốc có hạt nhân tầm thường không nhất thiết là đơn ánh (@pit:hfib-degree-zero). Một ánh xạ $n$-liên thông cho các song ánh trên $\pi_k$ với $k \le n$ và một toàn ánh trên $\pi_{n+1}$ (@prop:hfib-connected-map).
- Một H-không gian là một kiểu có điểm gốc với một phép nhân có phần tử đơn vị ở cả hai bên (@def:hfib-h-space). Trên một H-không gian $0$-liên thông, mỗi phép tịnh tiến là một tương đương (@prop:hfib-translations). Đường tròn là một H-không gian, nhờ một vòng tại mỗi điểm (@prop:hfib-circle-h-space).
- Nếu các phép tịnh tiến của một H-không gian $A$ là tương đương thì phép dựng Hopf trên $A$ là một họ trên $\Sigma A$ với thớ $A$. Không gian toàn phần của nó là $A * A$ (@thm:hfib-hopf-construction). Trên $\mathbf{2}$ với phép hoặc loại trừ, nó cho phủ hai lá của đường tròn (@ex:hfib-xor).
- Trên đường tròn, nó cho phân thớ Hopf $S^1 \to S^3 \to S^2$ của các kiểu (@thm:hfib-hopf). Dãy khớp dài của phân thớ này cho $\pi_2(S^2) \cong \mathbb{Z}$, và $\pi_k(S^2) \cong \pi_k(S^3)$ với $k \ge 3$ (@cor:hfib-sphere-groups).
- Ánh xạ cổ điển $(z, w) \mapsto (2 z \bar w, |z|^2 - |w|^2)$ có các thớ là các đường tròn, và hai thớ móc vào nhau một lần. Bất biến Hopf của nó là $\pm 1$ trong G5. Một mô hình hữu hạn hay một tổng tính bằng số cho thấy một ví dụ và không chứng minh định lý nào (@sec:hfib-classical).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{U}_i^{\leq n}$ | kiểu của các $n$-kiểu trong vũ trụ $\mathcal{U}_i$; chương này dùng $n = 0$, tức là các tập hợp | @sec:hfib-coverings |
| $\mathrm{Cov}(A)$ | kiểu của các phủ của $A$, tức là các họ $A \to \mathcal{U}_i^{\leq 0}$ | @sec:hfib-coverings |
| $\mathrm{Act}(G)$ | kiểu của các tập hợp có tác động của nhóm $G$ | @sec:hfib-coverings |
| $g \cdot x$ | tác động của $g$ lên $x$ | @sec:hfib-coverings |
| $\delta$ | ánh xạ $\Omega(B, b_0) \to \mathrm{fib}_f(b_0)$, $q \mapsto (e_0, f_0 \bullet q)$ | @sec:hfib-fibres |
| $\pi_k(X)$, $\pi_k(g)$ | với $k \ge 0$, tập hợp có điểm gốc $\lVert \Omega^k(X) \rVert_0$ và ánh xạ ứng với một ánh xạ bảo toàn điểm gốc $g$ | @sec:hfib-long-exact |
| $\partial_k$ | ánh xạ nối $\pi_k(\delta) : \pi_{k+1}(B) \to \pi_k(F)$ | @sec:hfib-long-exact |
| $\theta_k$ | tương đương từ $\Omega^k$ của một thớ tới thớ của $\Omega^k$ của ánh xạ | @sec:hfib-long-exact |
| $\mu$ | phép nhân của một H-không gian | @sec:hfib-h-spaces |
| $H$ | họ của phép dựng Hopf trên $\Sigma A$ | @sec:hfib-hopf-construction |
| $E$, $p$ | không gian toàn phần của phân thớ Hopf và phép chiếu của nó tới $S^2$ | @sec:hfib-hopf |
| $h$ | ánh xạ cổ điển $S^3 \to S^2$ của Hopf | @sec:hfib-classical |
