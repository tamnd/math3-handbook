---
title: "Tóm tắt"
source: content/A10-homological-algebra/02-long-exact-sequences/summary.md
source_hash: "66e8baa7"
translator: agent
reviewed_by: ""
---

- Một dãy khớp ngắn các phức cho một dãy khớp dài (@thm:lexh-long-exact). Cấu xạ nối nâng một đối chu trình, áp dụng $d$ và kéo về, không có dấu (@prop:lexh-delta-formula). Nó là tự nhiên (@prop:lexh-natural).
- Với một phức $C$ các nhóm không xoắn, $H^i(C/nC)$ gồm $H^i(C)/nH^i(C)$ và phần $n$-xoắn của $H^{i+1}(C)$. Đồng cấu Bockstein thỏa $\beta^2 = 0$, và với một số nguyên tố $p$, nó nhìn thấy các hạng tử $\mathbb{Z}/p$ (@prop:lexh-bockstein).
- Nón của $f\colon A \to B$ có các số hạng $A^{i+1} \oplus B^i$ và $d(a, b) = (-da,\ fa + db)$. Nó là acyclic đúng khi $f$ là một tựa đẳng cấu (@cor:lexh-cone-qis), và co rút được đúng khi $f$ là một tương đương đồng luân (@thm:lexh-cone-contractible).
- Với một dãy khớp ngắn, $\operatorname{cone}(f) \to C$ là một tựa đẳng cấu, và nó là một tương đương đồng luân khi dãy chẻ ra ở từng bậc (@prop:lexh-ses-cone, @thm:lexh-split-cone). Qua nó, $\pi$ trở thành $-\delta$ (@prop:lexh-triangle-sign).
- Nón của $\iota$ tương đương đồng luân với $A[1]$, và cấu xạ tiếp theo là $-f[1]$ (@thm:lexh-rotation). Vậy $[X, -]$ và $[-, X]$ cho các dãy khớp dài (@cor:lexh-hom-sequence).
- Một hình vuông tích thớ có một toàn cấu cho dãy Mayer-Vietoris (@prop:lexh-mayer-vietoris). Một hợp thành của hai đơn cấu cho một bện gồm bốn dãy (@prop:lexh-triple). Đối đồng điều giữ các đối giới hạn lọc của các môđun (@prop:lexh-filtered).
- Bảng trong @sec:lexh-signs có các dấu của chương này.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\delta$ | cấu xạ nối của một dãy khớp dài | @sec:lexh-sequence |
| ${}_nM$ | phần $n$-xoắn của một nhóm abel | @sec:lexh-bockstein |
| $\beta$ | đồng cấu Bockstein | @sec:lexh-bockstein |
| $\operatorname{cone}(f)$ | nón của một cấu xạ, với các cấu xạ $\iota$ và $\pi$ | @sec:lexh-cone |
| $\operatorname{cyl}(f)$ | trụ của một cấu xạ | @sec:lexh-ses-cone |
| $[X, Y]$ | nhóm các lớp đồng luân của các cấu xạ | @sec:lexh-rotation |
