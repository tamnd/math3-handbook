---
title: "Công thức đặc trưng Weyl"
source: content/A9-lie-algebras/12-weyl-character-formula/index.md
source_hash: "f33f790b"
translator: agent
reviewed_by: ""
---

Chương 11 đã cho mỗi môđun bất khả quy hữu hạn chiều một tên gọi, trọng cao nhất của nó. Chương ấy không nói môđun lớn đến mức nào. Hình @fig:wchf-opening cho thấy các số chiều đối với $\mathfrak{sl}_3$.

::: figure fig:wchf-opening {fig=a9-wchf-opening width=0.8}
Số chiều của $\mathfrak{sl}_3$-môđun bất khả quy $L(a, b)$, viết tại trọng trội $a\omega_1 + b\omega_2$. Hình cho thấy mọi cặp với $a + b \leq 4$, và cả $(3, 3)$. Hai mũi tên là các trọng cơ bản.
:::

Các số $1, 3, 6, 8, 10, 15, 27, 64$ là các giá trị của một đa thức duy nhất theo $a$ và $b$. Chương này chứng minh một công thức thuộc loại này cho mọi đại số Lie nửa đơn. Nó đến từ một kết quả mạnh hơn. Các bội của mọi trọng của $L(\lambda)$ là các hệ số của một thương của hai tổng trên nhóm Weyl. Mẫu thức là như nhau với mọi $\lambda$, và nó cũng là một tích trên các nghiệm dương.

## Mục tiêu

Sau chương này, bạn có thể:

- viết đặc trưng của một môđun như một phần tử của một vành, và tính với các tổng và các tích tensor;
- tìm vectơ Weyl và chứng minh đồng nhất thức mẫu thức;
- mô tả cách tâm của đại số bao tác động lên một môđun trọng cao nhất;
- tính các bội từ trên xuống bằng công thức Freudenthal;
- chứng minh công thức đặc trưng Weyl bằng phần tử Casimir;
- tính số chiều của mọi môđun bất khả quy hữu hạn chiều;
- tìm từng bội riêng lẻ bằng công thức Kostant, và phân tích các tích tensor.

## Kiến thức cần có

Từ Chương 11 bạn cần [[weight-lattice|dàn trọng]] $\Lambda$, các [[dominant-weight|trọng trội]] $\Lambda^+$, các [[verma-module|môđun Verma]] $M(\lambda)$, các thương $L(\lambda)$ của chúng và [[kostant-partition-function|hàm phân hoạch Kostant]] $p$. Chương 5 cho [[casimir-element|phần tử Casimir]] và định lý Weyl (@thm:ssla-weyl). Từ Chương 6 bạn cần dạng trên $H^*$, và từ Chương 8 tác động của [[weyl-group|nhóm Weyl]] $W$ lên các buồng. Chương 10 cho [[universal-enveloping-algebra|đại số bao]] $U(\mathfrak{g})$. Chương 2 cung cấp các môđun $V(m)$ của $\mathfrak{sl}_2$. Từ A4 ta dùng các vành đa thức và sự kiện rằng một tích các phần tử khác không trong một [[integral-domain|miền nguyên]] khác $0$.

## Quy ước

Ta giữ các quy ước của Chương 11. Mọi không gian vectơ đều trên $\mathbb{C}$, và $\mathfrak{g} \neq 0$ là một [[semisimple-lie-algebra|đại số Lie nửa đơn]] hữu hạn chiều. Ta cố định một đại số con Cartan $H$, các nghiệm $\Phi$, một cơ sở nghiệm $\Delta = \{\alpha_1, \dots, \alpha_\ell\}$ và các nghiệm dương $\Phi^+$. Không gian thực sinh bởi các nghiệm là $E$. Các phép phản xạ đơn là $s_1, \dots, s_\ell$. Dàn nghiệm $Q$ là tập các tổng $\sum k_i\alpha_i$ với $k_i \in \mathbb{Z}$, và $Q^+$ là tập con với mọi $k_i \geq 0$. Ta viết $\mu \leq \lambda$ nếu $\lambda - \mu \in Q^+$, tức là, nếu $\lambda - \mu$ là một tổng các nghiệm đơn (@eq:hwm-order).

Dạng $(\,\cdot\,,\,\cdot\,)$ trên $H^*$ đến từ dạng Killing (@eq:rtsp-form-dual). Nó xác định dương trên $E$, và $W$ bảo toàn nó. Đặt $\lvert v\rvert^2 = (v, v)$ với $v \in E$. Với một nghiệm $\alpha$, $\langle\mu, \alpha\rangle = 2(\mu, \alpha)/(\alpha, \alpha) = \mu(h_\alpha)$.

Ta viết $1$ cho phần tử đơn vị của $W$. Các nghiệm đơn được đánh số như trong Chương 9, theo Bourbaki. Ở hạng hai ta viết $(a, b)$ cho $a\omega_1 + b\omega_2$. Với $B_2$ nghiệm $\alpha_1$ là dài, và với $G_2$ nó là ngắn.
