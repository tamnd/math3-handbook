---
title: "Tóm tắt"
source: content/A10-homological-algebra/07-lie-hochschild/summary.md
source_hash: "4e2c1d32"
translator: agent
reviewed_by: ""
---

- $H^q(\mathfrak{g}, M) = \operatorname{Ext}^q_{U(\mathfrak{g})}(k, M)$ là đối đồng điều của phức Chevalley-Eilenberg gồm các ánh xạ thay phiên, và nó là $0$ với $q > \dim \mathfrak{g}$ (@thm:lieh-resolution, @cor:lieh-vanishing).
- $H^0$ là không gian các phần tử bất biến, $H^1$ là các phép suy dẫn modulo các phép suy dẫn trong, và $H^2$ phân loại các mở rộng abel (@prop:lieh-h1, @thm:lieh-extensions).
- Một phần tử nằm trong tâm bằng $0$ trên $k$ và khả nghịch trên $M$ triệt tiêu đối đồng điều (@lem:lieh-central). Vậy $H^1 = H^2 = 0$ với $\mathfrak{sl}_2$ trong đặc số $0$, và mọi môđun có số chiều hữu hạn là hoàn toàn khả quy (@thm:lieh-whitehead, @cor:lieh-reducible).
- $HH^n(A, M) = \operatorname{Ext}^n_{A^e}(A, M)$ (@thm:lieh-ext). $A$ là tách được đúng khi các nhóm này là $0$ với mọi $M$ và $n \geq 1$ (@thm:lieh-separable).
- $HH^2$ phân loại các mở rộng có bình phương bằng $0$ và các biến dạng cấp một, và các cản trở nằm trong $HH^3$ (@thm:lieh-square-zero, @thm:lieh-deformation, @thm:lieh-obstruction).
- Nếu $A/\operatorname{rad} A$ là tách được, thì nó là một đại số con của $A$ (@thm:lieh-wedderburn). Trên $\mathbb{C}$, điều tương tự đúng với căn của một đại số Lie (@thm:lieh-levi).
- Đồng điều Hochschild của một vành đa thức gồm các dạng vi phân (@thm:lieh-polynomial). Với $k[x]/(x^2)$, nó không dừng lại (@prop:lieh-dual-numbers).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $U(\mathfrak{g})$, $\varepsilon$ | đại số bao và ánh xạ bổ sung của nó | @sec:lieh-lie |
| $M^{\mathfrak{g}}$ | các phần tử bất biến của một môđun | @sec:lieh-complex |
| $H^q(\mathfrak{g}, M)$, $C^q(\mathfrak{g}, M)$ | đối đồng điều của đại số Lie và các đối xích của nó | @sec:lieh-complex |
| $\mathfrak{b}$, $\mathfrak{h}$, $\mathfrak{sl}_2$, $V(m)$ | các ví dụ | @sec:lieh-lie |
| $c$ | phần tử Casimir | @sec:lieh-lie |
| $A^e$ | đại số bao $A \otimes_k A^{\mathrm{op}}$ | @sec:lieh-hochschild |
| $HH^n(A, M)$, $b$ | đối đồng điều Hochschild và vi phân của nó | @sec:lieh-hochschild |
| $HH_n(A, M)$ | đồng điều Hochschild | @sec:lieh-forms |
| $A[t]/(t^2)$, $m_1$ | một biến dạng cấp một và đối chu trình của nó | @sec:lieh-deformation |
