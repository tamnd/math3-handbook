---
title: "Tóm tắt"
source: content/G26-convex-geometry/07-alexandrov-fenchel/summary.md
source_hash: "7e75fd16"
translator: agent
reviewed_by: ""
---

- Trong mặt phẳng, $\operatorname{vol}(K + tL)$ là một đa thức bậc hai theo $t$ có các nghiệm thực, và đây là bất đẳng thức thứ nhất của Minkowski. Bất đẳng thức Alexandrov-Fenchel nói điều tương tự cho mỗi cặp vị trí của một thể tích hỗn hợp (@thm:alfe-main).
- Một dạng song tuyến tính đối xứng có một hướng dương (@def:alfe-one-positive) khi và chỉ khi bất đẳng thức Cauchy-Schwarz đảo chiều đúng, và với một ma trận, khi và chỉ khi có đúng một trị riêng dương (@lem:alfe-hyperbolic). Một ma trận đối xứng bất khả quy có các phần tử ngoài đường chéo $\ge 0$ có trị riêng lớn nhất là trị riêng đơn, với một vectơ riêng dương (@lem:alfe-perron).
- Các đa diện đơn đẳng cấu mạnh của một lớp $\mathcal{C}$ có các vectơ số tựa $h(K)$ nằm trong một nón mở $H$ (@lem:alfe-strong-space). Thể tích hỗn hợp mở rộng thành một dạng đa tuyến tính đối xứng trên $\mathbb{R}^m$ (@prop:alfe-multilinear), và các mặt tối đa của một lớp lập thành những lớp có số chiều nhỏ hơn một đơn vị (@lem:alfe-facets, @prop:alfe-facet-formula).
- Quy nạp theo $n$ chứng minh bất đẳng thức cho một lớp (@thm:alfe-polytopes): ma trận $A$ của dạng có $Ac = c$, mỗi trị riêng $\ge 1$ hoặc $\le 0$, và Bổ đề Perron chỉ để lại một trị riêng dương. Sau đó phép xấp xỉ cho mọi vật thể lồi (@thm:alfe-main).
- Các thể tích hỗn hợp $V(K[m - j], L[j], C_{m+1}, \dots, C_n)$ lập thành các dãy lõm loga không có số không ở giữa (@cor:alfe-log-concave, @prop:alfe-long). Các tích phân quermass thỏa mãn $W_j^{k - i} \ge W_i^{k - j} W_k^{j - i}$ (@cor:alfe-quermass), và mỗi thể tích hỗn hợp có một bất đẳng thức Brunn-Minkowski tổng quát (@thm:alfe-general-brunn-minkowski).
- Cùng phương pháp đó chứng minh bất đẳng thức Alexandrov cho biệt thức hỗn hợp của các ma trận nửa xác định dương (@thm:alfe-mixed-discriminants). Các ma trận chéo biến nó thành một bất đẳng thức bậc hai cho vĩnh thức (@cor:alfe-permanent).
- Các số $N_i$, tức là số các mở rộng tuyến tính của một tập sắp thứ tự đặt một phần tử cố định vào vị trí $i$, là các thể tích hỗn hợp của hai đa diện thứ tự, nên chúng lập thành một dãy lõm loga (@thm:alfe-stanley).
- Dấu bằng có thể xảy ra cho các vật thể không vị tự với nhau (@ex:alfe-cut-cube). Trong số chiều ba, dấu bằng có nghĩa là các hàm tựa bằng nhau, sai khác một phép vị tự, trên các pháp tuyến $1$-cực biên của vật thể thứ ba (@thm:alfe-equality-three, phát biểu không chứng minh).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\langle x, y \rangle_p$ | tích vô hướng $\sum_i p_i x_i y_i$ với các trọng số $p_i > 0$ | @sec:alfe-forms |
| $\mathcal{C}$ | lớp của một đa diện đơn $P_0$ | @sec:alfe-fan |
| $h(K)$ | vectơ số tựa $h_K(u_1), \dots, h_K(u_m)$ | @sec:alfe-fan |
| $H$ | nón mở các vectơ $h(K)$, $K \in \mathcal{C}$ | @sec:alfe-fan |
| $J(i)$ | tập các láng giềng của mặt tối đa $i$ | @sec:alfe-fan |
| $L_i$ | ánh xạ tuyến tính từ các số tựa của $K$ tới các số tựa của $\pi_i F_i(K)$ | @sec:alfe-fan |
| $V_i$ | thể tích hỗn hợp trong $u_i^\perp$ của lớp $\mathcal{C}_i$ | @sec:alfe-fan |
| $A^{(i)}$ | ma trận $A$ bỏ đi hàng $i$ và cột $i$ | @sec:alfe-discriminants |
| $E_i$ | ma trận $e_i e_i^{\mathsf T}$ | @sec:alfe-discriminants |
| $\operatorname{per}(b_1, \dots, b_k)$ | vĩnh thức của ma trận có các hàng $b_i$ | @sec:alfe-discriminants |
| $N_i$ | số các mở rộng tuyến tính có $\sigma(z) = i$ | @sec:alfe-orders |
| $K_s$ | thiết diện $t_z = s$ của đa diện thứ tự của $P$ | @sec:alfe-orders |
