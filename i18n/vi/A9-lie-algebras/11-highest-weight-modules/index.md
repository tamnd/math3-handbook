---
title: "Môđun trọng cao nhất"
source: content/A9-lie-algebras/11-highest-weight-modules/index.md
source_hash: "27b8a856"
translator: agent
reviewed_by: ""
---

Chương 2 đã tìm thấy một môđun bất khả quy của $\mathfrak{sl}_2$ cho mỗi số chiều, và các trọng của nó tạo thành một xích. Với một đại số lớn hơn, các trọng là các điểm trong một không gian có số chiều cao hơn. Hình @fig:hwm-opening cho thấy các trọng của hai môđun của $\mathfrak{sl}_3$.

::: figure fig:hwm-opening {fig=a9-hwm-opening width=0.95}
Các trọng của $\mathbb{C}^3$ ở bên trái, và các trọng của đối ngẫu của nó ở bên phải, với $\mathfrak{sl}_3$. Mỗi tập là tập các đỉnh của một tam giác, và hai tam giác ngược nhau. Vòng tròn đánh dấu trọng mà tại đó vectơ bị $E_{12}$, $E_{23}$ và $E_{13}$ triệt tiêu.
:::

Mỗi môđun có một trọng cao nhất đối với một thứ tự thích hợp. Chương này chứng tỏ rằng trọng cao nhất xác định một môđun bất khả quy, và rằng mọi hàm tuyến tính trên đại số con Cartan là trọng cao nhất của một môđun như vậy. Số chiều hữu hạn khi và chỉ khi trọng cao nhất có các giá trị nguyên $\geq 0$ trên các đối nghiệm đơn. Ta dựng mọi môđun này như các thương của các môđun lấy từ đại số bao. Các môđun lấy từ đại số bao đều có số chiều vô hạn.

## Mục tiêu

Sau chương này, bạn có thể:

- tính toán với dàn trọng, các trọng cơ bản và các quỹ đạo của nhóm Weyl;
- tìm các vectơ trọng cao nhất của một môđun và các môđun con mà chúng sinh ra;
- mô tả các trọng của một môđun trọng cao nhất, và chứng minh rằng nó có một thương bất khả quy;
- dựng môđun Verma của một trọng và tìm một cơ sở cùng các bội;
- chứng minh rằng các môđun bất khả quy hữu hạn chiều ứng với các trọng trội;
- tìm các trọng của $L(\lambda)$ và của đối ngẫu của nó, với $\mathfrak{sl}_n$ và trong hạng hai;
- tìm mọi môđun con của các môđun Verma của $\mathfrak{sl}_2$, và phát biểu những ánh xạ nào tồn tại giữa các môđun Verma.

## Kiến thức cần có

Từ Chương 2 bạn cần các môđun bất khả quy $V(m)$ của $\mathfrak{sl}_2$, các [[primitive-vector|vectơ nguyên thủy]] và các công thức @eq:sltw-action. Từ Chương 5 bạn cần định lý Weyl (@thm:ssla-weyl). Chương 6 cho [[cartan-subalgebra|đại số con Cartan]] $H$, các [[weight-space|không gian trọng]], [[root-space-decomposition|phân tích không gian nghiệm]] và các [[coroot|đối nghiệm]]. Chương 7 cho các nghiệm đơn, các nghiệm dương và dàn nghiệm $Q$, còn Chương 8 cho [[weyl-group|nhóm Weyl]] $W$ và các quỹ đạo của nó. Từ Chương 10 bạn cần [[universal-enveloping-algebra|đại số bao phổ dụng]] và [[pbw-theorem|định lý PBW]]. A6 cung cấp [[tensor-product|tích tensor]] trên một vành không nhất thiết giao hoán, và A2 cung cấp các lũy thừa ngoài.

## Quy ước

Mọi không gian vectơ đều trên $\mathbb{C}$. Chữ $\mathfrak{g}$ là một [[semisimple-lie-algebra|đại số Lie nửa đơn]] hữu hạn chiều, và $\mathfrak{g} \neq 0$. Ta cố định một đại số con Cartan $H$ với các nghiệm $\Phi \subseteq H^*$ và các không gian nghiệm $L_\alpha$. Đối nghiệm của một nghiệm $\alpha$ là $h_\alpha \in H$. Ta cố định một cơ sở nghiệm $\Delta = \{\alpha_1, \dots, \alpha_\ell\}$ của $\Phi$ (@def:rsys-base), với tập $\Phi^+$ các nghiệm dương (@def:rsys-positive). Với $\mathfrak{sl}_n$, $H$ là tập các ma trận đường chéo có vết $0$, và $\varepsilon_i$ cho phần tử đường chéo thứ $i$. Ở đó $\alpha_i = \varepsilon_i - \varepsilon_{i+1}$, và các nghiệm dương là các $\varepsilon_i - \varepsilon_j$ với $i < j$.

Các môđun có thể có số chiều vô hạn. Với một $\mathfrak{g}$-môđun $V$ và $\mu \in H^*$ ta đặt $V_\mu = \{v \in V : hv = \mu(h)v \text{ với mọi } h \in H\}$. Ta gọi $\mu$ là một trọng của $V$ nếu $V_\mu \neq 0$, và $\dim V_\mu$ là bội của nó.
