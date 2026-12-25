---
title: "Tóm tắt"
source: content/A8-representations-of-finite-groups/02-maschke/summary.md
source_hash: "d361b98e"
translator: agent
reviewed_by: ""
---

- Một biểu diễn là hoàn toàn khả quy khi nó là tổng trực tiếp của các biểu diễn bất khả quy (@def:msk-completely-reducible), hay tương đương, khi mọi biểu diễn con đều có một phần bù bất biến.
- Định lý Maschke: khi $\operatorname{char} k \nmid |G|$, trung bình $\bar{\pi}$ của một phép chiếu là một phép chiếu đan xen, nên mọi biểu diễn đều hoàn toàn khả quy (@thm:msk-maschke) và $k[G]$ nửa đơn (@cor:msk-semisimple). Khi $\operatorname{char} k$ chia hết $|G|$, phần tử $N = \sum_g g$ thỏa mãn $N^2 = 0$, và $k[G]$ không nửa đơn (@prop:msk-converse).
- Phần tử lấy trung bình $e$ là một phần tử lũy đẳng tâm, và $\rho(e)$ chiếu lên $V^G$ (@def:msk-averaging). Trong đặc số $0$, $\dim V^G$ là trung bình của các vết (@prop:msk-invariants-dim), và điều này cho bổ đề Burnside.
- Trên $\mathbb{C}$, lấy trung bình một tích trong cho một tích trong bất biến (@thm:msk-invariant-inner-product), nên mọi biểu diễn đều unita trong một cơ sở thích hợp (@def:msk-unitary). Khi đó các phần bù trực giao là bất biến (@cor:msk-unitary-complement), và mỗi $\rho(g)$ chéo hóa được với các trị riêng là căn của đơn vị (@prop:msk-diagonalizable).
- Bội của một $W$ bất khả quy trong $V$ là $\dim\operatorname{Hom}_G(W, V)$ (@prop:msk-multiplicity-hom), và $\dim\operatorname{End}_G(V)$ là tổng các bình phương của các bội.
- $\mathbb{C}[G]$ chứa mỗi $W$ bất khả quy đúng $\dim W$ lần, nên $|G| = \sum (\dim W)^2$ (@thm:msk-regular). Biến đổi Fourier $\hat{f}(\rho) = \sum_g f(g)\rho(g)$ ánh xạ $\mathbb{C}[G]$ lên $\prod \operatorname{End}(W_i)$ (@def:msk-fourier).
- Các mảnh bất khả quy phụ thuộc vào trường. Phép quay cấp $3$ bất khả quy trên $\mathbb{Q}$ và $\mathbb{R}$, và tách ra trên $\mathbb{C}$. Mặt phẳng của $S_3$ có một đường thẳng bất biến không có phần bù trên $\mathbb{F}_3$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\bar{\pi}$ | trung bình của một phép chiếu trên $G$ | @sec:msk-maschke |
| $e$ | phần tử lấy trung bình $\frac{1}{\lvert G \rvert}\sum_g g$ của $k[G]$ | @sec:msk-averaging |
| $\langle u, v \rangle_G$ | tích trong lấy trung bình, bất biến dưới $G$ | @sec:msk-unitary |
| $m_W(V)$ | bội của một biểu diễn bất khả quy $W$ trong $V$ | @sec:msk-isotypic |
| $V_W$ | thành phần đẳng hình kiểu $W$ | @sec:msk-isotypic |
| $\hat{f}(\rho)$ | biến đổi Fourier của $f$ tại một biểu diễn | @sec:msk-group-algebra |
