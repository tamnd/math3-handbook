---
title: Giả thuyết continuum
source: content/F3-set-theory/08-cofinality-konig/05-cof-continuum.md
source_hash: "1094d160"
translator: agent
reviewed_by: ""
---

F1 đã phát biểu giả thuyết continuum bằng lời (@rem:card-continuum-hypothesis). Với các aleph, ta viết nó và dạng tổng quát của nó thành các đẳng thức.

::: definition def:cof-ch (Giả thuyết continuum)
**Giả thuyết continuum**, $\mathsf{CH}$, là mệnh đề $2^{\aleph_0} = \aleph_1$.
:::

::: lean def:cof-ch
:::

::: definition def:cof-gch (Giả thuyết continuum suy rộng)
**Giả thuyết continuum suy rộng**, $\mathsf{GCH}$, là mệnh đề $2^\kappa = \kappa^+$ với mỗi bản số vô hạn $\kappa$. Một cách tương đương, $2^{\aleph_\alpha} = \aleph_{\alpha + 1}$ với mỗi số thứ tự $\alpha$.
:::

::: lean def:cof-gch
:::

Theo @prop:crd-continuum, $2^{\aleph_0}$ là bản số của $\mathbb{R}$. Một tập số thực có lực lượng nhiều nhất là $2^{\aleph_0}$. Vậy dưới $\mathsf{CH}$, mỗi tập số thực hoặc đếm được hoặc có lực lượng $\aleph_1 = |\mathbb{R}|$.

## ZFC chứng minh được gì

Với các bản số vô hạn $\kappa$ và $\lambda$, ZFC chứng minh ba sự kiện về hàm $\kappa \mapsto 2^\kappa$:

1. $\kappa < 2^\kappa$, theo định lý Cantor (@prop:cof-cantor-special);
2. nếu $\kappa \le \lambda$ thì $2^\kappa \le 2^\lambda$;
3. $\operatorname{cf} 2^\kappa > \kappa$, theo @cor:cof-cof-power.

Với $\kappa$ kỳ dị, ZFC chứng minh được nhiều hơn về $2^\kappa$, và ta không xét trường hợp đó. Gödel đã chỉ ra rằng ZFC không bác bỏ được $\mathsf{CH}$, nếu ZFC phi mâu thuẫn [@godel1938]. Cohen đã chỉ ra bằng forcing rằng ZFC không chứng minh được $\mathsf{CH}$ [@cohen1963]. F9 dựng các mô hình như thế bằng forcing. Với các bản số chính quy, Easton đã chỉ ra rằng sự kiện 2 và 3 là tất cả những gì ZFC chứng minh được.

::: remark rem:cof-easton (Định lý Easton)
Cho $F$ là một hàm, được cho bởi một công thức, từ các bản số chính quy vào các bản số, với hai tính chất: nếu $\kappa \le \lambda$ thì $F(\kappa) \le F(\lambda)$, và $\operatorname{cf} F(\kappa) > \kappa$. Nếu ZFC phi mâu thuẫn thì ZFC có một mô hình trong đó $2^\kappa = F(\kappa)$ với mỗi $\kappa$ chính quy. Easton đã chứng minh điều này bằng forcing [@easton1970]. Ta chỉ phát biểu định lý, và không chứng minh nó.
:::

Với $\kappa = \aleph_0$, định lý Easton nói rằng $2^{\aleph_0}$ có thể là bất kỳ bản số nào có độ đồng cuối không đếm được. Vậy nó có thể là $\aleph_1$, $\aleph_2$, $\aleph_{\omega + 1}$ hay $\aleph_{\omega_1}$, nhưng không thể là $\aleph_\omega$. @fig:cof-continuum-options cho thấy các aleph mà ZFC cho phép, và @fig:cof-easton cho thấy một hàm thỏa các điều kiện của Easton.

::: figure fig:cof-continuum-options {fig=f3-cof-continuum-options width=0.9}
Các giá trị mà ZFC cho phép đối với $2^{\aleph_0}$. Các aleph có độ đồng cuối $\omega$, chẳng hạn $\aleph_\omega$ và $\aleph_{\omega \cdot 2}$, bị gạch bỏ bởi @cor:cof-cof-power. Mỗi aleph khác từ $\aleph_1$ trở đi là giá trị của $2^{\aleph_0}$ trong một mô hình nào đó của ZFC.
:::

::: figure fig:cof-easton {fig=f3-cof-easton width=0.55}
Một hàm trên các bản số chính quy $\aleph_0, \dots, \aleph_4$ thỏa các điều kiện của Easton: $2^{\aleph_0} = 2^{\aleph_1} = \aleph_2$, $2^{\aleph_2} = 2^{\aleph_3} = \aleph_5$ và $2^{\aleph_4} = \aleph_7$. Các giá trị không bao giờ giảm, và mỗi giá trị là một aleph kế tiếp lớn hơn $\kappa$, nên độ đồng cuối của nó lớn hơn $\kappa$. Đường nét đứt là $\kappa^+$, giá trị nhỏ nhất.
:::

::: check chk:cof-continuum
1. $\mathsf{GCH}$ có kéo theo $\mathsf{CH}$ không?
2. Hàm nào sau đây thỏa các điều kiện của Easton: $F(\aleph_n) = \aleph_{n + 2}$ với mỗi $n$; $F(\aleph_0) = \aleph_5$ và $F(\aleph_1) = \aleph_3$?
3. $2^{\aleph_\omega}$ bằng bao nhiêu dưới $\mathsf{GCH}$?
:::
