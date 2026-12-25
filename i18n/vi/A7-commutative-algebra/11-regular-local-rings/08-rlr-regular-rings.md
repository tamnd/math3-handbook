---
title: "Vành chính quy"
label: sec:rlr-regular-rings
source: content/A7-commutative-algebra/11-regular-local-rings/08-rlr-regular-rings.md
source_hash: "b55b7f55"
translator: agent
reviewed_by: ""
---

## Mọi điểm cùng lúc

::: definition def:rlr-regular-ring (Vành chính quy)
Một vành Noether $A$ là một **vành chính quy** nếu $A_{\mathfrak{p}}$ là một vành địa phương chính quy với mọi iđêan nguyên tố $\mathfrak{p}$ của $A$.
:::

::: lean def:rlr-regular-ring
:::

Định nghĩa này hỏi về mọi iđêan nguyên tố chứ không chỉ về các iđêan tối đại. Với một vành có chiều $1$, khác biệt này nhỏ. Cho $A$ là một miền nguyên Noether có chiều $1$. Địa phương hóa của nó tại $0$ là một trường, và trường thì chính quy. Theo @prop:rlr-dimension-one, các địa phương hóa tại các iđêan tối đại chính quy đúng khi chúng là vành định giá rời rạc. Vậy $A$ chính quy đúng khi mọi địa phương hóa ấy là vành định giá rời rạc. Mục 10.4 gọi một vành như vậy là miền Dedekind (@prop:dede-local), và không chứng minh nào trong chương này dùng điều đó. Vành $\mathbb{Z}[\sqrt{-5}]$ chính quy, dù nó không có phân tích duy nhất. Vành $\mathbb{Z}[\sqrt{-3}]$ không chính quy.

::: proposition prop:rlr-polynomial (Vành đa thức trên vành chính quy)
Nếu $A$ là một vành chính quy, thì $A[x]$ cũng vậy. Nói riêng, $k[x_1, \dots, x_n]$ và $\mathbb{Z}[x_1, \dots, x_n]$ là các vành chính quy, với mọi trường $k$.
:::

::: proof
Vành $A[x]$ là Noether. Cho $\mathfrak{q}$ là một iđêan nguyên tố của $A[x]$ và $\mathfrak{p} = \mathfrak{q} \cap A$. Các phần tử của $A \setminus \mathfrak{p}$ không thuộc $\mathfrak{q}$, nên $A[x]_{\mathfrak{q}}$ là một địa phương hóa của $A_{\mathfrak{p}}[x]$, tại iđêan nguyên tố mà $\mathfrak{q}$ sinh ra. Vành $A_{\mathfrak{p}}$ chính quy theo giả thiết. Vậy ta có thể giả sử $A$ là một vành địa phương chính quy với iđêan tối đại $\mathfrak{p}$, trường thặng dư $\kappa$ và chiều $d$. Ta so sánh các phần tử sinh của $\mathfrak{q}$ với một xích các iđêan nguyên tố nằm dưới nó.

Vành $A[x]/\mathfrak{p}A[x] = \kappa[x]$ là một miền iđêan chính, và ảnh của $\mathfrak{q}$ trong đó là một iđêan nguyên tố.

*Ảnh là $0$.* Khi đó $\mathfrak{q} = \mathfrak{p}A[x]$ có $d$ phần tử sinh. Cho $\mathfrak{p}_0 \subset \dots \subset \mathfrak{p}_d = \mathfrak{p}$ là một xích các iđêan nguyên tố của $A$. Các iđêan $\mathfrak{p}_iA[x]$ là nguyên tố, vì $A[x]/\mathfrak{p}_iA[x] = (A/\mathfrak{p}_i)[x]$ là một miền nguyên. Chúng khác nhau, vì $\mathfrak{p}_iA[x] \cap A = \mathfrak{p}_i$. Vậy $\dim A[x]_{\mathfrak{q}} \ge d$.

*Ảnh là $(\bar h)$ với $\bar h \ne 0$.* Khi đó $\mathfrak{q} = \mathfrak{p}A[x] + (h)$, với $h$ là một phần tử nâng của $\bar h$ trong $\mathfrak{q}$, và $\mathfrak{q}$ có $d + 1$ phần tử sinh. Xích ở trên cùng với bước $\mathfrak{p}A[x] \subset \mathfrak{q}$ cho $\dim A[x]_{\mathfrak{q}} \ge d + 1$.

