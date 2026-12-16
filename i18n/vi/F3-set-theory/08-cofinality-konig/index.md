---
title: Độ đồng cuối, bản số chính quy và định lý König
source: content/F3-set-theory/08-cofinality-konig/index.md
source_hash: "1a933f0a"
translator: agent
reviewed_by: ""
---

Một số bản số vô hạn có một con đường ngắn đi tới chúng từ phía dưới, còn những bản số khác thì không. Bản số $\aleph_\omega$ là giới hạn của $\aleph_0, \aleph_1, \aleph_2, \dots$, nên một dãy có độ dài $\omega$ đi tới được nó. Không dãy nào có độ dài $\omega$ đi tới được $\aleph_1$ hay $\aleph_{\omega_1}$. Độ dài nhỏ nhất của một con đường như thế là độ đồng cuối. Nó chia các bản số vô hạn thành các bản số chính quy, mà không con đường ngắn hơn nào đi tới được, và các bản số kỳ dị. @fig:cof-opening cho thấy hai con đường.

::: figure fig:cof-opening {fig=f3-cof-opening width=0.8}
Hai con đường đi lên theo các aleph. Ở hàng trên, $\omega$ bước $\aleph_0, \aleph_1, \aleph_2, \dots$ đi tới $\aleph_\omega$, nên $\operatorname{cf} \aleph_\omega = \omega$. Ở hàng dưới, các bước đi qua $\aleph_\omega$ và $\aleph_{\omega+1}$, và cần $\omega_1$ bước để đi tới $\aleph_{\omega_1}$.
:::

Độ đồng cuối chi phối các lũy thừa của bản số. Định lý König nói rằng một tổng các bản số nhỏ hơn một tích các bản số lớn hơn. Nó cho $\kappa < \kappa^{\operatorname{cf} \kappa}$, và do đó $2^{\aleph_0} \ne \aleph_\omega$. Đây gần như là tất cả những gì ZFC chứng minh được về lực lượng của continuum: Gödel, Cohen và Easton đã chỉ ra rằng các giá trị khác là phi mâu thuẫn. Chương này kết thúc với các lũy thừa $\kappa^\lambda$ dưới giả thuyết continuum suy rộng, công thức Hausdorff, và các phát biểu Mathlib.

## Mục tiêu

Sau chương này bạn có thể:

- tính độ đồng cuối của một số thứ tự, và của mỗi số thứ tự nhỏ hơn $\varepsilon_0$ bằng @alg:cof-ordinal;
- chứng minh rằng $\operatorname{cf} \operatorname{cf} \alpha = \operatorname{cf} \alpha$, rằng mỗi bản số kế tiếp là chính quy, và rằng $\operatorname{cf} \aleph_\alpha = \operatorname{cf} \alpha$ với $\alpha$ giới hạn;
- chứng minh định lý König bằng một lập luận đường chéo, và tính điểm đường chéo cho một họ hữu hạn bằng @alg:cof-konig-finite;
- chứng minh $\kappa < \kappa^{\operatorname{cf} \kappa}$ và $\operatorname{cf} 2^\kappa > \kappa$, và suy ra $2^{\aleph_0} \ne \aleph_\omega$;
- phát biểu $\mathsf{CH}$, $\mathsf{GCH}$ và định lý Easton, và nói được ZFC chứng minh được gì về $2^\kappa$;
- tính $\kappa^\lambda$ dưới $\mathsf{GCH}$, và dùng công thức Hausdorff;
- đọc các phát biểu Mathlib `Ordinal.cof`, `Cardinal.IsRegular`, `Cardinal.sum_lt_prod` và `Cardinal.lt_power_cof_ord`.

## Kiến thức cần có

Bạn cần số thứ tự, số thứ tự kế tiếp và số thứ tự giới hạn từ Chương 3 (@def:wo-ordinal, @def:wo-successor, @def:wo-limit), và dạng chuẩn của Chương 5 (@thm:oar-cantor-normal-form). Bạn cần các aleph, tổng, tích và lũy thừa của bản số, và chặn của hợp từ Chương 6 (@def:crd-aleph, @def:crd-family-sum, @def:crd-power, @thm:crd-union-bound, @thm:crd-hessenberg). Từ Mục 8.2 trở đi, ta dùng tiên đề chọn, như trong Chương 7 (@cor:cho-cardinal).
