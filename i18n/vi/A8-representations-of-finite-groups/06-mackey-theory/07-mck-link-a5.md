---
title: "Đặc trưng cusp và trường hữu hạn"
source: content/A8-representations-of-finite-groups/06-mackey-theory/07-mck-link-a5.md
source_hash: "f762a87c"
translator: agent
reviewed_by: ""
---

## Đặc trưng cusp và trường hữu hạn {#sec:mck-a5-link link=A5}

Mục này nối chương với A5, và phần còn lại của sách không phụ thuộc vào nó.

A5, Chương 5, chứng minh rằng với mỗi $q$ có một trường $E$ gồm $q^2$ phần tử chứa $F$. Chương đó cũng chứng minh rằng $E^{\times}$ là nhóm cyclic cấp $q^2 - 1$, và ánh xạ Frobenius $x \mapsto x^q$ sinh ra các tự đẳng cấu của $E$ trên $F$. Mục 6.6 đã gặp trường này bên trong $G$: một ma trận eliptic là một phần tử của $E^{\times} \setminus F^{\times}$, tác động lên $E \cong F^2$. Hai phần tử như vậy liên hợp trong $G$ đúng khi chúng bằng nhau hoặc được đổi chỗ cho nhau bởi $x \mapsto x^q$. Xuyến eliptic $E^{\times} \subseteq G$ đóng vai trò đối với các đặc trưng cusp giống như vai trò của $T$ đối với chuỗi chính.

Các đặc trưng cusp được đánh chỉ số bởi các đặc trưng $\varphi$ của nhóm cyclic $E^{\times}$ với $\varphi^q \ne \varphi$, trong đó $\varphi^q(x) = \varphi(x^q)$, xét theo quan hệ $\varphi \sim \varphi^q$. Có $q^2 - 1$ đặc trưng $\varphi$, và $q - 1$ trong số đó thỏa mãn $\varphi^q = \varphi$, đó là các đặc trưng phân tích qua chuẩn $x \mapsto x^{q+1}$ lên $F^{\times}$. Vậy có $(q^2 - q)/2$ cặp, đúng bằng số đặc trưng cusp tìm được trong @thm:mck-gl2-degrees. Người ta dựng đặc trưng của $\varphi$ từ $\mathrm{St}$, một đặc trưng chuỗi chính và $\operatorname{Ind}_{E^{\times}}^G\varphi$, và giá trị của nó tại một phần tử eliptic $\zeta$ là $-(\varphi(\zeta) + \varphi(\zeta^q))$ [@fultonharris1991, Section 5.2]. Vậy các lớp tách, với các trị riêng trong $F$, mang chuỗi chính, còn các lớp eliptic, với các trị riêng trong $E$ và không trong $F$, mang các đặc trưng cusp.
