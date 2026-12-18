---
title: Ghi chú
source: content/A5-galois-theory/07-cyclotomic/notes.md
source_hash: "83ff952b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Gauss [@gauss1801] khép lại Disquisitiones Arithmeticae bằng một phần về phép chia đường tròn. Ông chứng minh rằng $\Phi_p$ bất khả quy với một số nguyên tố $p$, nhóm các nghiệm thành các chu kỳ, và giải các chu kỳ bằng một dây chuyền các phương trình bậc thấp hơn. Với $p = 17$, mọi phương trình trong dây chuyền đều là bậc hai, và điều này cho đa giác đều 17 cạnh, được tìm ra năm 1796 (@exr:cycl-gauss-17). Gauss phát biểu rằng đa giác đều $n$ cạnh dựng được đúng khi $n$ là một lũy thừa của 2 nhân với các số nguyên tố Fermat phân biệt. Ông chỉ chứng minh điều kiện đủ, và Wantzel [@wantzel1837] chứng minh điều kiện cần năm 1837. Richelot tính xong đa giác đều 257 cạnh năm 1832, và Hermes dành khoảng mười năm cho đa giác đều 65537 cạnh.

Chứng minh tính bất khả quy của Gauss áp dụng cho các số nguyên tố. Năm 1854 Kronecker chứng minh rằng $\Phi_n$ bất khả quy với mọi $n$, và năm 1857 Dedekind đưa ra chứng minh bằng cách rút gọn modulo các số nguyên tố mà @sec:cycl-irreducible theo.

Kummer [@kummer1847] nghiên cứu vành $\mathbb{Z}[\zeta_p]$, với hy vọng phân tích $x^p + y^p$ thành các nhân tử bậc nhất và nhờ đó chứng minh định lý lớn Fermat. Sự phân tích thành các phần tử ở đó không duy nhất với $p = 23$, và ông khôi phục nó bằng các nhân tử nguyên tố lý tưởng (@exr:cycl-kummer). Dedekind biến chúng thành các iđêan của A4.

Năm 1853 Kronecker [@kronecker1853] phát biểu rằng mọi mở rộng abel của $\mathbb{Q}$ đều nằm trong một trường chia đường tròn. Weber [@weber1886] công bố một chứng minh năm 1886, và Hilbert đưa ra một chứng minh đầy đủ năm 1896. “Giấc mơ tuổi trẻ” của Kronecker là mô tả các mở rộng abel của các trường khác theo cùng cách đó, bằng các giá trị đặc biệt của các hàm giải tích. Với các trường bậc hai ảo, điều này thực hiện được bằng các hàm eliptic, và nó dẫn đến lý thuyết trường lớp.

## Đi tiếp về đâu

Chương 8 ghép các căn bậc $n$ $\sqrt[n]{a}$ vào một trường đã chứa $\zeta_n$, và tìm được một nhóm Galois cyclic. Một mở rộng căn thức được xây dựng thành hai tầng: một tầng chia đường tròn, là abel theo @thm:cycl-galois-group, và các mở rộng Kummer bên trên nó. Chương 8 dùng điều này để chứng minh rằng các phương trình giải được bằng căn thức có nhóm giải được, và Chương 9 áp dụng nó cho phương trình bậc năm. Chương 10 rút gọn các đa thức modulo các số nguyên tố để tìm các kiểu chu trình trong nhóm Galois, như @thm:cycl-mod-q làm với $\Phi_n$. Chương 12 đặt mọi $\mathbb{Q}(\zeta_{p^k})$ vào một mở rộng vô hạn của $\mathbb{Q}$, có nhóm Galois là nhóm các phần tử khả nghịch của các số nguyên $p$-adic. Kệ lý thuyết số tiếp tục với $\mathbb{Z}[\zeta_n]$, các phần tử khả nghịch và các iđêan của nó.

Gói `cyclotomic` xây dựng $\Phi_n$ bằng các đa thức hệ số nguyên `zpoly` của A4. Trong Mathlib [@mathlib2026], `Polynomial.cyclotomic n R` là $\Phi_n$ trên một vành $R$. Bổ đề `Polynomial.prod_cyclotomic_eq_X_pow_sub_one` là @prop:cycl-product. `Polynomial.cyclotomic.irreducible_rat` là @thm:cycl-irreducible, và `Polynomial.natDegree_cyclotomic` cho bậc $\varphi(n)$. `CyclotomicField n ℚ` là trường đó, và lớp `IsCyclotomicExtension` nói rằng một trường được sinh bởi các căn của đơn vị. `IsCyclotomicExtension.Rat.galEquivZMod` là @thm:cycl-galois-group, và `IsPrimitiveRoot.autToPow` gửi $\sigma$ tới số mũ $a$ với $\sigma(\zeta) = \zeta^a$. `Nat.exists_prime_gt_modEq_one` là phần 2 của @prop:cycl-primes-1-mod-n. Mathlib không có các chu kỳ Gauss và không có định lý Kronecker-Weber.

## Sách khác

[@dummitfoote2004, Sections 13.6 and 14.5] trình bày cùng nội dung: các đa thức chia đường tròn, tính bất khả quy của chúng, nhóm Galois, và đa giác đều 17 cạnh cùng các chu kỳ của nó. Ireland và Rosen [@irelandrosen1990] đi theo phía số học. Chương 6 của họ dùng tổng Gauss để chứng minh luật thuận nghịch bậc hai, và Chương 13 nghiên cứu vành $\mathbb{Z}[\zeta_p]$ và sự phân rã của các số nguyên tố trong đó. Cox [@cox2011] trình bày đầy đủ các chu kỳ của Gauss và phép dựng các đa giác, kèm lịch sử.