Trong cả hai trường hợp, iđêan tối đại của $A[x]_{\mathfrak{q}}$ không có nhiều phần tử sinh hơn chiều. Vậy vành địa phương này chính quy. Các trường và $\mathbb{Z}$ là các vành chính quy, và quy nạp theo $n$ cho khẳng định cuối cùng.
:::

::: lean prop:rlr-polynomial
:::

Với $k[x_1, \dots, x_n]$, điều này cho lại rằng các vành địa phương trong @prop:rlr-polynomial-local là chính quy, và nó bao gồm cả các iđêan nguyên tố không tối đại. Chứng minh dùng việc $A_{\mathfrak{p}}$ chính quy với mỗi iđêan nguyên tố $\mathfrak{p}$, và đây chính là định nghĩa.

## Hai định lý của đại số đồng điều

Một vành địa phương chính quy có phải là một vành chính quy không? Câu hỏi là các địa phương hóa của nó tại các iđêan nguyên tố nhỏ hơn có chính quy không. Một iđêan nguyên tố $\mathfrak{p}$ của $A$ có thể cần nhiều phần tử sinh hơn hẳn độ cao của nó, và không rõ $\mathfrak{p}A_{\mathfrak{p}}$ có cần ít hơn không.

- Định lý Serre: nếu $A$ là một vành địa phương chính quy và $\mathfrak{p}$ là một iđêan nguyên tố của $A$, thì $A_{\mathfrak{p}}$ là một vành địa phương chính quy.
- Định lý Auslander và Buchsbaum: mọi vành địa phương chính quy đều là miền phân tích duy nhất [@auslanderbuchsbaum1959].

Ta phát biểu cả hai mà không chứng minh. A16 chứng minh chúng. Ở đó Serre đặc trưng các vành địa phương chính quy bằng sự tồn tại của giải thức tự do hữu hạn cho mọi môđun hữu hạn sinh, và tính chất này chuyển được sang các địa phương hóa. Theo định lý Serre, một vành Noether là chính quy ngay khi các địa phương hóa của nó tại các iđêan tối đại là chính quy. Vậy một đa tạp chính quy tại mọi điểm của nó có vành tọa độ chính quy. Với đường bậc ba xoắn ta thấy điều này trực tiếp, vì $k[X] \cong k[t]$. Không chứng minh nào trong chương này dùng một trong hai định lý ấy.

Trong chiều $1$, định lý thứ hai nói rằng một vành định giá rời rạc là một miền phân tích duy nhất, điều mà @lem:dede-powers cho thấy. Với chiều $2$, @exr:rlr-ufd cho một chứng minh bằng các phương pháp của cuốn sách này. Theo @prop:kpit-ufd, định lý nói rằng mọi iđêan nguyên tố có độ cao $1$ trong một vành địa phương chính quy là iđêan chính. Trên một đa tạp chính quy, mỗi siêu mặt được cho bởi một phương trình ở gần mỗi điểm.

@fig:rlr-map tập hợp các kết quả của chương.

::: figure fig:rlr-map {fig=a7-rlr-map width=0.95}
Các kết quả của chương. Một vành địa phương chính quy là một vành có $\dim A = \operatorname{edim} A$. Mũi tên hai chiều dẫn tới một điều kiện tương đương, và mũi tên một chiều dẫn tới một hệ quả. Điều kiện về hạng là cho một điểm của một đa tạp như trong @thm:rlr-jacobian. Hai định lý trong các khung nét đứt được phát biểu mà không chứng minh.
:::

::: check chk:rlr-regular-rings
1. Vành $\mathbb{Z}/6$ có phải là một vành chính quy không? Còn $\mathbb{Z}/4$ thì sao?
2. Trong chứng minh của @prop:rlr-polynomial, trường hợp nào xảy ra với $A = \mathbb{Z}_{(p)}$ và $\mathfrak{q} = (p, x^2 + 1)$, khi $x^2 + 1$ bất khả quy theo modulo $p$?
3. Trong @exr:rlr-ufd, giả thiết chiều $2$ được dùng ở đâu?
:::
