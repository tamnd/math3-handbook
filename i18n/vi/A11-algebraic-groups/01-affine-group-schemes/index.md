---
title: "Lược đồ nhóm afin và đại số Hopf"
source: content/A11-algebraic-groups/01-affine-group-schemes/index.md
source_hash: "972241d6"
translator: agent
reviewed_by: ""
---

Cho $k$ có đặc số $p > 0$. Trong mọi trường chứa $k$, phương trình $x^p = 1$ chỉ có nghiệm $1$, vì $x^p - 1 = (x - 1)^p$. Trên $k[\varepsilon]$ với $\varepsilon^2 = 0$, mỗi $1 + c\varepsilon$ là một nghiệm, vì $(1 + c\varepsilon)^p = 1 + pc\varepsilon = 1$ (@fig:agsc-opening).

::: figure fig:agsc-opening {fig=a11-agsc-opening width=0.62}
Nhóm $\mu_p$ trong đặc số $p$: một điểm $1$ duy nhất trên mọi trường, và các điểm $1 + c\varepsilon$ trên $k[\varepsilon]$, được vẽ thành một mũi tên đậm.
:::

Đại số $\mathcal{O}(\mu_p) = k[x]/(x^p - 1)$ thấy hướng này: $x - 1 \neq 0$, nhưng $(x - 1)^p = 0$. Ở đây một nhóm là một hàm tử trên các $k$-đại số giao hoán, cùng với một đại số Hopf các hàm. Trên một trường đóng đại số, các điểm xác định nhóm khi và chỉ khi nhóm là trơn, và trong đặc số $0$ mọi nhóm kiểu hữu hạn đều trơn.

## Mục tiêu

Sau chương này bạn có thể:

- viết các đại số Hopf của các nhóm cổ điển;
- tìm đại số Hopf của một hạt nhân và của một hạt nhân Frobenius;
- mô tả một lược đồ nhóm con đóng như nhóm con ổn định của một không gian con;
- tính $\operatorname{Lie}(G)$ cùng với móc của nó, và quyết định $G$ có trơn hay không;
- đi từ một lược đồ nhóm trơn trên $\overline{k}$ đến nhóm các điểm của nó, và đi ngược lại;
- phân biệt $\mu_p$, $\alpha_p$ và $\mathbb{Z}/p$, và tính các đối ngẫu Cartier.

## Kiến thức cần có

Từ F14 bạn cần [[affine-group-scheme|lược đồ nhóm afin]] và [[hopf-algebra|đại số Hopf]] (@sec:tnag-group-schemes), [[comodule|đối môđun]] (@sec:tnag-representations), và [[grouplike-element|phần tử kiểu nhóm]], [[primitive-element-of-a-coalgebra|phần tử nguyên thủy]] và các đại số Hopf đối ngẫu (F14, Chương 4). Từ A7 bạn cần [[hilbert-nullstellensatz|định lý không điểm Hilbert]], chuẩn hóa Noether, [[hilbert-samuel-polynomial|đa thức Hilbert-Samuel]] và [[regular-local-ring|vành địa phương chính quy]]. Từ G7 bạn cần các đa tạp afin, [[product-of-varieties|tích]] và [[smooth-point-variety|điểm trơn]]. Từ A9 bạn cần các đại số Lie cổ điển (@sec:lalg-classical).

## Quy ước

Ở đây $k$ là một trường bất kỳ, $\overline{k}$ là một bao đóng đại số, và $p$ là số mũ đặc số của $k$. Chữ $R$ chỉ một $k$-đại số giao hoán, và các tích tenxơ được lấy trên $k$. Nhóm $G$ có đại số $A = \mathcal{O}(G)$, và $f(g) \in R$ là giá trị của $f \in A$ tại $g \in G(R)$. Đối đơn vị $\varepsilon$ là điểm $e$, nên $\varepsilon(f) = f(e)$; từ Mục 1.5 trở đi ta viết $f(e)$, và $\varepsilon$ là phần tử của $k[\varepsilon]$. Phép tịnh tiến phải bởi $g$ là $\rho_g = (\mathrm{id} \otimes g) \circ \Delta$, nên $(\rho_g f)(x) = f(xg)$. Một đại số hữu hạn sinh có một cơ sở đếm được, nên mỗi không gian con có một phần bù, và tích tenxơ bảo toàn tính đơn ánh của các ánh xạ. Không chứng minh nào dùng bổ đề Zorn.
