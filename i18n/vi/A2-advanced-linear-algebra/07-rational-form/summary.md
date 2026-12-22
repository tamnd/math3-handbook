---
title: Tóm tắt
source: content/A2-advanced-linear-algebra/07-rational-form/summary.md
source_hash: "8739953c"
translator: agent
reviewed_by: ""
---

- Một toán tử $T$ trên $V$ biến $V$ thành một môđun $V_T$ trên $F[x]$, với $p \cdot v = p(T)v$ (@def:rcf-module-of-operator). Các môđun con là các không gian con bất biến, các ánh xạ môđun là các ánh xạ tuyến tính giao hoán với các toán tử, và một đẳng cấu $V_A \cong V_B$ là một sự đồng dạng (@prop:rcf-dictionary).
- Không gian con cyclic $Z(v)$ có cơ sở $v, Tv, \dots, T^{d-1}v$ với $d = \deg m_{T,v}$, và trong cơ sở này $T$ có ma trận đồng hành $C(m_{T,v})$ (@thm:rcf-cyclic-companion). Đa thức đặc trưng và đa thức tối tiểu của $C(p)$ đều là $p$.
- Các phép biến đổi hàng và cột trên $F[x]$ đưa mọi ma trận đa thức vuông về dạng Smith $\operatorname{diag}(d_1, \dots, d_n)$ của nó với $d_1 \mid d_2 \mid \dots$, và $d_j = D_j / D_{j-1}$ với $D_j$ là ước chung lớn nhất của các định thức con cấp $j \times j$ (@thm:rcf-smith-form).
- Các nhân tử bất biến của $A$ là các phần tử khác hằng của dạng Smith của $xI - A$. Tích của chúng là $\chi_A$ (@eq:rcf-product), và các ma trận đồng dạng có cùng các nhân tử bất biến (@prop:rcf-similar-same).
- Mọi $A$ đồng dạng với đúng một ma trận $C(d_1) \oplus \dots \oplus C(d_s)$ với $d_1 \mid \dots \mid d_s$, là dạng chính tắc hữu tỉ của nó, và $m_A = d_s$ (@thm:rcf-rational-form).
- Hai ma trận đồng dạng khi và chỉ khi $xI - A \approx xI - B$ trên $F[x]$, khi và chỉ khi chúng có cùng các nhân tử bất biến (@thm:rcf-similarity). Một toán tử cyclic khi và chỉ khi $m_T = \chi_T$ (@cor:rcf-cyclic-test).
- Các ước sơ cấp là các lũy thừa nguyên tố $q^e$ trong các nhân tử bất biến đã phân tích. Mọi ma trận đồng dạng với tổng các ma trận đồng hành của chúng (@thm:rcf-elementary-form), và khi $\chi_A$ tách thành các nhân tử bậc nhất, tổng này là dạng Jordan (@cor:rcf-jordan-again).
- Các nhân tử bất biến không thay đổi khi trường lớn lên. Vậy hai ma trận trên $F$ đồng dạng trên một trường lớn hơn $K$ thì đồng dạng trên $F$ (@thm:rcf-field-independent).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $V_T$ | môđun trên $F[x]$ của một toán tử $T$ | @sec:rcf-module |
| $Z(v)$ | không gian con cyclic của một vectơ $v$ dưới $T$ | @sec:rcf-cyclic |
| $C(p)$ | ma trận đồng hành của một đa thức chuẩn hóa $p$ | @sec:rcf-cyclic |
