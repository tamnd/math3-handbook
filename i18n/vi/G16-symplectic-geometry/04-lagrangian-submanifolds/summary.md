---
title: "Tóm tắt"
source: content/G16-symplectic-geometry/04-lagrangian-submanifolds/summary.md
source_hash: "71a3de0b"
translator: agent
reviewed_by: ""
---

- Một đa tạp con $L$ của $(M, \omega)$ là Lagrange nếu $\dim L = \frac12\dim M$ và $\omega$ bằng không trên các không gian tiếp xúc của nó (@def:lagr-lagrangian). Các điểm bất động của một phép đối hợp đổi dấu của $\omega$ cho các ví dụ (@prop:lagr-involution), và các mức chung của $n$ hàm giao hoán cũng vậy (@prop:lagr-commuting). Mỗi siêu mặt đều đối đẳng hướng (@def:lagr-isotropic).
- Trong một phân thớ đối tiếp xúc $s_\alpha^*\lambda = \alpha$ (@prop:lagr-tautological). Đồ thị của $\alpha$ là Lagrange khi và chỉ khi $\alpha$ đóng (@prop:lagr-graph). Phân thớ đối pháp của mỗi đa tạp con của $Q$ là Lagrange, và $\lambda$ bằng không trên nó (@prop:lagr-conormal).
- Một đa tạp con Lagrange compact có một lân cận vi phôi symplectic với một lân cận của lát cắt không của $T^*L$ (@thm:lagr-weinstein). Phân thớ pháp của nó đẳng cấu với $T^*L$ (@cor:lagr-normal).
- Một vi phôi là vi phôi symplectic khi và chỉ khi đồ thị của nó là Lagrange đối với $\omega \oplus (-\omega)$ (@prop:lagr-symplectic-graph). Trên một đa tạp đóng, các vi phôi symplectic ở gần ánh xạ đồng nhất tương ứng với các $1$-dạng đóng nhỏ (@thm:lagr-near-identity). Một dòng Hamilton nhỏ cho các dạng khớp, nên ánh xạ cuối của nó có ít nhất hai điểm bất động (@thm:lagr-small-fixed-points).
- Với một đa tạp con Lagrange đóng, đã định hướng, $L \cdot L = (-1)^{n(n-1)/2}\,\chi(L)$ (@thm:lagr-self-intersection). Một mặt Lagrange đóng, liên thông, định hướng được trong $\mathbb{R}^4$ là một mặt xuyến (@cor:lagr-euclidean).
- Không đường cong đóng nhúng nào trong mặt phẳng là khớp (@prop:lagr-plane-exact). Mặt cầu Whitney là một phép dìm khớp với một điểm kép (@prop:lagr-whitney-sphere).
- Các vi phôi symplectic của $\mathbb{R}^4$ giữ nguyên lớp diện tích và lớp Maslov. Nếu $T(a, b)$ đi đến $T(a', b')$, thì $|a - b| = |a' - b'| = d$, và $a' - a$ là một bội của $d$ (@prop:lagr-product-tori). Một đường tròn lớn trên $S^2$ gặp mỗi ảnh của nó dưới các ánh xạ giữ nguyên diện tích (@prop:lagr-equator).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $T(a_1, \dots, a_n)$ | xuyến tích Lagrange, trên đó $\pi\lvert z_j\rvert^2 = a_j$ | @sec:lagr-definition |
| $s_\alpha$ | một $1$-dạng $\alpha$ trên $Q$ dưới dạng một ánh xạ từ $Q$ đến $T^*Q$ | @sec:lagr-cotangent |
| $\Gamma_\alpha$ | đồ thị của một $1$-dạng $\alpha$ trong phân thớ đối tiếp xúc | @sec:lagr-cotangent |
| $T_\alpha$ | ánh xạ của $T^*Q$ cộng $1$-dạng $\alpha$ vào các đối vectơ | @sec:lagr-cotangent |
| $N^*K$ | phân thớ đối pháp của một đa tạp con $K$ | @sec:lagr-cotangent |
| $\omega \oplus (-\omega)$ | dạng trên $M \times M$ mà đối với nó đồ thị của các vi phôi symplectic là Lagrange | @sec:lagr-near-identity |
| $\Theta$ | một ánh xạ từ một lân cận của đường chéo trong $M \times M$ đến $T^*M$ giữ nguyên các dạng | @sec:lagr-near-identity |
| $\alpha_\psi$ | $1$-dạng đóng của một vi phôi symplectic $\psi$ ở gần ánh xạ đồng nhất | @sec:lagr-near-identity |
| $L \cdot L$ | số tự giao của một đa tạp con đóng, đã định hướng, có một nửa số chiều | @sec:lagr-self-intersection |
| $\mu_L$ | lớp Maslov của một đa tạp con Lagrange, trong $H^1(L)$ | @sec:lagr-area-class |
