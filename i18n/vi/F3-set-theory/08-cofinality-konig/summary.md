---
title: Tóm tắt
source: content/F3-set-theory/08-cofinality-konig/summary.md
source_hash: "20e142d9"
translator: agent
reviewed_by: ""
---

- Một tập con của một số thứ tự $\alpha$ là đồng cuối khi không có phần tử nào của $\alpha$ nằm trên mọi phần tử của nó (@def:cof-cofinal). Độ đồng cuối $\operatorname{cf} \alpha$ là kiểu thứ tự nhỏ nhất của một tập con đồng cuối (@def:cof-cofinality). Nó là một bản số, và $\operatorname{cf} \operatorname{cf} \alpha = \operatorname{cf} \alpha$ (@prop:cof-cof-cof).
- Dưới $\varepsilon_0$, độ đồng cuối là $0$, $1$ hoặc $\omega$, và @alg:cof-ordinal tính nó bằng một dãy đồng cuối lấy từ dạng chuẩn.
- Một bản số vô hạn là chính quy nếu nó bằng độ đồng cuối của chính nó, và kỳ dị nếu ngược lại (@def:cof-regular, @def:cof-singular). Với tiên đề chọn, mỗi bản số kế tiếp là chính quy (@thm:cof-successor-regular). Với $\alpha$ giới hạn, $\operatorname{cf} \aleph_\alpha = \operatorname{cf} \alpha$, nên $\aleph_\omega$ kỳ dị (@prop:cof-aleph-omega).
- Định lý König: nếu $\kappa_i < \lambda_i$ với mỗi $i$ thì $\sum_i \kappa_i < \prod_i \lambda_i$ (@thm:cof-konig). Chứng minh là một lập luận đường chéo, và @alg:cof-konig-finite tính điểm đường chéo cho một họ hữu hạn. Định lý Cantor là một trường hợp đặc biệt (@prop:cof-cantor-special).
- Với mỗi $\kappa$ vô hạn, $\kappa < \kappa^{\operatorname{cf} \kappa}$ (@thm:cof-power-cof), và $\operatorname{cf} 2^\kappa > \kappa$ (@cor:cof-cof-power). Vậy $2^{\aleph_0} \ne \aleph_\omega$ (@cor:cof-continuum-not-aleph-omega).
- $\mathsf{CH}$ nói rằng $2^{\aleph_0} = \aleph_1$, và $\mathsf{GCH}$ nói rằng $2^\kappa = \kappa^+$ với mỗi $\kappa$ vô hạn (@def:cof-ch, @def:cof-gch). ZFC không chứng minh và cũng không bác bỏ được $\mathsf{CH}$, nếu ZFC phi mâu thuẫn. Theo định lý Easton, với $\kappa$ chính quy, $2^\kappa$ có thể là bất kỳ hàm không giảm nào có $\operatorname{cf} 2^\kappa > \kappa$ (@rem:cof-easton).
- Một bản số giới hạn mạnh lớn hơn $2^\lambda$ với mỗi $\lambda$ nhỏ hơn nó (@def:cof-strong-limit). Dưới $\mathsf{GCH}$, $\kappa^\lambda$ là $\kappa$, $\kappa^+$ hoặc $\lambda^+$, tùy theo $\operatorname{cf} \kappa$ (@prop:cof-gch-powers). Công thức Hausdorff $\aleph_{\alpha + 1}^{\aleph_\beta} = \aleph_{\alpha + 1} \cdot \aleph_\alpha^{\aleph_\beta}$ đúng trong ZFC (@thm:cof-hausdorff).
- Trong Mathlib, `Ordinal.cof`, `Cardinal.IsRegular`, `isRegular_succ`, `sum_lt_prod` và `lt_power_cof_ord` phát biểu các kết quả của chương này, và $2^{\aleph_0} \ne \aleph_\omega$ chỉ cần năm dòng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{cf} \alpha$ | độ đồng cuối của $\alpha$ | @sec:cof-cofinality |
| $\mathsf{CH}$ | giả thuyết continuum | @sec:cof-continuum |
| $\mathsf{GCH}$ | giả thuyết continuum suy rộng | @sec:cof-continuum |
