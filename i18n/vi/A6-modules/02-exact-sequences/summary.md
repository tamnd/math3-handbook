---
title: Tóm tắt
source: content/A6-modules/02-exact-sequences/summary.md
source_hash: "9609468e"
translator: agent
reviewed_by: ""
---

- Một dãy môđun là khớp khi mỗi ảnh là hạt nhân kế tiếp. Một ánh xạ $f$ cho dãy khớp $0 \to \ker f \to M \to N \to \operatorname{coker} f \to 0$, và một ánh xạ giữa các dãy khớp ngắn là một biểu đồ giao hoán có các hàng khớp (@def:exsq-commutative-diagram).
- Bổ đề năm ngắn (@prop:exsq-short-five) và bổ đề năm (@thm:exsq-five) được chứng minh bằng phép săn biểu đồ. Không thể bỏ các điều kiện ở hai đầu (@pit:exsq-five-hypotheses).
- Bổ đề con rắn (@thm:exsq-snake) nối các hạt nhân và các đối hạt nhân của một ánh xạ giữa các hàng khớp bằng đồng cấu nối $\delta$, được dựng qua bốn bước. Với phép nhân với $n$ trên $0 \to \mathbb{Z} \xrightarrow{m} \mathbb{Z} \to \mathbb{Z}/m \to 0$, bổ đề cho $0 \to \mathbb{Z}/d \to \mathbb{Z}/n \xrightarrow{m} \mathbb{Z}/n \to \mathbb{Z}/d \to 0$ với $d = \gcd(m, n)$. @alg:exsq-snake tính dãy này cho các nhóm abel hữu hạn.
- Bổ đề chẻ ra đúng trên mọi vành. Dãy $0 \to \mathbb{Z}/p \to \mathbb{Z}/p^2 \to \mathbb{Z}/p \to 0$ không chẻ ra, và trên một vành chia, mọi dãy khớp ngắn đều chẻ ra (@prop:exsq-division-ring-splits).
- Các mở rộng tương đương được so sánh qua một ánh xạ là ánh xạ đồng nhất ở cả hai đầu (@def:exsq-module-extension). Có $p$ lớp mở rộng của $\mathbb{Z}/p$ bởi $\mathbb{Z}/p$, và $p - 1$ lớp trong số đó có môđun ở giữa là $\mathbb{Z}/p^2$ (@prop:exsq-zp-extensions).
- Chỉ số $i(f) = |\operatorname{coker} f| / |\ker f|$ có tính nhân (@thm:exsq-index-product), theo bổ đề con rắn. Nó bằng $|N|/|M|$ với một ánh xạ giữa các môđun hữu hạn (@prop:exsq-index-endomorphism), và bằng $|\det A|$ với một ma trận nguyên vuông có $\det A \neq 0$.
- Đồng điều của một phức là $H_k = \ker d_k / \operatorname{im} d_{k+1}$ (@def:exsq-chain-complex). Trên $\mathbb{Z}$, ta tính nó từ dạng chuẩn Smith của các ma trận biên (@prop:exsq-homology-smith, @alg:exsq-homology). Một dãy khớp ngắn các phức cho một dãy khớp dài của đồng điều (@thm:exsq-long-exact).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{coker} f$ | đối hạt nhân của một đồng cấu môđun, tức là thương của môđun đích theo ảnh của đồng cấu đó | @sec:exsq-diagrams |
| $i(f)$ | chỉ số của một ánh xạ $f$, bằng cấp của đối hạt nhân chia cho cấp của hạt nhân | @sec:exsq-index |
| $H_k(C)$ | đồng điều thứ $k$ của một phức xích $C$ | @sec:exsq-homology |
