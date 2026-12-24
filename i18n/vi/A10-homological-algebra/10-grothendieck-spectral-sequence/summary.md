---
title: "Tóm tắt"
source: content/A10-homological-algebra/10-grothendieck-spectral-sequence/summary.md
source_hash: "caf8eca5"
translator: agent
reviewed_by: ""
---

- Các hàm tử siêu dẫn xuất mở rộng $R^nF$ lên các phức bị chặn dưới (@def:grss-hyperderived). Một giải thức Cartan-Eilenberg giải một phức cùng với các đối bờ, các đối chu trình và đối đồng điều của nó (@thm:grss-cartan-eilenberg).
- Hai dãy phổ hội tụ đến $R^{p+q}F(C)$. Một dãy bắt đầu bằng $H^p(R^qF(C))$, và dãy kia bằng $(R^pF)(H^q(C))$ (@thm:grss-hyperderived).
- Nếu $F$ gửi các vật nội xạ đến các vật $G$-acyclic, thì $(R^pG)(R^qF(A)) \Rightarrow R^{p+q}(GF)(A)$ (@thm:grss-grothendieck). Điều này đúng nếu $F$ có một hàm tử liên hợp trái khớp.
- Ở góc thấp, $d_2$ là hợp thành của hai cấu xạ nối (@prop:grss-edges).
- Với một nhóm con chuẩn tắc $N$ có nhóm thương $Q$, ta có $H^p(Q, H^q(N, A)) \Rightarrow H^{p+q}(G, A)$ (@thm:grss-lhs). Các cạnh là ánh xạ nâng và ánh xạ hạn chế (@cor:grss-inflation-restriction), và $Q$ tác động theo @eq:grss-action.
- Với các cấp nguyên tố cùng nhau, chỉ hai cạnh còn lại (@prop:grss-coprime). Với một mở rộng có lớp $c$ và hạt nhân abel, ánh xạ vượt là $\varphi \mapsto -\varphi_\ast c$ (@prop:grss-transgression).
- Công thức Hopf là $H_2(G, \mathbb{Z}) \cong (R \cap [F, F])/[F, R]$ (@thm:grss-hopf). Với $C_m \times C_n$, nhóm này là $\mathbb{Z}/\gcd(m, n)$ (@ex:grss-hopf-product).
- Với một ánh xạ liên tục $f\colon X \to Y$, ta có $H^p(Y, R^qf_\ast\mathcal{F}) \Rightarrow H^{p+q}(X, \mathcal{F})$ (@thm:grss-leray).
- Với một phủ mở, ta có $\check{H}^p(\mathcal{U}, \mathcal{H}^q(\mathcal{F})) \Rightarrow H^{p+q}(X, \mathcal{F})$ (@thm:grss-cech). Nếu các giao không có đối đồng điều ở các bậc dương, phức Čech tính $H^p(X, \mathcal{F})$ (@cor:grss-leray-cover). Ở bậc $1$, giới hạn trên mọi phủ luôn đúng (@prop:grss-cech-h1).
- Trong một tháp các mở rộng Galois, ánh xạ vượt quyết định những lớp Brauer nào trên $L$ đến từ $k$ (@prop:grss-brauer).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{inf}$ | ánh xạ nâng từ một nhóm thương lên nhóm | @sec:grss-normal-subgroup |
| $[F, R]$ | nhóm con sinh bởi các hoán tử của các phần tử của $F$ và của $R$ | @sec:grss-hopf |
| $U_{i_0 \dots i_p}$ | giao của $p + 1$ tập của một phủ mở | @sec:grss-leray |
| $\check{C}^p(\mathcal{U}, \mathcal{G})$ | các đối xích Čech bậc $p$ của một phủ mở với giá trị trong một tiền bó | @sec:grss-leray |
| $\check{H}^p(\mathcal{U}, \mathcal{G})$ | đối đồng điều Čech bậc $p$ của một phủ mở với giá trị trong một tiền bó | @sec:grss-leray |
| $\mathcal{H}^q(\mathcal{F})$ | tiền bó các nhóm $H^q(V, \mathcal{F})$ của một bó $\mathcal{F}$ | @sec:grss-leray |
