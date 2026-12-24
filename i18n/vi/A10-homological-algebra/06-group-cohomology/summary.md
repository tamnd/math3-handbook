---
title: "Tóm tắt"
source: content/A10-homological-algebra/06-group-cohomology/summary.md
source_hash: "0644094b"
translator: agent
reviewed_by: ""
---

- $H^n(G, A)$ và $H_n(G, A)$ là các hàm tử dẫn xuất của nhóm bất biến $A^G$ và của nhóm đối bất biến $A_G$ (@def:grco-cohomology, @def:grco-homology). Chúng là $\operatorname{Ext}^n_{\mathbb{Z}[G]}(\mathbb{Z}, A)$ và $\operatorname{Tor}_n^{\mathbb{Z}[G]}(\mathbb{Z}, A)$. Một giải thức xạ ảnh của $\mathbb{Z}$ tính chúng với mọi $A$.
- Giải thức bar dùng được với mọi nhóm (@thm:grco-bar). Nó cho các đối xích $G^n \to A$ với vi phân @eq:grco-cochain.
- Một nhóm cyclic có đối đồng điều với chu kỳ $2$, với $A^G/NA$ ở các bậc chẵn (@thm:grco-cyclic). Một nhóm tự do không có đối đồng điều ở trên bậc $1$ (@thm:grco-free).
- $H^1(G, A)$ đếm các lớp liên hợp của các phần bù của $A$ trong $A \rtimes G$ (@thm:grco-complements). $H^2(G, A)$ đếm các mở rộng của $A$ bởi $G$ với tác động đã cho (@thm:grco-extensions).
- Với $G$ hữu hạn, cấp $\lvert G \rvert$ triệt tiêu $H^n(G, A)$ khi $n \geq 1$ (@cor:grco-annihilate). Vậy một nhóm hữu hạn chẻ ra trên một nhóm con chuẩn tắc abel có cấp và chỉ số nguyên tố cùng nhau, và các phần bù liên hợp với nhau (@thm:grco-schur-zassenhaus).
- $H^n(G, \operatorname{Coind}_H^GB) \cong H^n(H, B)$ (@thm:grco-shapiro). Với một nhóm con có chỉ số hữu hạn, $\operatorname{cor} \circ \operatorname{res} = [G : H]$ (@thm:grco-cor-res). Vậy một lớp bằng $0$ khi nó bằng $0$ trên một nhóm con Sylow cho mỗi số nguyên tố (@cor:grco-sylow).
- Tích cup làm cho $H^\ast(G, R)$ thành một vành phân bậc (@prop:grco-cup-rules), và $H^\ast(C_n, \mathbb{Z}) = \mathbb{Z}[t]/(nt)$ (@prop:grco-cyclic-ring).
- Đối đồng điều của một nhóm profinite là đối giới hạn trên các nhóm thương hữu hạn của nó (@thm:grco-profinite).
- Với một mở rộng Galois hữu hạn, $H^1(G, L^\times) = 0$ (@thm:grco-hilbert-90), $H^n(G, L) = 0$ với $n \geq 1$ (@thm:grco-additive), và $H^2(G, L^\times) \cong \operatorname{Br}(L/k)$ (@thm:grco-brauer).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $I_G$ | iđêan bổ sung của vành nhóm của $G$ | @sec:grco-definition |
| $A^G$ | nhóm bất biến của một $G$-môđun $A$, gồm các phần tử mà $G$ cố định | @sec:grco-definition |
| $A_G$ | nhóm đối bất biến của một $G$-môđun $A$, tức môđun thương lớn nhất của nó mà trên đó $G$ cố định mọi phần tử | @sec:grco-definition |
| $H^n(G, A)$ | đối đồng điều của một nhóm với giá trị trong một môđun | @sec:grco-definition |
| $H_n(G, A)$ | đồng điều của một nhóm với giá trị trong một môđun | @sec:grco-definition |
| $C^n(G, A)$ | nhóm các đối xích bậc $n$, tức các hàm từ $G^n$ đến $A$ | @sec:grco-definition |
| $N$ | phần tử chuẩn của một nhóm hữu hạn, tổng các phần tử của nhóm | @sec:grco-cyclic |
| $\operatorname{res}$ | hạn chế của một lớp của một nhóm về một nhóm con | @sec:grco-subgroups |
| $\operatorname{Coind}_H^G B$ | môđun đối cảm sinh từ một môđun $B$ trên một nhóm con $H$ của $G$ | @sec:grco-subgroups |
| $\operatorname{cor}$ | ánh xạ đối hạn chế từ một nhóm con có chỉ số hữu hạn đến cả nhóm | @sec:grco-subgroups |
| $x \cup y$ | tích cup của hai đối xích hoặc hai lớp | @sec:grco-cup |
| $\operatorname{Br}(L/k)$ | nhóm các lớp Brauer của $k$ mà $L$ phân rã | @sec:grco-brauer |
