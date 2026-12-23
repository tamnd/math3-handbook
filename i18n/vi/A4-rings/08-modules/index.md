---
title: Môđun và các đồng cấu của chúng
source: content/A4-rings/08-modules/index.md
source_hash: "b172fb7d"
translator: agent
reviewed_by: ""
---

Ba cấu trúc của các tập trước trông giống nhau. Một không gian vectơ trên một trường $F$ có một phép cộng và một phép nhân với các phần tử của $F$. Một nhóm abel có một phép cộng, và một số nguyên $n$ tác động lên nó bởi $na = a + \dots + a$. Một toán tử tuyến tính $T$ trên một không gian $V$ biến $V$ thành một không gian mà mọi đa thức $f$ tác động lên, bởi $f \cdot v = f(T) v$. Trong mỗi trường hợp, một vành giao hoán tác động lên một nhóm abel: trường $F$, vành $\mathbb{Z}$ hoặc vành $F[x]$. @fig:modh-opening đặt ba trường hợp cạnh nhau.

::: figure fig:modh-opening {fig=a4-modh-opening width=0.95}
Một ý tưởng dưới ba dạng. Trái: mặt phẳng $\mathbb{R}^2$ như một môđun trên $\mathbb{R}$, với một vectơ $v$ và bội $2v$ của nó. Giữa: nhóm $\mathbb{Z}/6$ như một môđun trên $\mathbb{Z}$, trong đó $2$ tác động bằng cách nhân đôi. Phải: mặt phẳng như một môđun trên $\mathbb{R}[x]$, trong đó $x$ tác động bằng phép quay $T$ một góc vuông.
:::

Một môđun trên một vành giao hoán $R$ là một nhóm abel với một phép nhân với các phần tử của $R$ tuân theo các quy tắc của một không gian vectơ. Lý thuyết môđun chứng minh một mệnh đề một lần và nhận được nó cho không gian vectơ, cho nhóm abel và cho toán tử. Các định lý đẳng cấu của A2, A3 và Chương 2 trở thành một định lý. Dạng Smith của A2 cho các ma trận trên $F[x]$ và dạng Smith của A3 cho các ma trận trên $\mathbb{Z}$ trở thành một thuật toán trong Chương 9.

Chương này xây dựng ngôn ngữ. Nó định nghĩa môđun, môđun con, môđun thương và đồng cấu, và chứng minh các định lý đẳng cấu. Nó nghiên cứu tổng trực tiếp, môđun tự do và hạng, các dãy khớp và khi nào chúng chẻ ra, và tính xoắn. Nó kết thúc với các trình bày: một môđun được cho bởi các phần tử sinh và các quan hệ, dưới dạng một ma trận. Một gói Go tìm cấp của một môđun trên $\mathbb{Z}$ từ ma trận của nó.

## Mục tiêu

Học xong chương này, bạn có thể:

- nhận ra không gian vectơ, nhóm abel, iđêan, vành thương và môđun $V_T$ của một toán tử là các môđun;
- kiểm tra một tập con có phải môđun con không và một ánh xạ có phải đồng cấu không, và lập các môđun thương;
- chứng minh và dùng các định lý đẳng cấu cho môđun;
- tính $\operatorname{Hom}_R(M, N)$ trong các trường hợp nhỏ, chẳng hạn $\operatorname{Hom}_{\mathbb{Z}}(\mathbb{Z}/m, \mathbb{Z}/n) \cong \mathbb{Z}/\gcd(m, n)$;
- phân biệt một tổng trực tiếp trong với một tổng trực tiếp ngoài, và quyết định một môđun con có phải hạng tử trực tiếp không;
- làm việc với môđun tự do và cơ sở, chứng minh rằng hạng được xác định tốt, và chỉ ra rằng $\mathbb{Q}$ không tự do trên $\mathbb{Z}$;
- quyết định một dãy khớp ngắn có chẻ ra không;
- tìm môđun con xoắn của một môđun trên một miền nguyên;
- viết một môđun bằng các phần tử sinh và các quan hệ, và tính cấp của một môđun trên $\mathbb{Z}$ từ ma trận của nó.

## Kiến thức cần có

Từ Chương 1 và 2 bạn cần [[commutative-ring|vành giao hoán]], [[ideal|iđêan]], [[ring-homomorphism|đồng cấu vành]], [[quotient-ring|vành thương]], [[maximal-ideal|iđêan tối đại]] và sự kiện rằng một vành khác không có một iđêan tối đại. Từ Chương 3 bạn cần [[integral-domain|miền nguyên]]. Từ A1 bạn cần [[vector-space|không gian vectơ]], [[linear-map|ánh xạ tuyến tính]], [[basis|cơ sở]], [[dimension|số chiều]], [[matrix|ma trận]] và [[determinant|định thức]]. Từ A2 bạn cần [[quotient-space|không gian thương]], [[exact-sequence|dãy khớp]] (Chương 2) và [[module-of-operator|môđun của toán tử]] (Chương 7). Từ A3 bạn cần [[abelian-group|nhóm abel]], [[quotient-group|nhóm thương]], các định lý đẳng cấu cho nhóm (Chương 3), và [[free-abelian-group|nhóm abel tự do]] và [[torsion-subgroup|nhóm con xoắn]] (Chương 8).
