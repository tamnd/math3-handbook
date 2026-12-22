---
title: "Đại số bao phổ dụng và định lý PBW"
source: content/A9-lie-algebras/10-enveloping-pbw/index.md
source_hash: "bb9c8be7"
translator: agent
reviewed_by: ""
---

Trong một đại số Lie $L$ có móc $[x, y]$ nhưng không có tích $xy$. Trên một môđun của $L$ các phần tử tác động bằng các ánh xạ tuyến tính, và ta nhân được các ánh xạ này. Chương này dựng một đại số kết hợp $U(L)$ chứa các tích của mọi môđun cùng một lúc (@fig:pbw-opening).

::: figure fig:pbw-opening {fig=a9-pbw-opening width=0.95}
Hai thương của đại số tensor $T(L)$. Ở bên trái, hệ thức $xy = yx$ cho đại số đối xứng $S(L)$, tức là các đa thức. Ở bên phải, hệ thức $xy = yx + [x, y]$ cho đại số bao phổ dụng $U(L)$. Với $\mathfrak{sl}_2$, cả hai có cùng số đơn thức cơ sở ở mỗi bậc.
:::

Định lý của Poincaré, Birkhoff và Witt nói rằng $U(L)$ lớn hết mức có thể. Nó có một cơ sở gồm các đơn thức có thứ tự, giống như một đại số đa thức, dù tích của nó không giao hoán.

## Mục tiêu

Sau chương này, bạn có thể:

- định nghĩa đại số bao phổ dụng $U(L)$, chứng minh tính chất phổ dụng của nó, và chuyển các môđun trên $L$ thành các môđun trái trên $U(L)$ và ngược lại;
- lọc một đại số, tìm đại số phân bậc liên kết của nó, và so sánh $\operatorname{gr} U(L)$ với đại số đối xứng $S(L)$;
- chứng minh định lý Poincaré-Birkhoff-Witt trên một trường bất kỳ và với số chiều bất kỳ;
- đưa một phần tử của $U(\mathfrak{sl}_2)$ về cơ sở $f^a h^b e^c$, và chứng minh rằng tâm của $U(\mathfrak{sl}_2)$ là một vành đa thức một biến;
- dựng đại số Lie tự do trên một tập hợp, và tìm số chiều của các phần thuần nhất của nó bằng công thức Witt;
- trình bày một đại số Lie bằng các phần tử sinh và các hệ thức;
- tìm các phần tử mới trong tâm của $U(\mathfrak{sl}_2)$ ở đặc số $p$.

## Kiến thức cần có

Từ Chương 1 bạn cần [[lie-subalgebra|đại số Lie con]], [[lie-ideal|iđêan Lie]] và [[quotient-lie-algebra|đại số Lie thương]], [[lie-algebra-homomorphism|đồng cấu đại số Lie]], [[lie-module|môđun Lie]] và ánh xạ $\operatorname{ad} x$. Từ Chương 2 bạn cần các môđun $V(m)$ của $\mathfrak{sl}_2$ và toán tử $c$. Từ A6 bạn cần [[left-module|môđun trái]] và [[weyl-algebra|đại số Weyl]] (Chương 1) và tích tensor của hai đại số (Chương 5). Từ Chương 8 của A6 bạn cần [[tensor-algebra|đại số tensor]], [[free-algebra|đại số tự do]] và [[symmetric-algebra|đại số đối xứng]]. Mục 10.7 phỏng theo [[group-presentation|phép trình bày nhóm]] trong A3, Chương 11.

## Quy ước

Trong chương này $k$ là một trường bất kỳ, và một mục nói rõ khi nó cần nhiều hơn. Ở đây một đại số Lie có thể có số chiều vô hạn, vì các đại số Lie tự do của Mục 10.6 là như vậy. Một đại số là một đại số kết hợp trên $k$ có đơn vị $1$, và một đồng cấu đại số đưa $1$ đến $1$. Ta viết $[a, b] = ab - ba$ trong mọi đại số kết hợp. Theo @prop:lalg-associative điều này làm cho đại số ấy thành một đại số Lie.
