---
title: "Tóm tắt"
source: content/A14-lattices-universal-algebra/09-congruence-distributivity-jonsson/summary.md
source_hash: "e2770b15"
translator: agent
reviewed_by: ""
---

- Một đa tạp có tương đẳng phân phối khi mỗi thành viên của nó có một dàn tương đẳng phân phối (@def:jns-cd-variety). Một hạng thức đa số làm cho một đa tạp có tương đẳng phân phối, nên các dàn lập thành một đa tạp như thế (@prop:jns-majority-cd). Các nhóm thì không (@ex:jns-groups).
- Định lý Jónsson: một đa tạp có tương đẳng phân phối khi và chỉ khi nó có các hạng thức Jónsson $t_0, \dots, t_n$ (@thm:jns-jonsson-terms). Một xích trong đại số tự do trên ba phần tử sinh cho các hạng thức đó.
- Một bộ lọc $\mathcal{F}$ trên $I$ cho tương đẳng $\theta_{\mathcal{F}}$ của một tích, và cho tích rút gọn $\prod_{i \in I} A_i / \mathcal{F}$ (@prop:jns-filter-congruence, @def:jns-reduced-product). Một siêu lọc cho một siêu tích. Các siêu tích của một số hữu hạn đại số hữu hạn không cho gì mới (@prop:jns-finite-ultraproduct).
- Bổ đề Jónsson: nếu $\mathsf{V}(\mathcal{K})$ có tương đẳng phân phối thì mỗi thành viên bất khả quy trực tiếp con của $\mathsf{V}(\mathcal{K})$ nằm trong $\mathsf{HSP}_{\mathrm{u}}(\mathcal{K})$ (@thm:jns-jonsson-lemma). Chứng minh dùng bổ đề Zorn, qua @lem:jns-ultrafilter-inside. Với một tập hữu hạn $\mathcal{K}$ các đại số hữu hạn, các thành viên này nằm trong $\mathsf{HS}(\mathcal{K})$ (@prop:jns-finite-si).
- Các dàn phân phối lập thành $\mathsf{V}(\mathbf{2})$, và thành viên bất khả quy trực tiếp con duy nhất của nó là $\mathbf{2}$ (@lem:jns-distributive-variety, @ex:jns-two). Các đa tạp $\mathsf{V}(M_3)$ và $\mathsf{V}(N_5)$ là các phủ duy nhất của $\mathsf{V}(\mathbf{2})$ trong các đa tạp dàn (@prop:jns-covers).
- Định lý Pixley: một đa tạp là số học khi và chỉ khi nó có một hạng thức Pixley (@thm:jns-pixley). Nó cũng là số học khi và chỉ khi nó có một hạng thức Mal'cev và một hạng thức đa số. Một đại số là số học khi và chỉ khi nó thỏa mãn điều kiện phần dư Trung Hoa (@prop:jns-crt).
- Các hạng thức gần nhất trí cho tính phân phối (@prop:jns-nu-cd). Định lý Baker-Pixley (@thm:jns-baker-pixley) nói về một đại số hữu hạn $A$ có một hạng thức gần nhất trí có số ngôi $d + 1$. Các phép toán hạng thức của nó là các phép toán bảo toàn các đại số con của $A^d$.
- Một đại số hữu hạn là nguyên thủy khi mỗi phép toán trên nó là một phép toán hạng thức (@def:jns-primal). Đại số Boole $\mathbf{2}$ và các trường $\mathbb{Z}/p$ là nguyên thủy (@prop:jns-primal). Theo @prop:jns-primal (2) và quan hệ thứ tự, không dàn hữu hạn nào có hai phần tử trở lên là nguyên thủy. Một hạng thức phân biệt cho một hạng thức Pixley và các đại số con đơn (@ex:jns-discriminator).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\lVert a = b \rVert$ | tập các chỉ số $i$ sao cho $a(i) = b(i)$, cho hai phần tử $a$ và $b$ của một tích | @sec:jns-ultraproducts |
| $\theta_J$ | tương đẳng của một tích $\prod_{i \in I} A_i$ liên hệ hai phần tử khi chúng trùng nhau tại mỗi chỉ số trong $J$ | @sec:jns-ultraproducts |
| $\prod_{i \in I} A_i / \mathcal{F}$ | tích rút gọn của các đại số $A_i$ theo một bộ lọc $\mathcal{F}$ trên $I$, là thương của tích theo $\theta_{\mathcal{F}}$ | @sec:jns-ultraproducts |
| $\mathsf{P}_{\mathrm{u}}(\mathcal{K})$ | lớp các đại số đẳng cấu với các siêu tích của các thành viên của một lớp $\mathcal{K}$ | @sec:jns-ultraproducts |
