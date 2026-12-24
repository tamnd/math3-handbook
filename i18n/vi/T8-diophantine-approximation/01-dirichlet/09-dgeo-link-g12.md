---
title: "Liên kết: phép xấp xỉ và không gian các dàn"
source: content/T8-diophantine-approximation/01-dirichlet/09-dgeo-link-g12.md
source_hash: "74a77b18"
translator: agent
reviewed_by: ""
---

Mục này dành cho bạn đọc của G12 Nhóm Lie. Các chương sau không phụ thuộc vào nó. Ta thấy được các tính chất xấp xỉ của $A$ khi một nhóm các ma trận đường chéo di chuyển dàn $\Lambda_A$.

## Phép xấp xỉ và không gian các dàn {#sec:dgeo-link-lattices link=G12}

Đặt $N = m + n$. Không gian $X_N$ gồm mọi dàn có đối thể tích $1$ trong $\mathbb{R}^N$ là thương $SL(N, \mathbb{R})/SL(N, \mathbb{Z})$ (G12, @def:mahl-space-of-lattices). Với một ma trận thực $A$ cỡ $n \times m$, dàn $\Lambda_A$ của @eq:dgeo-lattice-of-system là một điểm của $X_N$. Với $t \geq 0$, cho $g_t$ là ánh xạ tuyến tính $g_t(x, y) = (e^{-nt}x, e^{mt}y)$ của $\mathbb{R}^m \times \mathbb{R}^n$. Định thức của nó là $1$, nên nó di chuyển các điểm của $X_N$.

::: theorem thm:dgeo-dani (Tương ứng Dani) {lean="none: Mathlib has neither the space of lattices nor Mahler's criterion"}
Một ma trận thực $A$ cỡ $n \times m$ xấp xỉ kém khi và chỉ khi quỹ đạo $\{ g_t\Lambda_A : t \geq 0 \}$ có bao đóng compact trong $X_N$.
:::

::: proof
Đặt $T = e^t$. Một vectơ khác không của $\Lambda_A$ là $(q, Aq - p)$ với $(q, p) \neq (0, 0)$, và ảnh của nó qua $g_t$ là $(T^{-n}q, T^m(Aq - p))$. Vậy theo @lem:dgeo-bad-box, $A$ xấp xỉ kém khi và chỉ khi có $\delta > 0$ sao cho $|v|_\infty \geq \delta$ với mọi vectơ khác không $v \in g_t\Lambda_A$ và mọi $t \geq 0$. Vì $|v|_\infty \leq |v|_2 \leq \sqrt N\,|v|_\infty$, ở đây ta có thể dùng độ dài. Theo tiêu chuẩn Mahler (G12, @thm:mahl-mahler), điều này tương đương với việc quỹ đạo có bao đóng compact.
:::

Trong G12, @thm:mahl-dani xét trường hợp $m = n = 1$ và cho hằng số chính xác. Dani đã chứng minh trường hợp tổng quát [@dani1985].

::: check chk:dgeo-link-lattices
1. Cho $m = n = 1$ và $A = 0$. Vectơ nào của $g_t\Lambda_A$ dần tới $0$?
2. Kết quả nào của chương này nói rằng quỹ đạo của $\Lambda_A$ bị chặn khi và chỉ khi quỹ đạo của $\Lambda_{A^{\mathsf T}}$ bị chặn?
:::
