---
title: "Tóm tắt"
source: content/F10-topos-theory/05-elementary-toposes/summary.md
source_hash: "45db2463"
translator: agent
reviewed_by: ""
---

- Một topos sơ cấp là một phạm trù có các giới hạn hữu hạn và có một vật tập lũy thừa cho mỗi vật (@def:etop-topos). Khi đó $\Omega = P1$ là một bộ phân loại vật con (@prop:etop-p1), và mỗi đơn cấu là một bộ cân bằng (@prop:etop-balanced). Các tập có lực lượng nhỏ hơn một bản số giới hạn mạnh, các tiền bó hữu hạn, các $G$-tập hữu hạn và các topos Grothendieck là các ví dụ (@prop:etop-examples, @thm:etop-grothendieck).
- Một topos là đóng Descartes, với $B^A$ được cắt ra từ $P(A \times B)$ nhờ ánh xạ tập một phần tử (@thm:etop-ccc).
- Hàm tử vật tập lũy thừa $P \colon \mathcal{E}^{\mathrm{op}} \to \mathcal{E}$ có tính đơn tử (@thm:etop-pare), nhờ điều kiện Beck-Chevalley cho các đơn cấu và tính đơn tử với các cặp phản xạ. Vậy một topos có các đối giới hạn hữu hạn (@cor:etop-finite-colimits).
- Mỗi phạm trù lát cắt là một topos, và $f^*$ có các liên hợp $\Sigma_f \dashv f^* \dashv \Pi_f$ (@thm:etop-slice, @thm:etop-pullback-functor).
- Mỗi ánh xạ là một toàn cấu theo sau là một đơn cấu (@thm:etop-image), và mỗi topos là một tiền topos (@prop:etop-exactness).
- $\Omega$ là một đại số Heyting nội tại (@prop:etop-internal-heyting). Một topos là topos Boole khi và chỉ khi $1 + 1 \cong \Omega$ qua $[\top, \bot]$ (@thm:etop-boolean-forms).
- Một vật số tự nhiên cho phép đệ quy có tham số (@prop:etop-recursion). Các topos Grothendieck có một vật số tự nhiên, $\mathsf{FinSet}$ thì không có (@prop:etop-nno-grothendieck).
- ETCS đòi hỏi một topos không suy biến trong đó $1$ là vật sinh, có các số tự nhiên và tiên đề chọn (@def:etop-etcs). Một topos có đủ phần tử toàn cục là một topos Boole (@prop:etop-well-pointed), và $f^*$ là logic (@prop:etop-logical-pullback).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\chi_A$ | ánh xạ phân loại của một vật con $A$ | @sec:etop-axioms |
| $\{\}_B$ | ánh xạ tập một phần tử $B \to PB$ | @sec:etop-exponentials |
| $\exists_m$ | ảnh trực tiếp theo một đơn cấu $m$, như một ánh xạ giữa các vật tập lũy thừa | @sec:etop-colimits |
| $\Sigma_f$ | phép hợp với $f$, liên hợp trái của $f^*$ | @sec:etop-slices |
| $\Pi_f$ | liên hợp phải của $f^*$ | @sec:etop-slices |
| $\leq_N$ | thứ tự trên một vật số tự nhiên | @sec:etop-numbers |
