---
title: "Tóm tắt"
source: content/G6-riemann-surfaces/10-fuchsian-groups/summary.md
source_hash: "6d9b94fe"
translator: agent
reviewed_by: ""
---

- Một đa giác trắc địa có $n$ đỉnh có diện tích bằng $(n - 2) \pi$ trừ đi tổng các góc của nó (@prop:fuch-triangle-area, @cor:fuch-polygon-area).
- Vết quyết định một phần tử của $\operatorname{PSL}(2, \mathbb{R})$ là eliptic, parabolic hay hyperbolic. Một nhóm là nhóm Fuchs, tức là rời rạc, đúng khi nó tác động gián đoạn thực sự trên $H$. Khi đó các nhóm con ổn định của nó là các nhóm cyclic hữu hạn (@prop:fuch-trace-types, @def:fuch-fuchsian, @thm:fuch-discrete).
- Một miền Dirichlet là một miền cơ bản lồi. Các phép ghép cạnh của nó sinh ra nhóm (@def:fuch-dirichlet-domain, @lem:fuch-bisector, @thm:fuch-dirichlet, @def:fuch-side-pairing, @prop:fuch-pairings-generate). Với nhóm modula, đó là miền modula, và một thuật toán với $S$ và $T$ đưa mỗi điểm vào miền đó (@prop:fuch-modular-domain, @alg:fuch-reduce).
- Một đa giác compact với một phép ghép cạnh là một miền cơ bản nếu mỗi chu trình đỉnh có tổng các góc $\frac{2 \pi}{m}$. Các quan hệ đến từ các chu trình (@thm:fuch-poincare-polygon). Vậy có các mặt với mọi giống $g \geq 2$, và có các nhóm tam giác (@prop:fuch-triangle-groups).
- Diện tích là $2 \pi (2g - 2 + s + \sum (1 - \frac{1}{m_i}))$ với ký hiệu $(g; m_1, \dots, m_r; s)$ (@def:fuch-cusp, @def:fuch-signature, @thm:fuch-area). Diện tích nhỏ nhất là $\frac{\pi}{21}$, ứng với $(0; 2, 3, 7)$ (@prop:fuch-least-area). Vậy một mặt compact có giống $g \geq 2$ có nhiều nhất $84(g - 1)$ tự đẳng cấu (@prop:fuch-hurwitz-area).
- Không gian $H/\Gamma$ là một mặt Riemann, và nó compact khi thêm các điểm nhọn nếu $\Gamma$ có chỉ số hữu hạn trong nhóm modula (@thm:fuch-quotient, @def:fuch-modular-curve). Đường cong $X(1)$ là $\mathbb{P}^1$ qua $j$ (@prop:fuch-j-invariant). Giống của $X(\Gamma)$ suy ra từ chỉ số, các điểm eliptic và các điểm nhọn (@thm:fuch-genus-formula, @alg:fuch-genus). Đường cong $X_0(11)$ có giống $1$ (@prop:fuch-x011).
- Các xuyến sai khác ánh xạ song chỉnh hình là các điểm của $H/\operatorname{PSL}(2, \mathbb{Z})$ (@prop:fuch-moduli-tori). Với $g \geq 2$, có $3g - 3$ vi phân bậc hai chỉnh hình độc lập (@prop:fuch-moduli-count).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Gamma_p$ | nhóm con ổn định của $p$ trong $\Gamma$ | @sec:fuch-groups |
| $\Gamma(N)$, $\Gamma_0(N)$ | các nhóm đồng dư mức $N$ | @sec:fuch-groups |
| $D_p$ | miền Dirichlet có tâm $p$ | @sec:fuch-dirichlet |
| $S$, $T$ | các ánh xạ $-1/z$ và $z + 1$ | @sec:fuch-dirichlet |
| $\Delta(p, q, r)$ | nhóm tam giác với các góc $\frac{\pi}{p}$, $\frac{\pi}{q}$, $\frac{\pi}{r}$ | @sec:fuch-polygon |
| $X(\Gamma)$, $X_0(N)$, $X(N)$ | các đường cong modula của các nhóm $\Gamma$, $\Gamma_0(N)$, $\Gamma(N)$ | @sec:fuch-quotients |
| $\mathcal{M}_g$ | không gian moduli các mặt Riemann compact có giống $g$ | @sec:fuch-moduli |
| $\mathcal{T}_g$ | không gian Teichmüller của giống $g$ | @sec:fuch-moduli |
